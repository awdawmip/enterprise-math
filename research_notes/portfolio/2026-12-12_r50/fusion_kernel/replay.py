"""Offline replay against an extracted, hash-checked F2 tree and a prepared Lean path."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PACKAGE = Path("EnterpriseMath/PrimeFusion")
ORDER = ("Channels FusionAlgebra ArithmeticSplit MixedLocus PhaseReadout PointedQuotient "
         "PointedRecovery Reconstruction DualPrime").split()
PREFIX = 'EnterpriseMath.PrimeFusion.'
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}
NATIVE = ['orientedRoots91_exact', 'fusedRoots91_exact', 'orientedRoots91_ne_fusedRoots91']
ADDED = ['field_iff_prime', 'dual_iff_semiprime', 'fields_iff_semiprime',
         'primitive_of_semiprime', 'product_of_semiprime', 'unique_strict', 'gate_iff_unique']
DIRECT = ['oriented91_kernel', 'fused91_kernel', 'comparison91_kernel']
COMMIT = 'd8b18978322de05a8f3dba51ef03cf5461676c17'


def demand(ok, detail):
    if not ok:
        raise RuntimeError(str(detail))


def run(cwd, env, *args):
    p = subprocess.run(['lean', *args], env=env, cwd=cwd, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, check=False)
    demand(not p.returncode, (args, p.stdout))
    return p.stdout


def setup(root, work, cfg):
    pins = {}
    for line in (HERE / 'sources.sha256').read_text().splitlines():
        sha, path = line.split()
        pins[Path(path)] = sha
    files = [PACKAGE / (name + '.lean') for name in ORDER] + [PACKAGE.with_suffix('.lean')]
    demand(set(pins) == set(files + [Path(x) for x in
                                     ('lakefile.toml', 'lake-manifest.json', 'lean-toolchain')]), pins)
    (work / PACKAGE).mkdir(parents=True)
    for path, sha in pins.items():
        src = (root / path).read_bytes()
        demand(hashlib.sha256(src).hexdigest() == sha, path)
        if path in files:
            (work / path).write_bytes(src)
    for name in ('Direct.lean', 'Edges.lean'):
        (work / name).write_bytes((HERE / name).read_bytes())
    if not cfg.all_mathlib:
        imports = (HERE / 'imports.txt').read_text().split()
        demand(len(set(imports)) == len(imports) == 20 and
               all(re.fullmatch(r'Mathlib(\.\w+)+', x) for x in imports), imports)
        f = work / files[0]
        first, rest = f.read_bytes().split(b'\n', 1)
        demand(first == b'import Mathlib', first)
        f.write_bytes(''.join('import ' + x + '\n' for x in imports).encode() + rest)
    if cfg.kernel:
        f = work / PACKAGE / 'MixedLocus.lean'
        data = f.read_bytes()
        demand(data.count(b'  native_decide\n') == 3, 'expected three native calls')
        f.write_bytes(data.replace(b'  native_decide\n',
                                    b'  set_option maxHeartbeats 3000000 in\n    decide +kernel\n'))
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path)
    ap.add_argument("--all-mathlib", action="store_true")
    ap.add_argument("--kernel", action="store_true")
    cfg = ap.parse_args()
    paths = [str(Path(x).resolve()) for x in os.environ['LEAN_PATH'].split(os.pathsep) if x]
    with tempfile.TemporaryDirectory() as d:
        work = Path(d).resolve()
        env = {**os.environ, 'LEAN_PATH': os.pathsep.join([str(work), *paths])}
        version = run(work, env, '--version')
        demand(COMMIT in version and '4.33.0-rc2' in version, version)
        files = setup(cfg.source.resolve(), work, cfg)
        names = re.findall(r'^#print axioms (\S+)', (work / files[-1]).read_text(), re.M)
        demand(len(set(names)) == len(names) == 21, names)
        names += [PREFIX + name for name in NATIVE] + DIRECT
        names += [PREFIX + 'Boundary.' + name for name in ADDED]
        trace = ''
        for path in files + [Path('Direct.lean'), Path('Edges.lean')]:
            trace += run(work, env, '-DwarningAsError=true', '-o',
                         str(path.with_suffix('.olean')), str(path)) + '\n'
        rows = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", trace)
        demand([name for name, _ in rows] == names, trace)
        result = {}
        for name, text in rows:
            actual = {x.strip() for x in text.split(',')}
            expected = STANDARD.copy()
            if not cfg.kernel and name in [PREFIX + n for n in NATIVE]:
                expected.add(name.split('.')[-1] + '._native.native_decide.ax_1_1')
            demand(actual <= expected and expected - STANDARD <= actual, (name, actual, expected))
            result[name] = sorted(actual)
        print(json.dumps(dict(lean=COMMIT, mathlib="all" if cfg.all_mathlib else "selected",
                              mode="kernel" if cfg.kernel else "original",
                              axioms=result), sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
