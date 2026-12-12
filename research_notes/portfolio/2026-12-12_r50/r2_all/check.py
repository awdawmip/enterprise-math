"""Replay the real-coefficient two-node obstruction with the pinned K6 kernel."""
import argparse
from collections import Counter
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("assertions must be enabled")


def sources(root):
    paths = {}
    for record in json.loads((HERE/"inputs.json").read_text())["groups"]["r2_all"]:
        p = root/record["path"]
        data = p.read_bytes()
        assert len(data) == record["bytes"]
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == record["blob"]
        assert sha256(data).hexdigest() == record["sha256"]
        paths[p.name] = p
    spec = spec_from_file_location("r2_original", paths["verify.py"])
    old = module_from_spec(spec)
    spec.loader.exec_module(old)
    return paths, old


def kernel(paths, enlarge=False):
    src = paths["lower.cpp"].read_text()
    if not enlarge:
        # Keep every definition of the previous verifier, omitting only main.
        return src.split("int main() {", 1)[0]
    # The extra two germs are needed only for a pure linear child.
    # Keep the pure-linear part, update the fixed sizes and avoid a shift by 128.
    src = src.split("// Veronese rows", 1)[0]
    changes = {
        "ng == 126 && np == 51": "ng == 128 && np == 53",
        "bit(ng) - 1": "~Mask(0)",
        "assert(lines.size() == 1028);": "assert(lines.size() == 1114);",
        "// Pair 125 has identical outputs.": "// Pair 127 has identical outputs.",
    }
    for start, replacement in changes.items():
        assert src.count(start) == 1
        src = src.replace(start, replacement)
    return src


def samples(f, rows, enlarge=False):
    P = list(f.P)
    G = []
    for a, b, w in f.E:
        G.extend([(a,b,w,1), (b,a,w,1)])
    for a, b, edge in f.DATA["extra"]:
        G.append((a,b,f.E[edge][2],1))
    assert len(G) == 125
    if enlarge:
        P.extend([(6,15,80), (3,12,235)])
        G.extend([(51,4,2,1), (52,23,15,1)])
    a, b, edge = f.DATA["reverse"]
    G.append((a,b,f.E[edge][2],-1))
    out, codes, extra = [], {}, []
    for j, (a,b,k,direction) in enumerate(G):
        p = P[a]
        q = P[b] if direction == 1 else f.neg(P[b])
        u = f.N[k]
        assert any(f.cross(p,q)) and f.dot(p,u) == f.dot(q,u) == 0
        answer = []
        for n in (u, f.neg(u)):
            key = f.label(rows,p,q,n)
            answer.append(codes.setdefault(key, len(codes)))
        assert (answer[0] != answer[1]) == (j+1 < len(G))
        out.append((a,b,k,direction,*answer))
    assert len(codes) == 35
    if enlarge:
        for a,b,k,direction,h,j in out[125:127]:
            extra.append(dict(p=P[a],q=P[b],normal=f.N[k],
                              sides=[next(t for t in codes if codes[t]==u) for u in (h,j)]))
    header = ""
    for type_name, name, matrix in (("Vec","P",P), ("Vec","N",f.N), ("Germ","G",out)):
        header += f"constexpr {type_name} {name}[] = {{\n"
        header += "".join("    {" + ", ".join(map(str,r)) + "},\n" for r in matrix)
        header += "};\n"
    return header, dict(points=len(P), germs=len(out), direct_scores=2*len(rows)*len(out),
                        extra=extra, header_sha256=sha256(header.encode()).hexdigest())


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    parser.add_argument("--portable", action="store_true", help="omit host-specific CPU flags")
    parser.add_argument("--sanitize", action="store_true",
                        help="enable undefined-behavior checks and a smaller pure-linear cache")
    args = parser.parse_args()
    paths, old = sources(args.root)
    rows = old.directions()
    results = {}
    for enlarge, job in [(True, "extra"), (False, "all")]:
        header, audit = samples(old, rows, enlarge)
        if not enlarge:
            assert audit["header_sha256"] == json.loads(paths["verification.json"].read_text())[
                "witnesses"]["header_sha256"]
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder/"inputs.hpp").write_text(header)
            (folder/"kernel.hpp").write_text(kernel(paths, enlarge))
            command = [os.environ.get("CXX","g++"), "-std=c++17", "-O3", "-Wall", "-Wextra"]
            if not args.portable:
                command.append("-march=native")
            if args.sanitize:
                command.extend(["-DCACHE_BITS=20", "-fsanitize=undefined",
                                "-fno-sanitize-recover=all"])
            command.extend(["-I", tmp, str(HERE/(job+".cpp")), "-o", str(folder/job)])
            subprocess.run(command, check=True)
            audit["result"] = json.loads(subprocess.check_output([str(folder/job)]))
            results[job] = audit
    print(json.dumps(results, sort_keys=True, indent=2))


if __name__ == "__main__":
    run()
