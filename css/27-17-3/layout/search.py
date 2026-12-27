"""Search only planar layouts. Constraints are min site spacing and max support diameter."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import json
from time import monotonic
import numpy as np
from scipy.optimize import minimize
HERE=Path(__file__).resolve().parent

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def labels_to_checks(x,z):
    return {side:[[i for i,col in enumerate(cols) if col>>j&1]
                 for j in range(max(cols).bit_length())] for side,cols in [('X',x),('Z',z)]}

class Geometry:
    def __init__(self,n,checks):
        self.n=n
        self.checks=checks
        self.i,self.j=np.triu_indices(n,1)
        s=np.zeros((n,n),bool)
        for rows in checks.values():
            for row in rows:
                s[np.ix_(row,row)]=True
        self.shared=s
        self.f=s[self.i,self.j]

    def measure(self,p):
        d=np.linalg.norm(p[self.i]-p[self.j],axis=1)
        return d.min(),d[self.f].max()

    def penalty(self,x,target):
        p=x.reshape(self.n,2)
        dr=p[self.i]-p[self.j]
        r=np.sqrt(np.einsum('ij,ij->i',dr,dr)+1.e-22)
        loss=np.minimum(r-1.,0.)+np.maximum(r-target,0.)*self.f
        dv=(2*loss/r)[:,None]*dr
        g=np.column_stack(tuple(np.bincount(self.i,v,minlength=self.n)-np.bincount(self.j,v,minlength=self.n) for v in dv.T))
        return loss@loss, g.ravel()

    def smooth(self,p,target,steps=55):
        return minimize(self.penalty,p.ravel(),args=(target,),jac=True,method='L-BFGS-B',
            options={'ftol':1.e-12,'gtol':1.e-6,'maxiter':steps,'maxcor':7})

    def polish(self,p):
        a,b=self.i,self.j
        m=len(a)
        def gap(v):
            pts=v[:-1].reshape(self.n,2)
            vec=pts[a]-pts[b]
            ds=np.einsum('ij,ij->i',vec,vec)
            return np.r_[ds-1.,v[-1]-ds[self.f]]
        def jac(v):
            pts=v[:-1].reshape(self.n,2)
            dr=2*(pts[a]-pts[b])
            J=np.zeros((m,2*self.n+1))
            r=np.arange(m)
            for h in range(2):
                J[r,2*a+h]=dr[:,h]
                J[r,2*b+h]=-dr[:,h]
            F=-J[self.f]
            F[:,-1]=1
            return np.vstack((J,F))
        obj=np.eye(2*self.n+1)[-1]
        start=np.r_[p.ravel(),self.measure(p)[1]**2]
        out=minimize(lambda v:v[-1],start,jac=lambda v:obj,method='SLSQP',
                     constraints=[dict(type='ineq',fun=gap,jac=jac)],
                     options={'ftol':5e-12,'maxiter':160})
        return out.x[:-1].reshape(self.n,2)

    def save(self,p,name):
        pts=np.round(p*(1+3e-9)/self.measure(p)[0],9)
        s,r=self.measure(pts)
        print(name, 'min',s,'max',r,flush=True)
        self.best_points=pts
        return r

    def search(self,p,name,seed=26,steps=2000,target=3.95,stop=3.999999):
        rng=np.random.default_rng(seed)
        start=monotonic()
        res=self.smooth(p,target,150)
        best=10.
        history=[]
        for it in range(steps):
            if it%100==0 and history:
                if rng.random()<.83:
                    res=history[int(rng.integers(len(history)))]
                else:
                    res=self.smooth(p+rng.normal(size=(self.n,2))*.48,target)
            pt=res.x.reshape(self.n,2).copy()
            for _ in range(0 if it==0 else int(rng.geometric(.57))):
                if rng.random()<.82:
                    i=rng.integers(self.n)
                    if rng.random()<.75:
                        neighbors=((pt-pt[i])**2).sum(axis=1).argsort()[1:7]
                        j=rng.choice(neighbors)
                    else:
                        j=rng.integers(self.n)
                    pt[[i,j]]=pt[[j,i]]
                else:
                    pt+=rng.normal(size=(self.n,2))*rng.uniform(.1,.46)
            cand=self.smooth(pt,target)
            t=.0005+.020*(1-it%100/100)**2
            if cand.fun<res.fun or rng.random()<np.exp((res.fun-cand.fun)/t):
                res=cand
            if not any(abs(cand.fun-q.fun)<2.e-6 for q in history):
                history.append(cand)
                history.sort(key=lambda v:v.fun)
                del history[16:]
                if cand.fun<=history[min(3,len(history)-1)].fun:
                    z=self.polish(cand.x.reshape(self.n,2))
                    s,r=self.measure(z)
                    if r/s<best-3.e-8:
                        print('iteration',it,'energy',cand.fun,'elapsed',monotonic()-start,flush=True)
                        best=self.save(z,name)
                        if best<=stop:
                            break
        return self.best_points
