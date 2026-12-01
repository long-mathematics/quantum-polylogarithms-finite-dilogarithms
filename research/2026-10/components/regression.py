#!/usr/bin/env python3
"""Regress the revised engine against previously saved exact point sets."""
from pathlib import Path
import json
from census import census
BASE=Path(__file__).resolve().parent
out=[]
for name in ['census_5_7_9.json','census_3x3.json']:
    old=BASE/'baseline'/name
    for row in json.loads(old.read_text()):
        result=census(row['mods'],row['diag'])
        assert result['poly']==row['poly']
        assert {tuple(v) for v in result['points']}=={tuple(v) for v in row['points']}
        out.append({'mods':row['mods'],'diag':row['diag'],'points':len(result['points']),'exact_match':True})
(BASE/'certificates'/'engine_regression.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
