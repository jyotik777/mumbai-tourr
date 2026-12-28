from build import *
C=lambda n,**k:Clip(n,**k)
drop=C('85_02',face=159);start=C('104_53');la=C('127_26');lb=C('127_25');N=drop.m[0];J={n:i for i,n in enumerate(N)};off=la.o;par=la.par
def dist(q1,q2):
    w=np.ones(31);w[[J[k] for k in('LeftUpLeg','RightUpLeg','LeftLeg','RightLeg')]]=4;return (w*(1-np.abs((q1*q2).sum(-1)))).sum()
def match(A,ra,B,rb):
    best=min((dist(A.q[i],B.q[j]),i,j) for i in ra for j in rb);print('match',best);return best[1:]
def samp(c,f):
    f=np.clip(f,0,c.n-1);i=int(f);t=f-i;j=min(i+1,c.n-1);return slerp(c.q[i],c.q[j],t),c.p[i]*(1-t)+c.p[j]*t
Q=[];X=[];mode=[];z=0.;x=0.;ROOF=[0,-1.3,-5.6]
def qx(a):return np.array([np.sin(a/2),0,0,np.cos(a/2)])
def qmul(a,b):
    ax,ay,az,aw=a;bx,by,bz,bw=b;return np.array([aw*bx+ax*bw+ay*bz-az*by,aw*by-ax*bz+ay*bw+az*bx,aw*bz+ax*by-ay*bx+az*bw,aw*bw-ax*bx-ay*by-az*bz])
def add(c,a,b,rate=1.,fade=6,boost=1.,tag=0,ys=0):
    global z
    last=Q[-1].copy() if Q else None;n=int(round((b-a)/rate));yl=X[-1][1] if X else None
    for k in range(n):
        f=a+k*rate;q,p=samp(c,f);_,pp=samp(c,f-rate);z+=(p[2]-pp[2])*boost if k else (.0 if not X else X[-1][2]-(X[-2][2] if len(X)>1 else 0));y=p[1]-c.g+ys
        if last is not None and k<fade:t=(k+1)/(fade+1);t=t*t*(3-2*t);q=slerp(last,q,t);y=yl*(1-t)+y*t
        Q.append(q);X.append([0,y,z]);mode.append(tag)
hold=159
for k in range(50): # crouched, breathing
    q,p=samp(drop,hold-0+1.2*np.sin(k*.09));Q.append(q);X.append([0,p[1]-drop.g,0]);mode.append(0)
z=0.;add(drop,hold,202,.85,10,0);mark={'stand':len(Q)}
add(start,4,26,.55,12,1);i,j=match(start,range(56,75),la,range(0,9))
mark['run']=len(Q);add(start,26,i,1.0,8,1.15)
S,E=[r for r in[(18,34)]][0]
add(la,j,S,1.12,6,1.35)
def fly(getq,T,v,dy,ys,vy_end_h):
    global z
    y0=X[-1][1];n=int(round(T*30));g=9.8;y1=vy_end_h+ys;vy=(y1-y0+.5*g*T*T)/T;last=Q[-1].copy()
    for k in range(1,n+1):
        t=k/30;q=getq(k/n);z_=v/30;z+=z_
        if k<=4:q=slerp(last,q,k/5)
        Q.append(q);X.append([0,y0+vy*t-.5*g*t*t,z]);mode.append(1)
