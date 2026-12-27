import math,random
from pathlib import Path
rng=random.Random(2613)
def dms(x,w):
    d,r=divmod(round(x*3600),3600)
    return f'{d:0{w}}{r//60:02}{r%60:02}'
sites=[(round((45.5+i*1.94+rng.uniform(-.22,.22))*3600)/3600,round((4.5+j*2.5+rng.uniform(-.3,.3))*3600)/3600) for i in range(6) for j in range(6)]
def dist(x,y,a,b):
    # Upper bound in NM on a sphere: linear interpolation in latitude and longitude.
    return 60.05*math.hypot(x-a,(y-b)*math.cos(math.radians(min(a,x))))
# A 0.1 degree grid covers the complete rectangle. Any point lies
# within 6.01 NM of a node by moving along the meridian and parallel.
worst=max(sorted(dist(i/10,j/10,*s) for s in sites)[2] for i in range(453,554) for j in range(43,173))
print(worst)
assert worst+6.01<185
Path('Radars.ini').write_text(''.join(f'S{i:02} N{dms(x,2)} E{dms(y,3)} 185\n' for i,(x,y) in enumerate(sites,1)))
