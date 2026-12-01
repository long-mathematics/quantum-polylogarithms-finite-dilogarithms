import json,time
from pathlib import Path
from itertools import product
from math import gcd
from census import census
root=Path(__file__).parent/'certificates'
root.mkdir(exist_ok=True)
cases=[([3,9],list(map(list,product([1,2],repeat=2))))]
for n in [29,31,33,35]:
 units=[a for a in range(1,n) if gcd(a,n)==1];sq={a*a%n for a in units};seen=set();diags=[]
 for a in units:
  if a in seen:continue
  seen.update(a*b%n for b in sq);diags.append([a])
 cases.append(([n],diags))
for mods,diags in cases:
 out=[]
 for diag in diags:
  o=census(mods,diag)
  assert all('skipped' not in s for s in o['stats'])
  out.append(o)
  fn=root/('census_'+'x'.join(map(str,mods))+'.json')
  fn.write_text(json.dumps(out,indent=2)+'\n')
  print(mods,diag,'points',len(o['points']),'stats',o['stats'],'sec',o['seconds'],flush=True)
