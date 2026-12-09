---
type: "concept"
field: "Mathematics for Physics"
epistemic_status: "mixed"
level: "advanced"
tags: ["physics", "field/mathematics", "number-theory", "quantum-chaos", "random-matrices", "status/mixed", "level/advanced"]
aliases: ["Riemann Hypothesis", "Hilbert–Pólya Conjecture", "Montgomery–Dyson Correspondence"]
created: 2026-12-09
updated: 2026-12-09
note_maturity: orientation-summary
source_audit: orientation-summary-needs-canonical-source
status_as_of: 2026-12-09
---

# Riemann Hypothesis and Quantum Chaos

> [!summary] Core idea
> The nontrivial zeros of the Riemann zeta function have local statistics that match the energy levels of chaotic quantum systems without time-reversal symmetry (random-matrix GUE statistics). For decades this suggested a physics route to the Riemann hypothesis: find a self-adjoint operator whose spectrum is the zeros (the Hilbert–Pólya idea). In November 2026 a proof was announced by a different, algebraic route. The physics correspondence still stands as evidence and as a dictionary, but it was not the mechanism of the announced proof.

> [!caution] Status and audit
> This is an orientation note. The 2026 entries are dated news-level summaries from secondary sources (listed below). They are not a reading of the proof. Treat the proof's status exactly as stated in the dated section and nothing stronger.

## Mathematical handle

$\zeta(s)=\sum_{n\ge1}n^{-s}$ continues analytically to $\mathbb C\setminus\{1\}$. The hypothesis states that every nontrivial zero has $\operatorname{Re}s=\tfrac12$.

Montgomery's pair-correlation conjecture (1973) says the normalised spacings $\tilde\gamma$ of zeros $\tfrac12+i\gamma$ have pair density
$$1-\Big(\frac{\sin\pi u}{\pi u}\Big)^2,$$
which is the GUE random-matrix form, as Dyson recognised.

The expression is an orientation point, not a substitute for checking assumptions, normalisations and the regime in which it holds.

## The physics correspondence (established as evidence, not as proof)

- **Spectral statistics.**
  - Pair correlation matches GUE: proved by Montgomery for a restricted class of test functions, assuming RH.
  - Odlyzko's large-scale numerics on zeros near the $10^{20}$th agree closely with GUE spacing statistics.
  - This is the same universality class as the energy levels of classically chaotic quantum systems with broken time-reversal symmetry (Bohigas–Giannoni–Schmit conjecture).
- **Trace formulas.** The explicit formula relating primes to zeros has the same structure as the Gutzwiller trace formula, which relates periodic orbits to energy levels. Primes play the role of primitive periodic orbits with "lengths" $\log p$.
- **Candidate Hamiltonians.** Berry–Keating ($H=xp$, suitably regularised) and Connes' adelic trace formula are proposals for a Hilbert–Pólya operator. None was completed into a proof.

## Dated status (as of 2026-12-09)

| Item | What is claimed | Evidence level |
|---|---|---|
| **Proof announced** | L. Alpöge (Anthropic), working with an internal Claude model, released a Lean formalisation on 2026-11-20, claiming RH and GRH for Dirichlet L-functions. | **Machine-verified.** On 2026-11-21 the Lean FRO and the Mathlib Initiative stated "full confidence" in correctness. A. Sutherland checked the headline theorems and, by 2026-11-26, the shortened versions (76k and 300k lines). |
| **Human understanding** | No complete human-readable account had been published in a journal as of 2026-12. Reported AI-assisted prose write-ups run to roughly 650–700 pages. | **Not yet human-verified.** The Clay Institute reportedly said it will wait at least two years for "rigorous human understanding". |
| **Method** | Reported by early readers to transport methods from the Weil conjectures (the function-field case) to the integers. | Secondary report only; not checked here. |
| **Further claims** | Reported 2026-12-07: extended RH, Vojta's conjecture, abc. | **Claims only.** |

## What this teaches the vault

1. **Verified versus understood.** A Lean-checked proof certifies the statement relative to Mathlib's foundations and the statement's formalisation. It does not yet give the human understanding the field calls a solution. Compare [[What Solved Means in Physics]].
2. **Analogy as evidence, not mechanism.** The Montgomery–Dyson correspondence was correct and productive. Yet the announced proof reportedly came from arithmetic geometry, not from a physical Hamiltonian. A strong analogy predicted the *answer* without supplying the *route*. Record that in [[Connection Ledger]]-style assessments.
3. **What remains physics-relevant.** Whether a natural self-adjoint "Riemann operator" exists is now a separate question about structure, not a route to RH. The spectral-statistics dictionary remains a tool in quantum chaos.

## Place in the world map

- Domain: [[Mathematics for Physics Map]]
- Related: [[Quantum Mechanics Map]] · [[Statistical Physics Map]] · [[Open Problems Dashboard]] · [[Physics Frontiers 2026 Evidence Audit]]

## Sources (secondary, dated)

- Science News, "Math's holy grail, the Riemann hypothesis, appears solved with AI's help" (2026-11-23).
- Washington Post, "Using Anthropic AI, mathematician claims to have solved Riemann hypothesis" (2026-11-20).
- Wikipedia, "Alpöge's proof of the Riemann hypothesis" (read 2026-12-09).
- Classical background, still needing canonical citations in the vault: Montgomery (1973); Odlyzko's numerical studies; Bohigas–Giannoni–Schmit (1984); Berry–Keating (1999); Connes (1999).
