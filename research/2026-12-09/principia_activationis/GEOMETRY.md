# AC-03–05 — Geometry of the activated opposite wavefront

## Intrinsic Gamma-weighted fidelity form

Use exactly the state Psi_N and labelled fan in WAVEFRONT.md. On paired registers define the diagonal probe D_f=f(N_L)-f(N_R) for real f on the finite address set. D_f kills the diagonal baseline. On Phi_(m,a) it has eigenvalues of opposite sign f(j)-f(m) and f(m)-f(j) on the two components. Consequently <D_f>=0 and

    E_N(f):=T_N <Psi_N,D_f^2 Psi_N>
          =sum_(2<=m<=N) w_m sum_(a in A_m) (f(m)-f(j_(m,a)))^2.

There are no fitted edge weights: w_m=(m!)^-2 comes from the uniquely matched Gamma mirror law, and each allowed channel is counted once. The declared probe orientation and channel bank are still choices. The exact squared fidelity with a phase-perturbed ray is

    F_N(t f)=|<Psi_N,exp(i t D_f)Psi_N>|^2
            =[ (Z_N+sum_(m,a) w_m cos(t(f(m)-f(j))))/T_N ]^2.
    lim_(t->0) (1-F_N(t f))/t^2=E_N(f)/T_N.

This is a literal state-derived quadratic differential geometry, not the fit to a preassigned metric in CV-06. T_N is an explicitly known amplitude norm, not hidden calibration. Edge conductance in the unnormalized form is w_m per channel; if endpoints coincide add their conductances. On marked vertices the off-diagonal stiffness entry -L_ij determines the aggregate conductance; channel labels separate parallel edges. The graph is connected by S. Common f is the precise null direction.

An alternative derivation directly uses the actual operators on the virtual reference. For the bare backward channel A and its Gamma mirror,
    D_f(A tensor I)Omega_N = ([f(N),A] tensor I)Omega_N
                           =D_f(I tensor M_G(A))Omega_N.
Take the squared norm, sum over the separate channels S^*, V_d^* (all admitted d), multiply by Z_N. This gives the same E_N, since each allowed coefficient is sqrt(w_m). No orientation symmetry required for this positive norm; the pure-state fidelity version above uses it to remove the mean. Thus the geometry is directly an energy form of relative quantum sensitivity of the actual EPR operator excitations, not a Beta substitute.

This responds to the author's hypothesis: the paired null state is observationally dark in the relative address, while the launched arithmetic differences are precisely its revealed differential connections. No physical momentum, Planck unit, or covariant stress assigned to these differences. The metric is in the declared phase/address units.

## Exact induced coupling: eliminating a newly activated but unresolved event

At event m, let c_i be the number of its channels ending at old label i<m, k=sum_i c_i. Let L_old be the unnormalized stiffness of the previous full graph. The new energy is
    E_m(f,x)=E_(m-1)(f)+w_m sum_i c_i (x-f_i)^2,
where x=f(m). The observer unable to fix x, but controlling all old labels, sees the minimum energy (the static boundary response, not causal time propagation). Let mu=sum c_i f_i/k. Completing the square gives
    E_m(f,x)=E_(m-1)(f)+w_m k (x-mu)^2
                      +w_m sum_i c_i (f_i-mu)^2.
Hence the induced old-label stiffness change is
    Delta L_m = w_m [diag(c)- c c^T/k],
and
    f^T Delta L_m f = (w_m/k) sum_(i<j) c_i c_j (f_i-f_j)^2.
This is the exact Schur complement at the new vertex (pivot w_m k>0). It is positive semidefinite and has rank |{i:c_i>0}|-1 on the old address space. The rank assertion follows by the variance zero condition: f must be constant on the neighbor support. Every formerly nonadjacent pair of distinct fan endpoints acquires a nonzero effective conductance w_m c_i c_j/k.

