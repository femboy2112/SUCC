# OP-01–04 — Unit states, reflected spectral functionals and coherent projection

Parent #761 dea76c7754b8c3da4869f2fd80805b5ef2457fe0. The author distinguishes a computational ket |1> from the scalar 1, and proposes that |-1> and |1> may encode one underlying object through opposite observations. This note keeps three types separate: a state label, a spectral exponent, and the scalar obtained by applying a trace. No physical Born law or quantum dynamics for pi is assumed.

## OP-01. Exact relative equivalence of opposite orientations

On H=L²(R/(2pi Z)), let |n>=exp(in theta), n in Z, with Haar-normalized inner product. N=-i d/dtheta has these signed integer eigenvalues. Let R|n>=|-n>. R is a unitary involution, RNR=-N and RN²R=N². Let P1 be the orthogonal projection onto span{|1>,|-1>}. On this two-dimensional subspace |N|=N²=|N|^-2=I. Thus these positive spectral powers give exactly the same unit measurement, not the same signed momentum. For any bounded observable A with RAR=A,
    <1|A|1>=<-1|A|-1>.
This is equality of the two vector states restricted to the fixed observable algebra. They remain distinct on the full algebra (e.g. signed momentum on its domain, or the bounded projection onto |1>). The pushforward of a vector state by R is the opposite oriented state, with all observables transported by conjugation. This is an actual typed observer-relative equivalence, not identification of two orthogonal vectors. It does not say that every scalar evaluating to 1 or -1 belongs to this equivalence class.

For n>0, N on H+ has spectrum n. Its ordinary positive spectral trace is Tr_+ N^-s=zeta(s), Re s>1; on H- use |N|. On the full zero-mode-free circle Tr' |N|^-s=2 zeta(s). At the normalized circumference-one rotor H=-(1/2)d²/dx², eigenvalue 2pi² n², Tr' H^-s=2(2pi²)^-s zeta(2s) in Re s>1/2. Hence Tr' H^-1=zeta(2)/pi²=1/6=-2 zeta(-1). The signed N trace with a symmetric finite spectral cutoff vanishes by orientation pairing; do not substitute the regularized trace of |N| or the positive branch for it. zeta(-1) is not an ordinary expectation of a positive observable.

## OP-02. A genuine common completed spectral object

The heat trace Theta(t)=sum_(n in Z) exp(-pi t n²), t>0, satisfies Theta(t)=t^-1/2 Theta(1/t) by the Fourier transform of the Gaussian and Poisson summation. The completed trace Lambda(s)=pi^-s/2 Gamma(s/2) zeta(s) has the exact continuation
    Lambda(s)=1/(s-1)-1/s
        +(1/2) int_1^infinity (Theta(t)-1)
          [t^(s/2-1)+t^((1-s)/2-1)] dt.
Initially derive by Mellin integration in Re s>1; split at 1 and transport the lower integral by t->1/t using the theta identity. The integral is entire by exponential decay on compact sets of s; the rational terms pay the constant/zero-mode contribution. This displays Lambda(s)=Lambda(1-s) without equating individual signed kets or discarding the zero-mode terms. In particular
    Lambda(-1)=Lambda(2)=pi/6,
    zeta(-1)=-zeta(2)/(2pi²).
These are two encodings of a single COMPLETED scalar spectral function under a declared reflection. The reflection is in s, whereas R acts on n. They are different maps, not an unproved unitary implementation of s->1-s on individual kets. The original BBP germ recovers the classical negative value by #757 RG-04/05; the theta reflection transports it to the inverse quadratic trace. References: NIST DLMF https://dlmf.nist.gov/25.4, https://dlmf.nist.gov/25.6; classical Gaussian Poisson summation. No RH or new global functional equation asserted.

## OP-03. Arithmetic projections give ordinary conditioned spectral states

