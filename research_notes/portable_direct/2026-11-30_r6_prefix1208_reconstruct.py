# Reconstruct the exact executed PREFIX-1208 sources from the frozen PREFIX-1206 archive.
from pathlib import Path
from hashlib import sha256
import re
def put(name,s,expected):
    p=Path(name);p.write_text(s)
    assert sha256(p.read_bytes()).hexdigest()==expected
s=Path('moment1206.cpp').read_text().replace('10,205','10,211')
s=re.sub(r'int main\(\).*', 'int main(){auto m0=moments({0},{6},16000);for(auto k:{11200,16000}) cout<<k<<" 0 "<<beta(m0,k,0)<<endl;}',s)
put('moment1208.cpp',s,'2efa7134de46866fb9e6c9f9fe0f9c124de27c4e622e1d9ca8b1aedb02fa28dc')
s=Path('refine1206.py').read_text().replace('10**208','10**214').replace('10**205','10**211').replace('grid1204.json','grid1206c.json').replace("s=1;G=D['G'];assert G==10**214","s=10**6;G=D['G']*s;assert G==10**214").replace('moment1206.txt','moment1208.txt').replace('S={4,5,6,7,13,14}','S={7,11}').replace('grid1206.json','grid1208.json')
put('refine1208.py',s,'e5b3f62169680167a6bf9a4de79702d937fc0295084ebe0604df3c19393495b0')