mark['leap1']=len(Q);e1=z
hl=la.p[E,1]-la.g
fly(lambda u:samp(la,S+(E-S)*u)[0],.9,5.6,0,ROOF[1],hl);mark['land1']=len(Q);l1=z
i2,j2=match(la,range(48,61),lb,range(0,9))
add(la,E,i2,1.1,3,1.35,0,ROOF[1]);add(lb,j2,17,1.12,6,1.35,0,ROOF[1])
mark['leap2']=len(Q);e2=z
# tuck: knees to chest, arms wrapped, chin down, from the crouch
tuck=drop.q[hold].copy()
def bend(j,a):tuck[J[j]]=qmul(tuck[J[j]],qx(a))
bend('LeftUpLeg',-.55);bend('RightUpLeg',-.35);bend('Spine',.35);bend('Head',.3);tuck[0]=qx(.15)
stretch=samp(lb,24)[0];openp=samp(drop,138)[0]
sm=lambda a,b,u:(lambda t:t*t*(3-2*t))(np.clip((u-a)/(b-a),0,1))
def flip(u):
    q=slerp(slerp(samp(lb,17+10*min(u*2.2,1))[0],tuck,sm(.16,.36,u)),openp,sm(.66,.88,u))
    a=2*np.pi*sm(.14,.86,u);q=q.copy();q[0]=qmul(qx(a),q[0]);return q
fly(flip,1.5,6.3,0,ROOF[2],samp(drop,143)[1][1]-drop.g);mark['land2']=len(Q);l2=z
base=len(Q);add(drop,143,hold,1.0,3,.6,0,ROOF[2])
for k in range(75):q,p=samp(drop,hold+1.0*np.sin(k*.08));t=min(1,(k+1)/6);Q.append(slerp(Q[-1],q,t));X.append([0,X[-1][1]*(1-t)+(p[1]-drop.g+ROOF[2])*t,z]);mode.append(0)
Q=np.array(Q);X=np.array(X);mode=np.array(mode)
for i in range(1,len(Q)):Q[i]=np.where((Q[i]*Q[i-1]).sum(-1,keepdims=True)<0,-Q[i],Q[i])
# plant the feet
R=R_from(Q);G,P=fk(R,X,par,off);ids=[J[k] for k in('LeftToeBase','RightToeBase','LeftFoot','RightFoot')]
roof=np.where(np.arange(len(Q))<mark['leap1'],ROOF[0],np.where(np.arange(len(Q))<mark['leap2'],ROOF[1],ROOF[2]))
low=P[:,ids,1].min(1)-roof;fix=np.where(mode==0,np.where(low<.035,.035-low,-np.minimum(low-.035,.08)),0);k=np.hanning(9);k/=k.sum();fix=np.convolve(np.pad(fix,4,'edge'),k,'valid');X[:,1]+=fix
G,P=fk(R,X,par,off)
print('frames',len(Q),len(Q)/30,mark,'edges',[round(v,2) for v in(e1,l1,e2,l2)],'min foot ground',round((P[:,ids,1].min(1)-roof)[mode==0].min(),3))
np.savez('seq.npz',Q=Q,X=X,P=P,G=G,par=par,off=off)
json.dump({'names':N,'par':par,'off':np.round(off,4).tolist(),'n':len(Q),'q':np.round(Q,4).ravel().tolist(),'p':np.round(X,3).ravel().tolist(),'mark':mark,'edge':[e1,l1,e2,l2],'roof':ROOF},open('moves.json','w'),separators=(',',':'))
from PIL import Image,ImageDraw
W=Image.new('RGB',(1960,760),'white');d=ImageDraw.Draw(W);fr=np.linspace(0,len(Q)-1,42).astype(int)
for a,f in enumerate(fr):
    ox,oy=70+(a%14)*138,200+(a//14)*250;S_=95
    for j in range(31):
        if par[j]>=0:
            A,B=P[f,par[j]],P[f,j];c=(200,60,40) if N[j][0]=='L' and N[j]!='LowerBack' else (30,60,160);d.line([ox+(A[2]-X[f,2])*S_,oy-(A[1]-roof[f])*S_*.8,ox+(B[2]-X[f,2])*S_,oy-(B[1]-roof[f])*S_*.8],fill=c,width=5)
    d.line([ox-60,oy,ox+60,oy],fill=(160,160,160));d.text((ox-20,oy+4),f'{f/30:.1f}s',fill=0)
W.save('stick.png')
