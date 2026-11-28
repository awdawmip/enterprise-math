from pathlib import Path
s=Path('replay_9600_n300_gmp.py').read_text().split('basis=[]')[0]
s=s.replace('assert (len(rows)', 'print("symbolic rows",flush=True)\nassert (len(rows)').replace('T=-rr', 'print("rref",flush=True)\nT=-rr').replace('R=radial;W=', 'print("H coefficients",flush=True)\nR=radial;W=').replace('Den=(R-16)', 'print("row reduction",flush=True)\nDen=(R-16)').replace('ps=[[[F', 'print("Pks",flush=True)\nps=[[[F')
s+='\njson.dump(dict(ps=[[[str(x) for x in row] for row in p] for p in ps],qs=list(map(str,qs)),es=list(map(str,es)),V=[[str(x) for x in row] for row in V.tolist()],nums=nums,pbound=str(pbound),qbound=str(qbound)),open("recurrence1168.json","w"),indent=2)\nprint("cached",flush=True)\n'
Path('derive1168.py').write_text(s)
