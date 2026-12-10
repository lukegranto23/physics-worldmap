---
type: computational-benchmark
field: Discrete Geometry
epistemic_status: effective
level: advanced
tags: [spherical-codes, exact-construction, algebraic-numbers, number-fields, certified-computation]
created: 2026-12-10
updated: 2026-12-10
note_maturity: expanded
source_audit: exact-certificate-independently-reviewed-and-live-table-checked
---

# Benchmark 024 — Exact Algebraic Values for Six Open Entries of Cohn's Table

**Status: computer-assisted proofs, independently re-verified.** Six entries of Henry Cohn's table of spherical codes list **no exact value** (live table checked on 2026-12-10). For each of them we prove that **an N-point code in ℝ^d exists whose cosine of minimal angle is exactly μ**, where μ is an explicit real root of the irreducible integer polynomial given below.
- The table's floating-point code agrees with this exact code in every inner product to within 2.8×10⁻¹⁶.
- Rounding μ up to 12 decimals reproduces each table value.
- This matches the table's convention that "a code with this exact angle has been proved to exist".
- **No optimality is claimed.**
- These values have **not yet been communicated** to the maintainer.

Reproduce everything with lab 61 (`61_exact_spherical_codes/`). Inputs are pinned with SHA-256 in `results/spherical_codes/exact_new/live_inputs/SHA256SUMS`.

## Results

| d | N | μ (17 sig. digits) | deg μ | exact rank | min nonzero eigenvalue | core + rattlers | rigorous rattler slack | min gap between Gram classes | distance from μ to nearest other root of q | table credit |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 43 | 0.23120119009082223 | 24 | 9 | 1.6960 | 37 + 6 | 0.0046525 ± 4e-11 | 1.21e-4 | 1.36e-3 | Henry Cohn, 2023 |
| 13 | 49 | 0.14109543617471242 | 18 | 13 | 2.3389 | 49 + 0 | — | 8.85e-3 | 1.44e-2 | Henry Cohn, 2025 |
| 17 | 56 | 0.1029934554867782 | 20 | 17 | 1.7940 | 53 + 3 | 0.0050915 ± 5e-11 | 4.48e-3 | 1.40e-2 | Henry Cohn, 2026 |
| 24 | 68 | 0.072116568733077542 | 20 | 24 | 1.7881 | 68 + 0 | — | 1.95e-2 | 2.02e-4 | Henry Cohn, 2026 |
| 19 | 44 | 0.059131790993909754 | 18 | 19 | 1.5349 | 44 + 0 | — | 9.34e-3 | 5.92e-3 | Henry Cohn, 2023 |
| 19 | 55 | 0.082178889827635704 | 21 | 19 | 1.7081 | 55 + 0 | — | 3.89e-3 | 7.16e-3 | Henry Cohn, 2025 |

Each μ is pinned by an exact rational sign change of q on an interval of width 2×10⁻²⁹⁰⁰, and the arb complex-root enclosure separates it from every other root.

**(d, N) = (9, 43)**, degree 24, constant term -6561:

`86098912120648155967*x^24+(-89005966931389623560)*x^23+(-133490496824596235860)*x^22+14760085192944914088*x^21+91179843434186211102*x^20+39393854011918550120*x^19+(-34383340810391018180)*x^18+(-13327651252597956744)*x^17+7820432424514337905*x^16+1419452487738254128*x^15+(-938476339928965288)*x^14+(-52516488182704880)*x^13+62070560626957860*x^12+(-711027169335216)*x^11+(-2359592164054056)*x^10+107801301330800*x^9+52355480918033*x^8+(-2957004120744)*x^7+(-682924750596)*x^6+30350293704*x^5+5313584286*x^4+(-56541240)*x^3+(-20753172)*x^2+(-682344)*x+(-6561)`

**(d, N) = (13, 49)**, degree 18, constant term 387420489:

`28024574937199562500*x^18+165141164809566412500*x^17+306203080299870605625*x^16+174695807347575264000*x^15+(-65174965074699172200)*x^14+(-54641625568635694320)*x^13+14154327342010044972*x^12+(-3524088741712044480)*x^11+(-888695475507473904)*x^10+833754037239095256*x^9+(-47801284028478522)*x^8+(-30371401694413440)*x^7+2442977344788552*x^6+462548126387664*x^5+(-28363637521908)*x^4+(-3975450777792)*x^3+72146304396*x^2+16013380212*x+387420489`

**(d, N) = (17, 56)**, degree 20, constant term 531441:

`63226124789061826622224*x^20+62601429447928254038304*x^19+(-14194950839633559070440)*x^18+(-11338819753036141648312)*x^17+2687280693968492243121*x^16+502901103582051987072*x^15+(-202328627741079328488)*x^14+(-8211914172401352288)*x^13+8217203175297451452*x^12+(-40300613375120320)*x^11+(-196935939207784872)*x^10+3785754908803440*x^9+2902231421863078*x^8+(-67405087177344)*x^7+(-26242314638616)*x^6+585172265760*x^5+141527112300*x^4+(-2515015008)*x^3+(-419799024)*x^2+4251528*x+531441`

**(d, N) = (24, 68)**, degree 20, constant term -1:

