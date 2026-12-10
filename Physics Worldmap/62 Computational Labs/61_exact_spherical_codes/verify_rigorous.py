"""Rigorous verifier for lab-61 certificates (written by the independent hostile review, 2026-12-10).
Usage: python3 -I verify_rigorous.py d N
Method (different from certify_nf.py):
  * q irreducible (flint factor), root isolated by exact rational sign change + arb complex_roots separation.
  * Gram values parsed from *_cert.json, re-checked against the 8200-digit solve AND the live table coordinates.
  * B = d well-conditioned indices; G11 positive definite proved by arb (rigorous balls) leading principal minors.
  * X solved over K by Gauss-Jordan on the d x d block only; then G11 X = G12 and G21 X = G22 checked by exact
    multiplication in Q[x]/(q).  => rank_K G = d exactly, and G PSD (G11 PD, Schur complement exactly 0).
  * every off-diagonal value < mu and > -1 proved with arb balls.
"""
import sys; sys.set_int_max_str_digits(0)
import json, re, time, numpy as np, mpmath as mp
from flint import fmpz_poly, fmpq_poly, fmpq, fmpz, arb, arb_mat, ctx

d, N = int(sys.argv[1]), int(sys.argv[2])
from pathlib import Path
RES = str(Path(__file__).resolve().parent.parent / "results" / "spherical_codes" / "exact_new") + "/"
HP = RES + f"hp_{d}_{N}_full.json"   # 8,200-digit solve file from schur_solve.py
LIVE = RES + f"live_inputs/data_{d}_{N}.txt"
qc = json.load(open(RES + f"hp_{d}_{N}_minpoly.json"))["coeffs_low_to_high"]
cert = json.load(open(RES + f"hp_{d}_{N}_cert.json"))
h120 = json.load(open(HP))
hp = json.load(open(HP))
assert hp["col"] == h120["col"] and hp["core"] == h120["core"], "col/core differ between HP and 120-digit files"

# ---------- polynomial ----------
qz = fmpz_poly(qc); deg = qz.degree()
c, fac = qz.factor()
print(f"q: degree {deg}, content {qz.content()}, factor degrees {[f.degree() for f,_ in fac]}, mult {[m for _,m in fac]}, lead {qz.leading_coefficient()}")
assert len(fac) == 1 and fac[0][1] == 1 and fac[0][0].degree() == deg
q = fmpq_poly(qc)

# ---------- root isolation ----------
mp.mp.dps = 8250
mu_hp = mp.mpf(hp["g"][-1])
def qsign(r):  # exact sign of q at rational r
    v = q(r); return (v > 0) - (v < 0)
mu_str = mp.nstr(mu_hp, 3000, min_fixed=-10, max_fixed=10)
def to_fmpq(s):
    s = s.strip(); neg = s.startswith('-'); s = s.lstrip('-')
    a, b = (s.split('.') + [''])[:2]
    v = fmpq(int(a + b), 10**len(b)); return -v if neg else v
m0 = to_fmpq(mu_str); eps = fmpq(1, 10**2900)
lo, hi = m0 - eps, m0 + eps
assert qsign(lo) * qsign(hi) < 0, "no sign change"
roots = qz.complex_roots()
real_near = [r for r, _ in roots if abs(float(r.real.mid()) - float(mu_hp)) < 1e-3]
others = sorted(abs(complex(float(r.real.mid()), float(r.imag.mid())) - float(mu_hp)) for r, _ in roots)
nreal = sum(1 for r, _ in roots if r.imag.contains(0) and abs(float(r.imag.mid())) < 1e-30)
print(f"root: sign change on interval of width 2e-2900; distance to nearest other root {others[1]:.3e}; #real roots (approx) {nreal}")
ctx.prec = 9000
MU = (arb(lo) + arb(hi)) / 2 + arb(0, 1) * arb(eps)   # ball containing [lo,hi]
assert MU.contains(arb(lo)) and MU.contains(arb(hi))
# table value: rounded up to 12 decimals
mu_f = float(mu_hp); print(f"mu = {mp.nstr(mu_hp, 20)}; ceil to 12 dp = {np.ceil(mu_f*1e12)/1e12:.12f}")

# ---------- parse Gram values ----------
def parse(s):
    s = s.strip()
    if s == '0': return fmpq_poly([])
    terms = s.split(' + ')
    coeffs = {}
    for t in terms:
        t = t.strip()
        m = re.fullmatch(r'(?:\(?(-?\d+(?:/\d+)?)\)?\*)?(x(?:\^(\d+))?)?|\(?(-?\d+(?:/\d+)?)\)?', t)
        assert m, t
        if m.group(4) is not None:
            cs, k = m.group(4), 0
        else:
            cs = m.group(1) or '1'; k = int(m.group(3)) if m.group(3) else 1
        if '/' in cs: a, b = cs.split('/'); cv = fmpq(int(a), int(b))
        else: cv = fmpq(int(cs))
        coeffs[k] = coeffs.get(k, fmpq(0)) + cv
    L = max(coeffs) + 1
    return fmpq_poly([coeffs.get(k, fmpq(0)) for k in range(L)])
