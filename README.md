# Ansatz Machine

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24431694.svg)](https://doi.org/10.5281/zenodo.24431694)

**v1.5.0 is the code, certificates and records of preprint version 3** (a computer-assisted theorem over most of the twist range). **Version 4 of the preprint (2026-12-04) corrects versions 2 and 3**; `paper/` on the main branch is version 4, and v1.5.0's copy is version 3's text apart from §7. The correction's scripts are in [`data/ext/domain/`](data/ext/domain/), not in v1.5.0. New: an order-4 certificate near Kerr that closes the two small-k stretches version 2 left open (spins 0.9 and 0.3; `data/nve/fable_c3/CERT_RESULT.md`). Separate from the theorem: interval certificates at spin 0.6 on all of [4, 30/7], from v1.4.0 and v1.4.1 ([`COVERAGE_3_5_REGION_B.md`](data/nve/route1_check/release/COVERAGE_3_5_REGION_B.md)); their raw per-cell outputs are a separate dataset ([10.5281/zenodo.24679068](https://doi.org/10.5281/zenodo.24679068)). Start at [`ARCHIVE_INDEX.md`](ARCHIVE_INDEX.md) and [`RELEASE_NOTES_v1.5.0.md`](RELEASE_NOTES_v1.5.0.md).

**Only Kerr axis-integrability results:** see [`ONLY_KERR.md`](ONLY_KERR.md). (Earlier statement, kept as written; where it differs from the paper, the paper governs.) Archived on Zenodo: all versions [10.5281/zenodo.24431694](https://doi.org/10.5281/zenodo.24431694) (resolves to the latest); v1.5.0 [10.5281/zenodo.24784223](https://doi.org/10.5281/zenodo.24784223) (the archive of preprint version 3); v1.4.1 [10.5281/zenodo.24705100](https://doi.org/10.5281/zenodo.24705100) (raw per-cell outputs: dataset version [10.5281/zenodo.24704963](https://doi.org/10.5281/zenodo.24704963)); v1.4.0 [10.5281/zenodo.24678955](https://doi.org/10.5281/zenodo.24678955) (raw per-cell outputs: dataset [10.5281/zenodo.24679069](https://doi.org/10.5281/zenodo.24679069)); v1.3.0 [10.5281/zenodo.24658556](https://doi.org/10.5281/zenodo.24658556) (the archive of preprint version 2); v1.2.0 [10.5281/zenodo.24593416](https://doi.org/10.5281/zenodo.24593416); v1.1.0 [10.5281/zenodo.24533026](https://doi.org/10.5281/zenodo.24533026); v1.0.0 [10.5281/zenodo.24431695](https://doi.org/10.5281/zenodo.24431695).

**Second preprint (2026-12-04), the black ring:** *Geodesics of the neutral black ring: no complete set of meromorphic integrals in involution near a complexified orbit* (AI-assisted, not externally reviewed): [doi:10.5281/zenodo.24798058](https://doi.org/10.5281/zenodo.24798058) (all versions: [10.5281/zenodo.24798057](https://doi.org/10.5281/zenodo.24798057)); sources in [`paper_ring/`](paper_ring/), code and records in [`data/ext/ring/`](data/ext/ring/) (not in v1.5.0).

**Preprint (paper):** concept DOI [10.5281/zenodo.24623410](https://doi.org/10.5281/zenodo.24623410). The concept DOI resolves to the latest version. **Version 4 (2026-12-04), a correction to versions 2 and 3: [doi:10.5281/zenodo.24794461](https://doi.org/10.5281/zenodo.24794461)**, sources in [`paper/`](paper/) ([what changed](paper/RELEASE_NOTES_v4.md)). Version 3: [doi:10.5281/zenodo.24784707](https://doi.org/10.5281/zenodo.24784707). Version 2, the computer-assisted proof with its appendices: [doi:10.5281/zenodo.24659299](https://doi.org/10.5281/zenodo.24659299). Version 1.1 (corrections only): [doi:10.5281/zenodo.24646332](https://doi.org/10.5281/zenodo.24646332), tag `preprint-v1.1`. Version 1: [doi:10.5281/zenodo.24623411](https://doi.org/10.5281/zenodo.24623411): *Twisted Kerr-mass vacuum fields: non-integrability of the axial geodesic flow* (draft 1, AI-assisted, not yet externally reviewed).

*A propose → verify → evolve loop hunting for new exact solutions of Einstein's
field equations. Genetic programming proposes metrics, SymPy proves them —
theorem or nothing — and curvature-invariant fingerprints unmask century-old
solutions in disguise.*

## Quickstart

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
./verify.sh          # runs every battery: verifier (incl. Kerr), fingerprints,
                     # blind rediscovery, discovery campaign, catalog growth,
                     # two-function hall. All must end green.
```

Requires Python ≥ 3.12 and exactly one dependency (SymPy). Everything runs on a
laptop CPU in minutes; no GPU, no API, no LLM.

**Docs:** [docs/CARTER_UNDER_DEFORMATION.md](docs/CARTER_UNDER_DEFORMATION.md) (the write-up: Carter's constant under deformations of Kerr — what survives, why, in what form) ·
[RESULTS.md](RESULTS.md) (lab notebook — measured results, failure→fix
tables) · [docs/JOURNAL.md](docs/JOURNAL.md) (dated activity log) ·
[docs/DECISIONS.md](docs/DECISIONS.md) (design rules and what bought them) ·
[docs/GLOSSARY.md](docs/GLOSSARY.md) (the vocabulary, CS-framed) ·
[docs/ROADMAP.md](docs/ROADMAP.md) (what's next, ranked).

---

## 1. The idea in one paragraph

Einstein's equation is a balance: geometry on one side, matter on the other. A
"solution" is a metric — the rulebook for how distances and clock rates vary from
place to place — that balances the equation everywhere, *exactly*. These are rare
treasures, found historically by humans guessing a simplifying ansatz. But the
checking part is pure algebra: a computer can verify a candidate metric
mechanically, and a verified solution is **true the moment the algebra says so** —
no experiment, no peer review needed for the math itself. So we build a loop:
something cheap proposes candidate metrics, SymPy reduces and verifies them, a
fingerprint check catches known solutions in disguise, and an evolutionary outer
loop keeps the near-misses and mutates them. The verifier is mathematics itself.

**CS framing:** it's fuzzing, but the target is the universe's field equations and
the sanitizer is symbolic algebra. Or: property-based testing where a "pass" is a
publishable theorem.

---

## 2. Why solutions are rare (the verified history)

- **The equations.** The metric in 3+1 dimensions is a symmetric 4×4 tensor, so the
  Einstein field equations are **10 coupled nonlinear PDEs** (n(n+1)/2 for n
  spacetime dimensions: 6 in 2+1, 10 in 3+1, 15 in 4+1). The contracted Bianchi
  identities make only 10 − 4 = 6 truly independent — the other 4 are coordinate
  (gauge) freedom. Expanded in a general metric, the 10 equations have *thousands
  of terms each* (MacCallum, [gr-qc/0601102](https://arxiv.org/abs/gr-qc/0601102)).
- **Schwarzschild, December 1915.** Karl Schwarzschild found the first non-trivial
  exact solution within weeks of Einstein publishing the theory, communicated in a
  letter to Einstein dated 22 Dec 1915, presented to the Prussian Academy 13 Jan
  1916 — derived while serving on the WWI Russian front
  ([history survey](https://arxiv.org/abs/2312.01865)). (Pedantic but honest:
  calling it "the first black-hole solution" is anachronistic — the horizon
  interpretation came decades later, the term "black hole" only ~1967.)
- **Kerr, 1963.** The spinning generalization took **47 more years**: R. P. Kerr,
  Phys. Rev. Lett. **11**, 237 (1 Sept 1963)
  ([APS](https://link.aps.org/doi/10.1103/PhysRevLett.11.237)). Found not by a
  metric-symmetry guess but by an *algebraic* ansatz (Petrov type D / algebraically
  special Weyl tensor).
- **How every solution was found.** "Only some special solutions can be found,
  principally those with some special symmetry or algebraic property" — MacCallum,
  co-author of the canonical catalog. Nearly every known solution came from an
  ansatz: spacetime symmetry, algebraic specialness, or a restricted metric form.
  (One honest counterexample: the Szekeres dust solutions (1975) have *no Killing
  vectors at all* — but they too came from a restricted coordinate-form ansatz.
  Solution-generating machinery like Belinski–Zakharov inverse scattering creates
  infinite families, but requires two commuting Killing vectors, so symmetry is
  still doing the work.)
- **The catalog.** Stephani, Kramer, MacCallum, Hoenselaers & Herlt, *Exact
  Solutions of Einstein's Field Equations*, 2nd ed., Cambridge 2003
  ([frontmatter](https://assets.cambridge.org/97805214/61368/frontmatter/9780521461368_frontmatter.pdf)).
  ~700 pages, thousands of papers surveyed; no canonical "number of solutions"
  exists. Crucially, its scope is **4D GR only** with four source types — no higher
  dimensions, no modified gravity. Those are off the map.
- **The mood of the field**, already in 1962 (Ehlers & Kundt): the main problem "is
  not to construct more but rather to understand more completely the known
  solutions." And MacCallum keeps a list of the *ten most commonly rediscovered
  solutions* — relativists keep "finding" Schwarzschild in funny coordinates. That
  failure mode is exactly what our novelty check (§5) exists for.

---

## 3. The loop

```
 PROPOSE ──► REDUCE ──► VERIFY ──► NOVELTY ──► (publish ✨)
    ▲          (SymPy)   (2-stage)  (invariant
    │                       │        fingerprint)
    └────── EVOLVE ◄────────┘
         keep near-misses,
         mutate, repeat
```

| Stage | What it does | Cost |
|---|---|---|
| **PROPOSE** | Emit a candidate metric ansatz (symbolic matrix). Genetic programming over expression trees, à la PySR — *no LLM/API required*. Optionally a small local model later. | ~free |
| **REDUCE** | Compute Christoffels → Riemann → Ricci → Einstein tensor for the candidate. | ms–s |
| **VERIFY** | Stage 1: numeric spot-check at random points (ms — kills almost everything). Stage 2: symbolic proof `simplify(G_ab + Λg_ab) ≡ 0` (s–min, only for survivors). | cheap → moderate |
| **NOVELTY** | Curvature-invariant fingerprint vs. the known-solution library; escalate suspicious matches. | s |
| **EVOLVE** | Fitness = smallness of the numeric residual. Near-misses breed; exact hits exit the loop. | ~free |

The economics insight (borrowed from
[FunSearch](https://www.nature.com/articles/s41586-023-06924-6) /
[AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)):
in propose-verify systems most of the win lives in the **evaluator and the
evolutionary bookkeeping**, not the proposer's IQ. AlphaEvolve confirmed the
cheap-model-for-volume + strong-model-for-quality split (Gemini 2.0 Flash for
breadth, Pro for depth); PySR ([Cranmer](https://arxiv.org/abs/2305.01582))
dispenses with language models entirely and still discovers equations. The real
cost of this project is our time, not tokens.

**Is this niche actually open?** Searched hard (June 2026; prior-art re-audited
2026-06-23): no published work has used an AI/GA/LLM loop to find a genuinely
**new exact metric**. The closest precedent — and proof the genre works — is a
March 2026 neuro-symbolic paper (Gemini Deep Think + tree search + numeric
feedback) that found novel exact analytic solutions for cosmic-string
gravitational radiation integrals
([arXiv:2603.04735](https://arxiv.org/abs/2603.04735)); the genre of GP recovering
*analytic* (not just numeric) solutions to differential equations is also
established (Oh et al. 2023). Exact GR-adjacent results from a propose-verify
pipeline — but a radiation integral, not a metric. The metric-hunting *method*
appears unclaimed — **but our actual solutions are rediscoveries, so this is a
capability demo, not a novelty pillar.** (And a 2026-06-23 re-audit overturned our
separate "rotating-EdGB gap" claim — closed-form rotating EdGB does exist; treat
all novelty claims here as provisional until re-searched.)

---

## 4. Verification: subtler than it looks ⚠️

The slogan "the verifier is mathematics itself" is true but needs three honest
footnotes — all now encoded in `scripts/01_verifier.py`:

1. **Zero-testing is literally undecidable.** Richardson's theorem (1968): deciding
   whether a symbolic expression involving exp/sin/π is identically zero is
   undecidable — proved by reduction from the **halting problem**
   ([Wikipedia](https://en.wikipedia.org/wiki/Richardson%27s_theorem)). So
   `simplify(...) != 0` never *proves* a candidate fails; it may just mean SymPy
   didn't find the cancellation. Verdicts must be **three-valued**:
   - ✅ `VERIFIED` — simplified to zero. A theorem.
   - ❌ `REJECTED` — nonzero at a numeric sample point. Definitive (up to tolerance).
   - ⚠️ `UNPROVEN` — numerically zero everywhere we look, symbolically stuck.
     A conjecture-within-the-conjecture-machine; worth human attention.
2. **Numeric-first is standard CAS practice.** Random-point evaluation
   (Schwartz–Zippel-flavored probabilistic zero-testing) is the canonical
   workaround for Richardson undecidability. Our spot-check uses exact rational
   substitutions + 30-digit evalf, and rejects in ~20 ms.
3. **Assumptions are load-bearing.** Without `positive=True` on M and r, SymPy
   correctly refuses `sqrt(x²) → x` (branch cuts), and expressions that are zero on
   the physical domain won't reduce. Also: targeted `together/cancel/trigsimp`
   beats blanket `simplify()` (a slow heuristic), and simplifying Christoffels
   *before* building Riemann prevents combinatorial expression-swell
   ([SymPy docs](https://docs.sympy.org/latest/tutorials/intro-tutorial/simplification.html)).

Tooling note: we hand-rolled the GR engine in ~100 lines of pure SymPy rather than
depend on a GR library. EinsteinPy's symbolic module is semi-dormant (last release
2021, targets Python 3.8 — we're on 3.14); OGRePy
([arXiv:2409.03803](https://arxiv.org/abs/2409.03803)) is the maintained modern
option if we ever want a cross-check. Zero black boxes between a candidate and its
verdict is worth 100 lines.

**The Kerr stress test — a measured engineering arc.** Verifying Kerr (the metric
that took humans 47 extra years) taught the engine three lessons, each bought by a
real failure:
1. Blanket `simplify()` on Kerr's full Einstein matrix ran **>12 CPU-minutes
   without terminating.** Fix: check the **Ricci form** of the field equations,
   `R_ab = [2Λ/(n−2)]g_ab` — equivalent for n>2 (take the trace), but skips the
   Ricci scalar and Einstein tensor entirely.
2. Even then, Boyer–Lindquist trig form drowned: 500 s → **UNPROVEN** (numerically
   vacuum to 10⁻¹³², symbolically stuck in sin 6θ swamps). The three-valued verdict
   doing exactly its job — Richardson's theorem in the wild.
3. The kill shot is a *coordinate choice*: substitute **u = cos θ** and every Kerr
   component becomes a **rational function** — where zero-testing is *decidable*
   (Richardson needs transcendental functions). Same spacetime: **VERIFIED in 9
   seconds.** Engine design rule, now permanent: prefer coordinates that make the
   metric rational. Undecidability is sometimes just a bad parameterization.

---

## 5. Novelty: the hard part 🔀

"Catches Schwarzschild in a funny costume" — the costume problem is real (see
MacCallum's most-rediscovered list) and harder than it sounds.

**CS framing:** two metrics related by a coordinate change are the same program
compiled with different register names. You can't diff the source; you need either
a *canonical form* or a *behavioral fingerprint*. Curvature invariants are the
fingerprint — hash functions that coordinate changes can't touch.

- **Invariants are necessary, not sufficient.** If any scalar invariant differs,
  the spacetimes are genuinely different — a clean inequivalence proof. But
  matching invariants do **not** prove equivalence. Worst case: **VSI spacetimes**
  (e.g. pp-waves), which are curved yet have *every* polynomial invariant equal to
  zero — by invariants alone, indistinguishable from flat space
  ([Coley–Hervik–Pelavas](https://arxiv.org/abs/0901.0791)). Our fingerprint filter
  is blind exactly there (Kundt-class metrics), and must say so rather than bluff.
- **Practical fingerprint set:** Ricci scalar R, Kretschmann K = R_abcd R^abcd,
  Ricci-squared, plus Carminati–McLenaghan invariants if needed
  ([CM set](https://en.wikipedia.org/wiki/Carminati%E2%80%93McLenaghan_invariants)).
  Since invariants are *functions* of position, compare functional relations
  (e.g. K as a function of areal radius), not raw expressions. Sanity anchor:
  Schwarzschild has R = 0 (useless alone!) and **K = 48M²/r⁶** — which our engine
  reproduces exactly.
- **The real equivalence test** is the **Cartan–Karlhede algorithm** (compare
  Riemann + covariant derivatives in canonically-fixed frames; decidable in ≤7
  derivative orders, usually ≤3) ([review](https://arxiv.org/abs/2007.04123)).
  It existed only in legacy SHEEP/CLASSI and Maple — **so we built it**:
  `scripts/ck.py` (§116–§118), 4D types D/I/N with the Ricci–Segre matter sector,
  three-valued verdicts. It recognizes Schwarzschild across four charts (including
  Zipoy–Voorhees δ=1 in prolate spheroidal coordinates), separates M=1 from M=2, and
  **decides VSI pp-waves where every polynomial invariant vanishes** — closing the
  fingerprint's declared blind spot. Types II/III and the order-1 null-rotation
  isotropy remain UNDECIDED, honestly.
- **Pipeline:** invariant fingerprint as the cheap filter → escalate fingerprint
  matches to human/CK scrutiny → fingerprint *mismatches with a verified zero
  Einstein tensor* are the treasure.

---

## 6. Where to aim (the honest risk profile)

A century of brilliant relativists strip-mined the symmetric ansatz families in
4D. Aiming the loop there means re-rediscovering catalog entries. The verified
unmined territory:

**(a) Higher dimensions** — the dimensional-ladder home game. In 4+1D the catalog
is real but thin: Myers–Perry rotating holes (1986), the Emparan–Reall **black
ring** (2002, [hep-th/0110260](https://arxiv.org/abs/hep-th/0110260)) which proved
black-hole *non-uniqueness* (same mass + spin, different topology!), Black Saturn
(2007, [hep-th/0701035](https://arxiv.org/abs/hep-th/0701035)). No uniqueness
theorem, classification of 5D stationary vacuum solutions still open, and
MacCallum: higher-D work is "for the most part still at the stage of using only
very simple metric forms." In d ≥ 6, rings/saturns are known only approximately.
✅ Our verifier is already dimension-agnostic and passed 4+1 Tangherlini.

**(b) Modified gravity** — genuinely thin. f(R) equations are fourth-order; the
Einstein-dilaton-Gauss-Bonnet black hole is known **only numerically** since 1996 —
no closed form exists even for the simplest static case. No Stephani-style catalog
exists for any modified theory. (Requires extending the verifier beyond G_ab + Λg_ab
— a later rung.)

**(c) Closed-form approximations to numerical solutions** — an established,
publishable genre: Konoplya & Zhidenko fit a continued-fraction closed form to the
numerical EdGB metric to <1% and published it in PRD
([arXiv:1706.07460](https://arxiv.org/abs/1706.07460)), explicitly usable "in the
same way as an exact solution." Different verifier (fit quality, not exact zero),
very PySR-shaped problem.

And one warm-up that ties to the ladder docs: **2+1 with Λ < 0**. Vacuum 2+1 GR has
no local degrees of freedom, yet the BTZ black hole (Bañados–Teitelboim–Zanelli
1992, [Carlip's review](https://arxiv.org/abs/gr-qc/9506079)) exists — a black hole
built by identification of AdS₃. Already in our verifier's ground-truth battery,
and the cleanest known microscopic derivation of S = A/4 lives there (the holography
thread again).

---

## 7. Ground rules (mirroring `echoes/`)

1. **Verifier before proposer.** Built and validated first — same spirit as
   "injections before search." ✅ done.
2. **Rediscovery before discovery.** Before aiming at unmined territory, the full
   loop must *re*-discover Schwarzschild from a generic static spherically
   symmetric ansatz it was never told the answer to. That's our injection test —
   if the loop can't find the thing we hid, it can't find anything.
3. **Three-valued honesty.** VERIFIED / REJECTED / UNPROVEN, never "probably fine."
4. **The fingerprint filter must declare its blind spot** (constant/vanishing
   invariants → escalate, don't conclude).
5. **Null results are results.** "The loop explored ansatz family X exhaustively
   and found nothing new" is a real finding about where solutions aren't.

---

## 8. Status & roadmap

| Step | What | Status |
|---|---|---|
| 01 | **Verifier** ([01_verifier.py](scripts/01_verifier.py), engine in [gr_engine.py](scripts/gr_engine.py)): dimension-agnostic, two-stage (numeric spot-check → symbolic proof), three-valued verdicts. Ground truth: BTZ (2+1), Schwarzschild + de Sitter (3+1), Tangherlini (4+1) ✅ VERIFIED; Kretschmann = 48M²/r⁶ reproduced; sabotaged metrics ❌ REJECTED in ~20 ms; **Kerr ✅ VERIFIED in 9 s** (rational u=cosθ form — see §4 for the arc). | ✅ |
| 02 | **Fingerprint library** ([02_fingerprints.py](scripts/02_fingerprints.py)): (K, \|∇K\|²) invariant-curve comparison with data-driven root-finding. Costume tests pass: Schwarzschild in **isotropic** and **Painlevé–Gullstrand** coordinates both unmasked with the correct mass recovered (M≈1, M≈2); Schwarzschild–de Sitter distinguished from Schwarzschild; flat space and CSI blind spots **declared**, never bluffed. | ✅ |
| 03 | **Rediscovery loop** ([03_rediscover.py](scripts/03_rediscover.py)): GP over exact-rational expression trees; full propose→reduce→verify→novelty→evolve. **Injection test PASSED**: Schwarzschild rediscovered blind in 3 generations (~6 s), BTZ in 1, Tangherlini in 2. | ✅ |
| 04 | **Campaign** ([04_campaign.py](scripts/04_campaign.py)): six rungs across the ladder, including two aimed deliberately outside the catalog to exercise the CANDIDATE_NEW pathway. Kept as the frozen *memoryless* regression — the time capsule of first discovery. Results in [RESULTS.md](RESULTS.md). | ✅ |
| 05 | **Catalog auto-growth** ([05_generalize.py](scripts/05_generalize.py)) — the machine's memory. A confirmed find gets its constants tested one by one against the full symbolic verifier: free ones are "hair" (mass), fixed ones are law (the Λ coefficient). The resulting family is proved as a theorem and persisted to `catalog_discoveries.json`; the machine never rediscovers it again. | ✅ |
| 06 | **Two-function hall** ([06_two_function.py](scripts/06_two_function.py)): ansatz −f(r)dt² + dr²/h(r) + r²dΩ² with independent genomes for f and h. Birkhoff's theorem says this hall holds nothing beyond the knowns — making it a pure honesty stress test, **passed with zero false novelty**: every hit classified as known/grown, every gauge check came out f/h = constant. | ✅ |
| 07 | **Stationary hall + closed-form REDUCE** ([08](scripts/08_stationary.py), [21–22](scripts/21_rot_fingerprint.py), [44](scripts/44_discover_rotating.py)): off-diagonal g_tφ hunt rediscovers Kerr + Kerr-Newman blind. The modified-gravity EdGB black hole (known only numerically since 1996) gets a compact closed-form fit — **0.2751%** static / **0.1730%** rotating, both on a *sealed* holdout, fewer constants than the published Konoplya–Zhidenko genre. | ✅ |
| 08 | **Matter, thermodynamics, no-hair** ([26–38](scripts/26_information_meter.py)): Reissner–Nordström discovered from a Maxwell source (not hand-derived), no-hair **proven** as a structural theorem for any n, Λ (not just observed on one metric), S = A/4 + the first law recovered, energy-conditions/cosmology/exotic-spacetime classifiers. | ✅ |
| 09 | **General analyzer + observational campaign** ([40–96](scripts/40_analyzer.py)): one tool eats *any* metric → a report card (horizon, thermodynamics, causal structure, energy conditions); a 21-lens cross-validation bridge to sibling projects; shadow/lensing/QNM/tidal observables; a horizon-independent black-hole-vs-mimicker discriminator (two-light-ring test). | ✅ |
| 10 | **Exact bumpy black holes + chaos as a LISA signature** ([97–110](scripts/97_zipoy_voorhees_integrability.py)): exact quadrupole-deformed vacua (Zipoy–Voorhees, Manko–Novikov) exhibit genuine chaos — Poincaré sections, Lyapunov exponents, box-dimension, and a native frequency-drift detector all agree; a resonance "devil's staircase" is a concrete, non-Kerr gravitational-wave signature. | ✅ |
| 11 | **Higher-dimensional theorems + thermodynamic gravity** ([111–115](scripts/111_kaluza_klein.py)): 5D/6D Kaluza–Klein reduction **proven** as a theorem (the dilaton is required — a planted "drop it" trap is caught, not missed), the twisted-fibre modulus identified as an axion; Jacobson's 1995 Clausius-to-Einstein derivation machine-verified. | ✅ |
| 12 | **Cartan–Karlhede + the emit-legibility theorem** ([116–123](scripts/ck.py)): the first Python/SymPy equivalence-problem solver, closing the fingerprint's declared VSI blind spot (§5 above); a linear-probe "does a conserved invariant exist in this basis" criterion proven exact, with its false-positive failure mode characterized and guarded. | ✅ |
| 13 | Open: CK types II/III + the null-rotation isotropy; the Kerr expression-swell wall (order-2 CK walls on Kerr — the simplifier, not the algorithm, per §4). Rotating EdGB as a full 2D PDE stays parked (prior art exists). | ⬜ next |

Environment: `.venv` (Python ≥3.12, SymPy 1.14). Run everything: `./verify.sh`

### Lessons the machine taught us (measured, not designed)

- **The loop is lazy: it found flat space first.** `f ≡ 1` solves the vacuum
  equations perfectly, so generation 0 "discovered" Minkowski. Fix: a triviality
  penalty in fitness (numerically-constant f, catches `r/r` tricks) plus a
  Kretschmann ≡ 0 rejection at promotion. Lesson: *a verifier defines what counts
  as a solution; only a novelty layer defines what counts as a discovery.*
- **The equations don't share our taste in mass.** The GP's first Schwarzschild was
  `f = 1 + 2/r` — **negative mass**, a naked singularity, exact vacuum all the
  same. The fingerprint must match the signed-parameter branch and say so.
- **2+1 confirmed its own ladder lesson unprompted.** Every Λ<0 vacuum the loop
  finds in 2+1 is locally AdS₃ — BTZ differs only globally (no local degrees of
  freedom in 3D gravity), so the fingerprint's honest verdict there is BLIND_SPOT,
  forever. The dimensional ladder's "⚠️ degenerate" tag, rediscovered by a machine.
- **Gene duplication is real (v2).** With two independent genomes (f, h),
  per-slot crossover stagnated on every seed: a building block discovered in the
  h-slot could never reach the f-slot, and Birkhoff-type solutions need the same
  structure (same mass constant) in both. One operator — copy/graft one slot onto
  the other, then let mutations diverge them — and the hall fell in generations.
  Biology's oldest trick, rediscovered as a necessity.
- **The machine recognized its own discovery (v2).** The two-function hunt in
  (4+1, Λ<0) found `f = h = r²/6 + 1 + 8/(9r²)` and classified it against the
  family *it had itself discovered and generalized* the day before
  (`catalog_discoveries.json`). The loop is closed: discover → generalize →
  remember → recognize.

---

## What's next

Full detail in [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/JOURNAL.md](docs/JOURNAL.md)
(dated, as-it-happened). Genuinely open right now: Cartan–Karlhede types II/III and
the order-1 null-rotation isotropy (§116–§123 cover D/I/N only); the Kerr
expression-swell wall that stops full-order-2 CK from completing on a rotating
metric (measured, not guessed — the wall is the simplifier, per §4, not the
algorithm); rotating EdGB as a full 2D PDE (parked — prior art exists). Two early
open threads were answered by the machine itself: the 2+1 rung's permanent blind
spot IS the "no local degrees of freedom in 3D" lesson, and catalog growth went
from open thread to shipped feature (05/07).

**A second mode of work since §111:** cross-validating with sibling projects — a
neural network that learns geometry from raw observations
([tabula-geometrica](https://github.com/sumit7194/tabula-geometrica)), real-LIGO
searches ([DeepStrain](https://github.com/sumit7194/deepstrain)), a quantum-
foundations lab ([vestigium](https://github.com/sumit7194/vestigium)), and the
entanglement-entropy corner function `a(θ)` in 3d CFTs
([cuspis](https://github.com/sumit7194/cuspis), joined 2026-09-05) — via a
shared falsification ledger ([trivium](https://github.com/sumit7194/trivium)).
This repo supplies the exact, proof-backed answers the others check their
inferred/measured/simulated ones against; §111–§123 (Kaluza–Klein, Jacobson,
Cartan–Karlhede, the emit-legibility theorem) all originated as asks from that
collaboration.

## AI assistance
This work was carried out with AI assistance: Claude (Anthropic) for code, analysis, literature checks and drafting,
and Gemini (Google) for hostile referee reads and cross-checks. AI outputs were treated as unverified until checked;
every result reported as established was verified independently, by exact symbolic computation, exact linear algebra
over two finite fields, independent reimplementations and 50-digit numerics with must-fail controls, interval-
arithmetic certificates where stated, and sources read at source; results not yet verified this way are labelled as
relayed, numerical or unverified. The author takes full responsibility for the content.
