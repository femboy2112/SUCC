# PRINCIPIA RATIFICATIONIS RETROSPECTIVAE
## Marked analytic completion, retrospective jet rigidity and the chronological obstruction module

Research-only, 2026-12-27. Source: SUCC main at
`52ae61d28721afcf42dc6316aaab008d1ef2da91`.
This is an extension of native Ping-Pong, computational Gamma, bipolar
dissipation, Talisman and Ascensio, not a replacement carrier. See
[claims](CLAIMS.md), [provenance](PROVENANCE.md), [validation](VALIDATION.md)
and [implementation](retrospective.py).

**The question.** An embedded observer cannot finish an infinite future.
Can a later finite window retrospectively ratify or nullify a prior candidate,
without discarding the hidden quotient or its carry? Is the completion
window a shift and twist of the current analytical window? We prove exact
finite, marked versions of both statements and construct a genuine
annihilation criterion for an Abelian obstruction. The global cofinal
coverage step is not proved.

## 1. Authentic carrier and its chronological chart

Work with nonnegative odd indices m=(x-1)/2, so the odd accelerated
Collatz successor is T(m)=(oddpart(6m+4)-1)/2; 0 is fixed.
Write a=v_2(6m+4)>=1. Native Ping-Pong gives

    m=2^a q+u_a,     T(m)=3q+d_a,
    d_a=2 if a odd, 0 otherwise,
    6u_a+4=2^a(2d_a+1),   0<=u_a<2^a.

For a word w=(a_1,...,a_n), let V_i=sum_{j<=i}a_j, V_0=0,
P=2^V_n, H=3^n. The native Word carries U,W,C:
    
    m=Pq+U,  m_n=Hq+W,  q>=0,
    P(2m_n+1)=H(2m+1)+C,
    C(w a)=3C(w)+P(w),
    0<=U<P, 0<=W<H.

The exact word is legal for every nonnegative q in this cylinder, and
only there. Write c_i=T^i(U). Then the complete marked history has a
single shared quotient chart:

    m_i=b_i q+c_i,   b_i=3^i 2^(V_n-V_i).                 (1)

Proof: at i=0 this is the source cylinder. At each next turn the
q-dependent term is divisible by the required 2^a; thus the suffix,
valuation and carried offset agree with the run starting at U. The
remaining term is multiplied by 3/2^a. Induction yields (1).
The native journal verifies the carry at each turn. In particular the q
that is exhausted during a renewal episode is not the entire state:
q=0 need not mean m=0.

The endpoint with its word is sufficient to reconstruct the start:
q=(m_n-W)/H, followed by the source chart. The unmarked endpoint alone
is not sufficient (indices 1 and 6, i.e. odd integers 3 and 13, both
map to index 2 / odd integer 5). No claim of reverse determinism on
the bare Collatz graph follows.

## 2. Retrospective jet rigidity (exact theorem)

Use chronological finite differences, not a smooth extension of T:
    
    J_{i,k}=Delta^k m_i=sum_{j=0}^k (-1)^(k-j) binom(k,j)m_{i+j}
           = beta_{i,k} q+gamma_{i,k},   i+k<=n.
    beta_{i,k}=sum_{j=0}^k (-1)^(k-j) binom(k,j)
                          3^(i+j)2^(V_n-V_{i+j}).

**Two-place extremal valuation theorem.**
For every legal word, including the empty word, and every allowed i,k,

    v_2(beta_{i,k})=V_n-V_{i+k},
    v_3(beta_{i,k})=i.                                    (2)

Proof: at 2, the last summand has uniquely minimal valuation, because
all a_j>=1, its binomial coefficient is 1, and powers of 3 are units.
All other terms have strictly larger 2-valuation (the binomial
coefficient contributes only nonnegative valuation). At 3 the first
summand has uniquely minimal valuation; the endpoint binomial
coefficient is again a unit. Extract the minimal prime power and
reduce modulo the corresponding prime. Neither sum can vanish.
The same argument includes k=0. QED.

In particular the full-window jet beta_{0,n} is a unit at both 2 and 3.
Every order carries the *latest* exposed binary precision and the
*earliest* exposed ternary precision, on the same chronological basis.
For a constant word a, beta_{0,n}=(3-2^a)^n by the binomial theorem.
Thus the a=3 rail yields (-5)^n, completely blind to q at modulus 5
for n>0, but fully invertible at 2 and 3. This is a concrete
complementary-port alias control: a denominator/pole associated with 5
is not by itself a new global orbit, and arbitrary additional odd ports
are not automatically independent or informative.

