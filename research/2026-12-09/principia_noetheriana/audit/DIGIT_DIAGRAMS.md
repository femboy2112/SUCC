# Audit: actual complementary digits, convergent diagrams, and the missing charged correlation

This note is an independent derivation from the pinned `POTESTATIS` / `TR-07` formulas. It does not assert selected cancellation. The `TR-07` arithmetic primary estimate is inherited, not independently reproved in every upstream detail. I checked the displayed two-port completion/differencing exponent chain and found no evident error.

## 1. Exact selected complementary word and arbitrary-word control

Let b=16, B>=1, N=2B+1. For the literal R_N=a/q, Q=Q_3 Q_5, E=q/Q, put c=[a E^{-1}]_Q, u=[a Q^{-1}]_E, z=(a-cE-uQ)/q and w=[z+cQ^{-1}]_(b^B). Modulus-one cases have the usual zero convention. Write

    w = sum_(j=1)^B d_j b^(j-1),    d_j in {0,...,b-1},
    x_t = [w]_(b^t)/b^t,           1<=t<=B.

Then x_0=0 and x_t=(d_t+x_(t-1))/b exactly. The complementary phase is F_h(t)=e(h x_t), e(y)=exp(2pi i y). In particular the recursion is a reverse-digit transducer, not an independent stochastic law for the d_j.

For each fixed Q odd and c coprime to Q, the control w_lock=[c Q^{-1}]_(b^B) obeys

    e(h P_t) e(h x_t^lock) = e(h c/(Q b^t)),
    P_t=[c b^{-t}]_Q/Q.

Indeed Q[w_lock]_(b^t)=c+k_t b^t and k_t+[c b^{-t}]_Q is divisible by Q. Therefore

    |B^{-1} sum_(t=1)^B e(hP_t)F_h^lock(t)-1|
        <= 2pi|h|/(B(b-1)).

This lock obeys exactly the same reverse-digit recurrence and primary character transport. It can be realized at terminal N by a changed rational initial seed s_B=(c/Q-R_N)/b^N under the original forcing. This simple control preserves the chosen primary Q,c and forcing; it is NOT claimed to preserve the full binary screen, denominator E, or native zero boundary. The stronger same-screen locks in the repository remain separate donors.

Consequently a proof based only on the reverse-digit recursion, group charge accounting, or general carry kinematics cannot establish actual cancellation. It must exploit the literal selected boundary/word or a property that this lock fails.

## 2. Exact convergent digit-vertex expansion

Pad d_j=0 for j<=0. For any L>=1,

    x_t^(L) = sum_(r=0)^(L-1) d_(t-r)/b^(r+1),
    |x_t-x_t^(L)| <= b^(-L),
    |F_h(t)-e(h x_t^(L))| <= 2pi|h| b^(-L).

The bound is uniform in t and B, including the left boundary due to padding. For h integer define the finite-group character coefficient

    c_(r,h)(nu) = (1/b) sum_(d=0)^(b-1)
                  e(h d/b^(r+1)) e(-nu d/b),
    nu in Z/bZ.

Equivalently this is a finite geometric sum; if z=e(h/b^(r+1)-nu/b) is not 1 it equals (1-z^b)/(b(1-z)); if z=1 it equals 1. This convention avoids all removable-zero errors. Then exactly

    e(h x_t^(L))
       = sum_(nu in (Z/bZ)^L) C_(h,L)(nu)
           e((1/b) sum_(r=0)^(L-1) nu_r d_(t-r)),
    C_(h,L)(nu)=product_(r=0)^(L-1)c_(r,h)(nu_r).

The newest digit is an exact charged vertex:

    c_(0,h)(nu)=1_(nu=h mod b).

Older digit interactions are uniformly summable. Indeed

    sum_nu |c_(r,h)(nu)-1_(nu=0)|
      <= b * (1/b) sum_d |e(hd/b^(r+1))-1|
      <= pi |h| (b-1) b^(-r),       r>=1.

It follows that

    sum_nu |C_(h,L)(nu)|
      = product_(r=0)^(L-1) sum_nu |c_(r,h)(nu)|
      <= exp(pi |h|)

for all L and B. This is a crude but explicit constant; much sharper constants are available by evaluating the finite geometric sums. The fixed-h bound suffices. It is independent of memory length and uses no unknown statistical independence.

An equivalent subset expansion retains the newest-digit factor and expands the older factors as 1+V_r with V_r(t)=e(h d_(t-r)/b^(r+1))-1. Since

    sum_(r>=1) ||V_r||_infty <= 2pi|h|/b,

all finite subsets form an absolutely convergent expansion with total norm at most exp(2pi|h|/b). This has smaller constants but its vertices are not pure Z/b characters. The sum of norms of subsets touching some r>=L is at most

    exp(2pi|h|/b) * (exp(2pi|h| b^(-L))-1).

The direct phase truncation bound above is sharper. Both are exact, useful diagram rules: signed weights, explicit ordering/lag, summable interaction tails. They are not physical Feynman amplitudes or a quantum-speedup assertion.

For h=b^s h_0 with b not dividing h_0, every r<s digit factor is neutral, r=s is the first charged vertex h_0 mod b, and the rest is the same expansion with h_0 after shifting the digit origin. In fact F_h(t)=F_(h_0)(t-s) for t>=s, with the zero-padded convention below that boundary. The primary character transforms compatibly A_h(t)=A_(h_0)(t-s). Thus powers of b in h pay only a finite clock shift, rather than producing a new unresolved charge species.

