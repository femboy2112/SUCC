# PRINCIPIA COMPLETITUDINIS BORWEINIANAE

## Origin-only terminal carrier coefficients, phaseful Borwein extraction, and finite first-hit completeness

2026-12-31 · additive child of #1232
(f587de299834925a6d0d2376f21a2e44d2abe249).
Use the parent native J*0/Gamma source encoding, Pressurae three-place
geodesic, Geodaeticae stopping budget, and global/local ternary rank
carry. Source blobs pinned; no sibling stack merged.

**Leah's question.** Can one construct an integer's finite nested
terminal Borwein form using only the integer and information in the
carrier, without directly iterating Collatz to obtain the word? Yes
for the declared bounded cohorts: a new standalone inverse
coefficient search builds such forms using only source arithmetic,
static exponent schedules, and a predeclared resource/horizon bound.
A proof that this succeeds at some finite bound for *every* positive
integer would indeed imply Collatz. We do not have that bound.

The strongest distinction is between (1) an unconditional finite
digit encoding of an integer, (2) an exact finite decision at a
given terminal horizon, and (3) a proof that a terminal horizon
exists for every source. (1) and (2) are established; (3) is open.
No claim of global Collatz convergence, physical wavefunctions,
Turing universality, or numerical evidence as universal proof.

## CB-01 — The terminal word is a carrier coefficient, not a queried orbit

Let x be a positive odd origin; the native accelerated map is
\(T(y)=(3y+1)/2^{v_2(3y+1)}\). For a proposed word of n≥1
positive letters a, let
\[
 0=e_0<e_1<\cdots<e_{n-1}<e_n=A,\qquad a_i=e_{i+1}-e_i .
\]
Gamma has \(P=2^A,H=3^n\) and integer carry
\[
 \boxed{C(E)=\sum_{i=0}^{n-1}3^{n-1-i}2^{e_i}.}
\]
The necessary terminal relation is
\[
 \boxed{C(E)=2^A-3^n x=:C^*_{x,n,A}.}
\]
It is also sufficient, *without constructing the forward orbit
to obtain the letters*. Indeed for any prefix i, the affine
composition law is \(C=H_{\rm tail}C_i+P_iC_{\rm tail}\),
where \(P_i=2^{e_i}\), \(H_i=3^i\). For i<n,
\(C_{\rm tail}\) is odd, \(P\equiv0\bmod2P_i\).
The terminal relation implies
\[
 H_{\rm tail}(H_i x+C_i)\equiv P_i\pmod{2P_i},
\]
so \(y_i=(H_i x+C_i)/P_i\) is a positive odd integer, since
\(H_{\rm tail}\) is odd and C_i≥0. At i=n y_n=1.
The affine prefix recurrences now give
\(2^{a_i}y_{i+1}=3y_i+1\) exactly, with odd target. Thus every
letter is the genuine valuation and the word is an actual
native realization of the given x. This is a finite certificate
whose proof need not be used to generate the word.

For n≥1, terminal last letter is even since \(3y+1=2^a\).
It equals 2 iff the last source is 1. Because the raw root is
absorbing, **first hit** is equivalent to the terminal last
letter being at least 4 (even); any earlier actual hit would
force the entire suffix to be (2,2,…). Hence
\[
 e_{n-1}<A-3,\qquad A\ge n+3
\]
is the exact extra first-hit condition for positive odd x≠1.
The empty word at x=1 is treated separately. Stripping finitely
many initial powers of two reduces any positive integer to
this odd carrier.

## CB-02 — Origin-independent arithmetic spectrum and global/local composition

Define the finite carrier polynomial
\[
 F_{n,b}(Z)=
 \sum_{0=e_0<e_1<\cdots<e_{n-1}<b} Z^{C(E)}
 \quad (b\ge n\ge1).
\]
Use F=0 for b<n, F_{1,b}=Z when b≥1. Its coefficients
are 0 or 1: when n>1, \(v_2(C-3^{n-1})=e_1\), since the
tail after factoring \(2^{e_1}\) has odd first term and
all other terms even. The quotient is the shorter carry.
Inductively the carry recovers every internal exponent.
The final letter still requires A; no omitted carry.