Examples: m=2 has two channels both ending at 1, so no induced change. A genuine prime m=p>2 has fan endpoints 1,p-1 and induces a conductance w_p/2 between them. It may reinforce an existing edge. For m=6, the actual S, V_2^*, V_3^*, V_6^* fan is (5,3,2,1); the last is a derived 2*3 channel. The exact new old-label clique has all six weights w_6/4, with rank three. This is a load-bearing arithmetic connection created by a hidden activation. It does not require the old labels to be physical points at the historical times named by their integers.

Independent quantum derivation: prepare the normalized conditional fan ray
    |q_m>=k^-1/2 sum_(a in A_m)|a>|j_a>.
For a phase f on the output label, its projective tangent squared is Var_(q_m)(f)=k^-1 sum_i c_i (f_i-mu)^2. Multiplying by w_m k gives EXACTLY the Schur increment. Thus a forward hidden event's reduced spatial response is equal to the virtual FUCC fan's conditional fidelity geometry, on a separating family of phase probes. This is not merely the same scalar at one fitted point. If one forgets the channel mark when distinct branches share a destination, interference can change the probabilities; the mark retention is required.

Successive elimination of a fixed set of hidden vertices commutes because each finite connected graph has positive definite grounded hidden block when the retained boundary is nonempty, and sequential minimizations equal minimization over the product. The induced graph remembers eliminated branches. Do not permanently discard their data and then add a future vertex as if it could no longer connect to a hidden old label. Future attachments require keeping the full graph or a verified sufficient boundary realization. Static response is not a traversable channel; PO-01 and CV-07 remain load-bearing.

## Exact projective curvature of the activation itself

A separate genuine curvature is visible in the family of activation states. Let P be the normalized old coherent ray and Q the normalized new event block in WAVEFRONT.md. They are orthogonal. Put A=T_(m-1)>0, b=(1+k_m)w_m>0 and declare a continuous activation parameter t>=0 plus an independently calibrated relative phase phi. Consider
    |psi(t,phi)>=(sqrt A P+t exp(i phi) sqrt b Q)/sqrt(A+b t^2).
For m>=2, at t=1, phi=0 this is the actual next normalized prefix; t=0 is the previous prefix. The interpolation and phase control are supplied instruments, not a derivation of a physical path from the source. Let r=t sqrt(b/A), z=r exp(i phi). The pure ray quantum geometric tensor is
    Q_ab=<partial_a psi,(I-|psi><psi|)partial_b psi>.
For the chart |psi>=(P+z Q)/sqrt(1+|z|^2), direct differentiation, or project the derivatives of (1,z) before normalization, gives
    ds_FS^2=(dr^2+r^2 dphi^2)/(1+r^2)^2,
    A_B=-i<psi,dpsi>=r^2/(1+r^2) dphi,
    F_B=d A_B=2r/(1+r^2)^2 dr wedge dphi.
Convention: A_B is the real connection as displayed; reversing its sign reverses curvature/loop phase. In Cartesian z=x+i y, metric conformal factor Omega=(1+x^2+y^2)^-2 and curvature K=-(1/(2Omega)) Delta log Omega=4, explicitly. The Berry curvature is 2 dx wedge dy/(1+x^2+y^2)^2. At t=1 the phase circle has holonomy angle (mod 2pi in the convention above)
    integral A_B=2pi b/(A+b)=2pi (1+k_m)w_m/T_m.
In other words the universal projective curvature is nonzero and the actual Gamma wavefront fixes the radius and area of the activation loop. At zero radius holonomy vanishes, but curvature in the Cartesian chart does not. The relative phase must be retained; a single unperturbed one-dimensional path does not operationally determine the two-form. This is not a claim that the arithmetic flat braid acquires nontrivial holonomy under diagonal conjugation.

Important types: AC-03 is a weighted graph stiffness; AC-04 is an observer-induced static coupling; AC-05 is genuine Fubini–Study and Berry curvature on an explicit two-control state family. They are not automatically the same curvature, nor the Lorentzian Riemann/Ricci tensor, nor physical backreaction. The complete Gamma lift S_G,V_p,G and their exact source phase endpoint dressing remain flat on their affine squares. Nontrivial geometry comes from specified state distinguishability, hidden-event minimization and projective reduction. No general spacetime metric has been derived from the activation law alone.
