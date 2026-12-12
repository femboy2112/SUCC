# DY-01/02/05 — Arithmetic frame, holonomy and the unitary boundary

## DY-01. The sheet of laws, not two independent tangents on N

On the orientation-preserving real affine group G={(a,c):a>0,c real}, (a,c)(b,d)=(ab,ad+c) acts on n by a n+c. Actual increasing address maps S_s=(1,s), V_p=(p,0), s>=0,p>=1, satisfy V_p S_s=S_(ps) V_p. Integer generators are restrictions of the chosen real Lie-group completion. Left multiplication flows are S_s(a,c)=(a,c+s), V_exp(t)(a,c)=(exp(t)a,exp(t)c). In coordinates lambda=log a,c, their infinitesimal generators are

    e_S=partial_c, e_F=partial_lambda+c partial_c,
    [e_F,e_S]=-e_S.

These are right-invariant vector fields (their flows act by left multiplication). They project under evaluation n=a n0+c to derivative 1 and n, respectively; on the line these projected vectors are collinear. The two-dimensional sheet records the transformations, not only their value at one n0. Evaluation can forget distinctions; the full solenoidal carrier is not identified with this Lie group. Real dilation by arbitrary a is not defined on the compact radix solenoid merely by analogy.

Set x=c/a. Then e_S=a^-1 partial_x, e_F=a partial_a, dual one-forms omega_S=a dx=dc-c d lambda, omega_F=d lambda. Both are right invariant under (a,c)->(a a0,c+a c0). Direct differentiation yields

    d omega_S=omega_F wedge omega_S, d omega_F=0.

Declare e_S and e_F future null, g(e_S,e_F)=-1. The unique symmetric metric satisfying these normalizations is

    g_arith=-(omega_S tensor omega_F+omega_F tensor omega_S)
           =-2 dx da.

