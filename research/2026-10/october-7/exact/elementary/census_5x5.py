#!/usr/bin/env python3
"""Reproduce the previously settled elementary order-25 case used in the note."""
from pathlib import Path
from itertools import product
import json
import subprocess
from general_census import census


def main():
    here = Path(__file__).resolve().parent
    subprocess.run(['g++', '-std=c++17', '-O3', '-o', str(here/'census_engine'),
                    str(here/'census_engine.cpp')], check=True)
    vertices = list(product(range(5), repeat=2))
    ix = {x: i for i, x in enumerate(vertices)}
    output = []
    for diag, expected in [([1, 1], 16), ([1, 2], 0)]:
        result = census([5, 5], diag, cap=1 << 24)
        assert all(isinstance(s[3], int) for s in result['stats'])
        points = {tuple(p) for p in result['points']}
        assert len(points) == expected
        maps, matrices = [], []
        u, v = diag
        for a, b, c, d in product(range(5), repeat=4):
            if ((a*d-b*c) % 5 and (u*a*a+v*c*c-u) % 5 == 0
                and (u*b*b+v*d*d-v) % 5 == 0 and (u*a*b+v*c*d) % 5 == 0):
                matrices.append([[a, b], [c, d]])
                maps.append([ix[((a*x+b*y) % 5, (c*x+d*y) % 5)] for x, y in vertices])
        unseen = set(points)
        orbits = []
        while unseen:
            point = min(unseen)
            orbit = {tuple(point[j] for j in mapping) for mapping in maps}
            assert orbit <= points
            stabilizer = sum(tuple(point[j] for j in mapping) == point for mapping in maps)
            assert len(orbit)*stabilizer == len(maps)
            unseen -= orbit
            orbits.append({'zero': point[0], 'size': len(orbit), 'stabilizer': stabilizer})
        if expected:
            assert len(maps) == 8 and len(orbits) == 2
            assert {o['zero'] for o in orbits} == {result['w'], result['w'] ^ 1}
            assert all(o['size'] == 8 and o['stabilizer'] == 1 for o in orbits)
        result.update({'complete': True, 'metric_automorphisms': matrices, 'orbits': orbits})
        output.append(result)
    target = here/'full_census_5x5.json'
    temporary = target.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(output, indent=2)+'\n')
    temporary.replace(target)
    print(json.dumps({'complete': True, 'split_points': 16, 'anisotropic_points': 0,
                      'split_orbits': 2, 'split_stabilizers': [1, 1]}))


if __name__ == '__main__':
    main()
