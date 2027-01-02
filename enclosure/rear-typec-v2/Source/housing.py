"""HM42 rear charging variant. All dimensions are in mm. Run with FreeCAD's Python."""
import FreeCAD as App
import Part
import MeshPart
import math
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cap import build_cap, CAP_CENTER

# Dimensions to adjust for a different board or connector
KEY_INSET = 5.0       # inward from original button centre
SOCKET_H = 2.60       # centre above the INSIDE floor, including bonding layer
SLOT_W, SLOT_H, SLOT_R = 10.40, 4.20, 1.55
BAY_WIDTH = 18.20     # inside relief for 17 mm PCB
BAY_HEIGHT = 6.10
SKIN = 1.20           # remaining rear skin in the local internal pocket
V = App.Vector
X = V(1,0,0)
Z = V(0,0,1)
RAD = math.pi/180
SLOPE, BACK = 15.0, 18.812086
TILT = BACK-SLOPE
TH = TILT*RAD
KEY_X,KEY_Y = 35.93897 - KEY_INSET, 23.641469
HALF = 39.278673
# Part coordinates are centred on their beds. Rear +Y points to top, +Z inside.
# Frame +Y points to the bottom as viewed face down for printing.
BOT, TOP = 41.82605, -41.67395
FLOOR = BOT*math.cos(SLOPE*RAD)-2.
Y_COVER, Z_COVER = 4.493494, -21.441512
MATE = Y_COVER*math.sin(BACK*RAD) - Z_COVER*math.cos(BACK*RAD)
C0 = Y_COVER*math.cos(SLOPE*RAD) + Z_COVER*math.sin(SLOPE*RAD)
def ordinate(h, z=0.):
    """Back-cover local Y of a horizontal axis at h above inner floor."""
    return (h - FLOOR - C0 + (z-2.)*math.sin(TH))/math.cos(TH)
def solid(s):
    assert s.isValid() and len(s.Solids)==1 and s.Volume>0, (s.ShapeType,len(s.Solids),s.Volume)
    return s.Solids[0]
def xprism(w,yz):
    ps=[V(-w/2,y,z) for y,z in yz]
    return Part.Face(Part.makePolygon(ps+[ps[0]])).extrude(V(w,0,0))
def lowfil(s,r,z=0):
    return s.makeFillet(r,[e for e in s.Edges if e.BoundBox.ZMax<z+1e-6])
def rounded(w,h,z0,z1,r,xc=0,yc=0):
    q=Part.makeBox(w,h,z1-z0,V(xc-w/2,yc-h/2,z0))
    return q.makeFillet(r,[e for e in q.Edges if e.BoundBox.ZLength>z1-z0-1.e-5])
def bucket(w,top,bot,z0,z1,rt,rb):
    lower=lambda z:bot-math.tan(SLOPE*RAD)*z
    s=xprism(w,[(top,z0),(lower(z0),z0),(lower(z1),z1),(top,z1)])
    for sign,r in [(-1,rt),(1,rb)]:
        es=[e for e in s.Edges if e.BoundBox.ZLength>z1-z0-1.e-5 and sign*e.CenterOfMass.y>5]
        assert len(es)==2
        s=s.makeFillet(r,es)
    return s
