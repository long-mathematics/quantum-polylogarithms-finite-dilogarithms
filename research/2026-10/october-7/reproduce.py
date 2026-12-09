#!/usr/bin/env python3
"""Reproduce the exact checks accompanying the quantum-completeness note.

Requires Python 3.10+ and g++ with C++17 support. No Python packages are needed.
Pass --quick to skip only the slower gcd cases 11/13 and rank-three census;
the default reruns every new executable certificate.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    jobs = [
        ('one-variable gcd', 'exact/torus/torus_gcd.py',
         ['5', '7'] if args.quick else ['5', '7', '11', '13']),
        ('reflection mod 4', 'exact/reflection/reflection_lift.py', ['2']),
        ('ternary box identities', 'exact/ternary/verify_box_exclusion.py', []),
        ('affine-line identities', 'exact/ternary/verify_affine_line_incidence.py', []),
        ('local arithmetic checks', 'exact/arithmetic/check_local_extension.py', []),
        ('class counts 21 and 25', 'exact/arithmetic/arithmetic_counts_21_25.py', []),
        ('cyclic prime census', 'exact/cyclic/census.py', ['17', '19', '23']),
        ('nonmaximal cyclic census', 'exact/cyclic/census.py', ['21', '25']),
        ('first divided obstruction', 'exact/cyclic/verify_psi.py', []),
        ('elementary order-25 census', 'exact/elementary/census_5x5.py', []),
    ]
    if not args.quick:
        jobs.append(('rank-three exhaustive census', 'exact/ternary/census_rank_three.py', []))
    logs = root/'verification_logs'
    logs.mkdir(exist_ok=True)
    result = []
    for i, (name, rel, argv) in enumerate(jobs):
        start = time.monotonic()
        command = [sys.executable, str(root/rel), *argv]
        run = subprocess.run(command, cwd=root, text=True, capture_output=True)
        (logs/f'{i+1:02d}.log').write_text(run.stdout+run.stderr)
        row = {'check': name, 'returncode': run.returncode,
               'seconds': round(time.monotonic()-start, 3)}
        result.append(row)
        print(json.dumps(row), flush=True)
        if run.returncode:
            print(run.stdout[-1500:]+run.stderr[-4000:])
            raise SystemExit(run.returncode)
        if name == 'reflection mod 4':
            certificate = json.loads(run.stdout)
            expected = json.loads((root/'exact/reflection/reflection_false_lift_mod4.json').read_text())
            assert certificate == expected
    (root/'verification_report.json').write_text(json.dumps(
        {'all_checks_passed': True, 'quick': args.quick, 'checks': result}, indent=2)+'\n')
    print('All requested exact checks passed.', flush=True)


if __name__ == '__main__':
    main()
