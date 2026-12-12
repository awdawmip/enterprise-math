"""Additional positive DAGs for the fixed inverse thresholds at depths 2 through 5."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from construct import build

if not __debug__:
    raise SystemExit('Assertions required')
print(json.dumps([build(k) for k in (3, 5, 7, 9)], separators=(',', ':')))