def build_front():
    # A single unpierced, tapered shell, including the right-hand wall.
    raw=bucket(97.7,TOP,BOT,0.,45.,4.,6.)
    raw=lowfil(raw,.5)
    rear=lambda y:(MATE+y*math.sin(BACK*RAD))/math.cos(BACK*RAD)
    trim=xprism(120,[(-55,rear(-55)),(55,rear(55)),(55,55),(-55,55)])
    raw=raw.cut(trim)
    screen=rounded(85.9,64.4,-2,5,2,0,-3.67395)
    raw=raw.cut(screen)
    border=[e for e in raw.Edges if e.BoundBox.ZMax<1.e-5 and abs(e.CenterOfMass.x)<43 and abs(e.CenterOfMass.y)<36]
    assert len(border)==8,len(border)
    raw=raw.makeFillet(.5,border)
    # 42 degree undercut at the display flex opening. Round the join with the floor.
    ramp=lambda z:41.652865-math.tan(42*RAD)*z
    cavity=bucket(93.7,TOP+2,FLOOR/math.cos(15*RAD),2.5,47.,3.,4.)
    tool=xprism(98,[(20,2.5),(ramp(2.5),2.5),(ramp(15),15),(20,15)])
    mask=Part.makeBox(87.7,6.,22,V(-43.85,33.82605,0))
    for x in (-43.85,43.85):
        mask=mask.fuse(Part.makeCylinder(3,22,V(x,36.82605,0)))
    tool=tool.common(mask.removeSplitter())
    cavity=cavity.fuse(tool).removeSplitter()
    es=[e for e in cavity.Edges if e.BoundBox.XLength>85 and 2.9<e.CenterOfMass.z<3.1]
    assert len(es)==1,len(es)
    cavity=cavity.makeFillet(1.,es)
    cavity=cavity.removeSplitter()
    cavity=solid(cavity)
    raw=raw.cut(cavity)
    recess=Part.makeBox(91.9,77.5,1.501,V(-45.95,-38.67395,1))
    tongue=xprism(18,[(36,1),(40.32605,1),(40.32605,1.473575),(ramp(2.501),2.501),(36,2.501)])
    return solid(raw.cut(recess.fuse(tongue)).removeSplitter())

LIP_RELIEF = 0.08    # local inset of lower inner edge to clear sloping floor

def base(z,h,lip=False,inset=0.0):
    # The back is an oblique section of the filleted frame. Its corner arcs are ellipses.
    rB,rT,half,cyB,cyT = ((4.,3.,46.85,-33.265365,33.996515) if lip else (6.,4.,48.85,-33.265365,35.052945))
    if lip:
        cyB += LIP_RELIEF
    def arc(r,y,a):
        cy=V((half-r)*(1 if a in (0,3) else -1),y,z)
        r-=inset
        ry=r/math.cos((BACK if y>0 else TILT)*RAD)
        e=Part.Ellipse(cy+V(0,ry,0),cy-V(r,0,0),cy)
        return e.toShape((a-1)*math.pi/2,a*math.pi/2)
    q=[arc(rT,cyT,0),arc(rT,cyT,1),arc(rB,cyB,2),arc(rB,cyB,3)]
    edges=[]
    for a,b in zip(q,q[1:]+q[:1]):
        edges.extend([a,Part.makeLine(a.Vertexes[-1].Point,b.Vertexes[0].Point)])
    return Part.Face(Part.Wire(edges)).extrude(V(0,0,h))
def make_key(body,cx):
    cy=KEY_Y
    sq=lambda w,z,h:Part.makeBox(w,w,h,V(cx-w/2,cy-w/2,z))
    body=body.fuse(sq(9.4,3,3))
    pocket=lowfil(sq(6.4,1,6),.7,1)
    f=lambda x,z:V(cx+x,cy,z)
    path=[Part.makeLine(f(0,-1),f(1.8,-1)),Part.makeLine(f(1.8,-1),f(1.8,.3)),
          Part.Arc(f(1.8,.3),f(2.5-.7/math.sqrt(2),.3+.7/math.sqrt(2)),f(2.5,1)).toShape(),
          Part.makeLine(f(2.5,1),f(0,1)),Part.makeLine(f(0,1),f(0,-1))]
    cutter=Part.Face(Part.Wire(path)).revolve(f(0,0),Z,360)
    return solid(body.cut(pocket).cut(cutter))
def axial(w,h,r,xc,ht):
    tool=rounded(w,h,-5,9,r)
    tool.rotate(V(),X,-TILT)
    tool.translate(V(xc,ordinate(ht),0))
    return tool
def build_lid(port=True,inset=.002,cx=KEY_X):
    outer=lowfil(base(0,2),1.5)
    inner=base(2,1,True,inset)
    lid=make_key(outer.fuse(inner),cx)
    if port:
        assert 0.4 < SKIN < 2 and SOCKET_H>SLOT_H*.5
        # Flat-bottom relief behind the opening allows the charging board to sit close to the face.
        tool=Part.makeBox(BAY_WIDTH,BAY_HEIGHT,4,V(cx-BAY_WIDTH/2,ordinate(-.22,SKIN),SKIN))
        tool=tool.makeFillet(.6,[e for e in tool.Edges if e.BoundBox.ZLength>3.99 and e.CenterOfMass.y>ordinate(3)])
        lid=lid.cut(tool).cut(axial(SLOT_W,SLOT_H,SLOT_R,cx,SOCKET_H))
    return solid(lid.removeSplitter())