The theorem is wordwise, not an assertion that a measured jet alone
identifies its unmarked word. Finite differences are coordinate
readouts on complete marked windows; an order-n jet consumes n+1
states or an equivalent carried measurement.

## 3. Talisman ports: ratification, nullification, ambiguity

Let B be an a priori finite source-index bound. Q=floor((B-U)/P).
A report r=beta q+gamma mod M gives one exact linear congruence.
Set g=gcd(beta,M). It has no solution if g does not divide r-gamma.
Otherwise the effective measurement is one residue of q modulo M/g,
computed by inversion (the modulus-one case is vacuous).
Several reports intersect by generalized CRT: two residues agree iff
they agree modulo the gcd of their effective moduli; the combined
modulus is their lcm, not their product.

Given the combined residue q0 in [0,L), the exact fibre count is

    N=max(0, 1+floor((Q-q0)/L)),

with N=0 if Q<0. N=0 nullifies the particular proposed marked history
against the supplied measurements; N=1 ratifies a unique candidate
within the declared bound; N>1 is unresolved. The first source is
Pq0+U and the spacing is PL. This is conditional on lawful report
provenance: a source-generated synthetic report is a control, not
evidence of an actually observed event.

For a full jet and M=2^e 3^d, (2) yields full effective aperture M.
There is uniform injectivity over 0<=q<=Q iff M>Q. Sufficiency:
two possible quotients differ by a multiple of M. Necessity: q=0 and
q=M alias if M<=Q. This is a sharp separation criterion.

Implementation uses the authentic paired Talisman row
`DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(depth))`, not a
fabricated prime field. A supplied jet operand enters the native
`masked_ternary(R,operand,odd_modulus)` of the admitted conductor;
the binary port measures the same operand mod 2^e. Its CRT joint
report is inverted with the chart above. The operand must already
be available, the conductor must admit the modulus; the code rejects
invalid ports. This is an exact aperture, not a probabilistic claim
about BBP, a new normality theorem, or an independently acquired report.
The pole/alias test mutates the operand by 81: the odd residue is
unchanged but the binary residue changes.

## 4. One marked shift and twist; finite completion is retrospective

On appending the next valuation a, native Word.extend returns the
binary birth digit k and ternary intermediate carry h, with

    q_old=2^a q_new+k,
    W_old+H_old*k=2^a h+u_a,
    U_new=U_old+P_old*k,
    W_new=3h+d_a.

Every old affine readout pulls back exactly:

    beta_new=2^a beta_old,
    gamma_new=gamma_old+beta_old*k.                       (3)

This includes every old jet and every old report. It is not permissible
to update the coefficient and neglect the offset, or to replace the
shared quotient by zero. Proof by substitution; successive rebases
compose exactly by mixed-radix digit composition. With compatible
data the candidate source sets are nested as the word is extended;
old reports remain valid in the new chart. A later window may
separate formerly aliased candidates, or give an empty fibre. A
uniquely ratified candidate cannot be replaced by a different candidate
under further compatible evidence. Lossy observations can leave
persistent ambiguity.

There is also a native analytic completion identity. Use actual odd
integers x_i=2m_i+1 and the common-frame state

    z_i=2^V_i x_i / 3^i,
    r_i=2^V_i / 3^(i+1),
    z_{i+1}-z_i=r_i.

Define two finite tapes on 0,...,n:

    f=(z_0,r_0,...,r_(n-1)),
    b=(-r_0,...,-r_(n-1),z_n).

The native computational-Gamma order-one forward summation of f
equals z, as does its order-one reverse summation of b. This is
a telescoping identity with the **actual future endpoint** and every
signed kick retained. The terminal anchor cannot be replaced with an
assumed global completion.

Let L_- be the causal lower shift, L_+ the reverse upper shift,
both nilpotent on this finite tape. Native Gamma is
G_s(rho,L)=sum_{j=0}^n (s)_j rho^j L^j/j!, i.e. (I-rho L)^(-s).
For any nonzero rational rho let D_rho=diag(rho^i).
Then D_rho L_- D_rho^-1=rho L_- and
D_rho L_+ D_rho^-1=rho^-1 L_+. The exact twist identity is

    D_rho z = G_1(rho,L_-) D_rho f
            = G_1(rho^-1,L_+) D_rho b.                    (4)

