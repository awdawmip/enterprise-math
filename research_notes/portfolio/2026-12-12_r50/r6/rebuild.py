"""Recreate three historical grids entirely from publicly committed inputs.

Normal mode starts from the SHA-checked, reproduced recurrence and moments.
--derive also derives the recurrence and both GMP programs from public sources.
No network, LP solver, historical ZIP, private document or native state needed.
"""
import argparse
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import io
import json
from math import ceil, floor
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "portable_direct"
PIN = {
    "2026-11-26_r6_prefix1095_frobenius_certificate.py":
        "1808c556464cc8d21b462697dac0bf500020367640b5557bbe01343c124665e9",
    "2026-11-27_r6_prefix1126_anchor_compact.json":
        "90d2891844e2db432af6efb66be7325f914f1934ad553d7d6e61cf9182cc88ff",
    "prefix1141/fixture1141.json":
        "cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a",
    "2026-11-30_r6_prefix1206_moment.cpp":
        "45834e277216f907a79960e076bf896adfe1a8c14a0f6e7f698838e6185ab805",
    "2026-11-30_r6_prefix1206_refine.py":
        "9b09aea8d0fd30e0f25dcfc0aad8e08676e53b9df7b94f108a9b8db08f0f8451",
    "2026-12-01_r6_prefix1222_point.py":
        "72380068ea336f4e0ef8b3da06e4f2782fb35c4277c87f44beee7cd0f0dd9f94",
    "2026-12-01_r6_prefix1226_verify.py":
        "6e80873b6ad84433aa164a951a24ee9b5dd4ae92edb9d1066fb1748599555c87",
    "2026-12-01_r6_prefix1227_compact.json.zlib.b64":
        "77a829d2062a5fcfb6bb6bf325df3ef9304744b979410e283dee7a80b201bcc6",
}
SHA_GRID = {
    1222: "fd5521a8ba21e1c60b78958241fbfcea8d3e7da01c0e7b57b801b5d1ffd2103e",
    1225: "b8ede1f80f71e91547d23ca0b5b30ff0ffc1a794c42f1e78e93b704371733a4d",
    1228: "e18b947e0eb685c7e0f54568cd405455c5fa3f012d00cad4be4a56d17d078cea",
}
SHA_MOM = (
    "179223f72a1938f6fdd56cf5a02c83938d1de954a24230447bb61fa4bfad3e69",
    "4117cbafc5a073ea37e28543513ff329ed95c148e08ab46161d66e15818032ee",
)
SHA_CPP = (
    "53ef6a91c5f16be79bd688df4c5a7ee34f0076707f5ffc6598fe994e78ac8733",
    "5f945b251c6c8ea14cde494741072a61b5fba3e975f989c3e264787a63abab29",
)
SHA_REC = "cd27dacff0697fa1a63a464270731312ae1250943a836829a1dc73478433a1d5"
SHAPE = [(10000, 0), (10400, 0), (10800, 0), (11200, 1), (11200, 2),
         (11200, 0), (11600, 0), (12000, 0), (14400, 0), (16000, 0),
         (20000, 0), (14400, 1), (14400, 2)]


def source(name):
    raw = (SOURCE / name).read_bytes()
    assert sha256(raw).hexdigest() == PIN[name], name
    return raw.decode()


def data():
    raw = (HERE / "data.json").read_bytes()
    assert sha256(raw).hexdigest() == "25bb953fc37efb231b79bcfaf4f6acba7295ac3b142dd7943aa5d39e97fc33c7"
    return json.loads(raw)


def execute(fragment):
    # Only hash-checked local mathematical source fragments are used.
    names = {}
    with redirect_stdout(io.StringIO()):
        exec(fragment, names)
    return names


