# PRINCIPIA TRANSVERSALITATIS ORIGINIS
## Reverse chronological current, exact historical branch selection and exponential exceptional-cylinder escape
Talisman round 24. Direct additive child of EC (#1188).
The actual fixed zero-origin BBP normality gate RO-R remains OPEN.
We prove a new quantitative distributional theorem and expose an
explicit native pointwise transversality coefficient; we do not replace
the actual observer by a Haar-random one.

### 0. Authentic carrier and target

Use the literal signed four-pole force, no change in J*0's
marked history or Gamma realization:
```
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
U_0=0, U_n=16 U_(n-1)+r(n)
D_n=lcm_{j<=n} denom(r(j)), a_n=D_n U_n
T(n)=sum_{j>=1}16^-j r(n+j)
X_n=U_n+T(n)=16^(n-1) pi.
```
D_n odd, a_n unwrapped; BBP identification and positive decreasing
tail are inherited. On [B,2B), B=2^m, L=2^floor(9m/20),
K=C0 2^ceil(2m/5), M=16^h least radix power >=2K
with C0 fixed, set H>=h, H=O(log B), eventually H<L.
Raw Q_n=floor(M U_n), R_n=M a_n-D_n Q_n,
w_n=Q_n mod M. All signed lane emissions, exact integer
windings and raw/completion seam carries remain separate.
Let F_B=M/(BL) times the number of ORDERED same-cell matching
raw pairs with lag>H. RO-R requires F_B<=B^o(1) on the
distinguished original-zero section for all sufficiently large
dyadic B. It is equivalent to CC-R and suffices via inherited
RC-06/CP-03 for OT-08 (not claimed necessary for OT-08).

EC-01 proved product readouts for separated clocks; EC-03/03b
proved conditional rare congestion and quadratic concentration.
TO adds a different instrument: reverse chronological branch
transfer, a signed merger current and a mean-one capital built
from the future occupancy of the actual affine orbit. We then
identify the native historical branch explicitly, without
silently conditioning a finite arithmetic point as Haar.

### TO-01 (PROVED) — exact reverse branch transfer and pointed obstruction

Let x_n=U_n mod 1 (or the phase of a declared same-force
translated history). Pay the full segment
```
G_(n,h)=sum_{j=1..h}16^(h-j)r(n+j)
x_(n+h) = (M x_n+G_(n,h)) mod 1.
```
For future y in [0,1), its M circle preimages are
```
x_j = ((y-G_(n,h)+j)/M) mod 1, 0<=j<M.
k_j=M x_j+G_(n,h)-y in Z,
k_j mod M=j,
floor(M x_j) mod M=(j+floor(y-G_(n,h))) mod M.
```
This is a permutation of all M raw words, including signed
seam shifts. The circle transfer gives weight 1/M to each
branch, for EVERY future y with our half-open convention.
It is the affine variant of AB-01. The full marked branch
(k_j, x_j, j, word, G) is retained before averaging. Iterated
inverse branches form the usual associative affine covering
with concatenated signed force segment and combined integer
winding; projection to later phase forgets the branch.
The raw word is an explicit finite coefficient of this cover,
not an independently resampled clock.

In contrast, restrict to a native historical candidate coset
of size S odd, x=offset+j/S mod1. Multiplication by M is
invertible on Z/S. Each possible exact image point has ONE
predecessor in that coset, not M. Thus the reverse transfer
on the historical grid conditioned on its entire future
point is a Dirac branch. This non-commutation is a precise
refutation of using the Haar branch expectation as the
selected source's conditional next-word law. No contradiction
with EC-01 (which concerns unconditioned/pushed-forward
distributions).

**Coarse future readout.** For a future interval I=[a,b) in
[0,1), split at any internal y-G integer crossing. There
are at most two pieces. For each piece and each j, take
the half-open inverse interval [(a'-G+j)/M,(b'-G+j)/M)
on the periodically extended shifted S-grid. Its count
is exactly ceil(S(right-offset))-ceil(S(left-offset)).
A given past word occurs in one branch per piece; hence
its count differs from S |I|/M by at most two.
The total future count N differs from S |I| by at most
one (the future grid is permuted). For N>0 the conditional
proportion of each word differs from 1/M by <=(2+1/M)/N.
This sharpens the semantic boundary: coarse readouts can
have uniformly balanced inverse branches; exact historical
readouts need not. An interval isolating one future point
selects one predecessor with all carry. Exact ceiling census
and a direct-grid oracle test these assertions, including
negative force and seam shifts.

### TO-02 (PROVED) — literal four-pole historical modular selector

For n and n+h, let D=D_n, C=D_(n+h), rho=C/D,
g=C G_(n,h) (integer, UNWRAPPED).
Use native descendant Y=a_(n+h) mod C in [0,C), and
A=a_n mod D. The full identity
```
a_(n+h)=M rho a_n+g
```
implies Y=M rho A+g mod C and rho divides Y-g.
Therefore t=(Y-g)/rho is an integer and
A=M^(-1)t mod D (unique on 0<=A<D).
This inverse can be realized using only the SMALL radix
inverse and an exact signed Euclidean division:
```
t=D v+s, 0<=s<D
u=(-D^(-1) s) mod M, 0<=u<M
A=(s+D u)/M
R_n=s, w_n=u
k=u-v, M A/D+g/C=Y/C+k.                       (TO-1)
```
Indeed s+D u is divisible by M and lies in [0,MD);
it is the unique historical numerator in that interval
with residue M^(-1)t. Thus R_n=s exactly, not approximate
phase matching. k is the signed winding in the raw circle
step; its class selects one of the M branches in TO-01.
The full lifting identity a_n=(a_(n+h)-g)/(M rho)
also retains the integer winding, rather than choosing
a representative mod D. Composing these lifts along paid
arrows reconstructs precisely the global original zero
provided the ENTIRE authentic source is used. A shifted
same-force entry gives its own witnessed lift and wrong
origin; a globally zero-origin altered source fails the
literal g check at mutated steps. Equality of coarse
prime reports is not equality of these morphisms.

This is a source-sensitive coefficient selector: the score
of a future histogram in TO-03 is evaluated by the
literal native modular expression (TO-1), not an arbitrary
word or the average over a branch family. It is also an
efficient exact computational certificate (no huge
modular-inverse multiplication). Tests compare the small
radix formula with independent big-modulus inversion,
direct raw divmod, and changed-force rejection.
However uniqueness of the selector alone does not
bound its congestion or capital.

### TO-03 (PROVED) — J*0 signed merger current and reverse capital

For each chronological n in a cell J define the exact
future histogram V_n(w)=#{b in J: b>n+H, w_b=w}, and
ell_n=sum_w V_n(w). Then the actual unordered forward
collision count at n is c_n=V_n(w_n). The value is a
genuine convolution coefficient:
```
xi_n = delta_(w_n) - (1/M) sum_(w in Z/M) delta_w
Vtilde_n(w)=V_n(-w)
s_n=(xi_n * Vtilde_n)(0) = c_n-ell_n/M.         (TO-2)
```
Use the finite typed convolution of J*0/PE/AB with its
marked source records. This is a zero TOTAL charge
current, not the zero measure, and not an assertion
of a physical energy identity. The orientation/reflection
in the convolution matters. Full future occupancy and
the actual word remain in the packet.

On the Haar affine carrier, V_n is measurable at
x_(n+h), because H>=h. By TO-01, conditional on that
complete future phase, the current has EXACT conditional
mean zero and variance
```
E(s_n | x_(n+h))=0,
E(s_n² | x_(n+h))=(1/M)sum_w V_n(w)^2-(ell_n/M)^2.
```
This uses all later words together, not independent edges.
The zero-origin section selects u in TO-1, not the
average. Sum over the epoch, with both orientations:
```
mu_B = (L-H-1)(L-H)/L²
F_B = mu_B + (2M/(BL)) sum_n s_n.              (TO-3)
```

For a rational signed tilt -1/2<=lambda<=1 define the
positive factor (ell=0 gives 1):
```
A_n(lambda)=(1+lambda*c_n/L)/(1+lambda*ell_n/(M L))
=1+lambda*s_n/(L+lambda*ell_n/M).
```
Its conditional mean is one, exactly. Group n by local
epoch age modulo h, with residue r=0,...,h-1. Traverse
each class in REVERSE chronological order. Later factors
in that class are measurable with x_(n+h), so its
product P_r(lambda)=prod_{n in class r} A_n(lambda)
has Haar mean one by repeated conditioning. This is a
finite nonnegative reverse martingale (partial products
with the reverse filtration), with no forward independence
assumed across classes. Their mixture
```
K_B(lambda)=(1/h) sum_r P_r(lambda)             (TO-4)
```
is nonnegative and has Haar mean one. No assertion that
the arithmetic grid has the exact martingale law when
conditioned on its entire future point. Negative tilt is
allowed because all factors stay positive. All products
are exact rational; code aggregates integer factors by
their multiplicities, not rounded log sums.

### TO-03b (PROVED) — native 2-primary coefficient filtration

Use e_M(z)=exp(2 pi i z/M) and the finite Fourier convention
Vhat(k)=sum_w V(w)e_M(-kw). TO-2 is exactly
```
s_n=(1/M)sum_{k=1..M-1} Vhat_n(k) e_M(k u_n),
u_n=(-D_n^(-1) R_n) mod M.
```
This exhibits the transported phase of the literal source
coefficient, not a free character. Since D_n is odd, the
unit inverse is a cyclotomic automorphism at each 2-power
conductor; do not treat that automorphism as a random phase.

Let d=4h, q_j=2^j, C_(n,j)=#{b>n+H in J:
w_b=w_n mod q_j}, C_(n,0)=ell_n. The signed Fourier shell
of exact conductor q_j is
(q_j C_(n,j)-q_(j-1) C_(n,j-1))/M. Proof: sum all q_j
characters, obtaining q_j on congruent differences and
zero otherwise; subtract the lower conductor sum. All shell
signs retained and their telescoping sum is s_n. In terms
of the authentic raw remainders, each shell match is EXACTLY
```
D_b R_n - D_n R_b = 0 mod 2^j.                 (TO-2b)
```
Multiply the two inverse-unit word coefficients by the odd
units D_n D_b. Thus the native signed merger shell has a
direct 2-primary determinant realization even though the
historical denominator is odd. No CRT independence assumed.

