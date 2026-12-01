#!/usr/bin/env python3
"""Exhaustive rank-three Fourier/reflection census and exact box matching.

The C++ stage enumerates reflection points only. This driver checks their
Fourier equations independently, matches every point to the specified boxes,
and supplies an explicit nonzero full-pentagon equation for every point.
"""
from itertools import product
from pathlib import Path
import json
import subprocess
from qd3 import census
from verify_box_exclusion import box_v, metric, mul, inv, power


def main():
    here = Path(__file__).resolve().parent
    subprocess.run(['g++', '-std=c++17', '-O3', '-o', str(here/'reflection_census'),
                    str(here/'reflection_census.cpp')], check=True)
    vertices = list(product(range(3), repeat=3))
    index = {x: i for i, x in enumerate(vertices)}
    add = lambda x, y: tuple((a+b) % 3 for a, b in zip(x, y))
    neg = lambda x: tuple(-a % 3 for a in x)
    sub = lambda x, y: add(x, neg(y))
    output = []
    for diag in [(1, 1, 1), (1, 1, 2)]:
        raw = census([3, 3, 3], diag, cap=1 << 24)
        assert all(isinstance(s[3], int) for s in raw['stats'])
        points = {tuple(v) for v in raw['points']}
        assert len(points) == 16
        q = raw['q']
        assert q == [metric(diag, x) for x in vertices]
        boxes = set()
        for z in (8, 10, 12, 15):
            assert power(z, 5) == 1 and z != 1
            for signs in product((1, -1), repeat=3):
                values = [0]*27
                for y in vertices:
                    x = y if diag == (1, 1, 1) else (
                        (y[0]+y[1]) % 3, (y[0]-y[1]) % 3, y[2])
                    values[index[x]] = mul(q[index[x]], box_v(z, signs, y))
                boxes.add(tuple(values))
        assert points == boxes

        def chi(x, y):
            return mul(q[index[add(x, y)]],
                       inv(mul(q[index[x]], q[index[y]])))

        witnesses = []
        for v in sorted(points):
            assert v[0] in (6, 7)
            # All survivors are in tau=1; check the original Fourier sum.
            for x in vertices:
                total = 0
                for y in vertices:
                    total ^= mul(chi(neg(x), y), v[index[y]])
                assert total == mul(q[index[x]], v[index[x]])
            witness = None
            for x, y in product(vertices, repeat=2):
                defect = mul(chi(x, y), mul(v[index[x]], v[index[y]])) ^ v[0]
                for t in vertices:
                    defect ^= mul(q[index[t]], mul(v[index[sub(x, t)]],
                              mul(v[index[t]], v[index[sub(y, t)]])))
                if defect:
                    witness = {'x': x, 'y': y, 'defect': defect}
                    break
            assert witness is not None
            witnesses.append({'point': list(v), **witness})
        output.append({'diag': diag, 'reflection_points': len(points),
                       'pentagon_points': 0, 'exactly_boxes': True,
                       'stats_columns': ['tau', 'zero', 'Fourier_vectors',
                                         'reflection_points', 'reflection_points_repeated'],
                       'stats': raw['stats'], 'witnesses': witnesses})
    (here/'rank_three_box_exhaustion.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'complete': True, 'metric_types': 2,
                      'reflection_candidates': 32, 'pentagon_points': 0}))


if __name__ == '__main__':
    main()
