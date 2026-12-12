# LI-01–03 — The record can survive while the observer loses its inverse

## LI-01. Quantitative hiding in the actual Γ suffix

At addresses n<k<m, EX-01's D_j=(j!)² yields L=D_k/D_n, H=D_m/D_k, R=LH. In TP-02's normalized suffix Fourier basis, little-endian b=a+L h gives exactly

    |chi_l> = |A_l> tensor |B_l>,
    |A_l> = L^-1/2 sum_(a=0)^(L-1) exp(2pi i l a/(LH)) |a>,
    |B_l> = H^-1/2 sum_(h=0)^(H-1) exp(2pi i l h/H) |h>.

This is a direct factorization of the existing Gamma Fourier instrument, not an arbitrary random code. Declare the earlier prefix accessible and later suffix hidden. For l=l0,...,l0+q-1 without wrap, 1<=q<=H, the B_l are orthonormal (distinct residues modulo H). Full joint code is isometric; hidden Fourier measurement recovers every classical label exactly. A coherent inverse of the code isometry recovers arbitrary amplitudes on the full code. Define rho_l=|A_l><A_l|. Pure-state trace distance D(rho_l,rho_l0)=sqrt(1-|<A_l0|A_l>|²)<=||A_l-A_l0||. Since |exp(it)-1|<=|t| and a<L,

    D(rho_l,rho_l0)<=2pi(l-l0)/H.

For ANY prefix POVM M_l summing to I and a uniformly prepared classical label from this bank,

    P_guess=(1/q) sum_l tr(M_l rho_l)
       <=1/q + (1/q) sum_l D(rho_l,rho_l0)
       <=1/q + pi(q-1)/H.

The bound can be truncated at 1. It holds with arbitrary known phase reference, ancilla or local preprocessing, since those are included in a prefix POVM. It does not apply if the receiver has access to a label-dependent external record. Taking q=floor(sqrt(H)) as H->infinity makes P_guess->0 (O(H^-1/2)), while full recovery remains exact. This is stronger than showing a fixed port goes dark. Orthogonal hidden records also give Tr_hidden |chi_l><chi_l'|=0 for l!=l'; hence relative phases are EXACTLY invisible on prefix, even though the complete code preserves them. Classical label retrieval from the hidden factor alone is perfect, but recovery of the full quantum phase generally needs joint access.

TP-02's actual clock l_t(R), built from F_+(t)=15 U_t modulo the binary part and t modulo the odd part, permutes the labels in a full R-tick cycle. Therefore these labels are a legitimate chosen finite reference bank. Adjacent Fourier labels need not be adjacent chronological ticks. Nothing proves the actual zero-seeded BBP winding samples this bank uniformly, or that an actual physical horizon implements this tensor-factor cut. This is an algebraic access horizon with an explicit all-measurement limit. Full causal access to both factors is an additional physical assumption. A classical singular black hole does not have a global unitary evolution merely because an abstract arithmetic code does.

MT-05/08 of #863 establishes port-rank loss and thermal/Bell correlation controls. In particular the Bell code (1/sqrt d) sum_j exp(2pi i b j/d)|j>|j+a> gives d² mutually orthogonal classical history labels with identical local marginals. Joint access decodes both; no arbitrary unknown quantum masking or early radiation signaling is implied. This is a comparison of distinguishability, not a physical statement that every infalling record must re-emerge.

## LI-02. Cost of returning access in a 2D conformal ray-map model

