"""Local certification extension for one frozen RP15 engine. Never writes the host.

The directions and exact mass are those of the typed 18-replica carrier.
All failed attempts carry either a lower bound or the original exact score.
"""
from hashlib import sha256
import inspect
import textwrap
from time import process_time_ns

PIN = '606aa6d3c404f10b131af4c8c4f3faa5cbabf52b0651b452ead8f42887266836'


def pair_gate(n, b, shift, K, floor16):
    """Magnitude prefix test. n is the first row's |n|, shift=2(e-e_min).

    The first two coordinates have weight 1, position 13 has weight 6.
    floor16 is floor(2^16 times the exact unscaled threshold ai * bound^2).
    """
    s = b - K
    if s <= 0:
        return None, 0
    k = max(0, s - 8)
    g = s - k
    x, y = n[0] >> k, n[1] >> k
    p, q = x >> g, y >> g
    U = (floor16 >> (shift + 2*k)) + 1
    # |x q - y p| with the two unobserved fractions allowed to vary.
    d = x*q - y*p
    z = max(0, d-p, -d-q) if k else abs(d)
    c = p*p + q*q
    if z and (z*z << 16) >= U*c:
        return (0, 1, k, z, c), 1
    if p >= q:
        i = 0
    else:
        i, x, p = 1, y, q
    y = n[13] >> k
    q = y >> g
    d = x*q - y*p
    z = max(0, d-p, -d-q) if k else abs(d)
    c = p*p + 6*q*q
    if z and (6*z*z << 16) >= U*c:
        return (i, 13, k, z, c), 2
    return None, 2


def guard_class(host, path, *, instrument=False, pairs=True):
    """Insert guards at three line boundaries without changing host decisions.

    Time attribution is a separate diagnostic build. pairs=False isolates
    lazy prefix work, keeping the same upward rounding and trigger policy.
    """
    if sha256(path.read_bytes()).hexdigest() != PIN:
        raise RuntimeError('wrong engine digest')
    ref = host.FusedBudget.finish_budget
    if path.resolve() != host_path(ref):
        raise RuntimeError('different selector')
    original, line0 = inspect.getsourcelines(ref)
    if line0 != 35 or len(original) != 81:
        raise RuntimeError('selector boundaries changed')
    parts = {
        59: """
        prefix = [0]
        floor16 = (ai * bound2.numerator << 16) // bound2.denominator
        upper = floor16 + 1
        anchor, width, shift = rows[0][2:]
""",
        68: """
                witness, probes = pair_gate(anchor, width, shift, K, floor16)
                self.performance['pairs_tested'] += probes
                if witness:
                    attempts.append(dict(cap=K, passed=False, guard_pair=witness))
                    self.performance['pair_rejections'] += 1
                    self.performance['skipped_rows'] += len(rows)
                watching = True
                failed = False
""" if pairs else """
                witness = None
                watching = True
                failed = False
""",
        82: """
                    used = len(pending)
                    if watching and used < len(rows):
                        if used == len(prefix):
                            v = self.replica.quad(x.n) if s else norm
                            prefix.append(prefix[-1] + (v << offset))
                            self.performance['extra_source_norms'] += int(bool(s))
                            self.performance['prefix_rows'] += 1
                        a = prefix[used]
                        L = (a * cn - jn * jn) << 16
                        R = upper * cn
                        self.performance['prefix_comparisons'] += 1
                        if L >= R:
                            attempts.append(dict(cap=K, passed=False,
                                guard_prefix=(used, len(rows), a, cn, jn, ai)))
                            self.performance['prefix_rejections'] += 1
                            self.performance['skipped_rows'] += len(rows) - used
                            failed = True
                        elif used >= 3 and 4 * L < R:
                            watching = False
                            self.performance['full_continuations'] += 1
"""}
    exits = {68: '                if witness: continue\n',
             82: '                    if failed: break\n                if failed: continue\n'}
    chunks = []
    for i, line in enumerate(original, line0):
        chunks.append(line)
        if i in parts:
            block = parts[i].lstrip('\n')
            if instrument:
                pad = block[:len(block)-len(block.lstrip())]
                timer = {59: 'setup', 68: 'pair', 82: 'prefix'}[i]
                block = (pad + 'ts = clock()\n' + block + pad +
                         f"self.performance['{timer}_cpu_ns'] += clock() - ts\n")
            chunks.append(block)
            chunks.append(exits.get(i, ''))
    space = dict(vars(host), pair_gate=pair_gate, clock=process_time_ns)
    code = textwrap.dedent(''.join(chunks))
    exec(compile(code, '<RP15 with dyadic guards>', 'exec'), space)
    return type('GuardBudget', (host.FusedBudget,), {'finish_budget': space['finish_budget']})


def host_path(fn):
    from pathlib import Path
    return Path(inspect.getsourcefile(fn)).resolve()