It is flat on the half-plane a>0, with future order given by both x and a nondecreasing. For alpha,beta>0, alpha e_S+beta e_F is timelike, squared length -2 alpha beta; the difference of the two normalized directions is spacelike. Distinct null directions are NOT mutually orthogonal in Lorentzian signature. Ordinary orthogonality can instead hold in a positive target metric. Flat affine group metrics are classical (Aubert–Medina, Tohoku Math J 55 (2003) 487–506, https://doi.org/10.2748/tmj/1113247126); here the normalization is chosen from the SUCC/FUCC frame. Noncommutation of a frame does not imply nonzero Riemann curvature. The patch a>0 has a coordinate boundary and is not complete Minkowski space, nor is that boundary a demonstrated event horizon. Along an elementary left dilation a evolves exponentially in its group parameter, not affine null time. No physical spacetime or source-derived metric asserted.

## DY-02. A minimal invariant phase connection

Adjoin a circle coordinate theta (or real lift), parameter beta real, and eta=d theta+beta omega_S. Among constant-coefficient right-invariant one-forms on the base, adding gamma omega_F is a pure gauge gamma d lambda; beta remains a model choice. Curvature d eta=beta omega_F wedge omega_S. This is curvature of a phase connection, not curvature of g_arith. Along a one-dimensional prescribed base path the positive kinetic term eta(dot)^2/2 has cyclic theta; choosing zero conjugate charge gives exact horizontal transport theta'=-beta omega_S(dot). This does not make the prescribed arithmetic path a geodesic of the full physical matter action.

For paths gamma_1=S_s then V_p, gamma_2=V_p then S_(ps), the endpoints agree. omega_S on e_S is one, on e_F zero, so integrals s and ps. Relative horizontal theta lift is beta(p-1)s modulo 2pi. Equivalently integrate d omega_S over their oriented rectangle (sign fixed by path order). This is exact path dependence of an extra mark, not failure of the bare braid. It holds from every base point. At p=16,s=1, beta=pi/30 gives relative quarter-turn; beta not derived. Phase wrapping can alias different loops, a bank or retained real lift may be necessary.

To represent the chiral phase, choose a two-dimensional code spanned by |+>_S|->_F and |->_S|+>_F with Z=diag(1,-1). It may be a selected pair of opposite Fourier orientations, or two explicitly chosen nonzero opposite modular-energy matrix-unit vectors in the finite Gamma space of GE-05 (not the diagonal zero modular ground). Let

    Psi(theta)=exp(-i theta Z)(|+ , ->+|- , +>)/sqrt(2).
    D Psi=(d-i beta omega_S Z)Psi=-i Z Psi eta.

Then <Psi|D Psi>=0 and ||D Psi||²=eta². The phase is retained coherently; theta=pi/2 implements -i Z on this code, as for the Fourier Hilbert transform on its opposite frequencies. This is a specified chiral gate generator; no universal physical implementation of the weighted Gamma transpose or antiunitary modular conjugation. The entangled ray is a representation of classical sigma-model target coordinates in the action below, not a quantum matter state solving semiclassical Einstein equations. Local unitary rotations of this code do not signal to a remote party.

Literal BBP interval maps are affine in the unwrapped U, with r(n) from the four signed poles and b=16:
    F_(n,m)=(b^(m-n), c_nm), c_nm=sum_(j=n+1)^m b^(m-j) r(j).
Fine implementation of the interval: each tick V_b then S_(r(j)); compressed implementation V_(b^(m-n)) then S_(c_nm). Both give the exact same U_m for any seed. The omega_S integrals are sum r(j) and c_nm. Thus fine-minus-compressed phase is beta(c_nm-sum r(j)), strictly positive as an unwrapped coefficient when beta>0 and m>=n+2 since all original r(j)>0. Actual rational replay through 24; no fitted winding phases. Critical hostile control: this holonomy depends on forcing and marked law path, NOT the initial seed or its empirical statistics. Same forcing plus wrong seed has the same shortcut mark. If beta=0 or one retains only endpoints, no distinction. No proof that the geometric phase costs energy merely by existing; DY-03/04 supply a separate stress mechanism.

## DY-05. A representation of both generators does not automatically implement a finite physical talisman

On L²(R,dz), the affine half-density action is
    U(a,c) f(z)=a^-1/2 f((z-c)/a).
Change of variable proves unitarity and group law U(a,c)U(b,d)=U(ab,ad+c). On Fourier transforms (angular wave-number convention) U acts by sqrt(a) exp(-ikc) fhat(a k). Thus positive dilation and translation preserve frequency sign; the real-line Hilbert transform -i sgn(k) commutes with both. Parity reverses translation and frequency sign, preserves positive dilation. This is a precise simultaneous representation of the two arithmetic directions and chirality on the REAL LINE. It is not the circle Hilbert transform lifted without boundary conditions, nor a solenoid/finite Gamma identity. The self-adjoint translation generator P and dilation generator K generate the groups; on smooth compactly supported test functions [K,P]=iP in hbar=1 units, with K=-i(z d/dz+1/2). U(p,0) exp(-isP) U(p,0)^*=exp(-ipsP). Differentiating on the domain gives U(p,0) P U(p,0)^*=pP.

If P were bounded and V unitary with V P V*=pP for p>1, operator norm equality forces P=0. More quantitatively ||V P V*-pP||>=(p-1)||P|| by reverse triangle. In particular a nontrivial continuous translation generator and exact dilation cannot live in a finite-dimensional unitary register with this relation. No claim of a universal finite computation lower bound. For discrete finite-dimensional unitary S,V with V S V*=S^p, the finite set of S eigenvalues is permuted by z->z^p; each eigenvalue then has finite order coprime to p (some z^(p^r)=z). Exact finite binary-order translation modes cannot survive an invertible doubling gate of this fixed type. If such gates exist for every prime p on the same finite S, its spectrum is only 1, hence S=I. Odd conductor permutations with a coprime p are allowed; growing registers, retained history and projective limits evade the fixed-register theorem. This is why arithmetic frame + exact all-aperture physical gates require a resource contract.

A connection obtained just by differentiating U, D=d-(dU)U^-1 on a common smooth-vector domain, is pure gauge: D(U psi)=U d psi. A covariant kinetic norm using this connection becomes the uncoupled norm after the frame transformation. It creates no gauge-invariant holonomy or forced stress by itself. The beta connection in DY-02 is nonflat and is additional physical/model structure; it cannot be claimed as a consequence of merely applying the exact bare affine representation. The weighted Gamma transpose of GE-05 is also not an ordinary bounded unitary on all operators (condition number grows). Finite protected code, paid dilation and actual marked phase access remain necessary.