`466876261517518080*x^20+142873474029479808*x^19+531793846898125904*x^18+74498967931135512*x^17+(-145929924382105393)*x^16+(-15256782071240776)*x^15+14710310701349496*x^14+(-25179283898952)*x^13+(-737405831235524)*x^12+87497715395560*x^11+9490803090136*x^10+(-2999811998568)*x^9+216738481098*x^8+11155893352*x^7+(-3456551672)*x^6+324852904*x^5+(-17785572)*x^4+621496*x^3+(-13736)*x^2+176*x+(-1)`

**(d, N) = (19, 44)**, degree 18, constant term -16:

`47119974592540859190000*x^18+(-3254809045752681417000)*x^17+(-2568906489513248727225)*x^16+162918654675134085900*x^15+56467217546576823870*x^14+(-4777328335405781700)*x^13+(-322855559607319951)*x^12+47653254713526760*x^11+(-3052002681507004)*x^10+126836217059792*x^9+12370330816713*x^8+(-1076566909508)*x^7+(-15193753602)*x^6+953884092*x^5+65380463*x^4+994064*x^3+(-77648)*x^2+(-2400)*x+(-16)`

**(d, N) = (19, 55)**, degree 21, constant term -1:

`658417077190656*x^21+(-1244286557356032)*x^20+(-628046306476032)*x^19+2619985079566336*x^18+(-1876033513062400)*x^17+689508070719488*x^16+(-567372552159232)*x^15+493966447558656*x^14+(-212893836627968)*x^13+44072930866944*x^12+(-2125770160384)*x^11+(-791284881856)*x^10+123916792832*x^9+1148622288*x^8+(-1327632656)*x^7+48243660*x^6+6116984*x^5+(-359740)*x^4+(-12892)*x^3+999*x^2+10*x+(-1)`

The constant terms of the first four are −3⁸, 3¹⁸, 3¹² and −1. This is a structural hint, unexplored here.

## What is proved, and how

For each entry, with the contact core of n points and its K distinct Gram values:
1. **Polynomial.** q is irreducible (flint factorisation) with content 1. μ is isolated as above.
2. **Exact Gram values.** All K Gram values are given as explicit elements of Q(μ) = Q[x]/(q) (`*_cert.json`). They agree with an independent 8,200-digit Gauss–Newton solve of the rank condition to about 10⁻⁸¹⁹³.
3. **Gram matrix: exact rank d, and PSD.** For a set B of d indices:
   - the block G₁₁ is **positive definite**, proved with arb ball arithmetic (all leading principal minors > 0);
   - G₁₁X = G₁₂ is solved over Q(μ), and both G₁₁X = G₁₂ and G₂₁X = G₂₂ are checked by **exact** multiplication, so the Schur complement is exactly 0.

   Hence G has rank exactly d and is PSD, so it is the Gram matrix of n unit vectors in ℝ^d.
4. **Ordering.** Every other Gram value is < μ, and all lie in (−1, 1). This is proved with arb balls.
5. **Rattlers** (for (9,43) and (17,56)). Each rattler is defined exactly by its inner products with the basis vectors (the table's floats taken as exact rationals). Its norm, and its inner products with all core points and other rattlers, are enclosed in arb balls. Every one is < μ, with the slack shown.
6. **The colour classes match the table code.** Re-clustering the live coordinates with a 10⁻⁹ threshold gives the same K. The within-class spread is ≤ 2.2×10⁻¹⁶, against between-class gaps ≥ 1.2×10⁻⁴. No two values were merged.

**Independent re-verification.** A separate hostile review on 2026-12-10 reimplemented steps 1 and 3–6 with a different method (`verify_rigorous.py`, now part of lab 61; the original pipeline used floating-point PSD). All six entries pass (four re-verified by the reviewer; (19,44) and (19,55) were verified afterwards with the same script). It found no error that invalidates a claim, and it corrected several statements in an earlier draft of this note.

**Isolation of the numerical solution** (supporting evidence, not part of the proof): the smallest singular values of the Schur-residual Jacobian are 2.57, 1.76, 1.94 and 1.02.

## What failed first, and how it was caught

- An eigenvalue-based residual stalled on non-smooth multiple zeros. It was replaced by the Schur complement.
- A degree-42 "minimal polynomial" for (11,37) sat exactly at chance height. Relations are now accepted only if far below chance height. At 1,600 digits no relation of degree ≤ 72 exists for (11,37).
- At 3,100 digits, two (9,43) Gram values were mis-identified, and the exact rank came out 24 (≠ 9); the exact check caught it. 8,200 digits fixed it.
- Earlier "hits" were already known: (14,43) and (22,66) were made exact by Cohn and Vahteristo in 2026, and lab 59's 21 entries by Cohn, Wang and Sloane.

## Other entries

- No relation of degree ≤ 60 was found for (22,61), (12,39), (17,38), (20,44), (19,41), (16,41), (10,62) and (13,39). (11,37) has none up to degree 72. These may be algebraic of high degree; this is not settled.

## Novelty check

- The live table lists no polynomial for these entries.
- Cohn's small-codes table only reaches N ≤ 32.
- Vahteristo's 2026 table (arXiv 2610.19988) lists 24 exact codes, all of degree ≤ 9, and none of these six.
- Not checked: the large DSpace data sets and Cohn's private notes. All six codes are Cohn's own (2023–26), so he may already hold these values unpublished.

[[Benchmark 023 — An Exact S5-Symmetric Spherical Code in 13 Dimensions]] · [[Benchmark 022 — Improved Spherical Codes for Cohn's Table]] · [[Computational Lab Index]] · [[Release Status and Next Work]]