The capital factor itself is a telescoping product of the
following dyadic reveal factors, j=1,...,4h:
```
[1+lambda*q_j*C_(n,j)/(M L)] /
[1+lambda*q_(j-1)*C_(n,j-1)/(M L)].
```
Conditional on the future and the previous low bits under
Haar, the two refinements of the current prefix are uniform;
the two child counts sum to the parent count. Hence the
local factor has mean one. Along the native point the next
bit is fixed by TO-1 at modulus 2^j, not chosen from the
two children. This gives a joint chronological/aperture
filtration with actual signed coefficients; each layer
is checked with the determinant oracle. Let Z_j be the
ordered long pair count modulo 2^j in the atlas. The
exact global aperture charge f_j=2^j Z_j/(BL) has
f_0=mu_B and f_(4h)=F_B; f_j-f_(j-1) are the signed
release increments. Their sum is the true pointwise
excess, not a sum of independent positive debts.

### TO-04 (PROVED) — exponential global two-sided congruence concentration

Let `mu=mu_B`. Jensen/AM-GM gives
log K_B(lambda) >= (1/h) sum_n log A_n(lambda).
For 0<=lambda<=1, use log(1+x)>=x-x²/2, x in [0,1],
and c_n<=L, log(1+y)<=y. Obtain
```
log K_B(lambda) >= B*lambda/(2 M h) *
                     [(1-lambda/2) F_B - mu].            (TO-5)
```
For lambda=1 this implies a useful pathwise identity-bound,
P(F_B>=2 mu+t) <= exp(-B t/(4 M h)), t>=0, by
Markov on K_B. Sharper: for t>0 choose lambda=t/(mu+t)
in (0,1] and use (1-lambda/2)(mu+t)-mu=t/2.
On the upper event, K_B >= exp(B t²/[4 M h (mu+t)]).
Thus
```
Pr_Haar[F_B>=mu+t] <= exp(-B t²/(4 M h (mu+t))).          (TO-6)
```
For a lower event with 0<t<=mu and mu>0, write
lambda=-a, a=t/(2mu)<=1/2. Since log(1-z)>=-z-z²
for 0<=z<=1/2 (differentiate) and log(1-y)<=-y,
```
log K_B(-a)>= B*a/(2 M h) [mu-(1+a) F_B].
```
On F_B<=mu-t the bracket >=t/2. Therefore
```
Pr_Haar[F_B<=mu-t] <= exp(-B t²/(8 M h mu)).              (TO-7)
```
If t>mu the lower event is empty. These are deterministic
inequalities on each phase followed by a measure bound on
the carrier, not randomness presumed for any phase.
No covariance truncation or concentration theorem imported.

