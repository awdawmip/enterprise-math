"""Fill the 13-state, 12-pending-block formula directly from the new machine."""
import json

from nodoublezero import NoDoubleZero
from control16 import test
from thirteen.short import A, B, FIRST

FOLLOW = [1, 0, 0, 0, 2, 0, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]


if __name__ == "__main__":
    result = test(A, B, FIRST, FOLLOW, NoDoubleZero("13-12"), omit=(21, 24, 33))
    print(json.dumps(result, indent=2, sort_keys=True))
