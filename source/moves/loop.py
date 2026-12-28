from seq import *
r=Clip('09_01');best=min((dist(r.q[i],r.q[j]),i,j) for i in range(2,r.n-18) for j in range(i+17,min(i+27,r.n)));print('cycle',best)
_,i,j=best;n=j-i;L=[];H=[]
for k in range(n):
    w=k/n;q=slerp(r.q[i+k],r.q[max(0,i+k-n)] if i+k-n>=0 else r.q[i+k],0);f=max(0,(w-.7)/.3);q=slerp(q,r.q[i+k-n],f) if i+k-n>=0 and f>0 else q
    L.append(q);H.append(r.p[i+k,1]-r.g)
D=json.load(open('moves.json'));D['loop']={'n':n,'q':np.round(np.array(L),4).ravel().tolist(),'h':np.round(H,3).tolist(),'v':round(float(np.linalg.norm(r.p[j]-r.p[i])/(n/30)),2)};json.dump(D,open('moves2.json','w'),separators=(',',':'));print(n,D['loop']['v'])
