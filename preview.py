"""Generate the assembly plate with a small orthographic STL renderer."""
from check import *
from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,radians
S=2
W,H=1560,1050
canvas=Image.new('RGB',(W*S,H*S),'#f3f5f7')
draw=ImageDraw.Draw(canvas)
ink='#152c3f'
muted='#4b6472'
teal='#006f70'
def label(x,y,s,size=21,color=ink,bold=False,anchor='la'):
    font=ImageFont.truetype('segoeuib.ttf' if bold else 'segoeui.ttf',size*S)
    draw.text((x*S,y*S),s,font=font,fill=color,anchor=anchor)
def rect(x,y,w,h,col,r=16):
    draw.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),r*S,fill=col)
def line(points,color,w=2):
    draw.line([(x*S,y*S) for x,y in points],fill=color,width=w*S,joint='curve')
def flat(shape,z,h):
    return np.asarray(list(stack([(h,shape)])))+[0,0,z]
def render(cx,cy,width,height,objects,yaw,elev,scale,center):
    w,h=width*S,height*S
    out=np.full((h,w,3),255,dtype=np.uint8)
    depth=np.full((h,w),-np.inf)
    a,e=radians(yaw),radians(elev)
    rot=np.array([[cos(a),-sin(a),0],[-sin(a)*sin(e),-cos(a)*sin(e),-cos(e)],[sin(a)*-cos(e),-cos(a)*cos(e),sin(e)]])
    for faces,col in objects:
        xyz=(faces-center)@rot.T*scale*S+[w/2,h/2,0]
        ns=np.cross(faces[:,1]-faces[:,0],faces[:,2]-faces[:,0])
        ns=ns/np.linalg.norm(ns,axis=1)[:,None]
        for (p,q,r),n in zip(xyz,ns):
            if n@rot[2]<1e-6: continue
            x,y,z=p
            u,v,k=q-p
            f,g,m=r-p
            d=u*g-v*f
            if abs(d)<1e-8: continue
            l=max(0,int(min(x,q[0],r[0])))
            t=max(0,int(min(y,q[1],r[1])))
            b=min(h,int(max(y,q[1],r[1]))+1)
            j=min(w,int(max(x,q[0],r[0]))+1)
            if t>=b or l>=j: continue
            yy,xx=np.ogrid[t:b,l:j]
            A=((xx-x)*g-(yy-y)*f)/d
            B=((yy-y)*u-(xx-x)*v)/d
            zz=z+k*A+m*B
            patch=depth[t:b,l:j]
            select=(A>=-1e-7)&(B>=-1e-7)&(A+B<=1.0000001)&(zz>patch)
            patch[select]=zz[select]
            bright=.63+.34*(n@[-.43,-.39,.8])+.09*(n@rot[2])
            out[t:b,l:j][select]=np.clip(np.array(col)*bright,0,255)
    canvas.paste(Image.fromarray(out),((cx-width//2)*S,(cy-height//2)*S))
tray_a,deck_a,gate_a=[read(k) for k in ('03','04','05')]
gate_a=gate_a[:,:,[0,2,1]]*[1,-1,1]+[gate_x-gate_w/2,gate_y+gate_t/2,FLOOR-1.2]
tray_col=(63,112,151)
deck_col=(114,182,201)
gold=(248,166,52)
pcb_col=(28,106,93)
pouch_col=(182,193,204)
Z=FLOOR+CLEAR
D=Z+DECK
base=[(tray_a,tray_col),(gate_a,gold)]
battery=flat(rr(-27.25,-35.3,27.25,27.2,2),FLOOR,17.6)
# Illustrative electronics to show allocated areas only.
board=rr(CX-BOARD_HALF,CY-25.4,CX+BOARD_HALF,CY+25.4,2.54)-dots(HOLES,1.27)
chip=rr(-2,0,10,15,1)
usb=rr(CX-4,CY-26.5,CX+4,CY-20,.5)
top=[(deck_a+[0,0,Z],deck_col),(flat(board,D+SEAT,1.6),pcb_col),
     (flat(chip,D+SEAT+1.6,2),(196,210,218)),(flat(usb,D+SEAT+1.6,3),(202,213,220)),
     (flat(rr(-36.5,-12.5,-11.5,12.5,1),D+.8,6),(244,194,106)),
     (flat(rr(16.8,-34,30.8,24,1),D+.8,.5),(51,67,86))]
# Illustrative M2 heads with cross-drive marks
cross = union(*(box(x-1.2,y-.2,x+1.2,y+.2) | box(x-.2,y-1.2,x+.2,y+1.2) for x,y in HOLES))
top += [(flat(dots(HOLES,2.0),D+SEAT+1.6,1.5),(218,228,230)),
        (flat(cross,D+SEAT+3.1,.05),(49,72,84))]
rect(0,0,W,132,ink,0)
label(48,23,'Icarus tracker insert',44,'white',True)
label(50,85,'Hammond 1554E2GYCL    /    Revision 3   /   M2 screws into PLA    /    Dimensions in mm',21,'#c7d9e3')
label(1510,48,'TRAY   +   KEEPER   +   DECK',22,'#a5e4db',True,'ra')
rect(38,161,746,843,'white')
rect(808,161,714,843,'white')
label(72,190,'01    Load from the USB end',29,teal,True)
label(72,240,'Exploded view  /  Top deck lifted for clarity',21,muted)
render(412,592,728,636,base+[(battery,pouch_col),(deck_a+[0,0,45],deck_col)],-31,30,5.9,(0,-4,33))
label(72,931,'Orange keeper seats in both grooves.',21,ink,True)
label(72,963,'Bring the leads up through the open deck notch.',20,muted)
label(843,190,'02    Secure the board with four M2 screws',29,teal,True)
label(843,240,'Lid view  /  Adhesive antenna pads on both sides',21,muted)
scale=7.35
render(1165,602,688,560,top,0,90,scale,(0,-6.0,0))
def xy(x,y):
    return 1165+x*scale,602-(y+6.0)*scale
label(1165,281,'NORTH    /    M8 WALL',19,muted,True,'ma')
line([(957,316),(1373,316)],'#e3a343',3)
for x,y,s,c in [(-24,0,'GPS',ink),(4,-9,'PCB','white'),(23.95,-5,'LTE','white')]:
    label(*xy(x,y),s,20,c,True,'mm')
label(1196,788,'USB',18,ink,True,'ma')
p=xy(-16,-35)
line([(914,824),(974,824),p],'#ad521e',2)
label(887,824,'Lead',18,'#ad521e',True,'ms')
label(843,931,'GPS pad   28 x 28           LTE pad   15 x 60',21,ink,True)
label(843,963,'Keep all components below the four round lid stops.',20,muted)
canvas.resize((W,H),Image.Resampling.LANCZOS).save(OUT.parent/'assembly.png')

W,H=1240,598
canvas=Image.new('RGB',(W*S,H*S),'white')
draw=ImageDraw.Draw(canvas)
rect(0,0,W,108,ink,0)
label(34,14,'Choose the M2 pilot hole',36,'white',True)
label(35,65,'Revision 3    /    Use the same PLA and profile for the test and the deck.',20,'#c7d9e3')
sample=read('00_pilot_gauge')
raised=sample[(sample[:,:,2].min(axis=1)>TEST_BASE+.55)&(sample[:,:,1].max(axis=1)<0)]
sample_view=[(sample,deck_col),(raised+[0,0,.001],(25,69,84))]
strip_mesh=read('00_test_strip')
label(38,132,'01    Read the four diameters in mm',25,teal,True)
label(656,132,'02    Place the strip over the posts',25,teal,True)
render(318,317,594,284,sample_view,0,61,11.4,(0,0,4))
render(924,317,594,284,sample_view+[(strip_mesh+[0,0,TEST_BASE+SEAT],gold)],-18,35,10.6,(0,0,5.5))
label(38,469,'The standard deck uses a 1.7 mm pilot.',21,ink,True)
label(38,509,'Start with 1.9 mm and work down only if loose.',19,muted)
label(38,538,'Choose the largest size that grips securely.',19,muted)
label(656,469,'Use an M2 x 6 mm screw and a hand driver.',21,ink,True)
label(656,509,'The orange strip simulates a 1.6 mm board.',19,muted)
label(656,538,'Stop if the post whitens, splits or resists strongly.',19,muted)
canvas.resize((W,H),Image.Resampling.LANCZOS).save(OUT.parent/'pilot.png')
