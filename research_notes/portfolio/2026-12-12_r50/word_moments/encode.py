"""Convert the positive-word DAG to a line format for the GMP checker."""
import json
from pathlib import Path

data = json.loads(Path(__file__).with_name("sharp11.json").read_bytes())
nodes = data['nodes']
assert nodes[:2] == ['A', 'B']
assert data['alphabet'] == ['2', '1'] and data['formal_layer'] == 11 and data['dimension'] == 24
print(len(nodes), *data['outputs'], data['length_hex'])
for i, terms in enumerate(nodes[2:], 2):
    assert terms and all(0 <= j < i and int(r, 16) > 0 for j, r in terms)
    print(len(terms), *(part for term in terms for part in term))
