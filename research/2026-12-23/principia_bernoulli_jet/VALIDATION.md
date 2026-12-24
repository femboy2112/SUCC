# Validation passport — native prime-resolved Bernoulli jets

Exact parent PR #1001, head 3009aa5b4d3ec539933c230b72b4f45b175a54b7.
Local runnable parent is a subset reconstructed from 241 exact
Git blobs, including needed source/provenance, scripts and research.
New tree is based on the full pinned remote parent tree, not the
local reconstruction. All inherited blobs rehashed unchanged.
Python 3.12.16. Standard-library code only.

Parent baseline: 512 tests passed in 123.178 s.
Final full discovery: 524 tests passed in 122.966 s (12 new).
Targeted: 12 passed in 0.850 s. Required provenance, observer
foundations and ordinal report outputs byte-identical to baseline.
The full deterministic rational receipt was replayed byte-identically.
No hosted CI claimed.

    python scripts/verify_provenance.py
    python scripts/observer_foundations_probe.py
    python scripts/ordinal_succ_report_probe.py
    python -m unittest discover -s tests -p 'test_*.py'
    python research/2026-12-23/principia_bernoulli_jet/probe.py > /tmp/jet-replay.json
    cmp /tmp/jet-replay.json research/2026-12-23/principia_bernoulli_jet/RESULTS.json

## Calibration, controls, mutation outcomes

- Analytic jet formula: six exact rational integral bracket
  comparisons from zero to third order, including n=243 and
  n=625. Independent polynomial geometric integration of
  1/D(t) using D between 1 and 4, 80-term expansion with
  certified positive remainder; no external special-function
  evaluator. Fixed-side asymptotic bracket and moving-size
  uniform H_n cap verified. Invalid zero side rejected by
  the positive-side numerical function, mathematical zero
  side handled separately as zero. Analytic integral signs
  and ordinary beta bound proved rather than fit.
- Exact Euler finite telescope on unrelated rational laws;
  both p=3 and p=5. Independent two-axis folded remainder
  control verifies why an axis fold ceiling is required.
- Genuine CRT coset labels: partition of actual t mod p^j
  bijective with label mod p^j across all tested depths,
  including depth-two charts and fresh holdout.
- Exact rational all-mode primitive conditional Green
  norms from the signed B2 kernel; adjacent conditional
  projections and matched band sums satisfy JB-03 by exact
  fractions. Endpoint certified integer floor and rational
  error raw receipt, outward intervals at scale 10^12.
  Old and new upper bounds use certified error charges.
- Constant residual null; R=pW lower-depth counterexample:
  whole residual variance is 0.16460905... but selected
  jet cost is exactly zero. Co-rotation R=W: selected jet
  positive (0.16643804...) but matched amplitude zero.
  Counterrotation R=-W: exact selected=matched=0.16643804...;
  moving A=1,2,3 keeps moving-depth obstruction. Thus
  reduction is strict and upper norm not necessary.
  These are synthetic controls, not counterfeit BBP sources.
- Primitive path second-return count (13) across p=3,5,
  independently counted ordered pairs, valid jet ranges only.
- Coarse measurable phase offset preserves selected
  innovation energy exactly on an unrelated rational grid.
  Actual source coarse-period audit below distinguishes it
  from non-returning deeper shell. Invalid chronological
  primitive depth rejected.

## Actual prime-depth native receipts

Two complete charts; empty old bank for finite feasibility,
not simulation of enormous cofinal banks. Literal BBP
source and inherited tail bound; no external digits.
The p=5 case changes both prime depth and chronological
offset, a declared shared-source holdout, not independent
data. Both use M=16. Ternary: fresh (3,4),(5,2),
L=135, D=9, start=14. Quinary: fresh (3,2),(5,4),
L=375, D=25, start=90. Lags d=1 and selected p.
Per lag full signed residual R is true lag minus the
actual isolated-atom vacuum; no independent draws.

Decimal display of center energies (OUTWARD exact bounds
and interval receipts in RESULTS):

| p,A,d | actual axis transverse target | selected jet | full residual variance | certified new upper | previous upper |
|---|---:|---:|---:|---:|---:|
|3,2,1|0.0032855901|0.0302067088|0.1603616856|0.0322648538|0.1624194484|
|3,1,3|0.0053660571|0.0101536445|0.1604418327|0.0286725015|0.1666666667|
|5,2,1|0.0014820487|0.0267343158|0.1656422976|0.0270010036|0.1659089716|
|5,1,5|0.0012997423|0.0049336796|0.1660039232|0.0116003608|0.1666666667|

The displayed upper bounds are rounded for prose; exact
rational new_upper and old_upper are in RESULTS. Every
matched interval lower endpoint is strictly positive.
For A=2,d=1 the depth-two selected/matched centers:
p=3: 0.0290512212 / 0.0027204268.
p=5: 0.0265159836 / 0.0014391946.
The a=1 band (b=1) receives exact p^-2 weighting:
p=3: 0.0011554877 / 0.0005651633.
p=5: 0.0002183322 / 0.0000428541.
Neither large selected jets nor small matched energies
prove a cofinal rate. The newer bound is legitimately
smaller than the coarse bound, not proof of asymptotic
transverse decay. Nonfolded p-power cap is charged in
both bounds, even though the other axis is folded for
these two selected native cases.

Actual coarse shell audit (independent modular forward
recurrence of UMBRA shell_force). Use fresh (3,5),(5,2),
M=16,L_bar=5,b0=335,k=16 and x_p fixed mod 9 inside
the other-axis fiber. Genuine ticks 335,1055,1775:
- (3,1), T=9 divides 16*5*9=720: lag values 1/3,1/3,1/3.
- (3,2), T=81 does NOT divide 720: 1/3,5/9,7/9.
- (5,1), T=25 does NOT divide 720: 0,2/5,2/5.

This is a check of the source period sieve in a native
thin fiber, not evidence that every non-returning shell
must vary in every particular fiber. Reproduce:

    from fractions import Fraction as Q
    # Import probe.py by importlib.util.spec_from_file_location as in tests,
    # name resulting module V.
    c=V.V.parameters([],[(3,5),(5,2)],2)
    M=c['M']; Lbar=c['atoms'][1]['L']
    for p,s in [(3,1),(3,2),(5,1)]:
        ys=[]
        for t in (0,9*Lbar,18*Lbar):
            n=c['b']+M*t; x=Q(); z={}
            for j in range(1,n+M+1):
                x=(16*x+V.U.shell_force(j,p,s))%1
                if j in (n,n+M): z[j]=x
            ys.append(str((z[n+M]-z[n])%1))
        print(p,s,ys)

The actual complete marked integer, binary, other-prime,
other-depth source and future analytic complement remain
specified by pinned UMBRA real lift and exact generator.
No inference of real source from projected circle data.
The exact higher-order analytic error and depth exclusion
are proved; authentic moving-jet suppression is OPEN.
No claim of quantum interference, physical mechanism,
normality proof, or quantitative asymptotic BBP mixing.