A second decomposition uses the **last** exponent, not
the first:
\[
 \boxed{F_{n,b}(Z)=
 \sum_{e=n-1}^{b-1} Z^{2^e} F_{n-1,e}(Z^3).}
\]
The corresponding exact coefficient recursion strips 2^e
and divides the remaining carry by 3, retaining the ordered
ceiling e. It enumerates carrier schedule branches, not
current orbit states or valuations of 3y+1. A query consists
only of (x,n,A), with target C* and ceiling b=A−3.
For every first-hit candidate with n≥1,
\[
 \boxed{[Z^{C^*}]F_{n,A-3}(Z)=1
       \quad\Longleftrightarrow\quad
       \text{first hit at }(n,A).}
\]
When C*<0 use coefficient zero. If C* is in the spectrum, the
parity of the last exponent relative to A is forced by C* mod 3,
as CB-01. No need to fit or select a forward word.

For a split after k letters and total prefix exponent B,
the exact unmasked full-word polynomial composition is
\[
 F_{n,A}(Z)=
 \sum_{B=k}^{A-(n-k)}
 F_{k,B}(Z^{3^{n-k}})
 F_{n-k,A-B}(Z^{2^B}),\quad 1\le k<n .
\]
Indeed prefix exponents are internal to B; the suffix
starts at B and adds its own ordered powers. Gamma carry
is precisely \(3^{n-k} C_u+2^B C_v\). The same identity
for first hit replaces the left side by F_{n,A−3} and
the tail factor by F_{n-k,A−B−3}, omitting empty
bands. Every composite coefficient is still 0 or 1,
by the uniqueness theorem, not by ignoring multiplicity.

On a **certified terminal word**, every suffix is also
terminal, and its source is obtained by the static quotient
\[
 \boxed{y_i=(P_{\rm tail}-C_{\rm tail})/H_{\rm tail}.}
\]
It is its own canonical source; \(q_{\rm tail}=0\),
\(s_{\rm tail}=1\). The parent GO global/local ternary carry
formula \(s_{uv}=s_v+2H_v e(u,v)\) therefore forces
\(e(u,v)=0\) at *every* split of a terminal certificate.
This is the exact terminal compatibility condition of the
compositional atom. In a general finite word the carry need
not vanish. Its vanishing for actual terminal certificates
does not assert the existence of such a certificate at a
fixed x. All suffix local Gamma data and ranks are retained.

## CB-03 — A tight static stopping-exponent band, using only the source

A genuine first-hit prefix \(x_0,\dots,x_{n-1}\) is
distinct and nonterminal. For i≥1 the positive odd state is
coprime to 6, never 1 before the hit, hence at least 5.
Let \(h_1,h_2,\ldots\) be the increasing list
5,7,11,13,… of positive units mod 6 above 1,
omitting x if present. This list uses no trajectory.
PI's native \(Q_i=P_i/H_i,W_i=Q_i x_i\) gives
\[
 W_n=x\prod_{i<n}\left(1+\frac1{3x_i}\right).
\]
Since a first-hit prefix is distinct, the sorted other
n−1 heights are each at least the corresponding h. Hence
\[
 W_n\le U_n(x):=\left(x+\frac13\right)
                 \prod_{j=1}^{n-1}\left(1+\frac1{3h_j}\right).
\]
This is a source-specific **finite first-hit** bound, not an
assumption that any such prefix actually hits. For example
it applies to all successful candidate horizons independent
of their discovery method. The infinite-window AC cap may
be intersected with it, but is not needed by the program.