Every finite order s is invertible by -s, by the native Gamma
semigroup (formal binomial convolution, truncated by nilpotence).
Consequently the marked tapes can be transported with no loss at any
rational shape; the finite coefficients are polynomial in shape and
the formal identities also extend over characteristic-zero fields.

For a one-row right extension of a reverse Gamma tape v of length N,
append the retained datum A. At every old index i the exact correction
is

    G_s^rev(v||A)_i-G_s^rev(v)_i
        = (s)_(N-i)/(N-i)! * rho^(N-i) * A.                (5)

When the datum is a new endpoint replacing the old endpoint, account
for its replacement as a separate signed tape correction; (5) alone
does not authorize forgetting that change. Formula (5) is the last
column of the reverse triangular Gamma matrix. In general A influences
more than the final old row. The implementation checks these identities
on rational shapes of either sign, native journal channels (a,trit,k,h,
q,binary_birth,ternary_change), and the inherited anchor cocycle where
its unit-domain conditions hold.

This gives a precise version of the proposed shift/twist: a lawful
marked future row alters the analytic presentation of the past by an
explicitly transported correction, while (3) preserves the arithmetic
meaning. It does not identify the infinite completed history with a
finite current window. An unobserved A is a free datum, not supplied
by Γ invertibility.

## 5. Abelian chronological obstruction

Let M=direct_sum_(m>=1) Z e_m; set e_0=0. Define the endomorphism
L(e_m)=e_{T(m)}; equivalently make M a Z[t]-module via t=L.
The root-relative chronological obstruction is

    O = M tensor_{Z[t]} Z[t,t^-1] = colim(M --L--> M --L--> ...).

This is an Abelian group and Laurent module, despite nonlinear
underlying successor. The labels, exact journal, and charts are the
certificates for the relations imposed by L; linearization does not
assert that T was additive or make Collatz automatically true.
The construction is the root-relative H_0 of the directed orbit
identifications with their time degrees preserved in the Laurent action.

**Obstruction equivalence.** O=0 iff every positive integer reaches
1 under Collatz. Proof: e_m/1=0 in a localization iff t^n e_m=0
for some n. Before reaching index 0, L^n e_m is a nonzero basis
element; after reaching 0 it is zero. Every positive integer has
a finite initial division by 2 before entering the odd dynamics.
Conversely a terminating orbit kills its generator; finite sums
are killed by a common maximum exponent. QED.
Divergence and nontrivial cycles are both represented by persistent
classes; a persistent generator cannot be killed by cancellation
with unrelated histories.

For M_B=span_Z(e_1,...,e_B) the exact finite-source filtration is

    O_B=image(M_B -> O) as an Abelian subgroup,
    O=union_(B,n>=0) t^-n O_B.

The equivalent **cofinal finite-annihilation target** is
forall B finite, exists N(B) finite such that L^N(B) M_B=0.
It does not require one universal N. Crucially this uses the full
operator L, not a projection of the state graph.

### Constructive retrospective relation certificates

A pair of marked legal histories from m and z<m with respective
lengths a,b and a common terminal y gives

    t^a e_m=t^b e_z, hence e_m=t^(b-a)e_z in O.

The native seam searches the ternary endpoint residue and computes the
other quotient, source index and strict inequality with all carry.
In the implementation a second exact seam uses endpoints in the
odd integer carrier:

    delta=P_right(H_left(2m+1)+C_left)
         -P_left(H_right(2z+1)+C_right)
         =2 P_left P_right (y_left-y_right).

A nonnegative exact size bound permits native Talisman bipolar signed
decoding via an admitted odd port plus a sufficient binary aperture
for modulus > 2*bound. Both literal word replays and zero decoded seam
are required. A modular seam without a bound or carry is not enough.
The port aperture is chosen after the exact bound is known, so this
does not assert a cheap uniform observer or independent measurement.

If z is certified by t^r e_z=0, then
t^(a+max(0,r-b)) e_m=0: multiply the forward relation by
t^max(0,r-b), never illegally invert t in the original module.
This supplies an independently replayable termination bound.
Include root z=0 as the initial certificate.

