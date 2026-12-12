"""Reconstruct the frozen R2 bytes. Only an exact match passes the old checker."""
from argparse import ArgumentParser
import base64
from hashlib import sha256
from itertools import islice
import json
import lzma
from pathlib import Path
from random import Random
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FAMILY = "P000_PHILOSOPHY_FIRST_RETURN_PROFILE_1WL_N13_COLLISION_FRONTIER"
CHECKER = ROOT / "research_checks" / (FAMILY + "_CHECK_20260902.py")
BASE = ROOT / "research_artifacts" / FAMILY
CERT = BASE / "P000_Q29_RETURN_PROFILE_1WL_N13_EXACT_ORBIT_CERTIFICATE_V1.json"
CHECKSUM = "d7e6e3ce9211fd7b4787c9cdf01315c1f9a8ce44b08e6e25ce1367166cb21de5"
MANIFEST = "0ede009b974b5cd3a4ca6458d8db1cfb64838854053b248f5db3e98a0f1ce05e"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sha(b):
    return sha256(b).hexdigest()


def encoded(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode("ascii")


def instance():
    check(sha(CHECKER.read_bytes()) == CHECKSUM, "checker drift")
    check(sha(CERT.read_bytes()) == MANIFEST, "manifest drift")
    return json.loads(CERT.read_bytes()), runpy.run_path(str(CHECKER))


def draws(r, seed, old):
    # Restore the sorted stubs after an accepted draw. Within a rejection
    # loop, reshuffle the current permutation, including after disconnection.
    first = [i for i in range(13) for _ in range(2 + int(i < r))]
    rng = Random(seed)
    stubs = first.copy()
    while True:
        rng.shuffle(stubs)
        rows = [0]*13
        for i, j in zip(stubs[::2], stubs[1::2]):
            if i == j or (rows[i] >> j) & 1:
                break
            rows[i] |= 1 << j
            rows[j] |= 1 << i
        else:
            if old["conn"](rows):
                yield tuple(rows)
                stubs = first.copy()


def graph6(adj):
    bits = 0
    for v, row in enumerate(adj):
        for i in range(v):
            bits = (bits << 1) | ((row >> i) & 1)
    return "L" + "".join(chr(63+((bits >> k) & 63)) for k in range(72, -1, -6))


def keys(rows, old, labelg):
    if labelg is None:
        for g in rows:
            yield sha(old["packet"](old["g6"](g))[2].encode())
    else:
        block = ("\n".join(rows) + "\n").encode("ascii")
        output = subprocess.check_output([str(labelg), "-qg"], input=block).splitlines()
        check(len(output) == len(rows) and all(len(g) == 14 for g in output), "labelg output")
        yield from output


def recover(r, m, old, labelg):
    reps = {}
    last = 0
    count = 0
    for seed, n in m["discovery_runs"][str(r)]:
        rows = [graph6(g) for g in islice(draws(r, seed, old), n)]
        for g, key in zip(rows, keys(rows, old, labelg)):
            count += 1
            if key not in reps:
                reps[key] = g
                last = count
    check(len(reps) == old["REPS"][r], ("representative count", r, len(reps)))
    ordered = sorted(reps.values())
    autos = []
    for g in ordered:
        adj = old["g6"](g)
        first, colors, _ = old["packet"](adj)
        autos.append(old["aut"](adj, first, colors))
    print("sector", r, count, last, len(reps), file=sys.stderr, flush=True)
    return {"graph6": ordered, "aut_sizes": autos}


def packed(data):
    raw = encoded(data)
    payload = base64.b64encode(lzma.compress(raw, preset=9)).decode("ascii")
    result = {"schema": "P000_Q29_N13_REPRESENTATIVE_SHARD_V1",
              "codec": "lzma+base64", "raw_sha256": sha(raw), "payload_b64": payload}
    return raw, encoded(result) + b"\n"


def run(folder, labelg, reuse):
    m, old = instance()
    def save(path, data):
        if reuse and path.is_file():
            check(path.read_bytes() == data, "cached file changed")
        else:
            with path.open("xb") as f:
                f.write(data)
    save(folder / CERT.name, CERT.read_bytes())
    checks = []
    for item in m["payload_shards"]:
        file = folder / item["file"]
        original = (BASE / file.name).read_bytes()
        if reuse and file.is_file():
            body = file.read_bytes()
            check(sha(body) == item["file_sha256"], "unverified cache")
            raw = lzma.decompress(base64.b64decode(json.loads(body)["payload_b64"], validate=True))
        else:
            data = {str(r): recover(r, m, old, labelg) for r in item["sectors"]}
            raw, body = packed(data)
        check(sha(raw) == item["raw_sha256"], ("raw payload mismatch", file.name, sha(raw)))
        check(sha(body) == item["file_sha256"], ("JSON envelope mismatch", file.name, sha(body)))
        save(file, body)
        checks.append(dict(file=file.name, sectors=item["sectors"], original_bytes=len(original),
                           original_sha256=sha(original), matches_original=original == body,
                           payload_sha256=sha(raw), restored_sha256=sha(body), restored_bytes=len(body)))
    n, mass, packets, digest = old["verify"](folder / CERT.name)
    return dict(checker_sha256=CHECKSUM, certificate_sha256=MANIFEST,
                segments=checks, representatives=n, normalized_connected=mass,
                distinct_packets=packets, combined_packet_image_sha256=digest)


def main():
    parser = ArgumentParser()
    parser.add_argument("--labelg", type=Path, help="optional nauty labelg executable")
    parser.add_argument("--out", type=Path, help="new local directory to keep verified R2 files")
    parser.add_argument("--resume", action="store_true", help="accept only byte-verified prior output files")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=args.resume)
        result = run(args.out, args.labelg, args.resume)
    else:
        with TemporaryDirectory() as name:
            result = run(Path(name), args.labelg, False)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
