# PRINCIPIA RECIPROCITATIS CONVOLUTIONALIS
## Authentic BBP innovations, marked Collatz semigroup, and Yoneda comparison of the successor and orbit rails

2026-12-17. Additive child of AQ #961 at
3dff9b5d9a06bf79c55798c41497ae0c455c19a4.
Donors: OC #960 common-N literal force and binary isometry,
active-conductor compiler OC-01–05b; AQ-05–06 norm-one
quadratic clock; DU signed historical stress and the
read-only categorical perspective in Principia Yonedae
(2026-12-09). No donor, archived original, or main altered.

**Verdict.** Moving the Collatz-bearing term across the
literal BBP equality produces an exact global log/arctangent
identity. The separately marked force innovation recovers
the accelerated Collatz step exactly; on the actual source
image the inverse is constructive without knowing the address.
Sampling the same force along actual Collatz paths gives an
autonomous second-order recursive convolution. The decorated
affine 3x+1 semigroup is free, with exactly one binary
cylinder and one terminal ternary cylinder per marked word,
connected by the full affine offset. Their accumulated gap
weights yield a sharp 1/4 contraction for the radix-16
weighted feedback, and a critical squared-gap channel
whose null-fixed-point-centered response contracts by 25/36.
A shared typed path category, faithful full discounted
edge tape, and actual natural transformation give a Yoneda
comparison between the BBP and Collatz accumulators.
The real number pi is the successor path boundary, not
the common boundary of all Collatz orbits. These are
exact path laws and discounted inverse/feedback closure,
NOT global Collatz convergence or pi normality.

## CR-01 — Shift the literal equation (PROVED)

For all positive integer N put k=2N-1 and define the
actual BBP force and zero-seeded chronology:

    r(N)=4/(8N-7)-2/(8N-4)-1/(8N-3)-1/(8N-2),
    U_0=0, U_N=16 U_(N-1)+r(N).

Use the marked accelerated odd Collatz edge

    h=v2(3k+1), y=(3k+1)/2^h, C(N)=(y+1)/2.

As in OC, write A(N)=4/(4k-3)-1/(4k+1) and

    B(N)=2^(h-1)y/[k(2k+1)]
        =(3k+1)/[2k(2k+1)]
        =1/(2k)+1/[2(2k+1)].

The literal mixed identity is

    r(N)+B(N)=A(N).                                  (CR-1)

Here A is the two-pole remainder and B is the Collatz
FORM (unseparated product of gap and odd output), not an
independent observed odd signal. Both r and B are
positive: r's OC reduced numerator 120N²-89N+16 and
denominator (2N-1)(4N-1)(8N-7)(8N-3) are positive for
N>=1. Also r<4/(8N-7)<=4; B<=2/3; A<4.

The original pi formula is pi=sum_(N>=1)16^(1-N)r(N).
Set n=N-1. Moving the Collatz form contribution to
the other side gives
    sum_(n>=0) 16^-n A(n+1)
      = pi + sum_(n>=0)16^-n B(n+1).

The latter sum can be evaluated independently:

    sum_(n>=0)16^-n/(2(2n+1))
        =2 atanh(1/4)=log(5/3),
    sum_(n>=0)16^-n/(2(4n+3))
        =(1/2) int_0^1 t²/(1-t^4/16) dt
        =4 int_0^(1/2) x²/(1-x^4) dx
        =2(atanh(1/2)-atan(1/2))
        =log 3-2 atan(1/2).

Uniform convergence of the geometric series on the
integration intervals justifies each interchange.
Therefore

    pi + log 5 - 2 atan(1/2)
     = sum_(N>=1) 16^(1-N) [4/(8N-7)-1/(8N-3)].      (CR-PI)

Equivalently pi is the difference between the two-pole
response and the weighted Collatz-form response. This is
a genuine analytic identity, not a discovery that pi
digits are a Collatz stopping-time oracle. The product
2^(h-1)y is identically 3N-1, so the scalar sum discards
the *separate* gap and odd-output marks. In particular a
fake decomposition 3N-1 = 2^0 (3N-1) obtains the same
summand while admitting even "outputs" on odd N. The
integer and oddness conditions, not CR-PI alone, select
the genuine gap. No cancellation along actual Collatz
orbits follows from evaluating this sum in successor order.

