"""Pin original sort sources, build in isolation, then run a single process."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PHASE = ROOT / "experiments/brc_residual_sort_preflight_20261111_b118ef26c242"
OLD = ROOT / "research_notes/portable_direct/20261118_fair_queue_6b0fba/sort_evidence"
PINS = {
    PHASE/"baseline_phase4.zip": "6f87174893dcd6d6bc42572573b61b8bf3d439cdb47ede4a514eaec11ddf08cf",
    PHASE/"phase5/build.py": "8a282114f9ddc5ed52cb33e1fb19c533778e7287ec2bfe62d8044fbac4ecdad3",
    PHASE/"phase5/probe.hpp": "f2e9186856ccc583890c13f140cea1aa61e142805de245133f95902faaa2843c",
    PHASE/"phase6/child.hpp": "33081d93895a7c774889208ee0aaeea56e657cf7dcfee76bfa3cdbd0dffe562b",
    OLD/"bench.cpp": "9e2e98e3460b5fc1b4317a5b29bbad0de9c18b39f6dfcb67bf21a518965f7471",
    OLD/"holdout.cpp": "13b797dcc29e85af16973bb3566d657c5e9b885c50ce72d19ccaf8d4933a2597",
}
PDQ = "1916aff237fc7ecc638dec6397662334552a1b6f823fa65011a8dfe831237fc0"


def build(base, checks, second):
    for path, key in PINS.items():
        if sha256(path.read_bytes()).hexdigest() != key:
            raise ValueError(path.name)
    for d in ["phase5","phase6","unit","backend"]:
        (base / d).mkdir()
    with ZipFile(PHASE/"baseline_phase4.zip") as f:
        file = "brc_residual_sort_robust_20261110_b0e94005/vendor/pdqsort.h"
        if sha256(f.read(file)).hexdigest() != PDQ:
            raise ValueError("pdqsort")
        f.extractall(base/"backend")
    for f in ["phase5/probe.hpp", "phase6/child.hpp"]:
        shutil.copyfile(PHASE / f, base / f)
    for f in ["bench.cpp", "holdout.cpp"]:
        content = (OLD/f).read_text()
        if f == "holdout.cpp":
            sig = "int main(int argc,char** argv)"
            if content.count(sig) != 1:
                raise ValueError(sig)
            content = content.replace(sig,"int unused_selector_entry(int argc,char** argv)")
        (base/"unit"/f).write_text(content)
    shutil.copyfile(HERE/"trial.cpp",base/"unit/trial.cpp")
    if second:
        unit=base/"unit/trial.cpp"
        src=unit.read_text()
        sig="int main(int argc,char** argv)"
        if src.count(sig)!=1:
            raise ValueError("entry")
        unit.write_text(src.replace(sig,"int old_trial_entry(int argc,char** argv)"))
        shutil.copyfile(HERE/"trial2.cpp",base/"unit/trial2.cpp")
    build_script = (PHASE/"phase5/build.py").read_text()
    if checks:
        original = '["-O3", "-DNDEBUG"]'
        replacement = '["-O1", "-g0", "-D_GLIBCXX_ASSERTIONS", "-fsanitize=undefined", "-fno-sanitize-recover=all"]'
        if build_script.count(original)!=1:
            raise ValueError("build flags")
        build_script = build_script.replace(original,replacement)
    (base/"phase5/build.py").write_text(build_script)
    cmd = [sys.executable, str(base/"phase5/build.py"), str(base/"backend"),
           "--unit", str(base/("unit/trial2.cpp" if second else "unit/trial.cpp")),
           "--output", str(base/"trial")]
    proc = subprocess.run(cmd,capture_output=True,text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpu",type=int)
    parser.add_argument("--ubsan",action="store_true")
    parser.add_argument("--second",action="store_true",help="Run the disjoint strata experiment")
    parser.add_argument("--measure",type=Path,help="New directory for a fresh paired run")
    args=parser.parse_args()
    cpu = args.cpu if args.cpu is not None else min(os.sched_getaffinity(0))
    os.sched_setaffinity(0,{cpu})
    if args.measure and args.ubsan:
        raise ValueError("UBSan checks are not timed")
    if args.measure and args.measure.exists():
        raise FileExistsError(args.measure)
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        build(base,args.ubsan,args.second)
        cmd = [str(base/"trial")]
        if args.measure:
            cmd.append(str(args.measure))
        subprocess.run(cmd, check=True)


if __name__=="__main__":
    main()