In addition \(C(E)\ge3^n-2^n\) from e_i≥i. Thus the
only possible total exponents A at the proposed first-hit n
obey
\[
 \boxed{3^n x+3^n-2^n\le 2^A\le3^n U_n(x),\qquad A\ge n+3.}
\]
Every bound is exact rational or integer, including the
power-of-two interval extraction. No floating logarithms.
As h_j≥3j+1, the elementary inequality log(1+t)≤t gives
for n≥2
\[
 \log(U_n(x)/x)\le \frac1{3x}
 +\frac19\sum_{j=1}^{n-1}\frac1j
 \le \frac1{3x}+\frac{1+\log(n-1)}9 .
\]
So the number of candidate exponents per proposed horizon
is O(log n), even without the inherited uniform cap. This
shrinks the formerly huge bidegree aperture to a short
origin-derived search. It is not a bound on n.
For x=27, the pure reverse construction through its discovered
first hit considers just 16 candidates over clocks 1..41,
including the successful (41,70). This is a measured
example, not a universal complexity claim.

For the ordered exponents at fixed n,b the exact lower and
upper carry support bounds are
\[
 \min C=3^n-2^n,\qquad
 \max C=3^{n-1}+2^{b-n+1}(3^{n-1}-2^{n-1}).
\]
The minimum places all e_i=i. For the maximum keep e_0=0
and place remaining exponents at b−n+i; summing the
geometric expression gives the formula. These bounds prune
reverse coefficient search without querying an orbit.

## CB-04 — Borwein extraction from the entire carrier, with origin phase

Use \(S(t)=\sin(\pi t)/(\pi t)\), extended at zero.
Choose positive dyadic widths
\(\omega_j=2^{-j-1}\) for j=0,…,n−1 and
\(\omega_n=2^{-n}\); their sum is 1. Define
\[
 K_n(t)= S(t)\prod_{j=0}^{n}S(\omega_j t).
\]
All factors are Fourier transforms of normalized centered
uniform boxes. The convolution of the small boxes has
support [−1/2,1/2], is absolutely continuous, and the
unit box has density 1 there. By Fourier inversion,
\[
 \int_\mathbb R K_n(t)e^{2\pi i m t}\,dt=\mathbf1_{m=0}
 \quad(m\in\mathbb Z).
\]
At m=0 the entire smoothing support fits in the unit
window; for nonzero integral m the intersection is empty
apart from measure-zero endpoints. At least two positive
sinc factors make the integral absolutely convergent.
The exact rational box CDF of GO-06 independently checks
these coefficients for finite n, including boundary nulls.

Now couple the source phase to the **entire** static carrier
spectrum:
\[
 \boxed{\Phi_{n,A}(x)=\int_{\mathbb R}
  K_n(t)e^{-2\pi i C^*_{x,n,A}t}
  F_{n,A-3}(e^{2\pi i t})\,dt.}
\]
The sum inside is finite, so termwise integration is lawful.
The formula extracts exactly the coefficient of C*, hence
\(\Phi_{n,A}\in\{0,1\}\) is the actual first-hit selector
without prior knowledge of its word. It is a phaseful
recursive Borwein **carrier coefficient**, not merely the
normalized plateau of a single word. This distinction
solves the problem of producing the word information from
the carrier at a supplied finite horizon. A missing
coefficient gives zero, not a universal normalized one.

An exact way of specifying the generated finite nested form
when \(\Phi=1\) is to retain its unique ordered exponent
schedule, selected frequency C*, full coefficient grammar,
and phase. The program then constructs every GO prefix
box from the known Gamma carry and source rank, and its
terminal atom. At the successful final clock, x<P and the
canonical source is x, so the paid grid width equals
2^{-A}; its atom necessarily gives 1. This is a consequence
of the exact coefficient witness, not arbitrary source
information being promoted to terminal information.

The empty root word has the value 1 only at x=1. For
other x the bidegree sum over n≥1, A≥n+3 has at most one
nonzero coefficient, because every selected word is a
first hit and the deterministic map has at most one first
hit. This supplies a rigorous pointwise recursive integral
series, with no interchange of an infinite exponential
polynomial sum and integral required.

## CB-05 — Standalone air-gap construction and distinct epistemic routes