More generally, for |z|<1 the analytic generating functions
satisfy R(z)+B(z)=A(z) coefficientwise with identical
source definitions. A marked generating function
B(z,u)=sum_(N>=1) z^(N-1) u^(h_N-1) y_N/[k_N(2k_N+1)]
equals B(z) at u=2. For each fixed |z|<1 it is entire in u:
h_N<=log_2(6N-2), so on compact u sets there is at most
polynomial growth of each marked coefficient before z's
geometric decay. At u=2 its Euler derivatives retain gap
moments, e.g. (u partial_u)B(z,u)=sum z^(N-1)(h_N-1)
B(N). Those derivatives are not specified by the single
scalar CR-PI. For a fixed h, the exact address class is
N=3^-1(1+2^(h-1)) mod 2^h. Thus retaining the gap variable
is a genuinely different probe from unmarked summation.

## CR-02 — Exact inverse and closed recursive path convolution

(PROVED for all actual positive-integer paths.)
The BBP innovation r(N)=U_N-16U_(N-1) determines

    Q_N=k(2k+1)[A(N)-r(N)]=3N-1,
    h_N=1+v2(Q_N),
    y_N=Q_N/2^(h_N-1).

This is the unique split into a nonnegative power of two
and a positive odd integer. It is an exact inverse from
the full innovation with N, not from a finite decimal
approximation to pi.

The address N itself can be recovered from r(N) alone
on the actual positive integer image. OC-01 proves r is
an onto isometry of Z2 (rational formula with odd
denominator, unit difference quotient). Given rational
r0 in the true image, solve r(n)=r0 mod2^b digit by digit
with unique representative n_b in [0,2^b). After each
step test n_b>0 and r(n_b)=r0 rationally. Since r is
injective and for large b the true N<2^b, the algorithm
terminates for that domain. This is NOT a decision
algorithm for membership in the positive integer image
of r for arbitrary rational inputs.

Let N_0 be any positive address and N_(i+1)=C(N_i).
Define the path-sampled convolution using the same BBP
unit-step radix and the actual source innovations:

    V_0=v (any rational seed),
    V_(i+1)=16 V_i+r(N_i),
    V_m=16^m v+sum_(i=0)^(m-1)16^(m-1-i)r(N_i).      (CR-2)

For consecutive V_i,V_(i+1) in the true image domain
put r0=V_(i+1)-16V_i, N=r^-1(r0), K=C(N) as decoded
above. Then

    V_(i+2)=16 V_(i+1)+r(C(r^-1(V_(i+1)-16V_i))).     (CR-FEEDBACK)

This is an autonomous exact second-order recursion:
the next address and next innovation are recovered from
the pair of consecutive path states, with no externally
supplied Collatz edge after initialization. Conversely,
a correctly initialized pair (v,16v+r(N_0)) evolving
by CR-FEEDBACK reproduces every marked Collatz edge by
induction. The same local force and radix give the
original U for the successor rail when initialized at
address 1 and seed zero; the Collatz-sampled V is NOT
the same chronology sampled at irregular addresses.

A key obstruction: the exact chronological pullback has
an endpoint-dependent multiplier. At nodes A,B>=1 its
transport is
    x -> 16^(B-A)x + U_(B-1)-16^(B-A)U_(A-1).
On increasing addresses the inhomogeneous term is the
weighted intervening block; on decreasing addresses it
is its inverse transport. Composition telescopes for
every route; any loop is identity. It cannot retain
path-dependent circulation. The genuine fixed point
N=1 yields a word of distinct self-loop paths of every
length; CR-2 instead records r(1)=47/15 on each step.
Thus reusing only chronological endpoints would have
erased the recursive signal. CR-2 is the unique affine
functorial extension for which each directed step has
the same local radix 16 and source innovation, not a
claim that BBP itself iterates in Collatz order.

Binary information cost: on an exact gap h branch,
    C(N')-C(N) = 3(N'-N)/2^h.
