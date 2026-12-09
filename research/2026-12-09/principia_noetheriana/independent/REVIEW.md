# Independent finite replay and boundary controls

This replay uses Python `Fraction`, integer residues and exponent identities.
It shares the mathematical source definition with the parent JS probes, so it
is an implementation bearing rather than independent source evidence.

## Parent reproduction

All three POTESTATIS probes exited zero locally. `charge_probe.js` and
`carry_audit.js` reproduce their archived output byte for byte. The terminal
probe reproduces all exact inputs and counts; five floating attenuation
values differ by one last-place unit, with maximum absolute difference
`1.1102230246251565e-16`. No theorem is inferred from the floating agreement.
Raw stdout/stderr and the local execution receipt are retained here.

## Exact binary-boundary flexibility lemma

Fix a finite terminal `N`, a reverse window `B <= N`, and the authentic
terminal split

    R_N = z + c/Q + u/E,    q=QE odd,
    S=16^B,    w=[z+c Q^-1]_S.

For every desired word `w* in Z/SZ`, choose an integer

    k = [w* - w]_S,    s=k/16^N.

The same forcing with initial seed `s` gives

    R'_n = R_n + 16^n s,    alpha'_n = alpha_n+s.

Its terminal is `R'_N=R_N+k`, so it has exactly the same reduced denominator
and every odd-prime fractional charge. At **every** clock the difference
`16^n s` has denominator a power of two, and thus is integral at every odd
prime. Its new complementary word is exactly `w*` because its integer lift
is `z+k`. Consequently the complete odd-prime charge history, the signed
forcing and the finite denominators do not determine this reverse word
without the binary boundary record.

This is a finite comparison theorem, not a counterexample to the literal
zero-seed normality conjecture. The seed is changed, depends on the chosen
terminal and word, and fixed rational seed changes have the same asymptotic
normality truth by the inherited rational-shift theorem. Indeed the raw
fractional phases rejoin the authentic ones for all `n >= N` in this
particular control, since `16^n s` is then an integer.
The comparison uses a larger rational ambient carrier: a nonzero seed is
not admitted by the native prepared clock-zero domain `G_0={0}`.

Taking `w*=[c Q^-1]_S` makes `z+k=0 mod S`. For all `1<=t<=B`,

    {P_t+F'_t}=c/(Q 16^t),
    |B^-1 sum_t e(h {P_t+F'_t}) - 1|
      <= 2*pi*|h|/[15 B].

The proof is direct integer CRT and a geometric sum. The script verifies the
identities on six actual terminal splits, without using a numerical value of
pi in construction. The final displayed complex means are floating
diagnostics only.

## Exact row transfer and why small local memory is insufficient

The reverse-digit coordinate satisfies

    F_t=[w]_(16^t)/16^t,
    F_(t+1)=(F_t+d_t)/16,    d_t=[floor(w/16^t)]_16.

On a rectangle `t=iH+j` it therefore satisfies

    F_(iH+j) = (F_(iH) + [floor(w/16^(iH))]_(16^j))/16^j.

At length `ell <= t`, deleting the more distant past has the exact error
`F_(t-ell)/16^ell`, between zero and `16^-ell`. This is fading dependence on
the row's incoming state. The new digit block can still have arbitrary
complexity. To make that distinction decisive, encode an arbitrary sign
matrix in separated high digits `d_(rL-1) in {0,8}`, all intervening digits
zero. Then

    F_(rL) = epsilon_r/2 + F_((r-1)L)/16^L,
    e(F_(rL)) = (-1)^epsilon_r + error,
    |error| <= 2*pi/16^L.

The replay uses an exact 8-by-8 Hadamard sign matrix and guard spacing six.
Its Gram matrix is exactly `8 I`, proving full rank before the uniformly
small phase perturbation. A single reverse-digit recurrence thus does not
imply a low matrix-rank or low interaction-complexity bound. The source
selection of the actual word remains the required arithmetic input.

## Pinned diagram contraction and finite Ward identity

On a fixed local conductor `M=p^A` containing the actual first `N` source
increments, write `x_t=x_0+sum_(r<=t) j_r mod M`. For integer external
character charges `k_0,...,k_N`, let

    K=sum_t k_t,    J_r=sum_(t>=r) k_t.

Then the exact exponent contraction is

    sum_t k_t x_t = K x_0 + sum_(r=1)^N J_r j_r mod M,
    J_r-J_(r+1)=k_r,    J_(N+1)=0.

The second line is an internal charge-balance rule; the first retains the
boundary charge. Local reframing `x_t -> x_t+epsilon_t` with transported
source `j_r -> j_r+epsilon_r-epsilon_(r-1)` changes the amplitude by the
declared external phase `e_M(sum k_t epsilon_t)`. The source and endpoint
terms are both necessary.

Uniform initial averaging annihilates all sectors with `K != 0 mod M`,
irrespective of source. This is an exact character projector. A pinned
nonzero harmonic has not vanished merely because an initial-state average
would annihilate it. The script checks the projector by integer orbit
counts, not a floating near-zero sum, and records explicit mutations where
dropping the boundary or reversing current orientation changes the exponent.

## Scope

The actual source replay reaches `N=1025`; finite exact identities were
checked on shells `B=16,32,64,127,256,512`. These checks support the stated
algebra, not any selected asymptotic cancellation estimate or physical QED,
QCD or quantum speedup. No root-suite or hosted CI claim is made by this
independent subtask.