def derive():
    ns = execute(source("2026-11-26_r6_prefix1095_frobenius_certificate.py").split("basis=[]")[0])
    rec = dict(ps=[[[str(x) for x in row] for row in p] for p in ns["ps"]],
               qs=list(map(str, ns["qs"])), es=list(map(str, ns["es"])),
               V=[[str(x) for x in row] for row in ns["V"].tolist()],
               nums=ns["nums"], pbound=str(ns["pbound"]), qbound=str(ns["qbound"]))
    cpp = source("2026-11-30_r6_prefix1206_moment.cpp").replace(",10,205)", ",10,225)")
    head, main = cpp.split("int main(){")
    radial, coupled = main.split("auto m1=")
    ks = "10000,10400,10800,11200,11600,12000,14400,16000,20000"
    tails = ("auto m1=" + coupled, radial.replace("10800,11200", ks) + "}\n")
    texts = []
    for i, tail in enumerate(tails):
        program = head + "int main(){" + tail
        assert sha256(program.encode()).hexdigest() == SHA_CPP[i]
        file = f"mom{i}.cpp"
        Path(file).write_text(program)
        subprocess.run(["g++", "-O3", file, "-lgmpxx", "-lgmp", "-o", f"mom{i}"], check=True)
        texts.append(subprocess.check_output([f"./mom{i}"]).decode())
    return rec, texts


def point():
    # End immediately after the two point rows. The archival files were used
    # only for the grid scale and a comparison with the old enclosure.
    s = source("2026-12-01_r6_prefix1222_point.py")
    s = (s[:s.index("old=json.load")] + "G=S=10**218\n"
         + s[s.index("m=[floor(S*c.mid())"):s.index("for i in range(2):\n pay=")])
    state = execute(s)
    assert state["e"] == [14, 14]
    return dict(G=10**218, m=state["m"], e=state["e"], cols=state["C"])


