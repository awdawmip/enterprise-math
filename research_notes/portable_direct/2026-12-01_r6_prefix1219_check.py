"""Exact LP-independent replay on the inherited PREFIX-1218 cover."""
from check1218 import *
from collections import Counter
records=json.load(open('diagnose1219.json'))
assert len(records)==len(lim)==2017 and {tuple(x['row']) for x in records}==lim
for rec in records: verify(rec)
f=[x for x in records if x['kind']=='feasible']; g=[x for x in records if x['kind']=='excluded']
assert len(f)+len(g)==len(lim) and len(f)==1953 and len(g)==64
assert tuple(f[0]['row'])==min(wide)
T=max(x['T'] for x in g+hi if x['kind']=='excluded')
print('PASS',len(records),len(f),len(g),'T',T,'limit-only max',max(x['T'] for x in g),'min slack',float(min(F(x['slack']) for x in f)))
print('distinct dual directions',len({primitive(x['w']) for x in g}))
print('minimum denominator',f[0]['row'][0])
print('excluded max threshold row',max(g,key=lambda x:x['T'])['row'][0])
