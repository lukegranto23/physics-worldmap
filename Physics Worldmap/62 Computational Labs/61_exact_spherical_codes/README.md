# Lab 61 — exact algebraic values for open entries of Cohn's spherical-code table

Pipeline (all in this folder; needs numpy, scipy, mpmath, python-flint):

1. `schur_solve.py d N dps` downloads the table code. It finds the contact core and its K distinct Gram values, then solves
   "G(g) has rank d" to `dps` digits by Gauss–Newton on the **Schur complement** of a well-conditioned d×d block (a smooth
   residual with an analytic Jacobian; a residual built from the smallest eigenvalues is not smooth and stalls).
   Output: `hp_d_N.json`.
2. `minpoly.py hp.json P maxdeg` searches for an integer relation for μ by LLL (python-flint) at precision P. A relation is
   accepted only if its height h satisfies (deg+1)·log10(h) < 0.85·P, i.e. it is far below the chance height
   10^{P/(deg+1)}. Without this test, degree-42 "relations" at exactly chance height appear for any number.
3. `certify_nf.py hp.json minpoly.json d` expresses every Gram value in Q(μ) by LLL (also with the chance-height test),
   then **certifies exactly**:
   - the Gram matrix has rank exactly d over Q(μ) = Q[x]/(q), by Gaussian elimination in the number field (python-flint `fmpq_poly`);
   - its d nonzero eigenvalues are positive (60 digits, margin ≫ error);
   - every other value is < μ, and all values are < 1.

   Exact rank d plus PSD means G is the Gram matrix of |core| unit vectors in R^d, with cosine of minimal angle exactly μ.

Lessons recorded the hard way:
- At 3,100 digits, two Gram values were mis-identified (their true representations have height ~10^209). The exact rank came
  out 24 and the certificate rightly failed. The chance-height filter now rejects such guesses.
- Check the *live* table for an existing polynomial before calling anything new. Several hits, e.g. (14,43) and (22,66),
  had been made exact by Cohn and Vahteristo in 2026.
