"""Exact certificate over Q(mu) = Q[x]/(q) for a spherical-code core, given high-precision Gram values."""
import sys as _s; _s.set_int_max_str_digits(0)
import sys, json, mpmath as mp
from flint import fmpz_mat, fmpq_poly, fmpq, fmpz_poly
D=json.load(open(sys.argv[1])); Q=json.load(open(sys.argv[2])); d=int(sys.argv[3])
mp.mp.dps=D["dps"]; g=[mp.mpf(v) for v in D["g"]]; mu=g[-1]
qc=Q["coeffs_low_to_high"]; deg=len(qc)-1; q=fmpq_poly(qc)
P=D["dps"]-60
pows=[mu**i for i in range(deg)]
def express(v):
    """find integers c0*v = sum c_i mu^i via LLL; return fmpq_poly"""
    scale=mp.mpf(10)**P; vec=[v]+pows; n=len(vec)
    rows=[]
    for i in range(n):
        r=[0]*n; r[i]=1; r.append(int(mp.nint(scale*vec[i]))); rows.append(r)
    M=fmpz_mat(rows).lll()
    for i in range(M.nrows()):
        c=[int(M[i,j]) for j in range(n)]
        if c[0]!=0 and abs(c[0]*v - mp.fsum(-c[k+1]*pows[k] for k in range(deg)))<mp.mpf(10)**(-(P//2)):
            h=max(abs(x) for x in c)
            if (n+1)*mp.log10(h+1) > 0.85*P: return None, h      # chance-level relation: reject
            return fmpq_poly([fmpq(-c[k+1],c[0]) for k in range(deg)]), h
    return None, None
exprs=[]; hs=[]
for k,v in enumerate(g):
    e,h=express(v)
    if e is None: print("FAILED to express value",k,mp.nstr(v,20),"(best height",h,")"); sys.exit(1)
    exprs.append(e % q); hs.append(h)
print("all", len(g), "Gram values expressed in Q(mu); max height", max(hs), "(chance height ~10^%d)"%(P//(deg+2)))
col=D["col"]; n=len(col)
# field arithmetic in Q[x]/(q)
def mul(a,b): return (a*b) % q
def inv(a):
    g_,s,t = a.xgcd(q)    # s*a + t*q = g_
    assert g_.degree()==0 and g_!=0
    return (s/ g_[0]) % q
ONE=fmpq_poly([1]); ZERO=fmpq_poly([])
G=[[ONE if i==j else exprs[col[i][j]] for j in range(n)] for i in range(n)]
# exact Gaussian elimination: rank over Q(mu)
M=[row[:] for row in G]; rank=0; rowsN=n
for c in range(n):
    piv=None
    for r in range(rank,rowsN):
        if M[r][c]!=ZERO: piv=r; break
    if piv is None: continue
    M[rank],M[piv]=M[piv],M[rank]
    ip=inv(M[rank][c])
    for r in range(rank+1,rowsN):
        if M[r][c]!=ZERO:
            f=mul(M[r][c],ip)
            M[r]=[ (M[r][j]-mul(f,M[rank][j])) % q for j in range(n)]
    rank+=1
print("EXACT RANK over Q(mu):", rank, "(d =", d, ")")
# numeric PSD and ordering, using the exact values evaluated at mu
mp.mp.dps=60
mu60=mp.mpf(D["g"][-1])
vals=[mp.fsum(mp.mpf(int(e[k].p))/int(e[k].q)*mu60**k for k in range(e.degree()+1)) if e.degree()>=0 else mp.mpf(0) for e in exprs]
Gm=mp.matrix(n,n)
for i in range(n):
    for j in range(n): Gm[i,j]= 1 if i==j else vals[col[i][j]]
L,_=mp.eigsy(Gm); nz=sorted(x for x in L if abs(x)>mp.mpf(10)**-30)
print("nonzero eigenvalues:",len(nz),"min",mp.nstr(nz[0],6),"| largest other value",mp.nstr(max(vals[:-1]),10),"< mu",mp.nstr(vals[-1],15), max(vals[:-1])<vals[-1])
ok = rank==d and len(nz)==d and nz[0]>mp.mpf(10)**-20 and max(vals[:-1])<vals[-1] and max(vals)<1
print("CERTIFIED" if ok else "NOT CERTIFIED")
json.dump({"exact_rank":rank,"d":d,"degree":deg,"min_nonzero_eig":mp.nstr(nz[0],10),"certified":ok,"gram_values_Qmu":[str(e) for e in exprs]},open(sys.argv[1].replace(".json","_cert.json"),"w"))
