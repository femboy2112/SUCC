# Validation, scope and next offensive

Parent #777 at 964433a65dcee621175f7da3bf1a24687606eb28; main a050f794e65363fd52d619068240e853390bd98a. #775 at 73d33fc6791a02431100fbd28e3c38bedbdc6e09 used read-only. Live check at recovery: #775/#776 four workflow successes each; #777 three successes and Observational SUCC validation in progress. Those statuses do not certify this branch.

The attached exact_replay.zip contains the locally executed probe.py and receipt.json. In a scratch directory:
    python -m zipfile -e exact_replay.zip /tmp/succ-cavitatis-replay
    cd /tmp/succ-cavitatis-replay
    python probe.py > replay.json
    diff receipt.json replay.json
The final local run exited zero. The script is standard-library-only Python. It builds the literal rational four-lane BBP recurrence and CRT terminal complement, without a digit oracle. All finite tests use integers/Fraction except the explicit complex floating shift diagnostics, whose assertion is a tolerance-based diagnostic not a proof certificate. A first successful run used the weaker full CRT input-grid bound for CB-AUTH; replaced it with the sharper binary-only coupling bound and reran successfully, leaving the actual output values identical.

- 5,036 exact covariance/Dirichlet-kernel checks (including irregular partitions), 1,076 exact pin orthogonality checks, and exact integrated reference trace table M=1..8.
- 19,950 exact Collatz transition/cylinder checks: stationary recursion and mod3 law, finite mixing couplings up to k=5, mixed binary/output cylinder enumeration to m=8,k=3. Classical Syracuse reference, not integer-orbit convergence.
- 36,288 actual BBP binary/output label checks on six shells B=64,127,256,513,1024,2048. Exact conditional Green energies, coarsening comparison and CB-AUTH sharper TV upper bound with exact rational stationary laws.
- 216 exact weighted boundary deposition checks on the actual ternary chirp with rational signed weights derived from actual complementary hexadecimal digits, including direct pair-kernel oracle on small cells. These are a rational witness for the complex-valued theorem, not a certificate of the complex selected pair itself.
- Eight exact cyclic cyclotomic tight-frame checks on arbitrary rational test vectors at Q=9,27,81,243; actual complex complement shift experiments on the six shells are explicitly floating diagnostics. 
- 152 exact algebraic dilation filter identities for a=4,9 on test powers, including both killed modes. No zero locations or RH claim. Classical analytic proofs in SPECTRAL.md, not tested by finite identities.

Executed file hashes:
| File | Git blob | SHA-256 |
|---|---|---|
| probe.py | 0cbfd4922dd629693882048b0d41876f128e17db | 40236981897de3f3e4c7d7ab07d38855e7acfc7a5588e3ecebb335e4a2daaf71 |
| receipt.json | ec0a2761807051a669c761aaf0136f6adeba665f | d1839b723251a20977c7aa52a70b8db05f47023b9b47f1a67bf3ead5e5886da5 |
| exact_replay.zip | 41841ccc5a99871d0b02bfa592ad2d2c2cd4bbab | 6598001726c022cbb42ca36742bb99678bdec2f31e6bd8315da7f3284d2d9664 |

No full repo checkout, root suite, provenance replay, Lean formalization or independent referee/agents performed in this round. The paper proofs are self-contained except for explicitly cited prior SUCC lemmas and classical inputs; finite checks do not certify asymptotics. No changes to original source or canonical frontier.

## Claim ledger

CA-01/02/03: exact finite Green boundary identities and classical Dirichlet spectral finite part, explicit normalization and noncommuting limits. CA-04/05: exact source-weighted cavity return and actual selected ternary conditional reference, paid spatial tail, retained complex flux OPEN.
CB-01: reference Collatz skew dynamics, stationary Syracuse law, unique joining over Haar2, elementary exact mixing bound; no claim of priority. CB-02/03: literal BBP output label and new selected contraction/conditioning bound, CLT aperture transition; signed complement OPEN. CB-04: quantitative classical density reasoning with exact real forcing and hostile finite ascent paths, no universal descent.
CC-01: exact tight selected chirp shift frame and uniform response bound; selected susceptibility OPEN. CC-02/03: two-scale source-prime RH reformulation, compensated critical pole and noise lower bound. Missing upper stability remains OPEN.
TARGET PS, selected short-history balance, boundary flux, actual signed overlap, Abel/product/purity, pi normality, Collatz conjecture and RH remain OPEN.

## Next discriminating attacks

1. Boundary flux (highest BBP priority): select M increasing within CA-REFERENCE and CB-03's budget. Work on the actual signed b_j=E[(F_h-E(F_h|Lambda)) ell_j(X_t)], not just its norm or the unweighted reference law. Exploit the retained exact binary word and primary residue changes at cell boundaries. Try bounds on the signed Fourier combination at fixed h; compare the same-forcing and same-denominator locks from #773 and the unit-chirp wrong complement. Do not use conditional ternary uniformity as proof of complement independence.
2. Susceptibility: use actual primary injection history to establish a new bound on the *relative* shift response CC-SUSCEPTIBILITY with the real winding retained. A modulus bound at high 3-adic depth would close the gate; local congruence equality alone is insufficient, as the tight-frame lock proves. Compare with #775/#777 exact cube removal and its extensive surviving conductor.
3. Collatz: target the exceptional selected integer histories, not improved uniform parity averages. Need a deterministic restriction that prevents the persistent odd excess plus affine forcing on a non-descending positive orbit. The exact output reference demonstrates that local contraction may forget initial conditions while the real selected orbit remains unresolved.
4. RH: use source-authenticated prime powers and completed analytic data to bound F_a in CC-RH beyond 1/2. Critical spectral lower response is now priced even after square correction; do not demand finite critical total norm. Respect the repository RH_HANDOFF conditions, including full source, conductor, Gamma/pole and fake-source controls if attempting any Weil positivity export.
