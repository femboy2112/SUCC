# ML-06–07 — Concentrated flux, event horizons and a radiation cost of returning access

## ML-06. Energy is not invariant mass, but null dust gravitates

In units c=1, two opposite collinear null momenta P±=(E±,±E±,0,0) give invariant squared mass (E++E-)²-(E+-E-)²=4E+E-. A single ideal collinear null stream has zero invariant rest mass in this sense, but its stress gravitates. This is a local Minkowski momentum sum, not the mass of a general curved spacetime or a requirement of two opposed streams to make a black hole. Spherical ingoing null dust can form one without an outgoing stream. Rail code throughput eta (FL-03/04) is not energy density or mass absent an independent power, transverse area and stress normalization. The reciprocal wave-map reaction of FL-01 is one possible stress source; it has not yet produced a localized guide.

Use G=c_light=1, signature (-+++), smooth ingoing Vaidya metric

    ds²=-(1-2m(v)/r)dv²+2 dv dr+r² dOmega².

Independent Ricci calculation for r>0 gives only Ric_vv=2 m'(v)/r², scalar curvature zero, so Einstein requires T_vv=m'(v)/(4pi r²); m'>=0 gives null dust NEC. This is an exact classical stress/geometry solution with a prescribed mass influx, not a native source or coupled quantum radiation calculation. The Misner-Sharp mass m follows from g^ab partial_a r partial_b r=1-2m/r. Outgoing null normal ell=partial_v+(1-2m/r)partial_r/2 and n=-partial_r have ell.n=-1, expansions theta_ell=(1-2m/r)/r and theta_n=-2/r. The marginally trapped tube r=2m(v) has tangent squared 4m'(v), not generally the event horizon.

Ideal positive ingoing shell m(v)=M 1_(v>=0), M>0; take standard thin-shell matching, flat interior before shell, Schwarzschild after, and exclude the singular center in the black hole region. In the distributional thin-shell limit m'=M delta(v), with local Ricci proof for smooth m applying away from the discontinuity. Outgoing ray before shell has r=(v-v_e)/2 when emitted from regular center v_e<0. At v=0, it crosses r=-v_e/2; escapes iff r>2M. Thus event-horizon generator in flat part is r=(v+4M)/2 for -4M<=v<=0, then r=2M. Different future shell masses give different accessible pasts of future null infinity even when local pre-shell geometry is identical. This is a global boundary classification, not retroactive dynamics. Local regularity does not determine access. No global reversibility of this classical singular spacetime claimed. Arithmetic inverse accessibility in ACCESS.md is a separate algebraic model.

## ML-07. Exact shell ray tracing, conformal entropy and flux

For outgoing early flat coordinate U=v-2r and late exterior coordinate u=v-2r_*, r_*=r+2M log(r/(2M)-1), match at v=0 for escaping r>2M. Let kappa_H=1/(4M), U_H=-4M, w=kappa_H(U_H-U)>0. Then

    u=U_H-(w+log w)/kappa_H,
    U=p(u)=U_H-W_0(exp(kappa_H(U_H-u)))/kappa_H,
    p'=w/(1+w), w'=-kappa_H w/(1+w).

Classical ray map on escaping sector is injective; its derivative vanishes asymptotically, inverse derivative diverges. Rays U>=U_H are not assigned a finite escaping retarded time. At late u, U_H-p(u)~exp(kappa_H(U_H-u))/kappa_H. Sampling late u at interval log(16)/kappa_H gives asymptotic factor 1/16 in the early-coordinate gap. This is a geometric realization of radix spacing, not a derivation of SUCC clock or of BBP dynamics. At fixed early-coordinate resolution, very late rays are hard to distinguish on that early chart; a late observer with sufficient access may still distinguish their arrival times. Ill-conditioning is different from complete inaccessibility.

Use a two-dimensional massless conformal probe in the incoming vacuum with central charge c_CFT>0, neglect greybody factors and backreaction. The standard ray-tracing flux is F= -hbar c_CFT {p,u}/(24pi), where Schwarzian {p,u}=p'''/p'-(3/2)(p''/p')². Define K=-p''/p'=kappa_H/(1+w)², K'=2 kappa_H² w/(1+w)^4. Then

    {p,u}=-K'-K²/2,
    F=hbar c_CFT kappa_H² (1+4w)/(48pi(1+w)^4).

This exact finite-u expression tends to positive constant. It is not a four-dimensional spectrum/stress calculation; compare Anderson, Good, Evans, "Black Hole - Moving Mirror I: An Exact Correspondence", https://arxiv.org/abs/1507.03489 and Bianchi, Smerlak, Phys Rev D 90, 041904 (2014), https://doi.org/10.1103/PhysRevD.90.041904. Vaidya collapse/geometric optics also studied in https://www.sciencedirect.com/science/article/abs/pii/S0370269300004160. We use the exact shell and conformal convention above. Independent SymPy checks included.

In the conformal vacuum convention vacuum-subtracted outgoing cut entropy S=-(c_CFT/12)log p' has S'=c_CFT K/12, and exactly

    F=hbar/(2pi)[ S''+(6/c_CFT)(S')² ].

For the permanent horizon shell S grows linearly asymptotically and F tends to constant, so total energy emitted over infinite retarded time diverges. A fixed finite M cannot pay this on its own under a Bondi energy ledger. This is the explicit limitation of the fixed-background approximation; no claim the test flux solves backreaction. The cut entropy is not the area entropy or the Bell-record entropy, and cannot be equated to arithmetic entropy without a transport theorem.

For a smooth strictly increasing ray map with p'->1 at both ends, S,S'->0, and the relevant weighted flux integrable, multiply the identity by exp(6S/c_CFT):

    int exp(6S/c_CFT) F du
       =hbar/(2pi) [exp(6S/c_CFT) S']_(-infty)^infty=0.

If the cut entropy is nontrivial, F cannot be everywhere nonnegative: if so F=0 everywhere by continuity and the weighted derivative identity forces S'=0, hence S=0. Moreover with finite unweighted integral, int F du=(3 hbar/(pi c_CFT)) int (S')² du>=0. This is the Bianchi–Smerlak restriction in the stated 2D conformal vacuum, not a general theorem that information recovery in 4D needs negative energy. A smooth enough explicit returning-access profile is S(u)=256 S0 (u/T)^4(1-u/T)^4 on [0,T] and zero outside; S0,T>0. Define p'=exp(-12S/c_CFT)>0 and integrate. Then p' approaches 1 at both ends; p is a global increasing bijection of the line; at u=T/2, S'=0, S''=-32 S0/T², F=-16 hbar S0/(pi T²)<0. The profile and first three derivatives match at endpoints. This is an explicit conformal ray map with finite flux and no permanent horizon, not a coupled gravitational solution, and p is not a proof of recovery of arbitrary interior records. It illustrates a possible cost of restoring access in a prescribed unitary conformal scattering model. The positive NEC focusing arguments cannot simply be carried unchanged into this negative-flux regime.

The user's rail hypothesis therefore splits into two distinct variants: permanent horizon with inaccessible record versus reversible scattering/temporary trapping with eventual record release. Neither is identified with the native arithmetic source. The next required model must vary the mass/geometry with the actual radiation stress and derive the horizon, the access algebra and the release mechanism together.
