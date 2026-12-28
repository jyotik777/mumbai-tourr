import numpy as np,json,glob,sys
from bvh import *
U=.0564
def q_from(R): # rotation matrices -> quaternion xyzw
    m=R;t=m[...,0,0]+m[...,1,1]+m[...,2,2];q=np.empty(m.shape[:-2]+(4,))
    w=np.sqrt(np.maximum(0,1+t))/2;x=np.sqrt(np.maximum(0,1+m[...,0,0]-m[...,1,1]-m[...,2,2]))/2;y=np.sqrt(np.maximum(0,1-m[...,0,0]+m[...,1,1]-m[...,2,2]))/2;z=np.sqrt(np.maximum(0,1-m[...,0,0]-m[...,1,1]+m[...,2,2]))/2
    q[...,0]=np.copysign(x,m[...,2,1]-m[...,1,2]);q[...,1]=np.copysign(y,m[...,0,2]-m[...,2,0]);q[...,2]=np.copysign(z,m[...,1,0]-m[...,0,1]);q[...,3]=w
    return q/np.linalg.norm(q,axis=-1,keepdims=True)
def R_from(q):
    x,y,z,w=np.moveaxis(q,-1,0);return np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1).reshape(q.shape[:-1]+(3,3))
def slerp(a,b,t):
    d=(a*b).sum(-1,keepdims=True);b=np.where(d<0,-b,b);r=a*(1-t)+b*t;return r/np.linalg.norm(r,axis=-1,keepdims=True)
class Clip: # facing +Z, rooted at origin, metres
    def __init__(s,n,face=None):
        f=glob.glob(f'cmu/data/*/{n}.bvh')[0];s.m=load(f);R,p=pose(s.m,4);p=p*U
        if face is None:d=p[-1]-p[0];yaw=np.arctan2(d[0],d[2])
        else:fw=R[face,0]@np.array([0,0,1.]);yaw=np.arctan2(fw[0],fw[2])
        c,z=np.cos(-yaw),np.sin(-yaw);Y=np.array([[c,0,z],[0,1,0],[-z,0,c]]);R[:,0]=Y@R[:,0];p=(p-p[0]*[1,0,1])@Y.T
        s.q=q_from(R);s.p=p;s.par=s.m[1];s.o=s.m[2]*U;G,P=fk(R,p,s.par,s.o);s.G=G;s.P=P
        feet=P[:,[s.m[0].index(k) for k in('LeftToeBase','RightToeBase','LeftFoot','RightFoot')],1].min(1);s.foot=feet;s.g=np.percentile(feet,8);s.air=feet>s.g+.09;s.n=len(p)
if __name__=='__main__':
    for n in['104_53','104_54','104_55','104_56','127_25','127_26','127_21','127_22','49_05','75_01','85_02','85_03','127_02','69_70','22_14']+[f.split('/')[-1][:-4] for f in glob.glob('cmu/data/127/127_3*.bvh')]:
        try:c=Clip(n)
        except Exception as e:print(n,e);continue
        a=c.air.astype(int);d=np.diff(np.r_[0,a,0]);S=np.where(d==1)[0];E=np.where(d==-1)[0];runs=[(int(x),int(y)) for x,y in zip(S,E) if y-x>=6]
        v=np.linalg.norm(np.diff(c.p[:,[0,2]],axis=0),axis=1)*30
        print(n,c.n,'air',runs,'v',np.round(v[::max(1,c.n//8)],1).tolist(),'lowhip',int(c.p[:,1].argmin()),round(c.p[:,1].min(),2),'maxhip',round(c.p[:,1].max(),2))
