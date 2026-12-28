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
# ---------- city ----------
HZ=(.105,.082,.082) if night else (.62,.27,.15)
def haze(M,k=1.0):
    nt=M.node_tree;out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];b=nt.nodes['Principled BSDF']
    cd_=N(M,'ShaderNodeCameraData');m=N(M,'ShaderNodeMath',operation='MULTIPLY');m.inputs[1].default_value=-k/(1150 if night else 980);L(M,cd_.outputs['View Distance'],m.inputs[0]);ex=N(M,'ShaderNodeMath',operation='EXPONENT');L(M,m.outputs[0],ex.inputs[0]);iv=N(M,'ShaderNodeMath',operation='SUBTRACT');iv.inputs[0].default_value=1;L(M,ex.outputs[0],iv.inputs[1])
    e=N(M,'ShaderNodeEmission');e.inputs[0].default_value=(*HZ,1);e.inputs[1].default_value=.85;ms=N(M,'ShaderNodeMixShader');L(M,iv.outputs[0],ms.inputs[0]);L(M,b.outputs[0],ms.inputs[1]);L(M,e.outputs[0],ms.inputs[2]);L(M,ms.outputs[0],out.inputs[0])
def citymat(n,base,scale,lit,hue):
    M=mat(n,base,.6);nt=M.node_tree;b=nt.nodes['Principled BSDF'];g=N(M,'ShaderNodeNewGeometry');sp=N(M,'ShaderNodeSeparateXYZ');L(M,g.outputs['Position'],sp.inputs[0])
    ad=N(M,'ShaderNodeMath',operation='ADD');L(M,sp.outputs[0],ad.inputs[0]);L(M,sp.outputs[1],ad.inputs[1]);cx=N(M,'ShaderNodeCombineXYZ')
    def cell(src,s):
        m=N(M,'ShaderNodeMath',operation='DIVIDE');m.inputs[1].default_value=s;L(M,src,m.inputs[0]);fl=N(M,'ShaderNodeMath',operation='FLOOR');fr=N(M,'ShaderNodeMath',operation='FRACT');L(M,m.outputs[0],fl.inputs[0]);L(M,m.outputs[0],fr.inputs[0]);return fl.outputs[0],fr.outputs[0]
    fx,rx=cell(ad.outputs[0],scale);fz,rz=cell(sp.outputs[2],3.2);L(M,fx,cx.inputs[0]);L(M,fz,cx.inputs[1])
    wn=N(M,'ShaderNodeTexWhiteNoise',noise_dimensions='2D');L(M,cx.outputs[0],wn.inputs['Vector'])
    def cmp(src,op,v):
        m=N(M,'ShaderNodeMath',operation=op);m.inputs[1].default_value=v;L(M,src,m.inputs[0]);return m.outputs[0]
    def mul(p,q):
        m=N(M,'ShaderNodeMath',operation='MULTIPLY');L(M,p,m.inputs[0]);L(M,q,m.inputs[1]);return m.outputs[0]
    win=mul(mul(cmp(rx,'GREATER_THAN',.24),cmp(rx,'LESS_THAN',.78)),mul(cmp(rz,'GREATER_THAN',.3),cmp(rz,'LESS_THAN',.78)))
    ns=N(M,'ShaderNodeSeparateXYZ');L(M,g.outputs['Normal'],ns.inputs[0]);ab=N(M,'ShaderNodeMath',operation='ABSOLUTE');L(M,ns.outputs[2],ab.inputs[0]);win=mul(win,cmp(ab.outputs[0],'LESS_THAN',.5))
    on=mul(win,cmp(wn.outputs[0],'LESS_THAN',lit));sc=N(M,'ShaderNodeMath',operation='MULTIPLY');pw=N(M,'ShaderNodeMath',operation='POWER');pw.inputs[1].default_value=2.4;sz=N(M,'ShaderNodeSeparateColor');L(M,wn.outputs[1],sz.inputs[0]);L(M,sz.outputs[2],pw.inputs[0]);L(M,mul(on,pw.outputs[0]),sc.inputs[0]);sc.inputs[1].default_value=(2.0 if night else 1.5)
    cr=N(M,'ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*hue,1);cr.color_ramp.elements[1].color=(.75,.88,1,1);cr.color_ramp.elements[1].position=.95;e=cr.color_ramp.elements.new(.6);e.color=(1,.72,.38,1)
    sx=N(M,'ShaderNodeSeparateColor');L(M,wn.outputs[1],sx.inputs[0]);L(M,sx.outputs[1],cr.inputs[0]);L(M,cr.outputs[0],b.inputs['Emission Color']);L(M,sc.outputs[0],b.inputs['Emission Strength'])
    mx=N(M,'ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(*base,1);mx.inputs[7].default_value=(.015,.02,.028,1);L(M,win,mx.inputs[0]);L(M,mx.outputs[2],b.inputs['Base Color'])
    haze(M);return M
lit=.42 if night else .2
mats=[citymat('c%d'%i,c,s,lit*k,(1,.45,.13)) for i,(c,s,k) in enumerate([((.2,.165,.14),3.1,1),((.12,.12,.13),2.6,.8),((.24,.2,.16),3.8,1.15),((.09,.1,.115),2.2,1.3)])]
R=random.Random(9);bx=[Boxes() for _ in mats];G=-62;beac=Boxes()
def bld(x,y,w,d,h,m):
    B=bx[m];B.add(x,y,G,w,d,h)
    if R.random()<.6:B.add(x+R.uniform(-.2,.2)*w,y,G+h,w*.35,d*.4,R.uniform(2,5))
    if h>105 and R.random()<.8:beac.add(x,y,G+h+5.5,.9,.9,.9);bx[1].add(x,y,G+h,.35,.35,5.5)
def shore(y):return -34-.00042*(y-60)*(y-60)*(1 if y<640 else 0)-(141 if y>=640 else 0)+max(0,y-640)*-.75 if y<640 else -175+(y-640)*-.55
def bay(y): # x of the waterline: swings in, then hooks round to the left far away
    return -46-120*math.sin(min(1,(y-60)/520)*1.57)+ (0 if y<580 else (y-580)*.18)
near=[Boxes() for _ in range(3)];tk=Boxes()
y=30
while y<1500:
    step=15+y*.03;x=bay(y)+30+min(120,max(0,(y-80)*.55))
    while x<y*1.1+60:
        if R.random()<.9:
            f=.35+.65*math.exp(-((x/y-.5)/.28)**2) if x/y>.0 else .16
            h=R.uniform(22,48)
            if y>330:h+=(R.random()**3.4)*f*230
            elif y>150:h=R.uniform(26,58)
            else:h=R.uniform(40,57)
            w,d=R.uniform(.6,.9)*step,R.uniform(.55,.85)*step;bld(x+R.uniform(-2,2),y+R.uniform(-3,3),w,d,h,R.randrange(4))
            if y<220:
                for q in range(R.randint(1,3)):lathe('rt',[(q_*.95,G+h+(z-3.5)*.95) for q_,z in pr],tank if R.random()<.7 else TW,x+R.uniform(-.3,.3)*w,y+R.uniform(-.3,.3)*d,16)
                if R.random()<.55:near[R.randrange(3)].add(x+R.uniform(-.1,.1)*w,y,G+h+R.uniform(1.6,2.4),w*R.uniform(.4,.75),d*.7,.12)
        x+=step*R.uniform(.98,1.25)
    y+=step*1.1
for q,cc in zip(near,((.02,.1,.42),(.03,.13,.36),(.2,.21,.22))):m_=mat('tarp',cc,.35);haze(m_);q.obj('tarp',m_)
# headland across the water
for k in range(150):
    x=-R.uniform(330,1050);y=R.uniform(1000,1250);bld(x,y,R.uniform(14,26),R.uniform(14,26),R.uniform(18,55)+(R.random()**3)*110+16,R.randrange(4))
SEA=mat('sea',(.012,.018,.024),.13);bs=SEA.node_tree.nodes['Principled BSDF'];sn=N(SEA,'ShaderNodeTexNoise');sn.inputs['Scale'].default_value=.11;sn.inputs['Detail'].default_value=8;tc_=N(SEA,'ShaderNodeTexCoord');bb=N(SEA,'ShaderNodeBump');bb.inputs['Distance'].default_value=1.3;bb.inputs['Strength'].default_value=.55;L(SEA,tc_.outputs['Object'],sn.inputs['Vector']);L(SEA,sn.outputs[0],bb.inputs['Height']);L(SEA,bb.outputs[0],bs.inputs['Normal']);haze(SEA,.6)
sv=[];ys=[30+i*20 for i in range(80)]
for q in ys:sv+=[(-3200,q,G+.8),(bay(q),q,G+.8)]
mesh('sea',sv,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],SEA)
mesh('sea2',[(-4000,1600,G+.8),(4000,1600,G+.8),(9000,5800,G+.8),(-9000,5800,G+.8)],[(0,1,2,3)],SEA)
lm=Boxes();q=70
while q<1100:lm.add(bay(q)+5,q,G+10,.7+q*.002,.7+q*.002,.7+q*.002);lm.add(bay(q)+19,q+4,G+10,.4+q*.0009,.4+q*.0009,.4+q*.0009);q+=8+q*.012
lm.obj('lamps',mat('lm',(0,0,0),1,0,(1,.62,.27),150 if night else 60))
# cable bridge far out over the water
BR=mat('br',(.3,.3,.31),.6);haze(BR,.8);by=1500
tube('deck',[(-1500,by,G+26),(-880,by,G+30),(-420,by+60,G+26)],[2.2]*3,BR)
bl=Boxes()
for k in range(60):bl.add(-1480+k*18,by+max(0,(k-34)*2),G+33,2,2,2)
bl.obj('bl',mat('bl',(0,0,0),1,0,(1,.75,.45),40 if night else 18))
for bx0 in(-1130,-840):
    tube('py',[(bx0-13,by,G),(bx0-15,by,G+32),(bx0,by,G+128)],[3.4,3.2,2.2],BR);tube('py',[(bx0+13,by,G),(bx0+15,by,G+32),(bx0,by,G+128)],[3.4,3.2,2.2],BR)
    for c in range(1,11):
        for d_ in(-1,1):tube('cb',[(bx0,by,G+124-c*3),(bx0+d_*c*13,by,G+30)],.5,BR)
for B,M in zip(bx,mats):B.obj('city',M)
beac.obj('beacons',mat('beac',(0,0,0),1,0,(1,.05,.02),60))
mesh('ground',[(-2500,20,G),(2500,20,G),(2500,2600,G),(-2500,2600,G)],[(0,1,2,3)],mat('gr',(.03,.028,.028),.35));haze(bpy.data.materials['gr'])
# street glow between buildings
st=Boxes();y=90
while y<1000:
    for k in range(int(16+y*.04)):st.add(R.uniform(bay(y)+25,y),y+R.uniform(-6,6),G+7,.7,.7,.5)
    y+=16+y*.03
st.obj('street',mat('st',(0,0,0),1,0,(1,.55,.2),90 if night else 34))
# ---------- hero: long hooded monsoon coat, seen mostly from behind ----------
hero=[];before=set(bpy.data.objects)
hx,hy=1.15,9.02
COAT=mat('coat',(.012,.105,.3),.42);b=COAT.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=.18;b.inputs['Coat Roughness'].default_value=.3;b.inputs['Sheen Weight'].default_value=.25
wv=N(COAT,'ShaderNodeTexNoise');wv.inputs['Scale'].default_value=9;wv.inputs['Detail'].default_value=6;bu=N(COAT,'ShaderNodeBump');bu.inputs['Distance'].default_value=.012;tcc=N(COAT,'ShaderNodeTexCoord');L(COAT,tcc.outputs['Object'],wv.inputs['Vector']);L(COAT,wv.outputs[0],bu.inputs['Height']);L(COAT,bu.outputs[0],b.inputs['Normal'])
TAPE=mat('tape',(.42,.5,.55),.4)
AMB=mat('amber',(0,0,0),.4,0,(1,.36,.05),14);BOOT=mat('boot',(.012,.012,.013),.3)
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
# ---------- light ----------
Wd=bpy.data.worlds.new('w');S.world=Wd;Wd.use_nodes=True;nt=Wd.node_tree;bg=nt.nodes['Background']
class X:node_tree=nt
tc=N(X,'ShaderNodeTexCoord');sp=N(X,'ShaderNodeSeparateXYZ');L(X,tc.outputs['Generated'],sp.inputs[0]);cr=N(X,'ShaderNodeValToRGB');L(X,sp.outputs[2],cr.inputs[0])
cols=[(0,(.10,.075,.075)),(.06,(.085,.07,.08)),(.22,(.03,.034,.052)),(1,(.008,.01,.018))] if night else [(0,(.95,.36,.13)),(.05,(.80,.30,.16)),(.15,(.33,.19,.2)),(.38,(.085,.095,.16)),(1,(.03,.045,.09))]
el=cr.color_ramp.elements
while len(el)>1:el.remove(el[-1])
el[0].position=cols[0][0];el[0].color=(*cols[0][1],1)
for p,c in cols[1:]:e=el.new(p);e.color=(*c,1)
mp=N(X,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,7.5);L(X,tc.outputs['Generated'],mp.inputs[0]);cn=N(X,'ShaderNodeTexNoise');cn.inputs['Scale'].default_value=1.9;cn.inputs['Detail'].default_value=11;cn.inputs['Roughness'].default_value=.58;cn.inputs['Distortion'].default_value=.35;L(X,mp.outputs[0],cn.inputs['Vector'])
rr=N(X,'ShaderNodeValToRGB');rr.color_ramp.elements[0].position=.44;rr.color_ramp.elements[1].position=.68;L(X,cn.outputs[0],rr.inputs[0])
mx=N(X,'ShaderNodeMix',data_type='RGBA');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;m2=N(X,'ShaderNodeMix',data_type='RGBA');m2.inputs[6].default_value=(1.25,1.2,1.15,1);m2.inputs[7].default_value=(.3,.3,.38,1) if not night else (.55,.5,.52,1);L(X,rr.outputs[0],m2.inputs[0]);L(X,cr.outputs[0],mx.inputs[6]);L(X,m2.outputs[2],mx.inputs[7]);L(X,mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1.0 if not night else .8
def area(loc,to,size,pw,c):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=pw;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();col.objects.link(o);o.visible_camera=False;return o
if not night:
    l=bpy.data.lights.new('sun','SUN');l.energy=1.7;l.color=(1,.5,.24);l.angle=.03;o=bpy.data.objects.new('sun',l);o.rotation_euler=(math.radians(-84),0,math.radians(24));col.objects.link(o)
    area((-5,1,5),(1,9,1.7),3,75,(.4,.55,1))
else:
    area((4.6,13.5,5.0),(1.1,9,1.7),1.2,430,(.62,.76,1));area((-7.6,3.9,2.7),(-3,3,0),.35,130,(1,.55,.22));area((-4,1,5),(1,9,1.7),3,34,(.4,.55,1))
    o=Boxes();o.add(-8.3,4.28,2.42,.3,.1,.12);o.obj('lamp',mat('lamp',(0,0,0),1,0,(1,.6,.28),45))
# ---------- camera ----------
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);S.camera=cam
if shot=='wide':cam.location=(-.3,1.2,2.55);to=Vector((.42,9,2.02));cd.lens=25
else:cam.location=(3.1,6.3,1.55);to=Vector((-.1,10.2,1.85));cd.lens=25
cam.rotation_euler=(to-cam.location).to_track_quat('-Z','Y').to_euler();cd.dof.use_dof=False
cd.clip_end=6000
# ---------- passes ----------
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.sample_clamp_indirect=4;cy.adaptive_threshold=.03;cy.use_adaptive_sampling=True
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='AUTO';S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
S.view_settings.exposure=.55 if not night else 1.0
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