E = [parse(s) for s in cert["gram_values_Qmu"]]
for s, e in zip(cert["gram_values_Qmu"], E): assert str(e) == s, "parse roundtrip failed"
E = [e % q for e in E]
K = len(E); print(f"K = {K} Gram values; max coeff height (digits) = {max(max((len(str(c.p))+len(str(c.q))) for c in e.coeffs()) if e.degree()>=0 else 0 for e in E)}")
assert str(E[-1]) == 'x', "last value is not mu itself"

# ---------- exact values vs 8200-digit solve ----------
def ev_mp(e, x):
    return mp.fsum(mp.mpf(int(c.p)) / int(c.q) * x**k for k, c in enumerate(e.coeffs()))
dev = max(abs(ev_mp(e, mu_hp) - mp.mpf(gv)) for e, gv in zip(E, hp["g"]))
print(f"max |e_k(mu) - g_k(8200-digit solve)| = {mp.nstr(dev, 3)}")

# rigorous balls of the values
def ev_arb(e, x):
    r = arb(0)
    for c in reversed(e.coeffs()): r = r * x + arb(c)
    return r
V = [ev_arb(e, MU) for e in E]
print("value balls radii max:", max(v.rad() for v in V))
mu_ball = V[-1]
ok_order = all((v < mu_ball) for v in V[:-1]) and all((v > -1) for v in V) and (mu_ball < 1)
print("rigorous ordering: all other values < mu, all in (-1,1):", ok_order)
vf = np.array([float(v.mid()) for v in V])
srt = np.sort(vf); print("exact values (float):", np.array2string(vf, precision=6), " min gap between distinct values:", f"{np.min(np.diff(srt)):.3e}")

# ---------- compare to live table ----------
X = np.array([[float(t) for t in l.split(',')] for l in open(LIVE).read().strip().splitlines()])
assert X.shape == (N, d), X.shape
print(f"live norms: max |‖x‖-1| = {np.max(np.abs(np.linalg.norm(X,axis=1)-1)):.2e}")
Xn = X / np.linalg.norm(X, axis=1, keepdims=True); Gt = Xn @ Xn.T; np.fill_diagonal(Gt, -2)
mu_t = Gt.max(); print(f"table code max cosine = {mu_t:.16f}; minus exact mu = {mu_t - mu_f:.2e}")
core = np.array(hp["core"]); col = np.array(hp["col"]); n = len(core)
Gc = Gt[np.ix_(core, core)]
iu = np.triu_indices(n, 1)
diffs = np.abs(Gc[iu] - vf[col[iu]])
print(f"core n={n}; max |G_table - G_exact| over core pairs = {diffs.max():.2e}")
# own clustering of table values: sorted gaps
gv = np.sort(Gc[iu]); gaps = np.diff(gv); big = np.sort(gaps)[::-1]
print(f"own clustering: #gaps>1e-9 = {(gaps>1e-9).sum()+1} classes (authors K={K}); largest within-class gap {np.max(gaps[gaps<=1e-9]) if (gaps<=1e-9).any() else 0:.2e}; smallest between-class gap {np.min(gaps[gaps>1e-9]):.2e}")
# contacts: pairs near mu
allpairs = np.sort(Gt[np.triu_indices(N, 1)])[::-1]
ncont = (allpairs > mu_t - 1e-8).sum()
print(f"#contacts (table) = {ncont}; next value below contacts = {allpairs[ncont]:.10f} (gap {mu_t-allpairs[ncont]:.3e})")
rat = np.setdiff1d(np.arange(N), core)
if len(rat):
    slack = [mu_t - Gt[r].max() for r in rat]
    print(f"rattlers {rat.tolist()} slack (mu - max cos) = {np.round(slack, 5).tolist()}; min {min(slack):.5f}")

# ---------- exact rank via Schur certificate ----------
G = [[None]*n for _ in range(n)]
ONE = fmpq_poly([1])
for i in range(n):
    for j in range(n):
        G[i][j] = ONE if i == j else E[col[i][j]]
