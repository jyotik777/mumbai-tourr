import numpy as np
def load(p):
    L=open(p).read().split('\n');names=[];par=[];off=[];ch=[];st=[];i=0;end=False
    while not L[i].startswith('MOTION'):
        t=L[i].split()
        if t:
            if t[0] in('ROOT','JOINT'):names.append(t[1]);par.append(st[-1] if st else -1);off.append(None);ch.append([]);cur=len(names)-1
            elif t[0]=='End':cur=-9
            elif t[0]=='{':st.append(cur)
            elif t[0]=='}':st.pop()
            elif t[0]=='OFFSET' and st[-1]>=0:off[st[-1]]=[float(x) for x in t[1:4]]
            elif t[0]=='CHANNELS':ch[st[-1]]=t[2:]
        i+=1
    D=np.array([[float(x) for x in l.split()] for l in L[i+3:] if l.strip()]);return names,par,np.array(off),ch,D
def rx(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(a),np.zeros_like(a);return np.stack([o,z,z,z,c,-s,z,s,c],-1).reshape(-1,3,3)
def ry(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(a),np.zeros_like(a);return np.stack([c,z,s,z,o,z,-s,z,c],-1).reshape(-1,3,3)
def rz(a):c,s=np.cos(a),np.sin(a);o,z=np.ones_like(a),np.zeros_like(a);return np.stack([c,-s,z,s,c,z,z,z,o],-1).reshape(-1,3,3)
def pose(m,step=4): # local rotation matrices [frame,joint,3,3], root pos
    n,p,o,ch,D=m;D=D[1::step];R=[];k=0;pos=None
    for j,c in enumerate(ch):
        M=np.tile(np.eye(3),(len(D),1,1))
        for x in c:
            v=D[:,k];k+=1
            if 'position' in x:
                if pos is None:pos=np.zeros((len(D),3))
                pos[:,'XYZ'.index(x[0])]=v
            else:M=M@{'X':rx,'Y':ry,'Z':rz}[x[0]](np.radians(v))
        R.append(M)
    return np.stack(R,1),pos
def fk(R,pos,p,o):
    G=[];P=[]
    for j in range(len(p)):
        if p[j]<0:G.append(R[:,j]);P.append(pos)
        else:G.append(G[p[j]]@R[:,j]);P.append(P[p[j]]+np.einsum('nij,j->ni',G[p[j]],o[j]))
    return np.stack(G,1),np.stack(P,1)