On H+ define V_p|n>=|pn>, Q_p=I-V_p V_p*. V_p is an isometry, Q_p projects onto p-free positive indices; Q_p commute. For a finite prime set S with M=prod_(p in S)p, Q_S=prod Q_p. Then
    T_S(s)=Tr(Q_S N^-s)=zeta(s) F_S(s),
    F_S(s)=prod_(p in S)(1-p^-s), Re s>1.
Proof by trace summation/inclusion-exclusion, or unique factorization. In particular T_{2,3}(2)=(1-1/4)(1-1/9)zeta(2)=pi²/9. These are precisely the spectral prime deletion factors of #759, expressed as orthogonal projections.

For real s>1 let rho_s=N^-s/zeta(s), a positive trace-one operator (a declared mathematical ensemble, NOT the selected BBP phase). The probability of the outcome Q_S is Tr(Q_S rho_s)=F_S(s). The conditioned state is
    rho_{s,S}=Q_S rho_s Q_S/F_S(s)
             = Q_S N^-s/T_S(s).
The surviving probability of |1> tends to 1 as all primes are tested; its initial probability is 1/zeta(s). If S contains all primes<=P, then surviving n>1 exceed P, so
    ||rho_{s,S}-|1><1|||_1
       =2(1-1/T_S(s)) <= 2 sum_(n>P) n^-s
       <= 2 P^(1-s)/(s-1).
All bounded observables converge to the unit-state expectation; on H- the same statement gives |-1>. On the orientation-symmetric direct sum, without measuring sign, the conditioned limit is the equal mixture of the two unit kets. This implements the author's probabilistic realization without claiming the ensemble is the literal distribution of pi digits. At s=2 the original survival probability is 6/pi². Positivity and trace class are essential; extending rho_s formally to -1 gives negative diagonal weights n/zeta(-1) and is not a probability state.

## OP-04. Reflection must transport the cutoff as well as the value

For each fixed S the continued trace is T_S(s)=F_S(s)zeta(s); let Lambda_S(s)=pi^-s/2 Gamma(s/2) T_S(s). Then
    F_S(1-s) Lambda_S(s)=F_S(s) Lambda_S(1-s).
This meromorphic identity is the coherent finite-cutoff reflection, not Lambda_S(s)=Lambda_S(1-s). At points with nonzero F factors it explicitly gives the transport multiplier. In particular
    T_S(-1) = -[F_S(-1)/F_S(2)] T_S(2)/(2pi²).
The finite deletion spectra are not preserved under the scalar zeta reflection. Dividing by F_S recovers the completed full trace; on the selected rank-one unit projection the ordinary spectral value is 1 at both exponents without any regularization. These are different evaluation protocols.

There is an exact cutoff-energy demonstration using the positive branch heat sum:
    Tr_+(N exp(-tN))=exp(-t)/(1-exp(-t))²=t^-2-1/12+O(t²).
For the deleted spectrum,
    Tr(Q_S N exp(-tN)) =
       sum_(d|M) mu(d)d exp(-td)/(1-exp(-td))²
       = prod_(p in S)(1-1/p)t^-2
           + zeta(-1)prod_(p in S)(1-p) + O_S(t²).
This follows from inclusion-exclusion and the Laurent series of the elementary geometric heat function; it is a finite-part regularization, not a positive trace at t=0. If S grows to all primes FIRST at fixed t>0, dominated convergence yields exp(-t), whose t->0 finite part is 1. If t->0 finite part is taken first at each S, the values are zeta(-1)F_S(-1), with magnitude tending to infinity. The subscript S on the remainder matters. This is the earlier noncommutation expressed as an actual state-selection versus regularization difference. A compatible path history must retain both the projector and the regularization subtraction. No assertion that the underlying states intrinsically disagree.

Status: OP-01–04 exact classical/operator deductions. Source authentication, statistical sampling and analytic regularization remain different operations. The positive conditioned state on the spectral ensemble is not the chronological BBP law. The following operator observer note uses actual source coordinates to address that distinct problem.
