"""Finite labelled decision problems. C++ builds every binary probe from these columns."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from registers import code, law, maps, power, visible


def emit():
    keys = ["000","003","023","113","123","132"]
    for name in keys:
        g = next(g for g in visible() if code(g)==name)
        ff = list(maps(g))
        classes = sorted({law(f) for f in ff})
        print(name,len(ff),len(classes))
        for f in ff:
            print(classes.index(law(f)), *(x for k in range(1,7) for x in power(f,k)[4:]))


if __name__ == "__main__":
    emit()
