# OP-05–08 — One Hilbert space for the observer's signed energies

Use circumference-one circle, e_h(x)=exp(2pi i h x), H=-(1/2)d²/dx² on the zero-mean subspace. Write lambda for Haar. For a real finite signed measure sigma of mass zero define Psi(sigma)_h=hat sigma(h)/(sqrt(2) pi |h|) for h!=0, with hat sigma(h)=int exp(-2pi i h x)d sigma(x). Summability of h^-2 ensures this is in ell² even for atomic measures. The amplitude of a probability mu is Psi(mu-lambda). All the operations below are classical Fourier/Green operators; no physical quantization is assumed.

## OP-05. Exact inverse Hamiltonian and variational principle

Write b(t)=B_2({t})={t}²-{t}+1/6. Its absolutely convergent Fourier series has zero constant and coefficients 1/(2pi² h²), h!=0 (DLMF 24.8). In distributions H b=delta_0-1. Thus
    J(sigma)=int int b(x-y)d sigma(x)d sigma(y)=||Psi(sigma)||².
With u=b*sigma, mean zero, Hu=sigma; u belongs to H¹(T) by the coefficient formula. Hence
    J(sigma)= (1/2) int |u'|²
             =sup_(f real H¹, mean zero) [2 int f d sigma -(1/2)int |f'|²].
The supremum is attained by u: subtract the Dirichlet square (1/2)int |f'-u'|². Pairings with measures are valid since H¹ on the circle has continuous representatives. Thus J is a positive inverse-Hamiltonian form on a distribution, not the expected physical kinetic energy of an L² quantum state. The two paths of #761 have amplitudes whose squared difference is J_B; their interference is the ordinary Hilbert inner product.

## OP-06. Cumulative field and exact transport cost

Let F(t)=sigma([0,t]) on 0<=t<1, defined almost everywhere; its periodic distributional derivative is sigma since sigma(T)=0. If Fbar=int F, then u'=-2(F-Fbar) by the Poisson equation and periodicity. Consequently
    J(sigma)=2 int_0^1 (F-Fbar)².
For an empirical signed cloud, sort the rational coordinates, coalesce equal points, update cumulative signed mass c at each cut and integrate c and c² over the gaps. If all atom positions are X/D and all weights w/N, put A=sum gap_integer*c, B=sum gap_integer*c². Then J=2(DB-A²)/(D²N²). This gives exact O(N log N) comparisons/arithmetic operations, not bit complexity. It includes the seam and duplicate points and is independently checked against pair sums.

For sigma=mu-nu with both probabilities, the circle W1 transport distance is
    W1(mu,nu)=inf_a int |F-a|.
Proof by the dual Lipschitz formula: integration by parts pairs sigma with -f' F, and the allowed derivatives have modulus<=1 and mean zero. The optimizer over them is a sign of F minus a median, with its values on the median level chosen to balance the mean; its periodic primitive is Lipschitz. Consequently
    2 W1² <= J <= 2 W1.
For the lower bound use a=Fbar and Cauchy–Schwarz. For the upper use the minimizing median and the fact that the essential oscillation of F is at most one (every circle interval has signed mass between -1 and 1, and the total positive mass is <=1). Mean minimizes L²; |F-median|²<=|F-median|. For any specified coupling of mu,nu, W1 is at most its mean circular distance. More precisely for paired atom transport the atomic amplitude distance squared is 2d(1-d), d=||x-y||_T; Jensen for the Hilbert norm bounds J by the average of these quantities. For a shift of a B-clock shell by r<=B only r observations are replaced, so its amplitude distance is at most r/(sqrt(2)B), the maximal two-atom amplitude distance times replaced mass. These are paid deterministic error bounds; no independence.

## OP-07. Radix adjoints and a stable projection onto invariant amplitudes

Define V_m on nonzero Fourier index space by V_m|h>=|mh> (integer m>=2), with orthogonal range projector V_m V_m*. The pushforward by x->mx corresponds exactly to A_m=m V_m* on amplitudes: Psi((T_m)_*sigma)_h=m Psi(sigma)_(mh). Its adjoint is not the pushforward and A_m is not unitary. Its norm is m, so J after dilation costs at most m². Rotation of measures corresponds to a unitary diagonal phase. For translation by 1/m let W be that unitary; the primitive signed tent of #749 equals
    E_m(mu)=<Psi(mu-lambda), O_m Psi(mu-lambda)>,
    O_m=m²(I-(W+W*)/2)
       =(m²/2)(I-W)*(I-W).
This follows mode by mode from the Bernoulli finite difference, or its Fourier formula; O_m is positive, bounded by 2m², and its kernel is the m-divisible frequency range. In particular with Q_m=I-V_mV_m*,
    2m² sin²(pi/m) Q_m <= O_m <= 2m² Q_m.
No projector erases the unknown selected amplitude by assumption.

Decompose each nonzero h uniquely as h=m^r k with m not dividing k. The invariant amplitudes satisfying A_m psi=psi have ladder entries psi_(m^r k)=m^-r psi_k. The orthogonal projection P onto ker(A_m-I) exists; on each ladder its normalized basis is proportional to (1,m^-1,m^-2,...). More quantitatively define L psi by preserving root entries psi_k and imposing this ladder. Put d=(A_m-I)psi. Then the error on each ladder obeys e_0=0, e_(r+1)=m^-1(e_r+d_r). The triangle inequality for shifted sequences (or Young's convolution inequality) gives
    ||psi-L psi|| <= ||d||/(m-1).
This also bounds distance to the orthogonal fixed-space projection. Since ||L psi||²=(1-m^-2)^-1 ||Q_m psi||²,
    ||psi|| <= [E_m/(2(m²-1)sin²(pi/m))]^1/2 + ||d||/(m-1).
For exact invariance the primitive hard projection carries fraction 1-m^-2 of the Green energy. This is a quantitative stable recovery of total observer discrepancy from the original primitive tent and a paid chronological invariance defect, not merely a weak-limit equivalence. For the actual X of #758, X_(k+1)-16X_k=I_(k+1)-I_k exactly, so OP-06 gives ||d||=O(B^-1/8)+O(B^-1) using the inherited innovation variation O(B^-1/4). For the original raw four-pole U phase the corresponding local tail is O(B^-2), giving ||d||=O(B^-1). These are different authenticated readout charts.

## OP-08. Heisenberg transport and the noncommuting innovation probes

For any measurable carrier map T, int f d(T_*mu)=int (f o T)dmu. This pushforward/pullback identity is the mathematical counterpart of state/test duality. It does not make the projected noninvertible radix map unitary. For the actual limiting observer with innovation I Haar, g_h(i)=E[e(hX)|I=i] belongs to L²(Haar), norm<=1. Let P_I=-i d/di on periodic H¹ and M_l f=e(l i) f for integer l. Then [P_I,M_l]=2pi l M_l on this domain. These are the modulation probes in the #761 Bessel argument. Under exact conditional radix invariance g_(16^r h)=g_h, the transported observations at innovation frequencies c16^r h are genuinely orthogonal tests of the SAME bounded function. They are not independent quantum events, and no uncertainty-principle statement or physical back-action is needed. See SHUFFLE_BUDGET.md for the joint quantitative budget, including the actual source estimates and the still-open selected scalar comparison.

Status: OP-05–08 paper deductions, classical Fourier and optimal-transport duality inputs. Exact finite calibration in probe.js and independent.py. Full source asymptotics of the named donors inherited, not newly re-proved.
