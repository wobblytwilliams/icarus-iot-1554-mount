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
WING, BODY, SOUTH, NORTH = 38.6, 30.1, -38.35, 29.1
BAY_HALF, STOP, CLEAR = 28.1, 27.5, 21.6
FLOOR, DECK, LID_RISE = 2.4, 3.4, 17.0
CX, CY = 4., -3.5
PITCH_X, PITCH_Y = 17.78, 45.72
PIN_D, SEAT, LATCH_GAP = 2.0, 8., 1.95
BOARD_HALF = 22.85 / 2
REG = [(s*34,t*5.5) for s in [-1,1] for t in [-1,1]]
FEET = [(-25,22),(-25,-31),(34,12),(34,-12)]
HOLES = [(CX+s*PITCH_X/2,CY+t*PITCH_Y/2) for s in [-1,1] for t in [-1,1]]
GPS = (-35.5,-13.5,-8.5,13.5)
LTE = (17.95,-35,29.95,25)
SIGNS = (-1,1)
def union(*parts):
    return sh.union_all(parts)
def rr(x0,y0,x1,y1,r):
    return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=6)
def disk(x,y,r):
    return Point(x,y).buffer(r,quad_segs=12)
def dots(pos,r):
    return union(*(disk(x,y,r) for x,y in pos))

body = rr(-BODY,SOUTH,BODY,NORTH,1.7)
wings = rr(-WING,-18.2,WING,18.2,3)
footprint = body | wings
slot = rr(-21.5,SOUTH-5,-9,-27.8,2.4)
# Open at the USB end. Round the rail noses to protect the wrapper.
walls = footprint - box(-BAY_HALF,SOUTH-1,BAY_HALF,STOP)
for side in SIGNS:
    x = side*BAY_HALF
    walls -= (box(x if side==1 else x-0.8,SOUTH,x+0.8 if side==1 else x,SOUTH+.8)
              - disk(x+side*.8,SOUTH+.8,.8))
sockets = dots(REG,1.95)
gate_x, gate_y = 8., SOUTH+1.9
gate_w, gate_t = 22., 1.4
groove = box(gate_x-gate_w/2-.3,gate_y-gate_t/2-.25,
             gate_x+gate_w/2+.3,gate_y+gate_t/2+.25)
plate = footprint - slot - sockets - groove
pads = rr(*GPS,1.25) | rr(*LTE,1.25)
stops = dots(FEET,3.0)
seats = dots(HOLES,2.25)
# The spring arms bend outwards in X. Hook profiles are extruded along Y.
def hooks():
    for s in SIGNS:
        for t in SIGNS:
            edge = CX + s*BOARD_HALF
            inner = edge+s*.35
            outer = inner+s*1.25
            nose = edge-s*.68
            y = CY + t*21.0
            yield inner,outer,nose,y-1.8,y+1.8
roots = union(*(box(min(i,o),a,max(i,o),b) for i,o,n,a,b in hooks()))
top_base = seats | stops | roots | pads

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

def clips(base):
    for i,o,n,a,b in hooks():
        # Bridge a 1.03 mm lip, then chamfer the entry face.
        stages = [(0,i,o),(SEAT+LATCH_GAP-.2,i,o),
                  (SEAT+LATCH_GAP,n,o),(SEAT+LATCH_GAP+.55,n,o),
                  (SEAT+LATCH_GAP+2.1,i,o)]
        prev=None
        for dz,x1,x2 in stages:
            ring=[(x,y,base+dz) for x,y in [(x1,a),(x2,a),(x2,b),(x1,b)]]
            if x2<x1: ring.reverse()
            if prev: yield from strip(prev,ring)
            prev=ring
        yield ring[0],ring[1],ring[2]
        yield ring[0],ring[2],ring[3]

def board_mount(z):
    yield from clips(z)
    pins=dots(HOLES,PIN_D/2)
    for tri in stack([(SEAT,seats),(SEAT+2.2,pins)],pins):
        if any(pt[2]>0 for pt in tri):
            yield tuple((x,y,h+z) for x,y,h in tri)
    yield from taper(HOLES,z+SEAT+2.2,PIN_D/2,PIN_D/2-.35,.4)

def deck():
    yield from stack([(2.2,plate),(DECK,footprint-slot)],top_base)
    yield from board_mount(DECK)
    for p,h in [(stops,LID_RISE),(pads,.8)]:
        yield from walls_mesh(p,DECK,DECK+h)
        yield from cap(p,DECK+h)

def pcb_test():
    frame=rr(CX-14,CY-26.5,CX+14,CY+26.5,2)-rr(CX-6,CY-19,CX+6,CY+19,2)
    frame-=box(CX-6,CY-30,CX+6,CY-16)
    yield from stack([(1.8,frame)],seats|roots)
    yield from board_mount(1.8)

def gauge():
    rim=footprint-footprint.buffer(-2.4)
    # V-shaped pointer faces north. Two bridges carry sockets for the tray pins.
    rim |= Polygon([(-5,NORTH-1),(5,NORTH-1),(0,NORTH-8)])
    rim -= Polygon([(-1.5,NORTH-4),(1.5,NORTH-4),(0,NORTH-2)])
    for s in SIGNS:
        rim |= box(min(s*30,s*37),-16,max(s*30,s*37),16)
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

def export(name,mesh):
    tri=stitch(mesh)
    a=np.asarray(tri,dtype=np.float32)
    n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])
    lens=np.linalg.norm(n,axis=1)
    assert lens.min()>1e-7
    vol=(n*a[:,0]).sum()/6
    assert vol>0
    with (OUT/(name+'.stl')).open('wb') as f:
        f.write(pack('<80sI',b'1554E2GYCL | mm | +Y north, USB south',len(a)))
        for t,normal in zip(a,n/lens[:,None]):
            f.write(pack('<12fH',*normal,*t.flat,0))
    print(name, len(a),'triangles', np.round(np.ptp(a,axis=(0,1)),3),round(float(vol/1000),2),'cm3')
if __name__=='__main__':
    for name,fn in [('01_case_gauge',gauge),('02_pcb_gauge',pcb_test),('03_tray',tray),('04_deck',deck),('05_keeper',gate)]:
        export(name,fn())




