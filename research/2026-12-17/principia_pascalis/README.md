# Principia Pascalis · one signed current for fifteen inverse charts

Research draft, 17 December 2026. Additive child of [IP](../principia_interpolationis/MANUSCRIPT.md)
at 1f7035c1d214c8cd787ff9dcf704b9532176214c. Local theorems below.
**Selected decay OPEN.** No external headline or physical claim.

**Steelman.** The fifteen spectral contrasts share a Pascal ancestry.
Can the resulting deterministic carry transport compel their historical
action to be subcritical? We derive a single real test, with four mandatory
cuts per clock, a quantitative inverse estimate and an exact historical
Gram kernel. The residual obstruction is a long-range signed pair sum.

## PA1 · Authentic lift and full current (proved)

Use TR-01 and IP-04 with the direct P convention of the
[proof spine](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md).
U_0=0 and U_n=16 U_(n-1)+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).
Set H_n=lcm(3,1,3,...,2n-1), C_n=floor(H_n U_n)/H_n, k_n=H_n{C_n},
v_n=k_n/H_n. The integral offset from TR disappears in v and in
q=C_(n+1)-16 C_n for n>=1. Write H=H_(n+1), c=Hq, d=H/H_n.
Then 16d k_n+c=k_(n+1)+H W for an integer W. On every shell
B<=n<2B use

    w = [H^{-1}(c-k_(n+1))]_16 = W mod 16
    y = v_(n+1),   z = (w+y)/16 = {v_n+q/16}.

Keep w even at wraps. Let μ and λ be empirical laws of v and z,
D(x)={2x}, T=D^4, Q=max|q|=O(B^-2) by IP. Use the IP Hilbert
feature Ψ with kernel G(t)=B_2({t}), J=||E Ψ||², and write dG for
the norm distance of mean features. Thus dG(μ,λ)<=sqrt(Q/8)=a.
Since Tz=y exactly, dG(Tλ,λ)<=a+1/(sqrt(2) B)=e by endpoint
replacement (pushforwards implicit).

For ξ=exp(2πir/16), 1<=r<=15, put

    C_r(t)=mean_n ξ^w (1[y<=t]+ξ/(1-ξ)).
    β(λ)=J(λ)-J(Tλ)/256 = (1/128) Σ_r ||C_r||².

Indeed the endpoint values obey ξ C_r(1)=C_r(0-) with atoms at
zero included as jumps. Integrating the jump measure against
exp(2πi(m+r/16)t) gives the characteristic coefficient of λ at
16m+r. Integration by parts cancels the boundary, leaving the
integral of C_r times the exponential multiplied by -2πi(m+r/16).
Parseval in this shifted orthonormal basis gives the identity.
G(t)-G(16t)/256 has Lipschitz constant <=17/16, so

    |β(μ)-β(λ)| <= 17Q/128.

This sharper energy comparison does not require hard-cell continuity.

## PA2 · Pascal transport and its limitation (proved)

On the integral digit register with S|j>=|j+1 mod 16>, Δ=S-I,
the mark is M_a S^c M_(-1)|k_(n+1) mod 16>, M_a|j>=|aj mod 16>,
a=H^{-1} mod 16. Conjugation sends Δ to (1+Δ)^a-1. Over F2,
Δ^16=0 by repeated squaring and the 16 powers applied to |0>
form a triangular basis. Every affine map j↦uj+t with odd u
acts on Δ^p|0> as (1+Δ)^t ((1+Δ)^u-1)^p|0>, hence fixes the
leading coefficient at depth p and preserves all deeper ideals
(use nonnegative representatives). This is pointwise, not a closed
transition between successive w's. Over C these maps are permutations,
so no norm decay follows. For each i=0,...,3 the actual bit is

    b_i(w)=binom(w,2^i) mod 2.

Indeed factor (1+X)^w over F2 into (1+X^(2^j)) for the set bits.
This reads four coefficients of the SAME Pascal row. All fifteen
character values are products over i of
1+(ξ^(2^i)-1)b_i(w). Products here use the lifted bits 0,1.

## PA3 · Four binary cuts, one signed field (proved)

Define t_i=((w mod 2^i)+y)/2^i, s_i=(-1)^b_i(w), and in real
L²[0,1] define

    |g_n> = Σ_i s_i |h_(t_i)>,    h_t(x)=1[t<=x]-1/2
    ν = (λ+Dλ+D²λ+D³λ)/4
    K_B = ||Σ_n g_n||²/(32 B²) = J(ν)-J(Dν)/4.

Indeed D^(3-i) z=(b_i+t_i)/2, so apply PA1's Parseval proof
with radix 2 and ξ=-1. The sum is taken BEFORE squaring.
Dν-ν=(Tλ-λ)/4, so by the reverse triangle inequality in the
orthogonal primitive/inherited decomposition,

    sqrt J(ν) <= 2 sqrt K_B + e/4,

writing x=sqrt J(ν), y'=sqrt J(Dν), by x<=sqrt K_B+y'/2 and y'<=x+e/4.

### Quantitative unfolding

