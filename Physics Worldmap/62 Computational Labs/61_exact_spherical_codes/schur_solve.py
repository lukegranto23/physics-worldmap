"""High-precision solve of a spherical code's Gram-colour system via a smooth Schur-complement rank condition."""
import sys as _s; _s.set_int_max_str_digits(0)
import sys, json, urllib.request, numpy as np, mpmath as mp
from scipy.optimize import least_squares
from scipy.linalg import qr
def fetch(d,N):
    with urllib.request.urlopen(f"https://spherical-codes.org/coordinates/{d}/{N}",timeout=60) as r:
        return np.array([[float(v) for v in l.split(",")] for l in r.read().decode().strip().splitlines()])
def setup(X,d):
    X=X/np.linalg.norm(X,axis=1,keepdims=True); G=X@X.T; np.fill_diagonal(G,-2); mu=G.max()
    C=np.abs(G-mu)<1e-8; core=np.where(C.sum(1)>0)[0]; Y=X[core]; n=len(core); Gc=Y@Y.T
    vals=np.unique(np.round(Gc[np.triu_indices(n,1)],6)); K=len(vals); col=np.searchsorted(vals,np.round(Gc,6)); np.fill_diagonal(col,-1)
    iu=np.triu_indices(n,1); c=col[iu]
    def res(v):
        Z=v.reshape(n,d); GG=Z@Z.T; g=GG[iu]; m=np.array([g[c==k].mean() for k in range(K)]); return np.concatenate([g-m[c],np.diag(GG)-1])
    s=least_squares(res,Y.ravel(),xtol=1e-15,ftol=1e-15,gtol=1e-15,method="lm"); Z=s.x.reshape(n,d); Z/=np.linalg.norm(Z,axis=1,keepdims=True)
    GG=Z@Z.T; g=np.array([GG[iu][c==k].mean() for k in range(K)])
    _,_,piv=qr(Z.T,pivoting=True); B=sorted(piv[:d]); R=[i for i in range(n) if i not in B]
    return n,K,col,g,B,R,core
def solve(col,g0,B,R,K,dps,tol_exp):
    mp.mp.dps=dps; n=len(col)
    A=[mp.matrix((col==k).astype(int).tolist()) for k in range(K)]
    def sub(M,I,J): return mp.matrix([[M[i,j] for j in J] for i in I])
    As=[(sub(a,B,B),sub(a,B,R),sub(a,R,R)) for a in A]
    m=len(R); idx=[(i,j) for i in range(m) for j in range(i,m)]
    g=[mp.mpf(float(v)) for v in g0]
    for it in range(40):
        G=mp.eye(n)
        for k in range(K): G+=g[k]*A[k]
        G11=sub(G,B,B); G12=sub(G,B,R); G22=sub(G,R,R); W=mp.lu_solve(G11,G12) if False else mp.inverse(G11)*G12
        S=G22-G12.T*W; F=mp.matrix([S[i,j] for i,j in idx]); nr=mp.norm(F,mp.inf)
        J=mp.matrix(len(idx),K)
        for k,(a11,a12,a22) in enumerate(As):
            dS=a22-a12.T*W-W.T*a12+W.T*a11*W
            for r,(i,j) in enumerate(idx): J[r,k]=dS[i,j]
        print(it,"residual",mp.nstr(nr,3),flush=True)
        if nr<mp.mpf(10)**(-tol_exp): break
        dx=mp.lu_solve(J.T*J,-(J.T*F)); g=[g[i]+dx[i] for i in range(K)]
    return g, nr
if __name__=="__main__":
    d,N,dps=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    n,K,col,g0,B,R,core=setup(fetch(d,N),d)
    print("core",n,"K",K,flush=True)
    g,nr=solve(col,g0,B,R,K,dps,dps-15)
    json.dump({"d":d,"N":N,"dps":dps,"residual":mp.nstr(nr,3),"g":[mp.nstr(v,dps-5) for v in g],"col":col.tolist(),"core":core.tolist()},open(f"hp_{d}_{N}.json","w"))
    print("mu",mp.nstr(g[-1],60))