def front_pose(f):
    s=f.copy()
    s.rotate(V(),X,180-SLOPE)
    s.translate(V(0,FLOOR+2,0))
    return s
def back_pose(b):
    s=b.copy()
    s.translate(V(0,0,-2))
    s.rotate(V(),X,BACK)
    s.translate(V(0,Y_COVER,Z_COVER))
    s.rotate(V(),X,-SLOPE)
    s.translate(V(0,FLOOR+2,0))
    return s
def cap_local(c):
    s=c.copy()
    s.translate(V(-CAP_CENTER[0],-CAP_CENTER[1],0))
    s.rotate(V(),X,180)
    s.translate(V(KEY_X,KEY_Y,3.1))
    return s

def cap_print(c):
    v=c.copy()
    v.translate(V(-CAP_CENTER[0],-CAP_CENTER[1],0))
    return v
def sample(f,b):
    # Exact section of the two mating bodies. Fuse the common boundary before slicing.
    # Trim 0.0001 mm on the print face to remove a rounding step at the join.
    trim=.0001
    crop=Part.makeBox(22.,11.-trim,32,V(KEY_X-11,trim,-28))
    s=solid(f.common(crop).fuse(b.common(crop)).removeSplitter())
    s.rotate(V(),X,90)
    s.translate(V(-KEY_X,-11.19225,-trim))
    return s

def tess(s):
    m=MeshPart.meshFromShape(Shape=s.copy(),LinearDeflection=.008,AngularDeflection=.08,Relative=False)
    assert m.isSolid() and not m.hasSelfIntersections() and not m.hasNonManifolds()
    return m
def make_doc(name,items):
    doc=App.newDocument(name)
    for label,part in items:
        o=doc.addObject('Part::Feature',label)
        o.Label=label
        o.Shape=part
    doc.recompute()
    return doc
def export_kit(out):
    """Generate centred print files and a three-piece assembly in a new folder."""
    import Import
    for sub in ['STL','STEP','Test','Assembly']:
        (out/sub).mkdir(exist_ok=True,parents=True)
    Part.setStaticValue('write.surfacecurve.mode',1)
    front,back,cap=build_front(),build_lid(),build_cap()
    f,b,c=front_pose(front), back_pose(back), back_pose(cap_local(cap))
    coupon=sample(f,b)
    items=[('01-front-frame',front), ('02-back-cover',back), ('03-button-cap',cap_print(cap)),('04-port-test',coupon)]
    for name,s in items:
        dest=out/('STEP' if name[:2]!='04' else 'Test')/(name+'.step')
        s.check(True)
        s.exportStep(str(dest))
        r=solid(Part.read(str(dest)))
        r.check()
        assert abs(r.Volume-s.Volume)<.01
        path=out/('STL' if name[:2]!='04' else 'Test')/(name+'.stl')
        m=tess(s)
        m.write(str(path))
        print(name,len(s.Faces),m.CountFacets,round(s.Volume,5),round(r.Volume,5),m.BoundBox)
    doc=make_doc('HM42_Rear_TypeC',[('Front_Frame',f),('Back_Cover',b),('Button_Cap',c)])
    try:
        dst=out/'Assembly'/'HM42-assembled.step'
        Import.export(doc.Objects,str(dst))
        r=Part.read(str(dst))
        assert len(r.Solids)==3 and r.isValid()
        doc.saveAs(str(out/'Assembly'/'HM42-assembled.FCStd'))
        print('assembly',[(round(j.Volume,4),j.optimalBoundingBox()) for j in r.Solids])
    finally:
        App.closeDocument(doc.Name)
if __name__=='__main__':
    export_kit(Path(__file__).resolve().parent/'generated')