For every integer L>=1,

    sqrt J(μ) <= a + e/L Σ_(j=0)^(L-1) (16^j-1)/15
                    + 2 sqrt(1/(6L) + 16^(L-1) sqrt(J(ν)/6)).

Proof. Pushforward T is 16-Lipschitz in dG by selecting multiples
of 16 in the Fourier sum. Telescope the seam to compare the λ mean
with the λ mean of F_L(x)=L^-1 Σ_(j<L) Ψ(T^j x). Jensen and λ<=4ν
bound the squared latter norm by 4 times the ν integral of ||F_L||².
The diagonal gives 1/(6L). Each off-diagonal integrates G(mx)
for m=16^j-16^k nonzero. Cauchy on its Fourier series bounds the
absolute integral by |m| sqrt(J(ν)/6). This proves the display.

Thus K_B→0 implies J(μ)→0 by first fixing L and then sending L to
infinity. Conversely sqrt J(ν)<=15/4 (sqrt J(μ)+a) by the same
Fourier Lipschitz argument. So K_B→0 iff all fifteen currents
vanish iff base-16 π normality (IP-04). The argument handles
cancellation between cuts without assuming positive cross terms.
This is a quantitative form of averaging over the four binary phases.

**Crucible.** Take independent hexadecimal digits uniform on {0,1}.
The induced T-invariant law has perfectly fair low bit independent
of the child, so C_8=0. Its support lies in [0,1/15], hence J>0
and PA3 forces K>0 (e=a=0). One unfurled parity test fails.
The zero orbit has K=1/8 and survives all Pascal identities.
Neither law is the selected BBP source.

## PA4 · Historical action and the unpaid sign (proved reduction)

Choose unit exposure per clock and raw L² history, as distinct from
TD's log-aperture calibration. In the binary twisted chart the signed
jump source at clock n is Σ_i s_i δ_(t_i). Solving the spatial
derivative with antiperiodic endpoints gives g_n uniquely, since
constants cannot satisfy the homogeneous twist except zero.
Solve the mixed equation ∂_x(X_j-X_(j-1))=source_(B+j-1)
with the same twist and X_0=0. Its unique solution is the prefix sum
of the g's. Thus with this declared metric the action is forced:

    A_B = Σ_(j=1)^B ||X_j||²
        = Σ_(n,m=B)^(2B-1) (2B-max(n,m)) <g_n|g_m>
    <g_n|g_m> = Σ_(i,l) s_ni s_ml (1/4-|t_ni-t_ml|/2).

Integrate the two step functions and count shared prefixes to prove
both equations. This is the Gram form of inverse temporal difference
tensored with inverse twisted spatial derivative. The choice of
metric itself is not a BBP theorem.

Since ||g_n||<=2, for R=||X_B|| the last floor(R/4)+1 terms have
norm >=R/2. Hence A_B>=R³/16 and K_B<=(16 A_B)^(2/3)/(32 B²).
Conversely K_B→0 gives Σ_[B,2B) g_n=o(B) for all integer B.
For P(N)=Σ_[1,N) g_n, splitting at floor(N/2) gives
P(N)=P(floor(N/2))+o(N)+O(1). Taking limsup of ||P(N)||/N
(bounded by 2) halves it, hence P(N)=o(N). Uniformly over the
shell all prefixes are o(B), proving A_B=o(B³).

**Selected bound obtained.** For every 0<=h<B, the absolute sum
over |n-m|<=h in A_B/B³ is <=4(2h+1)/B. Even summing the absolute
individual bit terms obeys this estimate. Thus every sublinear lag
band decays, including diagonal and short carry contacts. For the
zero lock A_B=4 Σ j² so macroscopic lags can saturate cubic growth.

**OPEN.** For h=floor(sqrt B), prove limsup of the remaining signed
sum divided by B³ is <=0 on the literal four-pole source. This is
equivalent, not evidence for the assertion. A stronger sufficient
probe is to split by the sixteen (i,l) pairs, testing each signed
far sum before pooling. Failure of that stronger test leaves room
for inter-bit cancellation. Compare with the {0,1} control and
[TR](../principia_rigiditatis_transversae/MANUSCRIPT.md) envelope
mutants before attributing a sign to the affine flag.

## Replay and ledger

Run python -m unittest -v test_pascalis and python probe.py from this folder
without optimization. probe.json records exact rational energies
floored after multiplication by 10^9. The finite checks cover PA1
lift and shift bound, PA2 affine filtration, PA3 sorted energy vs
integrated jumps and PA4 prefix vs pair arithmetic. They share
source data. No asymptotic inference or uniqueness claim for the
observer metric. PA1–4 are local deductions from the specified
models. The sign, normality and physical interpretations remain open.

Validation receipt, 2026-12-17. Nine local tests and six parent IP
tests passed. A rerun of probe.py reproduced probe.json byte for byte.
test_pascalis.py independently sums the fifteen character energies
using integer cyclic polynomial coefficients and finite Parseval.
During development the bit test rejected an extra binomial transform
and the character tests rejected a missing factor ξ in the seam
polynomial. Both implementations were corrected before the passing run.
The provenance verifier and two foundation/ordinal probes were run
separately. Full repository suite and CI are not certified here.