The executable module imports only the Python standard
library. Its primary method is a right-to-left coefficient
search. At node (k,b,c) use static support bounds, parity
and c mod 3 to enumerate possible last exponents e<b;
recurse on (k−1,e,(c−2^e)/3); base c=1,k=1. A
memoized node cap reports UNRESOLVED rather than absence.
The recursion never constructs a current Collatz state,
evaluates a forward step, or needs orbital information.
It validates found schedules by the explicit carry sum.

The source-only band CB-03 is generated incrementally from
the list of smallest allowed distinct heights, not a list
of actual heights. A predeclared finite clock cap N and
node cap supply the resource boundary. If every eligible
coefficient for n≤N is absent, the finite no-hit-by-N
statement is exact; a budget-exhausted branch gives
UNRESOLVED. A successful first-hit coefficient is sufficient
even if some earlier searches had unresolved nodes, because
the terminal last-letter condition independently certifies
that there was no earlier hit.

For cross-checking, an optional **low-end inverse-code**
method extracts \(v_2(c-3^{k-1})\) and divides by this
power of two. This is an exact static coefficient membership
test and does not call the native map. But at a true terminal
target with remaining total exponent greater than the next
letter, the expression differs by an odd scaling and the
higher power of two from the ordinary next forward
valuation; it is algebraically the same selection
information. The final letter is obtained from A. Thus
this route does not satisfy a stronger demand for
operationally independent valuation acquisition. It is
reported separately and never used to generate the pure
reverse search's word or reject its candidate horizons.

After a certificate is selected, the module reconstructs
all suffix states by CB-02 and checks the prefix Gamma
identity, exact source rank and canonical residual,
prefix/canonical budget transfers, chiral drive and source
purchase. It factors both signed rails and retains the
two-clock primitive maximum/Y/E from the *reconstructed*
integer endpoints, not forward queries. The nested phaseful
GO forms are then built from prefix data. The certificate
does not use this reconstruction to select the word.
Independent forward-orbit comparison and parent budget
verification are performed *after* the construction, in
the test/validation harness only. This is corroboration of
finite certificates, not the premise of the search.

The standalone file also runs in an isolated Python
interpreter with -I -S from a temporary directory containing
only the copied module, using only JSON source and bounds.
The AST import audit checks the restricted stdlib imports;
no SUCC package or trajectory table is present or required.
This is logical dependency isolation, not a claim that
the operating system network was physically air-gapped.
Resource caps are explicit; neither hidden orbit files nor
stop-time hints are used.

## CB-06 — Native stopping-budget and primitive closure of a selected form

For a selected word define the exact prefix \(B_i=W_i-Q_i\)
and retain its decomposition into unspent source and
canonical residual as in GO-02. The verifier derives
\(x_i=(P_{\rm tail}-C_{\rm tail})/H_{\rm tail}\) for each
suffix, positive and integral as proven in CB-01. Then
\[
 \sum_{i<n}2P_i d_i=x-1,\qquad
 \sum_{i<n}p_i(4-2^{a_i})=1-x.
\]
The first equality is finite source exhaustion; the second
is a consequence of \(B_n=0\), the selected terminal form.
They are different constraints. Every row contains both
signed centered drives and the native chiral label, primitive
rail factorizations, lookahead endpoint, pair maximum and
primitive-weighted residual. The actual terminal form gives
an exact zero for the latter at the root; root's subsequent
raw loop is not compressed into an invented extra step.
The prior native RZ records are unchanged. Optional parent
native comparison is validation only.

The static carrier reconstruction is therefore a global
source-to-terminal certificate which can be unfolded into
the full local geodesic, not merely a fitted arithmetic
answer or an unweighted integral. It yields the actual
terminal stopping budget once the word is selected.
The whole purpose of the new coefficient test is to
produce that word *before* any forward evaluation.

## CB-07 — Exact terminal completeness obstruction, and the J*0 identity

