"""Perturb the active geometric constraints, then restore and polish."""
from search import np, minimize, monotonic

def shake(g,points,seed,budget,target):
    n=g.n
    g.best_points=points
    rng=np.random.default_rng(seed)
    initial=g.smooth(points,target,120)
    anchors=[initial]
    best=g.measure(points)[1]
    t0=monotonic()
    for it in range(budget):
        base=anchors[int(rng.integers(len(anchors)))]
        p=base.x.reshape(n,2)
        lengths=np.linalg.norm(p[g.i]-p[g.j],axis=1)
        near=np.where(lengths<1.05)[0]
        long=np.where(g.f & (lengths>target-.055))[0]
        a=np.ones_like(lengths)
        b=np.full_like(lengths,target+.015)
        for k in rng.choice(near,size=min(len(near),int(rng.integers(1,7))),replace=False):
            a[k]=rng.uniform(1.22,2.3)
        for k in rng.choice(long,size=min(len(long),int(rng.integers(1,5))),replace=False):
            b[k]=rng.uniform(2.3,target-.30)
        def forced(x):
            q=x.reshape(n,2)
            vec=q[g.i]-q[g.j]
            r=np.sqrt(np.einsum('ij,ij->i',vec,vec)+1.e-20)
            loss=np.minimum(r-a,0.)+np.maximum(r-b,0.)*g.f
            dv=(2*loss/r)[:,None]*vec
            grad=np.column_stack(tuple(np.bincount(g.i,v,minlength=n)-np.bincount(g.j,v,minlength=n) for v in dv.T))
            return loss@loss,grad.ravel()
        rnd=base.x+rng.normal(size=2*n)*rng.uniform(.02,.23)
        stage=minimize(forced,rnd,jac=True,method='L-BFGS-B',options={'maxiter':23,'maxcor':5})
        cand=g.smooth(stage.x,target,70)
        if len(anchors)>=14 and cand.fun>anchors[-1].fun:continue
        if any(abs(cand.fun-q.fun)<2.e-6 for q in anchors):continue
        anchors.append(cand)
        anchors.sort(key=lambda q:q.fun)
        del anchors[14:]
        if cand.fun<initial.fun*1.35:
            q=g.polish(cand.x.reshape(n,2))
            s,r=g.measure(q)
            if r/s<best-1.e-7:
                print(it,cand.fun,r/s,monotonic()-t0,flush=True)
                best=g.save(q,'shake'+str(seed))
    print('done',best,monotonic()-t0)
    return g.best_points