The finite presentation F_B over R=Z[t,t^-1] has B generators and
at most one selected strict-descent relation for each m. It reduces
by triangular substitution in increasing source order. Each relation
has unit leading coefficient, so eliminate that generator and
substitute the lower one (or zero); the surviving presented module
is free on the unpaired generators. Every original generator equals
zero or t^ell times one surviving generator. This is a statement
about F_B, which maps to the R-span of the window sources in O, not
an identification with O_B. A surviving free generator is unresolved,
not a counterexample; future relations may eliminate it. If F_B=0,
the whole source window is unconditionally annihilated in O, with
explicit powers in M. Strict descent is in **source index**, not
necessarily synchronous trajectory height.

If each positive m admits a finite legal co-terminal strict smaller
source (direct descent is the special b=0 case), the least source
without an annihilation certificate cannot exist, and O=0.
Necessity if Collatz holds follows by choosing z=0. Thus the remaining
global theorem is a cofinal exact cover of strict source-descending
co-terminal certificates, or another noncircular proof of the same
annihilation target. No density or finite rank calculation substitutes
for that cover.

## 6. Hostile controls and boundary accounting

1. **Arbitrarily long finite root shadows.** For n>=1, m=4^n has
   word (2)^n for n turns, arrives at m_n=3^n, then has valuation 1.
   The root has the infinite 2-rail. Their words agree over an
   arbitrarily long finite aperture, without the sources agreeing.
   This family changes source with n and does not give a fixed
   positive infinite root shadow. Indeed a shared n-word forces
   m-m' divisible by P>=2^n, so distinct fixed finite sources
   eventually separate under complete marked observations.
2. **Unmarked merging.** 3 and 13 share endpoint 5 but not labels.
   Full jets / marked rebase recover which legal cylinder was used,
   provided enough aperture is supplied. A naked endpoint is lossy.
3. **Projection fraud.** Put P_B for the finite window projection,
   L_B=P_B L P_B, E_B=(I-P_B)L P_B. On M_B,

       L^n = L_B^n + sum_{j=0}^{n-1} L^(n-1-j) E_B L_B^j.

   This follows by iterating L-L_B on the compressed states.
   A compressed null class can still have a nonzero escape term.
   The simple successor L(e_m)=e_(m+1) on positive indices is
   nilpotent in each compressed graph but never kills any full
   generator. Our certificates replay full legal paths, including
   states outside B; no boundary erasure is allowed.
4. **Complementary alias.** The constant-a=3 rail annihilates the
   coefficient at 5. Extra primes must be admitted by the source
   conductor and effective aperture must be checked.
5. **Finite relation mutation.** A mismatched terminal relation is
   rejected, even if selected modular data agree. A later incomplete
   future tape does not independently specify its missing endpoint.

## 7. Reproducible finite receipt and the next theorem

The deterministic probe enumerates 1,365 words of lengths 0..5 over
a=1..4 and 26,093 chronological jet coefficients. Its independent
literal odd-step replay confirms each signed co-terminal certificate
and termination exponent in the source-index windows below.

| Source index bound | observed turns | alternative depth | selected relations | free presented generators | certified positive indices |
|---:|---:|---:|---:|---:|---:|
| 1000 | 4 | 0 | 798 | 202 | 400 |
| 1000 | 4 | 3 | 814 | 186 | 419 |
| 1000 | 12 | 3 | 954 | 46 | 600 |
| 1000 | 60 | 3 | 1000 | 0 | 1000 |

Alternative exponents are bounded by 6. The last row gives a common
certified power 66 (not necessarily optimal) for the first 1,000
positive odd indices, and every claimed power was literally replayed.
This is finite corroboration; the bounded computation does not
establish a cofinal family. It is not a novel numerical range record.
The load-bearing advance is the jet/aperture identity, marked
completion law, and exact finite module presentation.

Next discriminating theorem: derive a native history-dependent
upper bound on the waiting time to a strictly smaller co-terminal
source for each remaining cylinder, through Gamma carry and
Talisman apertures. Any claimed bound must withstand root-shadow
families, growing source windows, nontrivial boundary escape terms
and the complement-port alias. Retrospective separation of *sources*
is already proved under sufficient admitted aperture; retrospective
separation of *all potentially persistent obstruction classes* is
not. The missing ingredient is dynamical coercivity, not invertibility
of another finite matrix.

**Boundary:** No Collatz, pi-normality or Riemann-hypothesis proof is
claimed; no irrational translation, physical time reversal, or
global analytic completion is inferred from these finite identities.