Use the standard conformal in-vacuum cut-entropy/flux identities with central charge C>0, Planck constant hbar, smooth increasing ray map p(u), p'>0:

    S(u)=-(C/12) log p'(u),
    F(u)= -hbar C/(24pi) {p,u}
        = hbar/(2pi) [S''+(6/C)(S')²].

These hold in the declared 1+1 chiral conformal model with vacuum subtraction, no scattering potential. See Bianchi and Smerlak, Phys Rev D 90 041904 (2014), https://doi.org/10.1103/PhysRevD.90.041904. Verify directly using K=-p''/p', S'=C K/12, Schwarzian=-K'-K²/2. These identities are not universal 4D evaporation laws. The entropy is a cut entropy; it is not defined as the log of a Gamma register or the entropy of a recovered code.

Suppose p'->1 at both ends, S,S'->0, weighted flux integrable, and S nontrivial. Then

    int exp(6S/C) F du
      = hbar/(2pi) [exp(6S/C) S']_(-infty)^infty =0.

The identity follows by differentiating the expression on the right. Nonnegative F everywhere would force F=0, hence exp(6S/C)S' constant zero, hence S=0. Thus a nontrivial return profile has negative flux somewhere. If int (S')² finite and ordinary flux integrable, the total radiated energy is

    E = int F du = 3 hbar/(pi C) int (S')² du.

New quantitative refinement: for compactly supported S on [0,T], S(0)=S(T)=0, S>=0 and max S=S0>0 at t*, apply Cauchy-Schwarz separately to rise and return:

    int (S')² >= S0²/t* + S0²/(T-t*) >= 4 S0²/T,
    E >= 12 hbar S0²/(pi C T).

Equality for the piecewise linear triangular entropy profile in the H1 relaxation; a smooth nonzero profile has strict inequality but can approximate the energy infimum. No assumption of monotonicity needed. For E_plus=int max(F,0), E_minus=int max(-F,0), the weighted zero identity and 1<=exp(6S/C)<=exp(6S0/C) imply E_plus<=exp(6S0/C) E_minus, so

    E_minus >= E/(exp(6S0/C)-1)
            >= 12 hbar S0² / [pi C T (exp(6S0/C)-1)].

This is a lower bound on the integrated magnitude of negative flux, not an unrestricted local negative-energy construction. Its hypotheses include nonnegative bounded cut entropy; without the lower bound on S use its actual oscillation. E finite follows for compact smooth S. Both energy statements depend on the same conformal state and ray map, not merely arbitrary entropy data. A physical realization with backreaction and a finite energy reservoir must satisfy additional constraints. The inequalities do not identify S0 with log q; if a future intertwiner supplies that equality then they give a quantitative candidate cost for releasing q hidden labels. The present proof cannot establish that map.

## LI-03. Exact comparison with permanent trapping and returning pulse

For ingoing Vaidya ds²=-(1-2m(v)/r)dv²+2dvdr+r²dOmega² in G=c_light=1 units, smooth m(v) gives Ric_vv=2m'/r², all other Ricci components zero (independent symbolic check). Standard ideal positive null shell at v=0 takes m from 0 to M>0. Outgoing flat ray U=v-2r crosses at r=-U/2; U_H=-4M divides escaping from trapped. The event horizon extends into the flat region. Local continuity alone does not determine the causal past of future null infinity. No global unitary through classical singularity assumed. MT-06/07 #863 derives this, stress-isospectral labels and total-energy budget.

At escaping ray crossing let kappa=1/(4M), w=kappa(U_H-U)>0. Tortoise-coordinate matching gives

    u=U_H-(w+log w)/kappa,
    p(u)=U_H-W_0(exp(kappa(U_H-u)))/kappa,
    p'=w/(1+w), w'=-kappa w/(1+w).

As u->infinity the gap U_H-p(u)~exp(kappa(U_H-u))/kappa. Choose the exterior clock tick log(16)/kappa; successive late gaps have ratio ->1/16. This is a calibrated geometric radix spacing, not a source derivation. Fixed early-coordinate resolution loses distinction of these late arrivals; distinguish this from the complete inaccessibility of U>=U_H. The exact Schwarzian flux is

    F= hbar C kappa²(1+4w)/[48pi(1+w)^4].

It approaches a positive constant; indefinite fixed-M emission costs infinite energy. See Anderson, Good, Evans, https://arxiv.org/abs/1507.03489. This is a conformal test flux, not a self-consistent 4D stress tensor. The prior symbolic check uses smooth Vaidya, not a distributional Christoffel product at the discontinuity.

Construct a distinct no-permanent-horizon ray map by prescribing S(u)=256 S0 x^4(1-x)^4 for x=u/T in [0,1], zero outside, then integrating p'=exp(-12S/C). The first three derivatives of S match at endpoints; p is a strictly increasing bijection of the real line, p'->1. Peak S=S0, S'(T/2)=0, S''(T/2)=-32S0/T². Flux at peak F=-16 hbar S0/(pi T²). Independent polynomial and beta-integral calculation gives

    int_0^T (S')² du = (262144/45045) S0²/T,
    E = (786432/45045) hbar S0²/(pi C T).

This is an exact finite energy returning-access conformal profile, not a solution of the semiclassical Einstein equations or a proof of a physical Page curve. Positive classical NEC arguments from Demonis cannot simply be carried over to signed quantum flux. A real evaporation/recovery proposal needs a self-consistent quantum state, geometry, and causal output algebra. The construction is independent of the arithmetic tape and cannot prove its normality.