def grids(rec, moments):
    cache = json.dumps(rec, indent=2)
    assert sha256(cache.encode()).hexdigest() == SHA_REC
    Path("recurrence1168.json").write_text(cache)
    Path("fixture1141.json").write_text(source("prefix1141/fixture1141.json"))
    anchor = source("2026-11-27_r6_prefix1126_anchor_compact.json")
    Path("anchor_compact.json").write_text(anchor)
    raw = {}
    for i, packet in enumerate(moments):
        assert sha256(packet.encode()).hexdigest() == SHA_MOM[i]
        for k, j, value in map(str.split, packet.splitlines()):
            raw[int(k), int(j)] = int(value)
    assert len(raw) == 13 and set(raw) == set(SHAPE)

    grid = point()
    s = source("2026-11-30_r6_prefix1206_refine.py")
    # Reuse N=600 Frobenius data and the directed integral recurrence,
    # including its small exact tests. No earlier fitted rows are supplied.
    ns = execute(s[:s.index("# For n>N")].replace("import fiber1154 as f", ""))
    N, internal, basis = ns["N"], ns["IGRID"], ns["basis"]
    assert N == 600 and internal == 10**500
    pkt = json.loads(anchor)
    center = [F(int(x), 10**120) for x in pkt["center"]]
    W = [[F(int(x), 10**140) for x in row] for row in pkt["weighted_columns_rows"]]
    dr = [F(int(x), 10**140) for x in pkt["rounding_radii"]]
    assert max(abs(center[i]) + sum(map(abs, W[i])) + dr[i] for i in range(6)) < 1

    @lru_cache(None)
    def integrals(k, root):
        return [ns["integR"](k, h, N + 5, R=root**2, root=root) for h in (0, 1)]

    def observe(i, prec, power, wide=False):
        k, j = SHAPE[i - 2]
        root = F(33, 25) if wide else F(13, 10)
        R = root**2
        ints = integrals(k, root)
        M, J, G = 10**prec, 10**(prec + 3), 10**power
        v = raw[k, j] // 10**(225 - prec)

        def down(c, interval):
            lo, hi = sorted(t * c.numerator * J // (internal * c.denominator) for t in interval)
            assert lo == hi
            return lo

        row = []
        for a, z, h, _, _ in basis:
            off = int(a)
            half = int(2 * (a - off))
            arr = z if not j else h[j - 1]
            total = sum(down(c[0] if not j else c, ints[half][off + n + bool(j)])
                        for n, c in enumerate(arr))
            row.append(F(total, J))
        row.extend([F(0)] * 2)
        if j:
            row[3 + j] = F(down(F(1), ints[0][j]), J)
        b = sum(x * y for x, y in zip(row, center)) - F(2 * v + 1, 2 * M)
        col = ([sum(row[t] * W[t][l] for t in range(6)) for l in range(6)]
               + [row[t] * dr[t] for t in range(6)])
        tails = sum(64 * T * root**int(2 * a) * (R / 2)**(N + 1) / (1 - R / 2)
                    for a, _, _, _, T in basis)
        extra = tails * R**(1 + bool(j))
        if not wide:
            assert tails * R**3 < F(2, 10**226)
            if power >= 222:
                extra = F(2, 10**226)
        tail = (F(6**(j + 1), j + 1) if j else F(1)) * (1 - R / 36)**k
        error = tail + F(1, 2 * M) + extra + F(4 * (N + 1) + 1, J)
        nums = [floor(G * x) for x in [b, *col]]
        return v, row, nums, ceil(G * error) + 13

    def append(g, nums, e):
        g["m"].append(nums[0])
        g["e"].append(e)
        for col, x in zip(g["cols"], nums[1:]):
            col.append(x)

    # The old G=10^214 rows also reconstruct the historical payment fields.
    rows = []
    old_values = []
    for i, (k, j) in enumerate(SHAPE, 2):
        _, _, previous, old_e = observe(i, 211 if j else 217, 214, wide=i in (2, 8))
        v, row, nums, radius = observe(i, 221, 218, wide=i == 2)
        pay = sum(abs(x - y * 10000) for x, y in zip(nums, previous)) + radius
        assert pay <= 10000 * old_e
        rec = dict(i=i, k=k, channel=j, row=list(map(str, row)), radius=radius,
                   raw=str(v), nesting_payment=pay)
        if i > 2:
            rec["inherited"] = True
        rows.append(rec)
        append(grid, nums, radius)
        old_values.append(nums)
    g22 = dict(grid, rows=rows, R="1089/625")
    check(1222, g22)

    def scale(g, power):
        s = 10**power // g["G"]
        return dict(G=s * g["G"], m=[s * x for x in g["m"]], e=[s * x for x in g["e"]],
                    cols=[[s * x for x in col] for col in g["cols"]])

    g25 = scale(g22, 222)
    for i in range(3, 15):
        _, _, nums, radius = observe(i, 221, 222)
        pay = sum(abs(x - y * 10000) for x, y in zip(nums, old_values[i - 2])) + radius
        assert pay <= g25["e"][i]
        g25["m"][i], g25["e"][i] = nums[0], radius
        for col, x in zip(g25["cols"], nums[1:]):
            col[i] = x
    g25.update(rows=rows, R=g22["R"])
    check(1225, g25)

    g28 = scale(g25, 226)
    new_rows = []
    payments = []
    for i, (k, j) in enumerate(SHAPE, 2):
        if i < 4:
            new_rows.append(dict(rows[i - 2], radius=g28["e"][i], inherited=True))
            continue
        v, row, nums, radius = observe(i, 225, 226)
        old = [c[i] for c in [g28["m"], *g28["cols"]]]
        pay = sum(abs(x - y) for x, y in zip(nums, old)) + radius
        assert pay <= g28["e"][i]
        payments.append(pay)
        new_rows.append(dict(i=i, k=k, channel=j, row=list(map(str, row)), radius=radius,
                             raw=str(v), nesting_payment=pay))
        g28["m"][i], g28["e"][i] = nums[0], radius
        for col, x in zip(g28["cols"], nums[1:]):
            col[i] = x
    g28.update(rows=new_rows, R="169/100")
    check(1228, g28)
    return {str(k): {field: g[field] for field in ("G", "m", "e", "cols")}
            for k, g in ((1225, g25), (1228, g28))}, payments


def check(tag, grid):
    digest = sha256(json.dumps(grid).encode()).hexdigest()
    assert digest == SHA_GRID[tag], (tag, digest)
    print(tag, digest, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--derive", action="store_true", help="also run SymPy and GMP C++")
    args = parser.parse_args()
    frozen = data()
    base = Path.cwd()
    with TemporaryDirectory(prefix="r6-public-") as tmp:
        try:
            os.chdir(tmp)
            rec, texts = frozen["recurrence"], frozen["moments"]
            if args.derive:
                derived = derive()
                assert derived == (rec, texts)
                print("Symbolic and GMP reconstruction passed", flush=True)
            models, payments = grids(rec, texts)
            assert models == frozen["models"]
            print("All grid hashes and both model cores matched", payments)
        finally:
            os.chdir(base)


if __name__ == "__main__":
    main()
