"""Hammond 1554E2GYCL insert. Run with Python 3.10+, Shapely 2.1+, numpy.
Dimensions in mm, origin at the case centre. North (+Y) faces the nuts.
"""
from collections import Counter
from pathlib import Path
from struct import pack
import numpy as np
import shapely as sh
from shapely import box, Point, Polygon
from shapely.geometry.polygon import orient

OUT = Path(__file__).resolve().parent / 'print'
OUT.mkdir(exist_ok=True)
# Parameters shared by the gauges and the real parts.
WING, BODY, SOUTH, NORTH = 41.15, 31.55, -41.1, 29.1
SHOULDER = 21.6
BAY_HALF, STOP, CLEAR = 28.1, 27.5, 21.6
FLOOR, DECK, LID_RISE = 2.4, 3.4, 17.0
CX, CY = 4., -3.5
PITCH_X, PITCH_Y = 17.78, 45.72
SEAT, BOSS_D, BORE_D, BORE_DEPTH = 8., 6., 1.7, 5.6
PILOTS = (1.6,1.7,1.8,1.9)
TEST_POS = [(x,3.) for x in (-18.,-6.,6.,18.)]
TEST_BASE = 1.8
BOARD_HALF = 22.85 / 2
REG = [(s*34,t*5.5) for s in [-1,1] for t in [-1,1]]
FEET = [(-25,22),(-25,-31),(35.5,12),(35.5,-12)]
HOLES = [(CX+s*PITCH_X/2,CY+t*PITCH_Y/2) for s in [-1,1] for t in [-1,1]]
GPS = (-38.,-14.,-10.,14.)
LTE = (16.3,-35.,31.3,25.)
SIGNS = (-1,1)
def union(*parts):
    return sh.union_all(parts)
def rr(x0,y0,x1,y1,r):
    return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=6)
def disk(x,y,r):
    return Point(x,y).buffer(r,quad_segs=12)
def dots(pos,r):
    return union(*(disk(x,y,r) for x,y in pos))

body = rr(-BODY,SOUTH,BODY,NORTH,2.2)
wings = rr(-WING,-SHOULDER,WING,SHOULDER,2.1)
# Recess for the pair of moulded USB-end ribs. Keep the battery stop
# independent of this extension so the pack still has its original pocket.
rib_relief = rr(-3.3,SOUTH-2,3.3,-38.7,.7)
footprint = (body | wings) - rib_relief
slot = rr(-21.5,SOUTH-5,-9,-27.8,2.4)
# Open at the USB end. Round the rail noses to protect the wrapper.
walls = footprint - box(-BAY_HALF,SOUTH-1,BAY_HALF,STOP)
for side in SIGNS:
    x = side*BAY_HALF
    walls -= (box(x if side==1 else x-0.8,SOUTH,x+0.8 if side==1 else x,SOUTH+.8)
              - disk(x+side*.8,SOUTH+.8,.8))
sockets = dots(REG,1.95)
gate_x, gate_y = 8., -36.45
gate_w, gate_t = 22., 1.4
groove = box(gate_x-gate_w/2-.3,gate_y-gate_t/2-.25,
             gate_x+gate_w/2+.3,gate_y+gate_t/2+.25)
plate = footprint - slot - sockets - groove
pads = rr(*GPS,1.25) | rr(*LTE,1.25)
stops = dots(FEET,3.0)
seats = dots(HOLES,BOSS_D/2)
top_base = seats | stops | pads

def parts(g):
    for p in sh.get_parts(g):
        if p.geom_type == 'Polygon' and p.area>1e-8:
            yield orient(p,sign=1.)

def cap(g,z,up=True):
    for p in parts(g):
        for tri in sh.get_parts(sh.constrained_delaunay_triangles(p)):
            v = list(orient(tri,sign=1. if up else -1.).exterior.coords)
            yield tuple((x,y,z) for x,y in v[:3])

def strip(a,b):
    assert len(a)==len(b)
    for j in range(len(a)):
        k=(j+1)%len(a)
        yield a[j],a[k],b[k]
        yield a[j],b[k],b[j]

def walls_mesh(p,z0,z1):
    for geom in parts(p):
        for ring in [geom.exterior,*geom.interiors]:
            xy = list(ring.coords)[:-1]
            yield from strip([(x,y,z0) for x,y in xy],[(x,y,z1) for x,y in xy])

# Horizontal interfaces only expose the change in profile at each height.
def stack(layers,top_open=Polygon()):
    z0 = 0
    prev = Polygon()
    for z1,p in layers:
        assert z1>z0
        yield from cap(prev-p,z0)
        yield from cap(p-prev,z0,False)
        yield from walls_mesh(p,z0,z1)
        prev,z0 = p,z1
    assert top_open.difference(prev).area < 1e-7
    yield from cap(prev-top_open,z0)

def taper(pos,z,r,r2,h):
    for x,y in pos:
        def ring(rad,height):
            return [(u,v,height) for u,v in orient(disk(x,y,rad)).exterior.coords[:-1]]
        yield from strip(ring(r,z),ring(r2,z+h))
        yield from cap(disk(x,y,r2),z+h)

def tray():
    z=FLOOR+CLEAR
    yield from stack([(FLOOR-1.2,footprint),(FLOOR,footprint-groove),
                      (z,walls),(z+1.5,dots(REG,1.65))],dots(REG,1.65))
    yield from taper(REG,z+1.5,1.65,1.25,.4)

def gate():
    yield from stack([(gate_t,rr(0,0,gate_w,CLEAR+2.9,1.2))])