Define an origin-independent terminal catalogue at each
bidegree: enumerate the carrier coefficients of F_{n,A−3},
retain those with \(2^A-C>0\) divisible by \(3^n\), and
take \(x=(2^A-C)/3^n\). This positive x is odd since
C is odd, and CB-01 certifies it. All resulting atoms
are distinct across all first-hit bidegrees (unique
first-hit word). Include x=1 separately. Mark the J*0
source exponent by z and use weight x. The formal series
\[
 \mathscr J_{\rm terminal}(z)=z+
 \sum_{n\ge1,A\ge n+3}
 \sum_{\substack{C\in\operatorname{supp}F_{n,A-3}\\
                   0<2^A-C,\ 3^n\mid 2^A-C}}
 \frac{2^A-C}{3^n}\,z^{(2^A-C)/3^n}
\]
has coefficient either zero or precisely the source integer.
The sum is coefficientwise well-defined, regardless of the
unresolved global result. Equivalently it is absolutely
convergent for |z|<1 by comparison to the full odd rail.
The claimed universal terminal completeness is exactly
\[
 \boxed{\mathscr J_{\rm terminal}(z)
    \overset{?}{=}\frac{z(1+z^2)}{(1-z^2)^2}.}
\]
The right-hand side is the actual odd J*0 source rail
\(\sum_{k\ge0}(2k+1)z^{2k+1}\), derived by a geometric
series and its derivative. The difference is a nonnegative
coefficient series measuring uncovered integers. This is
another exact formulation of the target, **not a proved
identity**. The current carrier solver constructs
coefficients of the left-hand side at finite horizons;
there is no proof every right-hand coefficient is reached.

Equivalently, for every x a finite terminal Borwein form
generated from the carrier alone is precisely a witness
(n,A,E) of CB-01. If a total finite origin-only
construction of such witnesses could be proved, Collatz
follows. Conversely if Collatz holds, the unbounded
enumeration of clocks, finite exponent bands and complete
reverse coefficient search eventually produces witnesses for
every x. This equivalence does not establish termination
of the enumeration. Finite source bit depth does not bound
the stopping clock, and constructing a mere integer
aperture is not constructing a terminal form.

**Next lamp:** find an origin-dependent upper clock bound
or a source-sensitive carrier coverage principle that
forces a nonzero terminal coefficient. Preserve the
negative/sparse/moving-origin controls of GO and distinguish
unresolved coefficient search from absent coefficients.
The remaining problem is not selecting the correct word
at finite (n,A): that is now exact without the forward
operator. It is forcing one of the carrier's terminal
bidegrees to occur at finite n for every positive source.
A stronger analytic normalization must pay that debt.

## Finite receipts and controls

The same predeclared 45-clock, 100000-node reverse search
found terminal words for all 32 positive odd x≤63, with no
unresolved candidates needed to certify the found words.
Explicit larger 97 succeeds at (43,75) with the
250000-node cap. Source 27 returns (41,70) using 16
candidate bidegrees and 73698 reverse nodes with descending
branch ordering. The fast low-end method also certifies
871 at (65,113) within the declared 72-clock bound, but
the pure reverse method at 1000 nodes per candidate
returns UNRESOLVED. The latter is a resource outcome,
not a negative answer. Neither method was supplied n or A
of the actual orbit. Pure reverse 871 at an experimental
1-million-node cap on the correct bidegree also exhausted
the cap; it was not used as a generator for the independent
bounded cohort. Finite cohorts, not universal evidence.

The tests calibrate the sparse carrier polynomial by
direct combinations on small bidegrees; every coefficient
matches both recursion directions. The split law,
first-hit catalogue, and terminal-padding mutant 5→1→1
are explicit. The Borwein integer delta matches exact
rational uniform convolution CDF, not numerical quadrature.
Origin-only outputs are checked after construction against
an independent integer loop and parent GO budgets. The
receipt includes a true isolated subprocess result on 27.
See CLAIMS.md, VALIDATION.md and raw JSON receipts.
