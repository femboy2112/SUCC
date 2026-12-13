# Audit of the history register and transported aperture births

Targets: `principia_disintegrationis/HISTORY.md`, `SPECTRAL_BIRTHS.md`,
and `spectral_birth_probe.py`. The probe's audited SHA-256 is
`61f01ad767a930835cee520e7a57e239547d9d7714cf2cd630bd7e656a4908ea`,
matching its executed root receipt. This is a same-model delegated audit,
with distinct direct finite-measure checks; it is not external refereeing.

## Mathematical verdict

No defect found in the natural-extension identities, spectral-birth
identities, Green normalizations, or the stated distinction between a
single screen and a chronological empirical mean.

The two initial editorial/proof-scope corrections were sent to the root
and incorporated: the dyadic normality statement now cites CO-06's
invariant-limit argument rather than telescoping alone, and the finite
partial-current notation X_(k,L) is explicitly defined.

### History register H1--H4

The inverse residue `d=[-z']_16` has the correct sign. It makes
`z'+d` divisible by 16 in Z2 and returns x to the half-open unit interval.
Induction gives `z_n=16^n z_0-floor(16^n x_0)` and hence the exact recent
digit-word identity for n>=L. An integer-valued finite control is sufficient
to check signs; the proof itself correctly allows every z0 in Z2.

The normality equivalence uses every fixed block length, with the long
time limit afterward. The support/entropy bound at finite N is correct,
as is the stationary maximal entropy-rate argument. A periodic tape can
maximize entropy at some short block lengths, so the prose should say
it does not maximize entropy **at every block length**.

The separation between the declared natural-extension lift and the raw
rational source lift is necessary and is retained. The native hidden H2
fiber is forward-invariant and has zero p1 output. Its ability to change
past branches is compatible with its inability to perturb the fixed-source
forward real factor.

### Reconstruction power H5--H6

For the actual one-sided decoder tail of length epsilon_L, the midpoint
is within epsilon_L/2 in a real lift of every completed phase. The scalar
character error is at most `pi |h| epsilon_L`; conditional projection gives
the written squared residual bound. This remains valid across circle seams
because the character is periodic.

For the complete Green feature,
`||Phi(x)-Phi(y)||^2=2d(1-d)` for circle distance d. It is at most epsilon_L
at the record midpoint. Conditional projection and the ordinary variance
identity therefore give exactly

    1/6 = R_(K,L) + V_(K,L) + J_K,    0<=R_(K,L)<=epsilon_L.

No inner limit in K need exist for a fixed L. The precise two-limit
consequence is

    lim_(L->infinity) limsup_(K->infinity) (1/6-V_(K,L))
        = limsup_(K->infinity) J_K.

It follows by sandwiching `J_K <= 1/6-V_(K,L) <= J_K+epsilon_L`.
Equivalently the normality criterion uses
`lim_L liminf_K V_(K,L)=1/6`. Any schedule L(K)->infinity also has
`V_(K,L(K))->1/6` iff `J_K->0`, because the tail bound is uniform in K.
This concerns bounded Green variance, not a uniform moving-depth Shannon
entropy claim. This clarification was sent to the root for the final text.

There is a further exact fixed-sample statement. Nested records give

    R_(K,L)-R_(K,L+1)
       = E||m_(L+1)-m_L||^2
       = V_(K,L+1)-V_(K,L),

while J_K stays fixed. Conditional-projection Pythagoras proves it. Thus
refining a record moves power from unresolved within-record variance to
resolved between-record variance. It does not by itself lower the
chronological mean energy J. The known-zero lock has R=V=0 and J=1/6.

### Spectral births B1--B5

At scale j, the integer map `v -> b^2 v + D_j mod b^(j+1)` has exactly
`b^(j-1)` image points and b preimages per point. Its Fourier coefficient
is therefore the stated translation phase times
`1_(b^(j-1) divides h)`. Subtracting the new uniform grid removes the
`b^(j+1)`-divisible sector, leaving precisely the two radix valuations
j-1 and j. The weighted Fourier sum is
`(1-b^-4)/(6 b^(2j-2))`, with the correct Green normalization.

After transport to C, the frequency pulled back to the birth screen is
`b^(C-j-1)h`. Its surviving support condition is
`2j <= C+v_b(h) < 2j+2`, hence the unique birth
`j=floor((C+v_b(h))/2)`. The phase of that one term is the entire actual
screen phase. All older current contributions are integer multiples of
the final character period at this selected valuation. This checks both
the source phase and the b^2 integer transport multiplier.

The final supports are disjoint: `{2j-C,2j-C+1}` intersected with the
nonnegative valuations below C. At odd C the first surviving term has
only valuation zero and energy `(1-b^-2)/6`; all earlier terms vanish.
The sums telescope to `(1-b^(-2C))/6`. The Green operator-norm estimate
for pushforward by multiplication by b is also correct: energy can grow
by b^2, so norm can grow by b. The small untransported birth norm is not
a bound on its eventual low-frequency contribution.

## Independent finite check

`birth_audit.py` constructs the signed birth measures by direct finite
histograms, pushes every atom through the successive finite maps, and only
then checks the predicted Fourier supports. It does not use the valuation
formula to construct those measures. It includes base 2 at screen 5,
base 4 at screen 3, and the actual base-16 source at screen 3, each with a
zero-current lock. The actual source integer sector is independently
computed as `floor(R-c/Q)`.

Executed exact checks:

- 8984 transported atoms and six full signed-measure Duhamel identities.
- 152 direct cyclotomic character checks.
- 12 direct Bernoulli-kernel birth norms, 14 orthogonality products, and
  four full-screen Green energies at the smaller grids.
- 36 exact tail identities for an explicitly periodic positive decoder,
  three exact conditional Green variance decompositions and depth bounds,
  and the completely known zero-lock variance control.

The raw results are archived in `birth_audit_receipt.json` (the replay writes
`results/birth_audit_receipt.json`). No floating
arithmetic, full-suite rerun, hosted CI, or asymptotic inference enters
these checks. The universal statements are supported by the proofs above,
not promoted from the finite counts.