def screw_posts(z,posts,bores):
    # Blind pilots for M2 machine screws driven directly into the print.
    yield from walls_mesh(posts,z,z+SEAT)
    yield from cap(posts-bores,z+SEAT)
    yield from cap(bores,z+SEAT-BORE_DEPTH)
    for a,b,c in walls_mesh(bores,z+SEAT-BORE_DEPTH,z+SEAT):
        yield a,c,b

def deck(diameter=BORE_D):
    yield from stack([(2.2,plate),(DECK,footprint-slot)],top_base)
    yield from screw_posts(DECK,seats,dots(HOLES,diameter/2))
    for p,h in [(stops,LID_RISE),(pads,.8)]:
        yield from walls_mesh(p,DECK,DECK+h)
        yield from cap(p,DECK+h)

def pcb_test():
    frame=rr(CX-14,CY-26.5,CX+14,CY+26.5,2)-rr(CX-5,CY-18,CX+5,CY+18,2)
    frame-=box(CX-5,CY-30,CX+5,CY-16)
    yield from stack([(1.8,frame)],seats)
    yield from screw_posts(1.8,seats,dots(HOLES,BORE_D/2))

def pilot_labels():
    # Raised seven-segment digits with strokes wide enough for a 0.4 mm nozzle.
    segs = dict(a=(0,4.4,3.2,5.2), b=(2.4,2.2,3.2,4.8),
                c=(2.4,.4,3.2,2.8), d=(0,0,3.2,.8), e=(0,.4,.8,2.8),
                f=(0,2.2,.8,4.8), g=(0,2.2,3.2,3))
    codes = {16:'acdefg',17:'abc',18:'abcdefg',19:'abcdfg'}
    labels=[]
    for (x,_),diam in zip(TEST_POS,PILOTS):
        labels += [box(x-3.5,-6.5,x-2.7,-1.3),box(x-1.8,-6.5,x-.8,-5.5)]
        for key in codes[round(diam*10)]:
            l,b,r,t=segs[key]
            labels.append(box(x+l,-6.5+b,x+r,-6.5+t))
    return union(*labels)

def pilot_gauge():
    posts=dots(TEST_POS,BOSS_D/2)
    holes=union(*(disk(x,y,v/2) for (x,y),v in zip(TEST_POS,PILOTS)))
    labels=pilot_labels()
    yield from stack([(TEST_BASE,rr(-24,-8,24,8,2))],posts|labels)
    yield from screw_posts(TEST_BASE,posts,holes)
    yield from walls_mesh(labels,TEST_BASE,TEST_BASE+.6)
    yield from cap(labels,TEST_BASE+.6)

def test_strip():
    # This spacer stands in for the board so 6 mm screws cannot bottom out.
    yield from stack([(1.6,rr(-23,-1,23,7,1.5)-dots(TEST_POS,1.3))])

def gauge():
    rim=footprint-footprint.buffer(-2.4)
    # V-shaped pointer faces north. Two bridges carry sockets for the tray pins.
    rim |= Polygon([(-5,NORTH-1),(5,NORTH-1),(0,NORTH-8)])
    rim -= Polygon([(-1.5,NORTH-4),(1.5,NORTH-4),(0,NORTH-2)])
    for s in SIGNS:
        rim |= box(min(s*31,s*40),-10,max(s*31,s*40),10)
    yield from stack([(1.6,rim-sockets)])

def point(v):
    return tuple(round(c,5) for c in v)

def stitch(tris):
    # Resolve collinear interface vertices on the side walls.
    tris=[tuple(map(point,t)) for t in tris]
    for _ in range(12):
        edges=Counter((t[i-1],t[i]) for t in tris for i in range(3))
        assert max(edges.values())==1, 'overlapping faces'
        unmatched={e for e in edges if e[::-1] not in edges}
        if not unmatched: return tris
        pts=set(v for e in unmatched for v in e)
        new=[]
        for t in tris:
            for i in range(3):
                a,b,c=t[i-1],t[i],t[(i+1)%3]
                if (a,b) not in unmatched: continue
                ab=np.subtract(b,a)
                for p in pts-{a,b}:
                    ap=np.subtract(p,a)
                    if (0 < ap@ab < ab@ab and np.linalg.norm(np.cross(ab,ap))<1e-5*np.linalg.norm(ab)):
                        new.extend([(a,p,c),(p,b,c)])
                        break
                else: continue
                break
            else: new.append(t)
        if len(new)==len(tris): raise ValueError(list(unmatched)[:6])
        tris=new
    raise ValueError('Too many subdivisions')

def export(name,mesh,folder=OUT):
    tri=stitch(mesh)
    a=np.asarray(tri,dtype=np.float32)
    n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])
    lens=np.linalg.norm(n,axis=1)
    assert lens.min()>1e-7
    vol=(n*a[:,0]).sum()/6
    assert vol>0
    with (folder/(name+'.stl')).open('wb') as f:
        f.write(pack('<80sI',b'1554E2GYCL | mm | +Y north, USB south',len(a)))
        for t,normal in zip(a,n/lens[:,None]):
            f.write(pack('<12fH',*normal,*t.flat,0))
    print(name, len(a),'triangles', np.round(np.ptp(a,axis=(0,1)),3),round(float(vol/1000),2),'cm3')
if __name__=='__main__':
    export('00_pilot_gauge',pilot_gauge())
    export('00_test_strip',test_strip())
    for name,fn in [('01_case_gauge',gauge),('02_pcb_gauge',pcb_test),('03_tray',tray),('04_deck',deck),('05_keeper',gate)]:
        export(name,fn())
    options=OUT/'alternatives'
    options.mkdir(exist_ok=True)
    for diameter in PILOTS:
        if diameter!=BORE_D:
            export(f'04_deck_{diameter:.1f}mm',deck(diameter),options)
