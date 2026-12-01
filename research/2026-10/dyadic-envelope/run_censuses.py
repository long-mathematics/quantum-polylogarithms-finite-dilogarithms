#!/usr/bin/env python3
"""Repeat the two new exact censuses; compare full point sets with certificates."""
from pathlib import Path
import json
from fast_census import census

ROOT=Path(__file__).resolve().parent
CASES=[('full_census_3x3x3.json',[3,3,3],[[1,1,1],[1,1,2]]),
       ('full_census_5x5.json',[5,5],[[1,1],[1,2]])]
for name,mods,diags in CASES:
    expected=json.loads((ROOT/'certificates'/name).read_text())
    actual=[]
    for i,diag in enumerate(diags):
        result=census(mods,diag,cap=1<<26)
        assert all('skipped' not in s for s in result['stats'])
        assert result['stats']==expected[i]['stats']
        assert sorted(result['points'])==sorted(expected[i]['points'])
        assert len(result['points'])==len({tuple(v) for v in result['points']})
        print(f'{mods} {diag}: {len(result["points"])} points; exact certificate matched',flush=True)
        actual.append(result)
    (ROOT/('rerun_'+name)).write_text(json.dumps(actual,indent=2)+'\n')