The extension to Z2 excludes the singular address
1/3 (and its preimages for infinite iteration). On
a fixed branch the conjugated source force map
r C r^-1 expands 2-adic distances by 2^h, because
r is an isometry. To compute b binary output bits in
that branch requires b+h input bits (and matching
gap). There is no fixed input precision sufficient
even for one output bit uniformly over all positive
N: choose h>=b and an N of that gap, then N'=N+2^h
has the same gap, congruent input r mod2^b, but
C(N')-C(N)=3, so output source parities differ.
A 2-adic contraction of the radix filter is not a
contraction of its nonlinear decoded feedback.

## CR-03 — The marked affine semigroup and exact graph cylinders

(PROVED.) On positive odds k, accelerated branch maps
are f_h(x)=(3x+1)/2^h, h>=1, with the legal domain
v2(3k+1)=h. Equivalently they are the marked blocks
D^h A of the unaccelerated affine generators
A(x)=3x+1, D(x)=x/2. The *formal affine maps* can be
composed on Q, but only one mark is legal at each
positive odd vertex; arbitrary semigroup words are
not arbitrary choices of a trajectory at a fixed k.

For a finite ordered word w=(h_0,...,h_(m-1)) set
H_i=sum_(j<i) h_j, H=H_m, and

    B_w=sum_(i=0)^(m-1) 3^(m-1-i) 2^H_i,
    f_w(x)=(3^m x+B_w)/2^H.                           (CR-3)

Composition in chronological order (w then v):
    m_(wv)=m_w+m_v, H_(wv)=H_w+H_v,
    B_(wv)=3^m_v B_w+2^H_w B_v.
This follows either by substitution of affine maps or
direct convolution of offsets. Identity has m=H=B=0.
So the affine translation part is already an exact
mixed 3/2 historical convolution. Its boundary mark
is not an independent noise variable.

**Free semigroup certificate.** Equality of affine
maps over Q gives equality of slopes, hence m and H
by prime valuations, and then B. For m>0 recover
H_0=0 from the first term. After subtracting the first
j terms from B, the next term has strictly smallest
2-adic valuation H_j because h_i>=1; every coefficient
3^(m-1-i) is odd. Peel off 3^(m-1-j)2^H_j iteratively.
This recovers H_0,...,H_(m-1), and H_m from the slope,
so all h_i are recovered. No distinct positive-gap
words have identical formal affine maps. This is
freeness of this marked affine semigroup, not
freeness of every unaccelerated A,D word or the
unmarked reachability quotient.

**Exact binary source / ternary target cylinders.**
For any positive-gap word w, the odd positive source
integers that follow this exact sequence of marks are

    k = (2^H-B_w)*3^(-m) mod2^(H+1).                  (CR-4)

The target odds satisfy

    y = B_w*2^(-H) mod3^m.                            (CR-5)

Proof of necessity of (CR-4): the terminal odd integer
requires 3^m k+B_w=2^H mod2^(H+1). For sufficiency,
work in Z2 backwards from any odd terminal y:
f_h^-1(y)=(2^h y-1)/3 is odd in Z2 and realizes that
exact gap. Iterating this inverse gives the unique
source cylinder mod2^(H+1) described by (CR-4).
If a positive integer belongs to that cylinder,
each forward step is a positive integer: the
Z2 branch computation guarantees exact division by
2^h, and the numerator is a positive integer.
Thus a legal path is obtained on actual integers.

For (CR-5), the affine equation gives necessity.
Conversely for a positive odd terminal y satisfying
(CR-5), the last inverse branch is integral:
B_w=3B_prefix+2^H_prefix implies 2^h_last y=1 mod3.
Its output is odd and positive, and substitution
gives the corresponding prefix congruence mod3^(m-1).
Proceed backwards. This establishes a bijection of
positive odd source and target cylinders for each
word. For any one witness (k_*,y_*), all integral
witnesses in these odd classes have the form

    k=k_*+2^(H+1) t,
    y=y_*+2*3^m t

with the positivity restriction. Thus each binary
gap word is represented by one dyadic cylinder of
conditional Haar mass 2^-H on the odds, and its
terminal ternary cylinder has depth m. Every finite
word occurs infinitely often on positive integers.
This is an exact finite-tree count, not independence
of gaps along a fixed selected integer trajectory.

Infinite gap words also have a unique odd Z2 source:
inverse cylinders are nested, their radii tend to zero
(H>=m), and

    k_0=-sum_(i>=0) 2^H_i /3^(i+1) in Z2.

The endpoint term 2^H k_m/3^m tends to zero in Z2.
The inverse-branch construction shows exact marked
iteration at every finite depth, including shift of
the infinite code (there is no singular branch on
a finite-prefix cylinder for the prescribed first mark).
Itinerary shift is a symbolic conjugacy on odd
2-adic points with infinite legal paths excluding
the singular orbit preimages. Most such points are
not positive integers. Determining the inverse codes
that correspond to positive integers is an additional
constraint; this is not a proof of Collatz convergence.

## CR-04 — Recursive historical coupling to the AQ common clock

(PROVED given the actual active source conductor.)
Let w be the actual length-m marked orbit prefix,
ending at y=k_m. Its last source address is
N=(k_(m-1)+1)/2. OC-05b supplies an active depth a,
primitive source unit b, and orientation eps; its
compiler yields

    y = eps b 16^J mod3^a.

If a<=m, CR-5 determines y mod3^a from the ENTIRE
gap word and its offset, without separately evaluating
the initial integer k_0. Together with the retained
active source b, it determines the exact ternary
rotation J. If a>m only its first m conductor
digits are forced by that history. The unrestricted
cylinder parameter t varies y by 2*3^m t, so all
3^(a-m) possible higher lifts occur among that
word's legal positive integer paths. The BBP unit
b, active depth and orientation may change among
those paths; no claim that they are constant.

Feed the resulting marks into AQ-06, with its
eta=(4+sqrt(17))^8 norm-one generator:
    e=z mod2^B, e=J mod3^(a-1),
    L2=eps eta_2^e, L3=eps eta_3^e.
Here z is the actual chronological BBP U_N mod2^B,
not the path-sampled V. The binary side preserves
the original BBP address, and the ternary side sees
the accumulated Collatz word to the stated precision.
No new ternary conductor is fabricated when the
active source phase is trivial. Exact probes below
exercise this connection at actual source addresses.

There is a nontrivial information distinction: the
word cylinder has total binary depth H, but its
ternary terminal precision is m, with H>=m and
unbounded excess H-m possible. Folding into a
single scalar gap product loses this history; the
offset B_w and the active source address must be
retained. This is a resolvable common-place transport,
not an identification of Z2 and Z3 or an assertion
that AQ's shared exponent evolves by a fixed step.

## CR-05 — Infinite discounted feedback; marked-gap contraction

(PROVED for all positive odd initial integers,
whether or not their orbit terminates.)
For X=S or C on addresses (S(N)=N+1), let
P_X(N,z)=sum_(t>=0) z^t r(X^t N), |z|<1.
Since 0<r<4, this converges absolutely and uniformly
in N; the length m error at z=1/16 is bounded by
(64/15)16^-m. With pullback X* f=f composed with X,
the bounded l-infinity solution is unique:
    P_X=(I-z X*)^-1 r,
    P_X=r+z X* P_X.
Neumann series gives existence, uniqueness follows
from sup norm contraction. In particular P_S(1,1/16)
is pi. The Collatz response P_C is a well-defined
recursive boundary functional even for a hypothetical
divergent orbit. Compare them without false equality:
    P_C-P_S=z (I-z C*)^-1(C*-S*)P_S,
    ||P_C-P_S|| <= |z|/(1-|z|) ||(C*-S*)P_S||.
The exact identity follows by multiplication by
I-z C*. It is a difference between graph pullbacks
of the same source, not a proof of equality of
their spectral measures.

For a genuine marked trajectory on odds k_t, let
H_t=sum_(j<t) h_j. Retain the binary gain in the
BBP-discounted path convolution, with beta>=0:

    K_beta f(k) = (2^(beta h(k))/16) f(y(k)),
    P_beta,g(k) = sum_(t>=0) 16^-t 2^(beta H_t) g(k_t).

At beta=0 and g(k)=r((k+1)/2) this is P_C.
At beta=1 it retains the actual accumulated binary
gain, not a stochastic replacement for h. This kernel
is a defined weighted readout, not inferred to be the
unique physical action or historical Green stress.

The native integer equality provides the exact
telescoping gain formula
    2^H_t k_t/k_0=prod_(i<t)(3+1/k_i).

On the weighted Banach space
    X_beta={f : sup_(odd k>=1)|f(k)|/k^beta < infinity},
the isometry f -> f(k)/k^beta conjugates K_beta to
    q_beta(k) f_normalized(y(k)),
    q_beta(k)=(3+1/k)^beta/16.
Consequently

    ||K_beta||_(X_beta)=4^beta/16.                    (CR-GAP)

Upper bound uses k>=1; test f(k)=k^beta achieves
equality at k=1 (also beta=0). At beta=1 the exact
norm is 1/4. For 0<=beta<2 and g in X_beta,
P=(I-K_beta)^-1g exists uniquely with
    ||P - sum_(t<m) K_beta^t g||_beta
        <= ||g||_beta rho^m/(1-rho),
    rho=4^beta/16.
In particular this applies to the literal r and the
shifted form/signal separately, with |g|<=4. It is
a genuinely gap-sensitive quantitative history bound
on the entire selected trajectory, including
potentially unbounded positive k_t. It is NOT a
bound on k_t itself. No probabilistic averaging of
binary gaps has been performed.

**Critical squared-gap vacuum.** At beta=2,
16=4² and K_2 has unit multiplier at k=1, h(1)=2,
y(1)=1 (the accelerated Collatz fixed point).
If g(1)!=0 the fixed-point response diverges and
P(1)=g(1)+P(1) is impossible. This is an exact
negative control on claiming unconditional contraction.
On the invariant subspace X_2^0={f in X_2:f(1)=0},
the norm instead is

    ||K_2||_(X_2^0)= (3+1/3)^2/16 =25/36.           (CR-NULL)

For k>=3 the normalized multiplier is at most
25/36; at k=3 the target y=5 is nonvacuum and
f(k)=k² 1_(k>1) attains equality. The step into
k=1 contributes zero for every such f. Thus for the
actual fixed-state-centered source
    g_0(k)=r((k+1)/2)-r(1),
the squared-gap weighted response exists uniquely
in X_2^0 with exact tail bound
    |tail_m(k)| <= k² ||g_0||_2 (25/36)^m/(1-25/36).
It also holds with the literal source killed at
the fixed point, a different explicit null projection;
we do NOT equate these two centered sources.
This is an exact recursive vacuum-conditioned
contraction, not a deduction that every path visits
the vacuum. The choice of squared-gap readout and
centered source is declared; the norm and critical
threshold follow from authentic marked arithmetic.

## CR-06 — Yoneda comparison: two rails, one natural relation

(PROVED; explicit category, functors and naturality.)
Define a small free path category P whose objects
are positive addresses N and whose generating
arrows are two typed edges from each N:
    s_N:N -> N+1,
    c_N:N -> C(N) carrying the genuine h_N.
Keep parallel arrows and repeated self-loops
distinct. Do not replace P by its thin reachability
category: that would erase the histories in CR-2.
The Collatz-only subcategory is the positive
integer action category of accelerated iteration;
every fixed marked path maps to the affine
semigroup from CR-03. The path category need not
be a tree because vertices may merge or repeat.

Define F_split:P -> Vect_Q by the same fiber Q³
over every object, with coordinates (a,b,w) for
two-pole form, Collatz-form accumulation, and
discount clock. Either generating edge from N acts by
    (a,b,w) -> (a+w A(N), b+w B(N), w/16).
Define F_r:P -> Vect_Q with fiber Q² and edge action
    (c,w) -> (c+w r(N), w/16).
These are linear maps and extend uniquely as functors
on the free path category. At every object let
    L_N(a,b,w)=(a-b,w).
By CR-1 the square for every generating edge commutes:
    F_r(e)L_N = L_target F_split(e).
Therefore L:F_split => F_r is a genuine NATURAL
TRANSFORMATION. Its kernel is the common-mode
line (u,u,0), unchanged by the edge operators.
There is a natural short exact sequence of functors
0 -> constant Q -> F_split -> F_r -> 0.
This is the shared arithmetic comparison; it requires
no identification of the successor and Collatz arrows.

For any fixed address N, take the outgoing representable
h^N=Hom_P(N,-). Regarding these vector-space functors
as Set-valued, Yoneda identifies
    Nat(h^N,F_split) ~= F_split(N),
    Nat(h^N,F_r) ~= F_r(N).
Choose origin states (0,0,1) and (0,1) respectively.
Their natural families evaluate each finite path by
applying its product of edge maps. Composing the first
family with L gives exactly the second by naturality.
This is an actual Yoneda-mediated relation between
all path-local comparisons, not a claim that pi is
a representing object or that the scalar responses
are naturally isomorphic. Extending along an infinite
chosen path requires the separate convergence proof
of CR-05. For pure successor from N=1 the scalar
difference at the boundary is pi via CR-PI; for a
pure Collatz path from the same or another node it
is P_C(N,1/16). The same pointwise difference relation
survives, but the selected infinite path changes
the response.

**Faithful full tape.** Let E be the countable set of
typed edges. For a finite or infinite path p with
edge sequence e_i define in l^1(E) (also l^2)
    |mu_p> = sum_i 16^-i |e_i>.
Concatenation after m edges gives
    |mu_(pq)> = |mu_p> + 16^-m |mu_q>.
The map (a,w) -> (a+w|e>, w/16), with a in l^1(E),
extends to a faithful path-accumulation functor:
different paths between fixed endpoints give distinct
tape outputs at zero seed and unit w. To prove
injectivity even for infinite words, at first
different index j choose the edge present in one
word not the other. Difference of that component
has absolute value at least
    16^-j - sum_(i>j)16^-i = (14/15)16^-j.
If one finite word is a strict prefix, its missing
tail has positive mass. Thus full edge-test
observations recover the entire ordered typed tape,
not just a histogram. The same argument gives
cofinal discrimination of finite-prefix classes.
The scalar r,A,B readouts are pairings against
edge observables r(source),A(source),B(source);
these are in l²(E) by their O(1/N) bounds and two
edges per source. Therefore in full bra-ket form

    <r|mu_p> = <A|mu_p> - <B|mu_p>.

For the successor infinite path from 1,
    <r|mu_S> = pi,
    <B|mu_S> = log 5 - 2 atan(1/2).
For the Collatz path, |mu_C> replaces |mu_S>.
Yoneda's full family is faithful; the particular
scalar projection is not. Exact hostile witness:
at N=2 the successor and Collatz edges both end
at N=3 but are distinct typed arrows; their
r,A,B, and even all later identical path responses
coincide. The complete typed tape separates them.
Also at N=1 the Collatz loop has constant source:
    P_C(1,1/16)=(16/15)(47/15)=752/225,
whereas pi < 47/15+(4/9)/15 < 752/225 by the BBP
positive tail from N>=2. Thus neither naturality
nor shared edge labels equate pi with the Collatz
boundary. This is a direct discriminator.

## CR-07 — Ledger and next falsifier

- CR-01: DISCLOSED exact shifted analytic identity.
  Source-marked product is not independent Collatz data.
  Scalar identity => termination or normality: not proved.
- CR-02: DISCLOSED exact autonomous marked feedback for
  actual source-image seeds and its binary precision cost.
  Endpoint-only transport as a history-sensitive cocycle:
  REFUTED by the fixed-point loop. Direct feedback does
  not infer positive-integer descent.
- CR-03–04: DISCLOSED finite-word free affine semigroup,
  independent algebraic cylinder proof and actual
  shared-conductor transport. Unrestricted positive
  integer infinite-itinerary legality remains open.
- CR-05: DISCLOSED bounded discounted response and
  exact weighted contraction norms (including the
  explicit squared-gap vacuum conditioning). Equating
  this chosen normalized response with the native DU
  signed historical stress remains UNVERIFIED. The
  genuine literal r is used, but neither these weights
  nor source centering are claimed as forced physical
  action. The uncentered critical-bound claim is
  REFUTED by k=1.
- CR-06: DISCLOSED naturality, representable evaluation
  and faithful full tape reconstruction on the typed
  graph. Equality of scalar pi and Collatz boundary or
  scalar path faithfulness: REFUTED by the native
  fixed-point and parallel-edge controls.

Next falsifier: construct the actual DU historical
stress on marked graph paths and compare it to the
gap-weighted centered resolvent, retaining the real
chronological cut as well as AQ active-conductor
sewing. Need to show a source-selected, non-tautological
estimate for unweighted positive integer evolution or
the real BBP phase current, rather than a contraction
obtained by explicit discounting/weighting. Test
unweighted orbit escape, endpoint-only aliasing, fixed
point, source fake mark, and alternative discount
controls. Neither path representability nor the
critical 16=4² readout alone settles a Millennium-
shaped problem or selects physical constants.