## 3. The actual selected amplitude is a weighted sum of charged diagrams

Set A_h(t)=e(hP_t) and

    M_(B,h,L)(nu)
      = B^{-1} sum_(t=1)^B A_h(t)
          e((1/b) sum_r nu_r d_(t-r)).

Then the exact terminal source pairing satisfies

    |B^{-1} sum A_h F_h - sum_nu C_(h,L)(nu) M_(B,h,L)(nu)|
       <= 2pi |h| b^(-L).

Add the inherited O_h(1/B) terminal-to-completed-orbit correction when claiming anything about W_B(h). For b not dividing h every nonzero coefficient has nu_0=h mod b, so there is no fully neutral diagram. In particular

    |W_B(h)|
       <= exp(pi|h|) max_(nu:nu_0=h mod b)|M_(B,h,L)(nu)|
          +2pi|h|b^(-L)+O_h(1/B).

If every fixed finite charged mixed correlation tends to zero, first B->infinity at fixed L and then L->infinity yields Weyl cancellation. This is a sufficient criterion, potentially stronger than normality; no bound on these actual mixed correlations has been proved. The exact weighted sum (with its complex signs) is preferable when individual terms do not vanish.

The bare neutral diagram M(0)=mean A has known primary cancellation. That fact cannot control the charged diagrams which are precisely the ones appearing in F. It would be circular to impose digit independence from A or a uniform newest-digit conditional law as an unproved symmetry of the literal source.

## 4. Ward identity with the defect retained

Define the complex empirical measure on L-digit words

    mu(v)=B^{-1} sum_(t: (d_t,...,d_(t-L+1))=v) A_h(t).

Its total variation is at most one. Let T_a shift only the newest digit by a mod b, leaving the older digits fixed; use pushforward convention. Its Fourier moments satisfy exactly

    M_mu(nu)-M_(T_a mu)(nu)
        = (1-e(nu_0 a/b)) M_mu(nu).

This is an elementary finite-character Ward identity WITH its defect. Let Psi_(h,L)(v)=e(h sum_r v_r/b^(r+1)). For b not dividing h, Psi(T_a v)=e(ha/b)Psi(v), including the digit wrap because h is integral. Hence for any a with e(ha/b)!=1,

    sum_v Psi(v)mu(v)
       = [1-e(ha/b)]^(-1) sum_v Psi(v)(mu-T_a mu)(v),
    |sum_v Psi(v)mu(v)|
       <= ||mu-T_a mu||_variation/|1-e(ha/b)|.

The right-hand defect is a concrete selected-source target. It may be large; it is NOT zero merely because the source dynamics admits a separate gauge rephasing. Artificially averaging mu over all newest-digit shifts kills the charged diagrams for both the actual word and the locked control and changes the source ensemble. Conversely a simultaneous opposite transformation of the primary probe makes the total pairing gauge-neutral and supplies invariance without forcing it to vanish. Noether/gauge conservation and signed cancellation are different mathematical claims.

A finite-group character identity is not by itself an application of Noether's differential theorem. A continuous variational model must separately specify its action, fields, transformations, and boundary terms. This finite identity can calibrate the resulting diagram charge rules.

## 5. Fourier-l1 and signed-weight variants of the carry criterion

On a retained m by H clock rectangle of T=mH entries, the chronological DFT of the ACTUAL F is

    Fhat(k)=T^{-1} sum_(t=0)^(T-1)F(t)e(-kt/T).

Each Fourier basis matrix e(k(iH+j)/T) factors into a row and column phase, of normalized Frobenius norm one. Therefore

    |mean A_ij F_ij|
      <= sqrt(delta_B) sum_k |Fhat(k)|,
    delta_B=||A||_op^2/(mH).

One may replace the full sum by a fitted or derived spectral set with the remaining actual Frobenius error paid explicitly. The inequality is valid even for adaptive choices, but a useful source-derived upper estimate on the l1 mass is not known. For generic phases the l1 norm grows like sqrt(T); that is far above the scale needed. Taking absolute values discards the phase alignment which distinguishes the actual word from its lock.

PO-07's threshold rank approximation and PO-08's resulting bound are algebraically sound. The serious gap is the representation of the literal F by few threshold gates. High exact rank is not a disproof of small weighted gate cost, but neither small raw Weyl pairing nor generic computational descriptions establish it.

## 6. Independent finite probe

`probe.py` in this scratch directory reconstructs R_N with Python Fraction for B=64,128,256,512, uses the exact terminal Q,c,z,w formula, and independently checks 1,920 reverse-digit recurrence identities across actual and locked words. NumPy SVD and DFT values are ordinary floating diagnostics, not interval certificates.

At the balanced B=512 cut (23 by 22), actual pairing=.02964910266 and locked pairing=.99997291671, whereas normalized nuclear effective ranks are respectively 16.15680377 and 16.35246181 and phase-vector entropies 2.60855156 and 2.62446477 nats. This finite probe does not support a small-rank or small-entropy explanation for the actual signed cancellation at that cut. The prescribed asymptotic TR-07 block width gives only one row at these small B, so it does not calibrate the asymptotic matrix bound. No claim of failure or success of the asymptotic low-gate hypothesis follows.