On any odd grid coset of size S, every event of raw words
is constant on EC-02's full-epoch atoms. Thus either bound
transfers with additive A_B/S, A_B=1+M(16^B-1)/15, capped
at one. This is an EVENT comparison, not an unjustified
finite-grid expectation of the potentially enormous K_B.
For the native anchored Talisman reserve (TR-04/CO-05,
E=lcm(Q,D_floor(B/8),P), all late p=5 mod8 anchors),
log S >= (3+o(1))B > B log 16, so the grid debt is
exponentially small. At fixed t>0 the exceptional bound
decays as exp(-Omega(B^(3/5)/log B)). At deviations
t=B^-gamma, 0<gamma<3/10, exponential rare-set decay
still holds. This substantially strengthens EC-03b
quadratic concentration and EC-03's whole-epoch union
bound (which had a smaller exponent at fixed excess).
It does NOT supersede EC-03 on deep smaller fibers:
the global nonlinear event pays A_B, while applying
TO-6/7 to one cell and using EC's rebase pays A_L.
The actual native origin remains a point in the fiber,
and no measure-to-point implication has been asserted.

### TO-05 (PROVED) — exact fixed-origin coefficient gate, selected escape OPEN

At lambda=1 combine TO-5 with log K_B<=max_r log P_r
<=sum_n c_n/L=B F_B/(2M). For every single phase
(including the actual original zero) obtain
```
F_B <= 2 mu_B + 4 M h/B * log^+ K_B(1),
(M h/B) log^+ K_B(1) <= h F_B/2.                         (TO-8)
```
Because h=O(log B), the following selected-coefficient
condition is EQUIVALENT to RO-R:
```
(M h/B) log^+ K_B(1; literal U_0=0, four exact poles)
    <= B^o(1).                                           (TO-R)
```
Use floor(log_2 of exact rational K) by integer comparison
and bounded additive conversion if desired; no numerical
log tolerance is needed to evaluate any finite certificate.
All input coefficients are computed by TO-1 and TO-2.
The reduction is quantitative and has an independent
distributional control (TO-6/7). It is not yet a proof of
TO-R: the Haar mean-one property does not control a
distinguished source value. The new problem is to bound
the capital generated by the native reverse modular
selector using its unwrapped four-pole history. A stronger
fixed-origin signed bound on K_B(+/-lambda) would give
convergence F_B ->1 via TO-5 and its negative counterpart,
but is not required for RO-R.

