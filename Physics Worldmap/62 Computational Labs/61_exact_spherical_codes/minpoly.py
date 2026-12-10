import sys, json, time, mpmath as mp
import sys as _s; _s.set_int_max_str_digits(0)
from flint import fmpz_mat, fmpz_poly
D=json.load(open(sys.argv[1])); mp.mp.dps=D["dps"]; mu=mp.mpf(D["g"][-1])
P=int(sys.argv[2]) if len(sys.argv)>2 else D["dps"]-40
maxdeg=int(sys.argv[3]) if len(sys.argv)>3 else 60
def try_deg(deg):
    rows=[]
    scale=mp.mpf(10)**P
    for i in range(deg+1):
        r=[0]*(deg+1); r[i]=1; r.append(int(mp.nint(scale*mu**i))); rows.append(r)
    M=fmpz_mat(rows).lll()
    best=None
    for i in range(M.nrows()):
        c=[int(M[i,j]) for j in range(deg+1)]
        if any(c):
            val=abs(mp.fsum(c[k]*mu**k for k in range(deg+1)))
            h=max(abs(x) for x in c)
            if best is None or val<best[0]: best=(val,c,h)
    return best
for deg in range(2,maxdeg+1):
    t=time.time(); val,c,h=try_deg(deg)
    digits_needed=(deg+1)*mp.log10(h+1)
    sig = val < mp.mpf(10)**(-(P-10)) and digits_needed < 0.85*P   # genuine relations are much smaller than chance height 10^(P/(deg+1))
    if sig:
        p=fmpz_poly(c); fac=p.factor()
        print(f"deg {deg}: relation found, height {h}, |p(mu)|={mp.nstr(val,3)}, factor degrees {[f.degree() for f,_ in fac[1]]}",flush=True)
        for f,_ in fac[1]:
            fc=[int(x) for x in f.coeffs()]
            if abs(mp.fsum(fc[k]*mu**k for k in range(len(fc))))<mp.mpf(10)**(-(P-10)):
                json.dump({"degree":f.degree(),"coeffs_low_to_high":fc},open(sys.argv[1].replace(".json","_minpoly.json"),"w"))
                print("minimal polynomial degree",f.degree(),"height",max(abs(x) for x in fc)); print(f)
        break
    if deg%5==0: print(f"deg {deg}: no relation (best height {h}, {time.time()-t:.1f}s)",flush=True)
else:
    print("no relation up to degree",maxdeg)
