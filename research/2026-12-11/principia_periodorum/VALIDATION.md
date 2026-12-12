# Validation receipt — PERIODORUM

Executed local isolated Python 3.13.5 standard-library Fraction script:
~~~
python -W error /tmp/succ-periodorum/probe.py
clock 64 imag denominator bits 83 lcm bits 90 missing log 5.257495
clock 128 imag denominator bits 177 lcm bits 184 missing log 4.852030
clock 256 imag denominator bits 351 lcm bits 363 missing log 8.378391
clock 512 imag denominator bits 718 lcm bits 743 missing log 17.755192
clock 1024 imag denominator bits 1469 lcm bits 1479 missing log 6.931472
prime-mark zero events (both coordinates, not a failure): 451
PASS grouped exact checks {'poles': 115, 'gauges': 6, 'recurrences': 3328, 'prime_marks': 95264, 'intervals': 94, 'controls': 193} total 99000
Only displayed missing-log diagnostics use floats.
~~~

Coverage: direct rational checks of the partial fractions at 65 points; 25 deterministic polynomial residue cases; exact polynomial gauge and rational tail checks for M=1,2,4,8,16 and six truncations; both Gaussian rational coordinates through clock 1024, every odd prime top-power residue and exponent certificate at clocks divisible by four; independent Machin alternating-series brackets (192 terms) for 64 Gaussian source approximations at clocks divisible by eight through 512; exact saturated-LCM rational locked source through 64. These counts are grouped checks/cases, not independent witnesses. The 451 zero top digits are lawful cancellations at small prime powers, not suppressed failures. Finite tests do not certify asymptotics.

Local executed script Git blob 7aec1173df282f1c62bfc07488b8311c7650d005; remote fetch at 4592d35b0e65eee2162a3f9a5a6cf3603998a26b returned exactly that SHA. README subsequently corrected archive wording and bibliography only, commit cf13e910fef207bd970c2c6351c434ab3a7b68f4, blob cf726ea4d99eb58788814ca2187a0bed0ef500c6.

Separate symbolic calibration actually executed, SymPy 1.14.0. The first attempt used structural equality on an expanded vs factored polynomial remainder and raised AssertionError; inspection showed its expanded difference was identically zero. Corrected replay below returned PASS. This is an independent algebra implementation, not an independent proof referee.
~~~python
import sympy as s
u=s.symbols('u'); a,b,d,e=s.symbols('a b d e')
H=u*u-2; Q=(u-1)**2+1; D=1-u**8/16
f=4-2*u**3-u**4-u**5; K=s.cancel(f/D)
assert s.cancel(K-4*u/H+4*(u-1)/Q-4/Q)==0
Fh=s.rem((a+b*u)*Q*s.invert(Q,H),H*Q,u)
Fg=s.rem((d+e*(u-1))*H*s.invert(H,Q),H*Q,u)
P=s.expand(Fh+Fg)
assert s.expand(s.rem(P,H,u)-a-b*u)==0
assert s.expand(s.rem(P,Q,u)-d-e*(u-1))==0
R=4*a*u/H+8*b/H+4*(e-d)*(u-1)/Q+4*(d+e)/Q
assert s.cancel(K*P-R)==4*a+8*b-4*d-4*e
Fs=(u*u-2)*(1-u)/4
assert s.cancel(K*Fs-4/Q+4)==0
for M in range(1,13):
    FM=(2-u*u)*(1-u)**(2*M-1)/4
    assert s.cancel(K*FM-4*(1-u)**(2*M)/Q)==0
    assert s.cancel(D*4*(1-u)**(2*M)/Q).is_polynomial(u)
print('PASS independent SymPy: symbolic CRT/residue identity, polynomial quotient, 24 gauge identities (M=1..12).')
~~~
Actual output:
~~~
PASS independent SymPy: symbolic CRT/residue identity, polynomial quotient, 24 gauge identities (M=1..12).
sympy version 1.14.0
~~~

PE-01's Baker classification, PE-05's denominator estimate, PE-06's selected prime-rail cancellation and PE-07's weighted gate are paper derivations with the named classical/external theorem inputs; no claim of numerically verifying BGK, an explicit numeric exponent, full-source Weyl cancellation, or pi normality. No physical measurements.

Local checkout attempt git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main failed ("Could not resolve host: github.com"). Thus full checkout and required AGENTS.md repository-wide discovery, provenance, observer/ordinal probes, Lean and hosted CI remain UNVERIFIED. No manual workflow dispatch, main/core/archive edits or sibling merges. Parent #898 pinned a4c6472e76a592efad09f0d653f26944f34291b7. Draft review only; independent proof audit still owed.
