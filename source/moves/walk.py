from build import *
def dist(q1,q2):return (1-np.abs((q1*q2).sum(-1))).sum()
r=Clip('07_01');b=min((dist(r.q[i],r.q[j]),i,j) for i in range(5,r.n-28) for j in range(i+26,min(i+42,r.n)));print(b,r.n);_,i,j=b;n=j-i
L=[];H=[]
for k in range(n):
    w=k/n;f=max(0,(w-.75)/.25);q=r.q[i+k];p=r.q[i+k-n] if i+k-n>=0 else r.q[i]
    L.append(slerp(q,p,f) if f>0 and i+k-n>=0 else q);H.append(r.p[i+k,1]-r.g)
D=json.load(open('/home/claude/mumbai-tourr/assets/run/moves.json'));D['walk']={'n':n,'q':np.round(np.array(L),4).ravel().tolist(),'h':np.round(H,3).tolist(),'v':round(float(np.linalg.norm(r.p[j]-r.p[i])/(n/30)),2)};json.dump(D,open('/home/claude/mumbai-tourr/assets/run/moves.json','w'),separators=(',',':'));print(n,D['walk']['v'])
