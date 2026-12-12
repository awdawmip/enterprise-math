"""Read a fixed ordered coefficient on compressed witnesses via the frozen CWM patch."""
from fractions import Fraction
from hashlib import sha1, sha256
import importlib.util
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[2]/"chatgpt_direct/20261007_residual_algebra_patch_7c2e8a/BRC_PATCH.py"
FILE = Path(sys.argv[1]) if len(sys.argv) == 2 else DEFAULT
BLOB = "e3397722b0ee88dc9810cb872a14e7889403eee5"
SOURCE = FILE.read_bytes()
if sha1(f"blob {len(SOURCE)}\0".encode()+SOURCE).hexdigest() != BLOB:
    raise SystemExit("BRC_PATCH.py differs from the frozen source")
spec = importlib.util.spec_from_file_location("frozen_subsequence_patch", FILE)
patch = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = patch
spec.loader.exec_module(patch)


def observe(data, letters):
    # Only contiguous factors can enter the desired coefficient under concatenation.
    pattern = tuple(1 if c == 'A' else 2 for c in letters)
    parts = sorted({pattern[i:j] for i in range(len(pattern)) for j in range(i+1, len(pattern)+1)})
    unit = {(): patch.CWM_ONE}

    def concat(left, right):
        result = {}
        for w in [()]+parts:
            acc = patch.CWM_ZERO
            for i in range(len(w)+1):
                if w[:i] in left and w[i:] in right:
                    acc = patch.add(acc, patch.mul(left[w[:i]], right[w[i:]]))
            if acc.live:
                result[w] = acc
        return result

    def repeat(V, n):
        assert n >= 1 and V[()] == patch.CWM_ONE
        if n == 1:
            return V
        strict = {w: v for w, v in V.items() if w}
        out = dict(unit)
        current = unit
        for t in range(1, min(len(pattern), n)+1):
            current = concat(current, strict)
            if not current:
                break
            # Choose the t contributing copies. Each selection has unit weight.
            number = comb(n, t)
            choose = patch.CWMState(number, Fraction(number), Fraction(1))
            for w, v in current.items():
                out[w] = patch.add(out.get(w, patch.CWM_ZERO), patch.mul(choose, v))
        return out

    assert data["nodes"][:2] == ["A", "B"]
    memo = [patch.signature((i,), len(pattern)) for i in (1, 2)]
    lengths = [1, 1]
    for terms in data["nodes"][2:]:
        value, length = unit, 0
        for child, e in terms:
            assert 0 <= child < len(memo)
            count = int(e, 16)
            value = concat(value, repeat(memo[child], count))
            length += count*lengths[child]
        lengths.append(length)
        memo.append(value)

    def pair(outputs, size):
        u, v = outputs
        assert lengths[u] == lengths[v] == int(size, 16)
        for i in (u, v):
            for x in memo[i].values():
                assert x.total == x.count and x.dominant == 1
        for sub in parts:
            if sub != pattern:
                assert memo[u].get(sub) == memo[v].get(sub)
        a, b = (memo[i].get(pattern, patch.CWM_ZERO).count for i in (u, v))
        assert a != b
        return dict(nodes=max(u, v)+1, length_bits=lengths[u].bit_length(), pattern=letters,
                    difference_hex=format(a-b, "x"))

    out = pair(data['outputs'], data['length_hex'])
    if "stages" in data:
        results = [pair(s['outputs'], s['length_hex']) for s in data['stages']]
        assert results[0]['difference_hex'] == "-2"
        out['stages'] = results
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    a, b = (1, 2, 2, 1), (2, 1, 1, 2)
    assert patch.signature(a, 2) == patch.signature(b, 2)
    sig = [patch.signature(w, 3) for w in (a, b)]
    key = (1, 2, 2)
    assert sig[0][key] == patch.CWM_ONE and key not in sig[1]
    def read(name):
        return json.loads((HERE/name).read_text())

    fixed = [observe(w, "A"*(r-1)+"B")
             for r, w in enumerate(read("small.json")+[read("sharp11.json")], 2)]
    kernel = observe(read("kernel.json"), "AAAAABB")
    print(json.dumps(dict(source_blob=BLOB, source_sha256=sha256(SOURCE).hexdigest(),
                          calls=patch.CALLS, original_1221_2112=[1, 0], fixed=fixed,
                          kernel=kernel), sort_keys=True, indent=2))