Gf = np.array([[1.0 if i == j else vf[col[i][j]] for j in range(n)] for i in range(n)])
w = np.linalg.eigvalsh(Gf); print(f"float eigenvalues: {np.sum(w>1e-8)} > 1e-8, min of those {w[w>1e-8].min():.4f}, max |others| {np.abs(w[w<=1e-8]).max():.1e}")
# choose B by greedy pivoted Cholesky on float Gram
B = []; R = list(range(n)); Wm = Gf.copy()
from scipy.linalg import qr
evals, evecs = np.linalg.eigh(Gf); Vf = evecs[:, -d:] * np.sqrt(evals[-d:])
_, _, piv = qr(Vf.T, pivoting=True); B = sorted(piv[:d].tolist()); R = [i for i in range(n) if i not in B]
print("B =", B)
# rigorous PD of G11 via arb leading principal minors
G11b = arb_mat([[arb(1) if i == j else V[col[B[i]][B[j]]] for j in range(d)] for i in range(d)])
mins = []
for k in range(1, d+1):
    sub = arb_mat([[G11b[i, j] for j in range(k)] for i in range(k)])
    mins.append(sub.det())
pd = all(m > 0 for m in mins)
print(f"G11 positive definite (arb, all {d} leading minors > 0): {pd}; smallest minor ~ {min(float(m.mid()) for m in mins):.3e}")
assert pd
def mulm(a, b): return (a * b) % q
def invm(a):
    g_, s, t = a.xgcd(q); assert g_.degree() == 0 and not g_.is_zero(); return (s / g_[0]) % q
t0 = time.time()
A = [[G[B[i]][B[j]] for j in range(d)] + [G[B[i]][r] for r in R] for i in range(d)]
m = n - d
for c in range(d):  # Gauss-Jordan; pivot exists since G11 nonsingular (proved above)
    p = next(r for r in range(c, d) if not A[r][c].is_zero())
    A[c], A[p] = A[p], A[c]
    ip = invm(A[c][c]); A[c] = [mulm(ip, x) for x in A[c]]
    for r in range(d):
        if r != c and not A[r][c].is_zero():
            f = A[r][c]; A[r] = [(A[r][j] - mulm(f, A[c][j])) % q for j in range(d + m)]
Xs = [[A[i][d + j] for j in range(m)] for i in range(d)]
print(f"solve over K: {time.time()-t0:.1f}s; max X coeff digits {max(len(str(cc.p))+len(str(cc.q)) for row in Xs for e in row for cc in e.coeffs()) if m else 0}")
t0 = time.time()
ZERO = fmpq_poly([])
def dot(row_idx, jcol):
    s = ZERO
    for k in range(d): s = s + G[row_idx][B[k]] * Xs[k][jcol]
    return s % q
ok1 = all(dot(B[i], j) == G[B[i]][R[j]] % q for i in range(d) for j in range(m))
ok2 = all(dot(R[i], j) == G[R[i]][R[j]] % q for i in range(m) for j in range(m))
print(f"exact checks G11 X = G12: {ok1};  G21 X = G22 (Schur complement = 0): {ok2}; {time.time()-t0:.1f}s")
print("=> rank_K(G) = d and G PSD:" , ok1 and ok2 and pd, "| rigorous ordering:", ok_order)

# ---------- rigorous rattler check (no coordinates of the exact core needed) ----------
# Exact core vectors v_i in R^d with Gram G(mu). v_B is a basis. A rattler y is DEFINED by <y, v_b> = t_b (b in B),
# t taken from the table coordinates (floats are exact rationals). Then ||y||^2 = t^T G11^{-1} t and for every core i,
# <y, v_i> = G_{iB} G11^{-1} t. Rattler-rattler: <y1,y2> = t1^T G11^{-1} t2. All evaluated in arb balls.
if len(rat):
    Gb = arb_mat([[arb(1) if i == j else V[col[i][j]] for j in range(n)] for i in range(n)])
    G11i = G11b.inv()
    Yc = Xn[core]
    T = []
    for r in rat:
        T.append(arb_mat([[arb(fmpq(*np.float64(Yc[B[k]] @ Xn[r]).as_integer_ratio()))] for k in range(d)]))
    W = [G11i * t for t in T]
    nrm = [((t.transpose() * w)[0, 0]).sqrt() for t, w in zip(T, W)]
    worst = None; allok = True
    for a, r in enumerate(rat):
        for i in range(n):
            ip = sum((Gb[i, B[k]] * W[a][k, 0] for k in range(d)), arb(0)) / nrm[a]
            s = mu_ball - ip; allok &= bool(s > 0)
            worst = s if worst is None or float(s.mid()) < float(worst.mid()) else worst
        for b2 in range(a + 1, len(rat)):
            ip = (T[b2].transpose() * W[a])[0, 0] / (nrm[a] * nrm[b2])
            s = mu_ball - ip; allok &= bool(s > 0)
            worst = s if float(s.mid()) < float(worst.mid()) else worst
    print(f"RIGOROUS rattlers: all inner products < mu: {allok}; min slack {worst.mid().str(8)} (radius {float(worst.rad()):.1e})")