### TO-06 (PROVED / REFUTED) — seam-free intermittent hostile source

The EC-04 maximal lock has long consecutive ridges and
all completion seams +1. Could excluding those phenomena
solve RO-R? No. On each sufficiently large native coarse
anchored fiber construct an exact same-force nonzero-entry
control with large collision congestion but NO seam
carry and all equality ridges only logarithmic.

Let N=B+h+1. Choose k>=1 minimal with
14^k>=ceil(N/(h+k)), set P=h+k=O(log B).
Construct the prefix of length N by concatenating
blocks of length P: h consecutive digits 1, followed by
a tag of k base-14 digits from {2,...,15}, coding successive
block indices injectively. Truncate only after N digits.
All digits are nonzero. Every h-run of ones begins at
a marker, and every full marker+tag block is unique.
If two distinct substrings of length 2P were equal,
one contains an entire marker+tag block; the other must
contain the same marker and tag at the same relative
position. Its block index must be the same, contradiction.
Thus every equality ridge of R consecutive h-word
matches at nonzero lag satisfies h+R-1<2P.
This includes all lags, not merely one root-lock pattern.

Choose the same native E as in EC-04 and S=D_B/E.
For large B, log S> (log16+delta)B and
S >>16^N. From a native descendant state and explicit
tail, bracket X_B within 1/(8*16^N). If p is the prefix
integer, choose x=j/S so the entire bracket of X_B+x
lies strictly inside an integer translate of
[p/16^N,(p+1)/16^N). Round toward its midpoint on the
S-grid and move by one step if the offset would be zero
mod 1; the margin is sufficient when 8/S<=16^-N.
Thus D_B*x=0 mod E while x!=0 mod 1. All later charge
emissions are EXACTLY native, and all declared bank/
coarse/late anchor residues at B are preserved. The
offset is not a native zero history.

