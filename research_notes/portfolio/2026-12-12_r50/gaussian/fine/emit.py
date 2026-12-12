"""Instrument the frozen king-graph scan with an extra candidate channel."""
from hashlib import sha256
from pathlib import Path
import sys

source = (Path(__file__).resolve().parents[1] / "lines.cpp").read_bytes()
if sha256(source).hexdigest() != "b0594889f159e5b59a0fb7e8bf8d8d0d9c3a92466fb592ef76f83e711dcd7f76":
    raise ValueError("unexpected parent source")
code = source.decode()
needle = "        if (size > max_size)"
extra = r"""        // Lifted size or coordinate box requires a closer look.
        const int width = hi - lo;
        if (size > 4813 || 1LL * width * width + 1LL * height * height >= 200000) {
            std::fprintf(stderr, "%d,%d,%d,%d,%d,%d\n", index, center, seed,
                         size, width, height);
        }
"""
if code.count(needle) != 1:
    raise ValueError("wrong scan body")
sys.stdout.write(code.replace(needle, extra + needle))
