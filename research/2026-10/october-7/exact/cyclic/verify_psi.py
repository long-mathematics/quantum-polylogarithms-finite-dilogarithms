#!/usr/bin/env python3
"""Verify the first divided reflection equation on saved cyclic points."""
from pathlib import Path
import json
import sys
from census import bit_mul, metric_classes


def run(path):
    obj = json.loads(path.read_text())
    assert obj['all_requested_metrics_complete']
    expected_metrics = {(n, a) for n in obj['orders'] for a, _ in metric_classes(n)}
    actual_metrics = {(r['N'], r['metric_representative']) for r in obj['results']}
    assert actual_metrics == expected_metrics
    assert len(obj['results']) == len(expected_metrics)
    assert all(len(r['sectors']) == 6 and all(s['exhaustive'] for s in r['sectors'])
               for r in obj['results'])
    total = 0
    for data in obj['results']:
        n = data['N']
        degree = data['field_degree']
        poly = data['field_polynomial']
        mul = lambda a, b: bit_mul(a, b, poly)

        def power(a, k):
            ans = 1
            while k:
                if k & 1:
                    ans = mul(ans, a)
                a = mul(a, a)
                k >>= 1
            return ans

        inverse = lambda a: power(a, (1 << degree)-2)
        roots = [power(a, 1 << (degree-1)) for a in data['q']]
        assert all(mul(a, a) == q for a, q in zip(roots, data['q']))
        for point in data['points']:
            v = [mul(a, b) for a, b in zip(roots, point)]
            e = v[0]
            assert mul(e, e) ^ e == 1
            for u in range(1, n):
                assert mul(v[u], v[-u % n]) == 1
                assert v[2*u % n] == power(v[u], 4)
                square = mul(v[u], v[u])
                out = ((n-1)//2) % 2 ^ mul(e, square ^ inverse(square))
                for t in range(1, (n+1)//2):
                    if t in (u, -u % n):
                        continue
                    a = mul(mul(v[(u+t) % n], v[(u-t) % n]), inverse(square))
                    out ^= a ^ inverse(a)
                assert out == 0, (n, data['metric_representative'], u, out)
            total += 1
        assert all(s['reflection_points'] == s['pentagon_points']
                   for s in data['sectors'])
    return total


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    names = sys.argv[1:] or ['census_17_19_23.json', 'census_21_25.json']
    print(json.dumps({'complete': True, 'point_count': sum(run(here/name) for name in names),
                      'all_first_obstructions_zero': True}))
