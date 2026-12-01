import json, mpmath as mp
from pathlib import Path
mp.mp.dps=65
P=Path(__file__).parent
z=mp.e**(mp.pi*1j/12)
def co(c):
 val=mp.mpc(0)
 for x in c:
  if '/' in x:a,b=x.split('/');x=mp.mpf(a)/mp.mpf(b)
  else:x=mp.mpf(x)
  val=val*z+x
 return val
def poly(p,vs):return sum(co(t['coefficient'])*mp.fprod(v**e for v,e in zip(vs,t['monomial'])) for t in p)
def roots_last(pol):
 # polynomial only in final variable
 abc=[mp.mpc(0)]*3
 for t in pol:abc[t['monomial'][-1]]=co(t['coefficient'])
 cc,bb,aa=abc;D=mp.sqrt(bb*bb-4*aa*cc)
 return [(-bb+D)/(2*aa),(-bb-D)/(2*aa)]
def points(d):
 n=len(d['free']);g=d['groebner'];ans=[]
 for w in roots_last(g[-1]):
  if n==2:
   const=poly(g[0],[0,w]);vs=[-const,w]
   ans.append([poly(p,vs) for p in d['coords']])
  else:
   # g[-2] is quadratic in v2, with v3=w
   aa=poly(g[-2],[0,0,1,w])-poly(g[-2],[0,0,0,w]);
   cc=poly(g[-2],[0,0,0,w])
   bb=aa-1
   DD=mp.sqrt(bb*bb-4*cc)
   for v in [(-bb+DD)/2,(-bb-DD)/2]:
    v0=-poly(g[0],[0,0,v,w]);v1=-poly(g[1],[v0,0,v,w]);vs=[v0,v1,v,w]
    assert max(abs(poly(p,vs)) for p in g)<mp.mpf('1e-55')
    ans.append([poly(p,vs) for p in d['coords']])
 return ans
rows=[('order8_row1',[.7853981,1.77783,-2.497219,1.570796,-.7853981]),('order8_row2_corrected',[-.785398,.9924406,1.42977,-1.57079,.7853981]),('order8_row3',[.785398,1.42977,-1.777838,-1.570796,-.785398]),('order8_row4',[-.7853981,-2.497219,-.9924406,1.5707963,.7853981]),('order12_row1',[-2.35619,.0611997,2.469129,.89833,-1.88433,.785398,1.57079]),('order12_row2',[2.356194,-.0611997,-2.4691295,-.8983332,1.884331,-.785398,-1.570796])]
out=[]
for lab,target in rows:
 d=json.load(open(P/(lab+'.json')));ps=points(d);n=len(target)
 diffs=[max(abs(mp.arg(es[j+1])-target[j]) for j in range(n)) for es in ps];k=min(range(len(ps)),key=lambda k:diffs[k]);es=ps[k]
 print(lab,'points',len(ps),'phase error',float(diffs[k]))
 print([mp.nstr(mp.arg(x),18) for x in es[1:n+1]])
 print('maximum unit norm error',mp.nstr(max(abs(abs(x)-1) for x in es[1:]),4))
 rec={'row':lab,'number_of_roots':len(ps),'phase_error_vs_printed':float(diffs[k]),'chosen_root_index':k,'precise_phases':[mp.nstr(mp.arg(x),60) for x in es[1:n+1]],'point':[[mp.nstr(x.real,60),mp.nstr(x.imag,60)] for x in es]}
 out.append(rec)
json.dump(out,open(P/'numerical_phase_matches.json','w'),indent=2)