For every n in the epoch the completed h-word is the
specified digit block; because the (h+1)-st digit is
>=1, the fractional part of M X'_n is >=1/16.
For large B M T(n)<1/16, so raw and completed quotients
are equal at EVERY clock. This is a seam-free control.
Marker words repeat at periods P. Each whole cell has
at least floor(L/P)-1 marker starts; all but at most
O(1+H/P) other starts per marker pay the long lag.
As L/P->infinity, H=O(log B), the normalized ordered
long charge is
```
F_B >= Omega(M/P²) = Omega(B^(2/5)/log² B).
```
Hence the control fails RO-R and TO-R on every sufficiently
large such scale while all equality ridges are only
O(log B) and all seam carries zero. It is more hostile
than a single root lock for any proposed *intermittent*
return exclusion. This family chooses a different
same-force entry each B; no claim that it is one
coherent fixed-origin sequence across all scales.
RO's globally zero-origin flat-force control remains the
distinct adversary when an argument only uses original
zero, generic smoothness or unchanged historical marks.
Both controls are tested by TO-1 with the actual carried
force: nonzero entry is not zero; altered force is
rejected when passed as literal Gamma.

### TO-07 (OPEN) — the next verdict-changing discriminator

TO-R is a precise finite-state coefficient growth question
on the original-zero arithmetic section. Its conditional
quadrature, the exact native modular selector, full signed
current and exponential ensemble cost have been paid.
The two-sided exponential result is genuine new analytical
progress, but a selected-source transversality estimate
has not been derived. The native four-pole arithmetic must
control how the branch
u=(-D_n^(-1) * ((Y-g)/rho mod D_n)) mod M
couples to the future histogram over MANY cells.
A proof merely enforcing bounded ridges, zero seams, local
nonreturn, or generic class rarity fails explicit controls.
Do not infer a probabilistic distribution of the branch
from a historical inverse which is already deterministic.
A next viable lamp is a carry-sensitive incidence bound
on this explicit inverse coefficient over native pole
births, or a source-derived functional inequality for
the TO-4 capital on the genuine chronological section.
RO-R, CC-R and OT-08 are not promoted.

See CONTRACT, CLAIMS, VALIDATION and RECEIPT for the
exact tests and the partial-checkout boundary.
