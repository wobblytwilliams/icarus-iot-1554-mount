"""Read back the exported binary STLs and verify the nominal assembly."""
from holder import *
from collections import defaultdict
from itertools import combinations
from struct import unpack_from

def read(name):
    data = next(OUT.glob(name+'*.stl')).read_bytes()
    count = unpack_from('<I',data,80)[0]
    assert len(data)==84+50*count
    rows = np.frombuffer(data,offset=84,dtype=[('normal','3f'),('v','(3,3)f'),('att','u2')])
    a=rows['v'].astype(float)
    assert np.isfinite(a).all() and a[:,:,2].min()==0
    ns=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])
    assert np.allclose(ns/np.linalg.norm(ns,axis=1)[:,None],rows['normal'],atol=.00001)
    volume=(ns*a[:,0]).sum()/6
    assert volume>0
    edges=Counter()
    links=defaultdict(dict)
    for face in a:
        f=list(map(tuple,face))
        for i,v in enumerate(f):
            w=f[i-1]
            edges[v,w]+=1
            links[v][w]=f[i-2]
    assert all(cnt==edges[b,a]==1 for (a,b),cnt in edges.items())
    # Every vertex link is a single cycle.
    for v,adj in links.items():
        start=next(iter(adj))
        p=adj[start]
        seen={start}
        while p not in seen:
            seen.add(p)
            p=adj[p]
        assert p==start and len(seen)==len(adj)
    seen=set()
    todo=[next(iter(links))]
    while todo:
        p=todo.pop()
        if p not in seen:
            seen.add(p)
            todo.extend(links[p])
    assert len(seen)==len(links)
    print(name,count,'faces, one closed oriented shell, volume',round(volume,2),'mm3')
    return a

def check():
    models=[read(f'{i:02d}') for i in range(1,6)]
    # Verify lid-side features are separate and sit fully on the deck.
    for a,b in combinations([stops,pads,roots,seats],2):
        assert a.distance(b)>.4
    assert (footprint-slot).covers(top_base)
    assert walls.covers(sockets)
    assert dots(REG,1.65).within(sockets)
    assert 1.9 < 2.2 < DECK
    assert 1.2+2.2>2.9>2.2
    assert gate_y-gate_t/2>SOUTH
    # Box estimate uses the narrow central shoulder of the Hammond panel.
    inner = box(-30.875,-38.735,30.875,38.735)|box(-39.205,-19.355,39.205,19.355)
    assert inner.covers(footprint)
    assert 39.455-NORTH>=10
    for i in [0,2,3]:
        xy=models[i][:,:,:2].reshape((-1,2))
        assert sh.contains_xy(inner,xy[:,0],xy[:,1]).all()
    assert STOP-gate_y-gate_t/2>=62.5+.5 and BAY_HALF*2>=54.5+1 and CLEAR>=17.6+3
    assert (box(-27.25,SOUTH-1,27.25,STOP-.3)&walls).is_empty
    assert slot.covers(box(-20,-38,-10,-30)) and groove.distance(slot)>4
    assert np.isclose(models[4][:,:,1].max(),CLEAR+2.9)
    assert np.isclose(models[3][:,:,2].max(),DECK+LID_RISE)
    assert LID_RISE-SEAT-1.6>7 and LID_RISE-.8>16
    assert LATCH_GAP-.2>1.6
    print('Nominal bay',BAY_HALF*2,STOP-gate_y-gate_t/2,CLEAR)
    print('Assembly height',FLOOR+CLEAR+DECK+LID_RISE,'mm')
if __name__=='__main__': check()

