from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
def read(name): return (root/name).read_text(encoding='ascii')
sectors=read('sectors.ini')
codes=set(re.findall(r'\tSector (\w+)',sectors))
fixes={l.split()[0] for l in read('Fixes.ini').splitlines()}
routes=read('Routes.ini')
assert set(re.findall(r'FIX (\w+)',routes))<=fixes
assert set(re.findall(r'TO RTE (\w+)',routes))<=set(re.findall(r'^RTE (\w+)',routes,re.M))
for line in read('XFL.ini').splitlines():
    if line.startswith(';'): continue
    a,dep,arr,level,fix,b,_,_,_=line.split()
    assert a in codes and b in codes and fix in fixes and level.isdigit()
for k in codes:
    m=read('Map_'+k+'.ini').splitlines()
    assert m[0].split()[-1]==k
    for part in '\n'.join(m).split('SOLID,7\n')[1:]:
        label,hi,lo,*points=part.splitlines()
        assert int(hi.split()[1])>int(lo.split()[1])
        assert points[0]==points[-1] and len(set(points))>=3
for adj in re.findall(r'Adjacent (\S+)',sectors):
    assert set(adj.split(','))<=codes
assert len(read('Radars.ini').splitlines())==36
print(len(codes),'sectors validated')
