# A single aperture birth supplies each instantaneous character

**PROVED LOCAL.** This is an exact decomposition of #822's authenticated
growing-modulus recurrence. It identifies why a very small local Green defect
cannot be used as a decay estimate without paying chronological transport.
It concerns individual screens; normality concerns their time averages.

## B-1. A new reference defect lives in precisely two radix valuation bands

Write `b=16`, `M_j=b^j`, and let lambda_j be uniform on the M_j screen
residues, embedded at `v/M_j` in the circle. The actual source current D_j
defines the map

\[
K_j(v)=[b^2v+D_j]_{M_{j+1}},\qquad
x\longmapsto\{bx+D_j/M_{j+1}\}.
\]

For `j>=1`, the image of lambda_j is uniform on the coset
`D_j+b^2 Z` modulo M_(j+1), with exactly `b^(j-1)` points. Each image point
has b preimages. Define the signed reference defect

\[
\nu_j=(K_j)_*\lambda_j-\lambda_{j+1}.
\]

For every integer h, using positive Fourier characters,

\[
\widehat\nu_j(h)
=e(hD_j/b^{j+1})\mathbf1_{b^{j-1}\mid h}
 -\mathbf1_{b^{j+1}\mid h}.                    \tag{B1}
\]

If `b^(j+1)` divides h, the phase in the first term is one. Therefore for
nonzero h the exact support is `v_b(h) in {j-1,j}`, where
`v_b(h)=max{r>=0:b^r divides h}`. Every nonzero coefficient on that support
has modulus one. Fourier orthogonality gives the birth Green energy

\[
\boxed{J(\nu_j)=\frac{1-b^{-4}}{6b^{2j-2}}.}   \tag{B2}
\]

This follows by summing `1/(2 pi^2 h^2)` over multiples of b^(j-1) and
subtracting the multiples of b^(j+1). The bound is independent of D_j;
the D_j phases, which matter after averaging times, have not been discarded.

## B-2. Exact Duhamel decomposition and unique birth index

Let `sigma_j=delta_(v_j/M_j)-lambda_j` for the actual screen. Then

\[
\sigma_{j+1}=(K_j)_*\sigma_j+\nu_j.             \tag{B3}
\]

For `C>=2`, transport the expansion from scale 1. The initial signed
measure vanishes after the first map, because K_1 is constant on its
16-element domain. Thus

\[
\sigma_C=\sum_{j=1}^{C-1}\nu_{j\to C},\qquad
\nu_{j\to C}=(K_{C-1}\cdots K_{j+1})_*\nu_j.  \tag{B4}
\]

The pullback of final frequency h to scale j+1 is
`ell=b^(C-j-1) h`, with a known unit-modulus translation phase. If
`v=v_b(h)<C`, B1 makes its contribution nonzero exactly when

\[
j-1\le C-j-1+v<j+1,
\]

equivalently

\[
\boxed{j=\left\lfloor\frac{C+v_b(h)}2\right\rfloor.} \tag{B5}
\]

That index lies between 1 and C-1. If `b^C` divides h, all terms are zero.
Because B4 is exact and the actual v_C is a grid point, the single
surviving term has the entire actual phase

\[
\widehat\nu_{j\to C}(h)=e(hv_C/b^C)
\]

on its support. Its modulus is one, even though its birth norm in B2 was
exponentially small at large j. This is not a lower bound on a time-averaged
Weyl sum: the phases at distinct C can still cancel, and proving that for
the actual source is the normality problem.

There is no approximation or reference-randomization of D_j in B1--B5.
The source currents are exactly the zero-seed CRT currents of #822.

## B-3. Orthogonal spectral sectors after transport

The transported term j has final support

\[
v_b(h)\in\{2j-C,2j-C+1\}\cap\{0,\ldots,C-1\}.
\]

These supports partition the nonzero frequencies not divisible by b^C.
The transported defects are therefore orthogonal in the Green inner
product. If `a=2j-C>=0`, their squared norms are

\[
J(\nu_{j\to C})=(1-b^{-4})/(6b^{2a}).
\]

For the earliest term at odd C, `a=-1` and only valuation zero remains,
giving `(1-b^-2)/6`. Earlier terms vanish. The sum is exactly

\[
\sum_jJ(\nu_{j\to C})=(1-b^{-2C})/6=J(\sigma_C).
\]

Again this instantaneous discrepancy is present even on a normal orbit.
The desired vanishing energy is that of the empirical mean of many
completed screens, not the energy of a single Dirac screen.

## B-4. The expansion cost is explicit

For any finite signed zero-mass circle measure mu with Green norm,

\[
\|T_{b*}\mu\|_G^2
=b^2\sum_{b\mid k}\frac{|\widehat\mu(k)|^2}{2\pi^2 k^2}
\le b^2\|\mu\|_G^2.
\]

Translations are isometries. Thus one source-screen step can multiply the
Green norm by b. A small defect born near `j=C/2` has roughly C/2 subsequent
steps in which to move from fine spatial frequencies to a fixed observable
frequency. B5 shows the exact surviving sector, not just a worst-case norm
estimate.

For h=1, a single birth at j=floor(C/2) supplies the instantaneous phase.
Define `X_(k,L)=sum_(r=0)^(L-1) D_(k+r)256^(-r-1)` (the finite partial sum
called S_(k,L) in #822 GLUING). Writing C=2k or 2k+1 gives precisely those
finite local-current readouts:

\[
v_{2k}/16^{2k}=\{X_{k,k}\},\qquad
v_{2k+1}/16^{2k+1}=\{16X_{k,k+1}\}.
\]

The new decomposition exposes the transport that makes these readouts
load-bearing. A proof that each birth is small in its own untransported
Green norm is insufficient: B2 already gives that fact for every possible
bounded or unbounded integer current tape, including locked and biased
comparison tapes. The missing estimate is cancellation of the source's
transported phases across the actual clock sample.

## Provenance and next discriminator

The recurrence, its correct source current and the local decoder are from
#822 GLUING.md at b176eb20da6843a4adcc360862988fed712c1a60. This decomposition
was developed by the root and carry-arithmetic agents using distinct
Fourier and finite-screen calculations; they are same-model collaborators,
not independent external referees. The Green normalization is the inherited
Bernoulli kernel convention. Exact finite tests and controls are recorded
in spectral_birth_probe.py and its receipt.

A proposed cross-rail contraction must be measured after the B4 transport,
retain the signed D_j phases, and survive a changed-current coherent lock.
No such authentic asymptotic contraction is asserted here.
