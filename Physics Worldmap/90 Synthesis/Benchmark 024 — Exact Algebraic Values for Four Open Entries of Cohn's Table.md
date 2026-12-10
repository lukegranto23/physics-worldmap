---
type: computational-benchmark
field: Discrete Geometry
epistemic_status: effective
level: advanced
tags: [spherical-codes, exact-construction, algebraic-numbers, number-fields, certified-computation]
created: 2026-12-10
updated: 2026-12-10
note_maturity: expanded
source_audit: exact-rank-certificate-and-live-table-checked
---

# Benchmark 024 — Exact Algebraic Values for Four Open Entries of Cohn's Table

**Status:** for four entries of Henry Cohn's table of spherical codes that list **no exact value** (live table checked on 2026-12-10), the cosine of the minimal angle of the table's own code is certified to be an explicit algebraic number. Each core's existence at that exact angle is proved by an exact rank computation over the number field. Lab 61 (`61_exact_spherical_codes/`) reproduces everything; results are in `results/spherical_codes/exact_new/`. **Not yet communicated** to the maintainer. No optimality is claimed: these are exact descriptions of the *table's* codes, not proofs that the codes are best possible.

## Results

| d | N | μ = cos θ_min | deg μ | exact rank over Q(μ) | min nonzero eigenvalue | core + rattlers | rattler slack | table credit |
|---|---|---|---|---|---|---|---|---|
| 9 | 43 | 0.23120119009082 | 24 | 9 | 1.6959 | 37 + 6 | 0.0047 | Henry Cohn, 2023 |
| 13 | 49 | 0.14109543617471 | 18 | 13 | 2.3389 | 49 + 0 | — | Henry Cohn, 2025 |
| 17 | 56 | 0.10299345548677 | 20 | 17 | 1.7940 | 53 + 3 | 0.0051 | Henry Cohn, 2026 |
| 24 | 68 | 0.07211656873307 | 20 | 24 | 1.7880 | 68 + 0 | — | Henry Cohn, 2026 |

The minimal polynomials are irreducible over Q, with integer coefficients and leading coefficient positive. The relevant root is the one near the tabulated μ.

**(d, N) = (9, 43)**, degree 24:

`86098912120648155967*x^24+(-89005966931389623560)*x^23+(-133490496824596235860)*x^22+14760085192944914088*x^21+91179843434186211102*x^20+39393854011918550120*x^19+(-34383340810391018180)*x^18+(-13327651252597956744)*x^17+7820432424514337905*x^16+1419452487738254128*x^15+(-938476339928965288)*x^14+(-52516488182704880)*x^13+62070560626957860*x^12+(-711027169335216)*x^11+(-2359592164054056)*x^10+107801301330800*x^9+52355480918033*x^8+(-2957004120744)*x^7+(-682924750596)*x^6+30350293704*x^5+5313584286*x^4+(-56541240)*x^3+(-20753172)*x^2+(-682344)*x+(-6561)`

**(d, N) = (13, 49)**, degree 18:

`28024574937199562500*x^18+165141164809566412500*x^17+306203080299870605625*x^16+174695807347575264000*x^15+(-65174965074699172200)*x^14+(-54641625568635694320)*x^13+14154327342010044972*x^12+(-3524088741712044480)*x^11+(-888695475507473904)*x^10+833754037239095256*x^9+(-47801284028478522)*x^8+(-30371401694413440)*x^7+2442977344788552*x^6+462548126387664*x^5+(-28363637521908)*x^4+(-3975450777792)*x^3+72146304396*x^2+16013380212*x+387420489`

**(d, N) = (17, 56)**, degree 20:

`63226124789061826622224*x^20+62601429447928254038304*x^19+(-14194950839633559070440)*x^18+(-11338819753036141648312)*x^17+2687280693968492243121*x^16+502901103582051987072*x^15+(-202328627741079328488)*x^14+(-8211914172401352288)*x^13+8217203175297451452*x^12+(-40300613375120320)*x^11+(-196935939207784872)*x^10+3785754908803440*x^9+2902231421863078*x^8+(-67405087177344)*x^7+(-26242314638616)*x^6+585172265760*x^5+141527112300*x^4+(-2515015008)*x^3+(-419799024)*x^2+4251528*x+531441`

**(d, N) = (24, 68)**, degree 20:

`466876261517518080*x^20+142873474029479808*x^19+531793846898125904*x^18+74498967931135512*x^17+(-145929924382105393)*x^16+(-15256782071240776)*x^15+14710310701349496*x^14+(-25179283898952)*x^13+(-737405831235524)*x^12+87497715395560*x^11+9490803090136*x^10+(-2999811998568)*x^9+216738481098*x^8+11155893352*x^7+(-3456551672)*x^6+324852904*x^5+(-17785572)*x^4+621496*x^3+(-13736)*x^2+176*x+(-1)`

The constant terms are powers of 3 for three of the four codes (3⁸, 3¹⁸, 3¹²). This is a structural hint, unexplored here.

## Certificate (per entry)

1. **High precision.** The contact core's K distinct Gram values solve "rank G = d", via a smooth Schur-complement residual and Gauss–Newton at 8,200 digits (residual below 10⁻⁸¹⁸⁸). Each solution is isolated: the Jacobian has full column rank.
2. **Minimal polynomial.** It comes from LLL at 8,000 digits, with residual below 10⁻⁸¹⁸⁸. The relation's height is far below the chance height 10^{8000/(deg+1)}, and the same polynomial is already found at 1,000 digits.
3. **Exact Gram values.** Every Gram value is expressed in Q(μ) by LLL. The heights of these representations are well below chance height; at 3,100 digits two (9,43) values were mis-identified, and the exact check caught it.
4. **Exact rank.** Gaussian elimination in Q[x]/(q) gives rank exactly d. With PSD (d positive eigenvalues, margin ≥ 1.79 against an error of 10⁻⁵⁰), G is the Gram matrix of unit vectors in R^d. All other values are below μ.
5. **Rattlers.** They are not exact. They sit strictly inside their holes, with slack 0.0047 for (9,43) and 0.0051 for (17,56), about 10¹² times the floating-point error.

## What failed first, and how the failures were caught

- An eigenvalue-based residual stalled on non-smooth multiple zeros; it was replaced by the Schur complement.
- A degree-42 "minimal polynomial" for (11,37) had exactly chance height. The chance-height test now rejects such relations, and at 1,600 digits no relation of degree ≤ 72 exists for (11,37).
- The first (9,43) certificate gave rank 24 (≠ 9) because two Gram values were mis-identified. More digits plus the chance-height filter fixed this.
- Three earlier "hits", (14,43), (22,66) and the 21 entries from lab 59, were already exact in the table, from Cohn, Vahteristo, Wang and Sloane.

## Open entries checked with no low-degree value

No integer relation of degree ≤ 60 exists for (22,61), (12,39), (17,38), (20,44), (19,41), (16,41), (10,62) and (13,39), and none of degree ≤ 72 for (11,37). These may be algebraic of high degree; that is not settled here.

[[Benchmark 023 — An Exact S5-Symmetric Spherical Code in 13 Dimensions]] · [[Benchmark 022 — Improved Spherical Codes for Cohn's Table]] · [[Computational Lab Index]] · [[Release Status and Next Work]]
