"""Check the complete 16-action, length-three instance against physical packet bytes."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from r37_certificate import Segment, produce, verify

WORD = "aab"
STATES = range(5)
ACTIONS = [None, *product(STATES, (-1, 0, 1))]
PUBLIC = {
    ("a", 1): (3, 0), ("a", 2): (1, 1), ("a", 3): (2, 1), ("a", 4): (1, -1),
    ("b", 0): (0, 1), ("b", 1): (0, 0), ("b", 2): (2, 1), ("b", 4): (1, -1),
}
MASKS = range(32)
PAIRS = [(0, 2), (5, 11), (5, 15), (6, 8), (9, 11)]
FIRST = 2


def follow(model, position, state, flag):
    seen = set()
    outputs = set()
    while (position, state, flag) not in seen:
        seen.add((position, state, flag))
        if state in model.accepting:
            outputs.add(("A", flag))
        move = model.rules.get((WORD[position], state))
        if move is None:
            break
        state, direction = move
        position += direction
        flag = 1
        if not 0 <= position < len(WORD):
            outputs.add(("X", int(position >= len(WORD)), state, 1))
            break
    return outputs


def checked_packet(model):
    native = produce(model)
    verified = verify(model, native)
    exit_mask = 0
    hit_mask = 0
    for pos, state in product(range(len(WORD)), STATES):
        bit = 1 << (pos * len(STATES) + state)
        outputs = follow(model, pos, state, 0)
        if any(kind[0] == "X" for kind in outputs):
            exit_mask |= bit
        if any(kind[0] == "A" for kind in outputs):
            hit_mask |= bit
    data = bytearray(exit_mask.to_bytes(2, "little") + hit_mask.to_bytes(2, "little"))
    for side, state, flag in product((0, 1), STATES, (0, 1)):
        outputs = follow(model, side * (len(WORD) - 1), state, flag)
        assert verified.outputs(("I", side, state, flag)) == outputs
        if flag == 0:
            exits = [1 + out[1] * 5 + out[2] for out in outputs if out[0] == "X"]
            assert len(exits) <= 1
            exit_id = exits[0] if exits else 0
            data.append(4 * exit_id + 2 * (("A", 0) in outputs) + (("A", 1) in outputs))
    assert bytes(data) == native
    return native


def build():
    rows = []
    for action in ACTIONS:
        rules = PUBLIC.copy()
        if action is not None:
            rules["a", 0] = action
        rows.append([checked_packet(Segment(WORD, 5, rules, {s for s in STATES if f >> s & 1}))
                     for f in MASKS])
    assert len({tuple(row) for row in rows}) == 16
    used = set()
    requirements = []
    for a, b in PAIRS:
        masks = {f for f in MASKS if rows[a][f] != rows[b][f]}
        assert masks and used.isdisjoint(masks)
        requirements.append({"actions": [a, b], "masks": sorted(masks)})
        used.update(masks)
    panel = [1 << s for s in STATES]
    assert len({tuple(r[f] for f in panel) for r in rows}) == 16
    # Independent direct count of every smaller candidate panel.
    smaller = 0
    for size in range(5):
        for trial in combinations(MASKS, size):
            assert len({tuple(row[f] for f in trial) for row in rows}) < 16
            smaller += 1
    assert smaller == 41449
    groups = defaultdict(list)
    for a, row in enumerate(rows):
        groups[row[FIRST]].append(a)
    branches = []
    for packet, actions in sorted(groups.items()):
        branch = {"first_packet": packet.hex(), "actions": actions}
        if len(actions) > 1:
            f = next(f for f in MASKS if len({rows[a][f] for a in actions}) == len(actions))
            branch["second_mask"] = f
            branch["decision"] = {rows[a][f].hex(): a for a in actions}
        branches.append(branch)
    assert len(branches) == 11 and sum(len(b["actions"]) > 1 for b in branches) == 5
    assert all(len({r[f] for r in rows}) < 16 for f in MASKS)
    return {
        "word": WORD, "hidden_key": ["a", 0], "states": 5, "actions": ACTIONS,
        "public_rules": [[c, s, r, d] for (c, s), (r, d) in sorted(PUBLIC.items())],
        "classes": 16, "fixed_cost": 5, "adaptive_depth": 2, "fixed_panel": panel,
        "disjoint_requirements": requirements, "smaller_fixed_panels_checked": smaller,
        "first_mask": FIRST, "branches": branches, "packets": 512, "bytes_per_packet": 14,
        "raw_configurations_checked": 7680, "entry_outputs_checked": 10240,
        "packet_order": "action ID first, then accepting mask 0..31",
        "concatenated_sha256": sha256(b"".join(p for row in rows for p in row)).hexdigest(),
        "raw_packets_hex": [[p.hex() for p in row] for row in rows],
    }


if __name__ == "__main__":
    result = build()
    evidence = HERE / "certificate.json"
    if sys.argv[1:] == ["--emit"]:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        assert not sys.argv[1:]
        assert json.loads(evidence.read_text()) == json.loads(json.dumps(result))
        print(f'16 classes, 512 packets; f=5, d=2; {result["concatenated_sha256"]}')
