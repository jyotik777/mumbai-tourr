# Original rooftop scene and original hooded hero, all geometry generated here.
import bpy,sys,math,random
from mathutils import Vector,noise
a=sys.argv; mode=a[1]; shot=a[2]; what=a[3]; W=int(a[4]); H=int(a[5]); spp=int(a[6]); out=a[7]
night=mode=='night'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.data.collections; col=S.collection
def mat(n,c=(.1,.1,.1),r=.6,m=0,em=None,es=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return M
def mesh(n,v,f,M,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me);col.objects.link(o)
    if M:me.materials.append(M)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
class Boxes:
    def __init__(s):s.v=[];s.f=[]
    def add(s,x,y,z,w,d,h):
        i=len(s.v);s.v+=[(x+sx*w/2,y+sy*d/2,z+sz*h) for sz in(0,1) for sy in(-1,1) for sx in(-1,1)]
        s.f+=[tuple(i+k for k in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
    def obj(s,n,M,bev=0):
        o=mesh(n,s.v,s.f,M)
        if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
        return o
def tube(n,pts,r,M,seg=14):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=5;cu.use_fill_caps=True
    sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=min(4,len(pts))
    for p,q,rr in zip(sp.points,pts,r if isinstance(r,(list,tuple)) else [r]*len(pts)):p.co=(*q,1);p.radius=rr
    o=bpy.data.objects.new(n,cu);col.objects.link(o);cu.materials.append(M);return o
def N(M,t,**k):
    n=M.node_tree.nodes.new(t)
    for q,v in k.items():setattr(n,q,v)
    return n
def L(M,a,b):M.node_tree.links.new(a,b)
# ---------- wet concrete ----------
F=mat('floor',(.055,.052,.05),.5);b=F.node_tree.nodes['Principled BSDF']
tc=N(F,'ShaderNodeTexCoord');n1=N(F,'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.42;n1.inputs['Detail'].default_value=7
n2=N(F,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=26;n2.inputs['Detail'].default_value=8
r1=N(F,'ShaderNodeValToRGB');r1.color_ramp.elements[0].position=.44;r1.color_ramp.elements[0].color=(.02,.02,.02,1);r1.color_ramp.elements[1].position=.62;r1.color_ramp.elements[1].color=(.42,.42,.42,1)
r2=N(F,'ShaderNodeValToRGB');r2.color_ramp.elements[0].color=(.02,.019,.018,1);r2.color_ramp.elements[1].color=(.13,.12,.11,1)
bp=N(F,'ShaderNodeBump');bp.inputs['Distance'].default_value=.02;mu=N(F,'ShaderNodeMath',operation='MULTIPLY')
for n in(n1,n2):L(F,tc.outputs['Object'],n.inputs['Vector'])
L(F,n1.outputs[0],r1.inputs[0]);L(F,r1.outputs[0],b.inputs['Roughness']);L(F,n2.outputs[0],r2.inputs[0]);L(F,r2.outputs[0],b.inputs['Base Color'])
L(F,n2.outputs[0],mu.inputs[0]);L(F,r1.outputs[0],mu.inputs[1]);L(F,mu.outputs[0],bp.inputs['Height']);L(F,bp.outputs[0],b.inputs['Normal'])
CON=mat('conc',(.16,.14,.125),.75);b=CON.node_tree.nodes['Principled BSDF'];n=N(CON,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=10;n.inputs['Roughness'].default_value=.7
r=N(CON,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[0].color=(.035,.03,.028,1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(.24,.21,.18,1);t=N(CON,'ShaderNodeTexCoord');L(CON,t.outputs['Object'],n.inputs['Vector']);L(CON,n.outputs[0],r.inputs[0]);L(CON,r.outputs[0],b.inputs['Base Color']);bu=N(CON,'ShaderNodeBump');bu.inputs['Distance'].default_value=.03;L(CON,n.outputs[0],bu.inputs['Height']);L(CON,bu.outputs[0],b.inputs['Normal'])
MET=mat('met',(.32,.32,.33),.42,.9);DK=mat('dk',(.02,.02,.022),.5)
mesh('floor',[(-26,-14,0),(26,-14,0),(26,9,0),(-26,9,0)],[(0,1,2,3)],F)
P=Boxes();P.add(0,9.1,-1,52,.42,1.6);P.add(-13,3,0,.4,12,1.0);P.add(13.4,3,0,.4,12,1.0);P.obj('parapet',CON,.03)
P=Boxes();P.add(0,9.1,.6,52,.56,.09);P.obj('cap',CON,.02)
P=Boxes();P.add(-9.2,6.2,0,4.6,3.6,3.3);P.add(-9.2,6.2,3.3,5,4,.18);P.obj('stairhead',CON,.03)
P=Boxes();P.add(-8.3,4.36,0,1.05,.08,2.15);P.obj('door',mat('door',(.03,.07,.085),.5,.3),.01)
P=Boxes()
for x,y in((8.3,6.6),(9.6,6.7),(10.9,6.5)):P.add(x,y,.25,1.05,.5,.86)
P.obj('ac',mat('ac',(.42,.41,.38),.5),.03)
for x,y in((8.3,6.6),(9.6,6.7),(10.9,6.5)):
    for q in(.12,.2,.28):tube('grill',[(x-.16+q*math.cos(k*math.pi/8),y-.27,.68+q*math.sin(k*math.pi/8)) for k in range(17)],.008,DK)
def lathe(n,prof,M,x,y,seg=48,fold=0):
    v=[];f=[]
    for rr,z in prof:
        for k in range(seg):t=k/seg*2*math.pi;v.append((x+rr*math.cos(t),y+rr*math.sin(t),z))
    for i in range(len(prof)-1):
        for k in range(seg):f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    return mesh(n,v,f,M,True)
tank=mat('tank',(.012,.012,.013),.38);pr=[(0,3.5),(.95,3.5)]
for i in range(9):z=3.55+i*.2;pr+=[(1.0,z),(1.0,z+.12),(.94,z+.16)]
pr+=[(.9,5.42),(.45,5.72),(.45,5.82),(0,5.84)];TW=mat('tw',(.17,.17,.16),.6);lathe('tank',pr,tank,-9.9,6.3);lathe('tank2',[(q,z-3.48) for q,z in pr],tank,11.6,3.2)
for p in([(-7.4,4.3,0),(-7.4,4.3,3.2),(-7.6,4.6,3.6)],[(-6.7,8.6,.25),(2,8.62,.25),(7.6,8.5,.25)],[(-6.7,8.45,.38),(3,8.5,.36),(7.8,8.3,.4)]):tube('pipe',p,.045,MET)
for x in(-3.8,5.6):tube('mast',[(x,8.7,0),(x,8.7,4.6 if x<0 else 3.4)],.035,DK)
for k in range(6):tube('ant',[(-4.5+k*.05,8.7,3.5+k*.2),(-3.1-k*.05,8.7,3.5+k*.2)],.014,DK)
tube('wire',[(-3.8,8.7,4.5),(-1,9.3,3.5),(3,9.2,3.0),(5.6,8.7,3.3)],.012,DK);tube('wire2',[(-3.8,8.7,4.2),(-7,7.5,3.7),(-9,5.6,3.6)],.012,DK)
# ---------- hero: long hooded monsoon coat, seen mostly from behind ----------
hero=[];before=set(bpy.data.objects)
hx,hy=1.15,9.02
COAT=mat('coat',(.012,.105,.3),.42);b=COAT.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.18;b.inputs['Coat Roughness'].default_value=.3;b.inputs['Sheen Weight'].default_value=.25
wv=N(COAT,'ShaderNodeTexNoise');wv.inputs['Scale'].default_value=9;wv.inputs['Detail'].default_value=6;bu=N(COAT,'ShaderNodeBump');bu.inputs['Distance'].default_value=.012;tcc=N(COAT,'ShaderNodeTexCoord');L(COAT,tcc.outputs['Object'],wv.inputs['Vector']);L(COAT,wv.outputs[0],bu.inputs['Height']);L(COAT,bu.outputs[0],b.inputs['Normal'])
TAPE=mat('tape',(.42,.5,.55),.4)
AMB=mat('amber',(0,0,0),.4,0,(1,.27,.03),4.5);BOOT=mat('boot',(.012,.012,.013),.3)
seg=220;rows=120;v=[];f=[]
def prof(t): # t 0 neck .. 1 hem -> half width x, half depth y, z
    pts=[(0,.115,.12,1.60),(.05,.17,.145,1.565),(.1,.255,.165,1.515),(.17,.285,.175,1.42),(.32,.25,.175,1.2),(.45,.225,.165,1.04),(.6,.29,.23,.8),(.8,.385,.33,.48),(1,.475,.44,.16)]
    for p,q in zip(pts,pts[1:]):
        if t<=q[0]:
            k=(t-p[0])/(q[0]-p[0]);k=k*k*(3-2*k)*.5+k*.5;return [p[i]+(q[i]-p[i])*k for i in(1,2,3)]
    return pts[-1][1:]
for i in range(rows+1):
    t=i/rows;w,d,z=prof(t);lo=max(0,(t-.42)/.58)
    for k in range(seg):
        a=k/seg*2*math.pi;ca,sa=math.cos(a),math.sin(a)
        fd=1+lo**1.25*(.13*math.sin(a*9+1.2*math.sin(a*2)+t*1.3)+.07*math.sin(a*17+2.1+t*2)) 
        nn=noise.noise(Vector((ca*2.2,sa*2.2,z*3.1)))*.022+noise.noise(Vector((ca*6,sa*6,z*7)))*.007
        wind=lo**1.7
        x=ca*w*fd+nn*ca+wind*(.36+.1*math.sin(a*3+z*5));yy=sa*d*fd+nn*sa-wind*.1*math.sin(a*2)
        v.append((hx+x,hy+yy,z+wind*.09*math.sin(a*5+.8)+wind*.12*max(0,ca)))
for i in range(rows):
    for k in range(seg):f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
co=mesh('coat',v,f,COAT,True);s=co.modifiers.new('s','SOLIDIFY');s.thickness=.008
# hood
v=[];f=[];n1_,n2_=56,96
for i in range(n1_+1):
    ph=i/n1_*math.pi
    for k in range(n2_):
        a=k/n2_*2*math.pi;x=math.sin(ph)*math.cos(a);yy=math.sin(ph)*math.sin(a);z=math.cos(ph)
        q=max(0,-z);wid=.126*(1+.95*q**2.2);dep=.155*(1+.45*q**2);fold=.022*math.sin(a*6+z*3)*max(0,-z+.15)**1.1+.01*math.sin(z*9+a*2)*max(0,-math.sin(a))+.008*noise.noise(Vector((x*4,yy*4,z*4)))
        v.append((hx+x*(wid+fold),hy+.015+yy*(dep+fold)-.03*max(0,z)**2,1.70+z*(.148 if z>0 else .2)+(-.02 if yy<0 else 0)*max(0,-yy)))
for i in range(n1_):
    for k in range(n2_):f.append((i*n2_+k,(i+1)*n2_+k,(i+1)*n2_+(k+1)%n2_,i*n2_+(k+1)%n2_))
mesh('hood',v,f,COAT,True)
# storm yoke across the shoulders, collar, arms, boots
for sx in(-1,1):
    tube('arm',[(hx+sx*.15,hy+.0,1.5),(hx+sx*.245,hy-.005,1.43),(hx+sx*.3,hy-.03,1.18),(hx+sx*.29,hy+.03,.97),(hx+sx*.27,hy+.09,.83)],[.065,.078,.062,.056,.058],COAT)
    tube('glove',[(hx+sx*.3,hy+.09,.84),(hx+sx*.293,hy+.11,.76),(hx+sx*.28,hy+.13,.7)],[.04,.046,.03],BOOT)
    tube('leg',[(hx+sx*.115,hy,.8),(hx+sx*.13,hy,.4),(hx+sx*.14,hy-.01,.1)],[.095,.075,.07],BOOT);tube('foot',[(hx+sx*.14,hy-.07,.06),(hx+sx*.15,hy+.05,.06),(hx+sx*.165,hy+.19,.04)],[.055,.062,.045],BOOT)
def back(x,t,off=.006):
    w,d,z=prof(t);c=max(-1,min(1,x/w));return(hx+x,hy-d*math.sqrt(1-c*c)-off,z)
tube('spine',[back(0,q) for q in(.1,.16,.24,.32,.4,.45)],.0042,AMB)
for sx in(-1,1):tube('seam',[back(sx*.13,q,.004) for q in(.08,.14,.2,.28,.36,.42,.46)],.0055,TAPE)
tube('belt',[back(x,.45,.008) for x in(-.215,-.15,-.07,0,.07,.15,.215)],.011,TAPE)
herob=[o for o in bpy.data.objects if o not in before]
for o in herob:o.location.z+=.67
# ---------- camera, photo backdrop, light ----------
tall=H>W
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);S.camera=cam;cd.clip_end=6000
if shot=='wide':
    cam.location=((1.0,.9,2.35) if tall else (-.1,1.3,2.3));to=Vector((1.3,9,1.95)) if tall else Vector((.72,9,2.0));cd.lens=54 if tall else 29
else:
    cam.location=((2.4,5.6,1.7) if tall else (2.75,6.1,1.6));to=Vector((1.02,9.02,1.66)) if tall else Vector((.72,9.3,1.66));cd.lens=47 if tall else 28
q=(to-cam.location).to_track_quat('-Z','Y');cam.rotation_euler=q.to_euler()
name=('night2' if shot=='close' else mode)
img=bpy.data.images.load('/home/claude/render/ph/%s.png'%name);iw,ih=img.size
# (photo u, photo v) sits at (frame x, frame y); k = photo width in frame widths
u0,v0,fx,fy,k={('dusk',0):(.5,.6,.5,.475,1.03),('dusk',1):(.505,0,.5,-.01,3.02),('night',0):(.5,.39,.5,.235,1.03),('night',1):(.5,.5,.5,.5,1.03),('night2',0):(.5,.525,.5,.5,1.03),('night2',1):(.5,.5,.5,.44,1.14)}[(name,int(tall))]
D=400;big=D*36/cd.lens;fw=big*(W/H if tall else 1);fh=big*(1 if tall else H/W);pw=k*fw;ph_=pw*ih/iw
ox=(fx-.5)*fw+(.5-u0)*pw;oy=-(fy-.5)*fh-(.5-v0)*ph_
ax,ay,az=q@Vector((1,0,0)),q@Vector((0,1,0)),q@Vector((0,0,-1));ce=cam.location+az*D+ax*ox+ay*oy
cs=[ce+ax*(sx*pw/2)+ay*(sy*ph_/2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
PM=bpy.data.materials.new('photo');PM.use_nodes=True;nt=PM.node_tree;nt.nodes.clear();em=nt.nodes.new('ShaderNodeEmission');ti=nt.nodes.new('ShaderNodeTexImage');ti.image=img;ti.extension='EXTEND';ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(ti.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ou.inputs[0])
pl=mesh('photo',[tuple(c) for c in cs],[(0,1,2,3)],PM);uv=pl.data.uv_layers.new(name='u')
for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))):l.uv=c
Wd=bpy.data.worlds.new('w');S.world=Wd;Wd.use_nodes=True;bg=Wd.node_tree.nodes['Background'];bg.inputs[0].default_value=(.42,.36,.35,1) if not night else (.013,.015,.021,1);bg.inputs[1].default_value=.55 if not night else 1
def area(loc,to,size,pw,c):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=pw;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();col.objects.link(o);o.visible_camera=False;return o
if not night:
    area((2.5,17,4.2),(1.1,9,1.8),3,360,(1,.66,.5));area((-4,2,6),(1,9,1.6),5,48,(.72,.78,1))
else:
    area((4.2,13.5,4.6),(1.1,9,1.8),1.2,240,(1,.72,.42));area((-3.2,12.5,4),(1.1,9,1.7),1.2,150,(.6,.76,1));area((-4,2.5,5),(1,9,1.7),3,26,(.5,.62,1));area((-7.6,3.9,2.7),(-3,3,0),.35,60,(1,.55,.22))
from bpy_extras.object_utils import world_to_camera_view as wv_
S.render.resolution_x=W;S.render.resolution_y=H;bpy.context.view_layer.update()
def pj(*p):r_=wv_(S,cam,Vector(p));return '%.4f,%.4f,%.3f'%(r_.x,1-r_.y,r_.z)
print('PIVOT',shot,'tall' if tall else 'land','waist',pj(hx,hy-.15,1.71),'hem',pj(hx,hy-.4,.83),'ledge',pj(hx,8.82,.69),flush=True)
# ---------- passes ----------
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.sample_clamp_indirect=4;cy.adaptive_threshold=.03;cy.use_adaptive_sampling=True
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='AUTO';S.view_settings.view_transform='Standard'
try:S.view_settings.look='None'
except Exception as e:print(e)
S.view_settings.exposure=0
if what=='bg':
    for o in herob:o.visible_camera=False   # keeps his shadow and reflection on the wet floor
if what=='hero':
    S.render.film_transparent=True
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE') and o not in herob:o.visible_camera=False
if what=='depth':
    for o in herob:o.hide_render=True
    M=bpy.data.materials.new('z');M.use_nodes=True;nt=M.node_tree;nt.nodes.clear()
    class Z:node_tree=nt
    cdn=N(Z,'ShaderNodeCameraData');dv=N(Z,'ShaderNodeMath',operation='DIVIDE');dv.inputs[0].default_value=2.0;L(Z,cdn.outputs['View Z Depth'],dv.inputs[1]);em=N(Z,'ShaderNodeEmission');L(Z,dv.outputs[0],em.inputs[0]);ou=N(Z,'ShaderNodeOutputMaterial');L(Z,em.outputs[0],ou.inputs[0])
    bpy.context.view_layer.material_override=M;bg.inputs[1].default_value=0;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.view_settings.exposure=0;cy.samples=8;cy.use_denoising=False;cy.max_bounces=0
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA' if what=='hero' else 'RGB';S.render.filepath=out
bpy.ops.render.render(write_still=True)
