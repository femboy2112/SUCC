# DIAGONALIS — squared-center closure and the binary source discriminator

Author cue: "A: -1/3 -> 4 because 4 = (-2)(-2) / B: -2 -> 4/9 because ((-2)(-1/3))² / C: 1/2 -> 1/4 because divide by 2. Its all 2 / A = beginning, A' = end ... A' = B² / B' = (AB)² / C' = C² / A = (B'^(1/2))/-2 / B = -sqrt(A')". Here A,B,C denote fixed centers, primes denote one-rail-step positive scale factors, not derivatives of the accelerated Collatz map named A elsewhere. This additive note extends DG-26–31, pinned predecessor 31ffe5b9a0194449c88f5739b454cea8c19bb03d, draft PR #900. Read FUCC_ARITHMETIC_SPIRAL.md and DG-22/23/27/28/29. Use the source's original zero, unit and branch labels. All affine claims are algebraic, not new physical dynamics; the arithmetic legal domains are kept separately.

## DG-32 — simultaneous affine conjugation and closure (PROVED LOCAL)

Let I_0(x)=2x, I_1(x)=(2x-1)/3 be the shortened arithmetic inverse branches, F_0(x)=x/2, F_1(x)=(x+1)/2 their chronological readout branches. I_0 and F_0 fix 0, I_1 fixes -1. Define three conjugates:
R_A=I_1 I_0^2 I_1^(-1), R_B=I_0 I_1^2 I_0^(-1), R_C=F_1 F_0^2 F_1^(-1), with composition from right to left.
The centers are A=I_1(0)=-1/3, B=I_0(-1)=-2, C=F_1(0)=1/2. The exact maps are
R_A(x)=4x+1, R_B(x)=(4x-10)/9, R_C(x)=x/4+3/8.
Their positive scale factors A'=4,B'=4/9,C'=1/4 obey the author's identities A'=B^2,B'=(AB)^2,C'=C^2. The exponent two matches the two-clock gap extension in the actual odd inverse rail (DG-26); R_B and R_C are its complementary and observed-chart conjugations (DG-28/29). BC=-1, A'C'=1, B'C'=A^2, B'/A'=A^2. Under the stated signs B<0,A<0,C>0 the reconstruction is unambiguous: B=-sqrt(A'), C=sqrt(C'), A=sqrt(B')/B. In the actual carrier A=1/(1-A')=-1/(2^2-1)=-1/(2+1), and B'=(2/(2+1))^2. These relations do not establish that any arbitrary three affine charts automatically obey the author's closure; it is a special property of this realization.

The two inverse arithmetic slopes are 2 and 2/3. A'B'=(16/9), A'/B'=9, hence the forward paired geometric mean rho=(A'B')^(-1/4)=sqrt(3)/2 and rapidity theta=(log(A'/B'))/4=log(sqrt(3)) in DG-22. The inverse rail scales describe two inserted clocks, not one. The geometric/rapidity laws refer to linear parts, not to the full affine pair.

## DG-33 — fixed-coordinate uniqueness of the 3x+1 source (PROVED LOCAL)

For positive odd a>=3,c>=1 consider shortened T_(a,c) with even branch x/2 and odd branch (ax+c)/2. These are legitimate Z_2 parity branches; inverse I_0=2x and I_1=(2x-c)/a. The same three affine conjugations give
A=-c/a, B=-2c/(a-2), C=1/2;
A'=4, B'=4/a^2, C'=1/4.
The I_1 fixed point is -c/(a-2); conjugation transports it by I_0. The full R_A=4x+3c/a and R_B=(4x-2c(a+2))/a^2. This describes the virtual affine maps for all a,c; extending an actual positive integer gap by two clocks need not preserve legality for general a.

A'=B^2 iff c=a-2. Under that identity B=-2, so B'=(AB)^2 iff c^2=1, hence c=1,a=3. Conversely these values satisfy the closure. This is a source-parameter identification theorem under the declared coordinate gauge, not a characterization invariant under arbitrary conjugation. For instance scaling x by the odd integer c conjugates T_(3,1) to T_(3,c) on Z_2; but that changes the arithmetic unit and the positive integer marked source. The same parity and linear spectra are compatible with different additive sources. In the native gauge T_(3,3), T_(3,5) fail both identities; T_(5,3) satisfies the first only. Both T_(3,3) and T_(3,5) have the positive cycles c -> 2c -> c, disjoint from 1. The closure rejects these concrete hostile controls, unlike the bare linear scale or two-fiber geometry. It does not prove all actual T_(3,1) orbits terminate. It is an exact discriminator for the parametric rivals, not proof of uniqueness among all possible nonlinear carriers.

## DG-34 — symbolic radix and literal displacement (PROVED LOCAL)

For integers q>=2,a>q,c>=1, take the formal affine I_0=qx,I_1=(qx-c)/a and F_0=x/q,F_1=(x+1)/q. They need not constitute a complete arithmetic or parity map for q>2; the following are affine identities only. Then
A=-c/a, B=-qc/(a-q), C=1/q,
A'=q^2, B'=q^2/a^2, C'=q^(-2).
The first squared-center closure gives c=a-q; the second gives c=1 and a=q+1. Thus these two identities alone allow every q>=2 with a=q+1,c=1; they do NOT select q=2. Add the explicit condition that the A-rail displacement equals the literal unshortened odd source signal, as an affine identity in x:
R_A(x)-x = ax+c.
Since R_A(x)=q^2 x+(q^2-1)c/a, its displacement is (q^2-1)(ax+c)/a. The literal-displacement condition is precisely a=q^2-1. Together with closure this yields q+1=q^2-1, hence q=2, a=3,c=1 in the stated domain. Conversely the binary genuine source satisfies all three. This third condition is an additional author-inspired normalization, not a consequence of the first two. It ties the chosen rail step to the actual unshortened odd signal; the reference integer unit cannot be changed silently. For the actual source R_A-Id=3x+1 and the shortened odd branch is C*(R_A-Id). On an authenticated rail this displacement also equals 2^k y for the actual endpoint y and gap k. This is a stronger exact source relationship than merely matching eigenvalues.

## DG-35 — noncommuting square and additive signal (PROVED LOCAL)

Use commutator convention [I_0,I_1]=I_0 I_1 (I_1 I_0)^(-1). For general binary a,c,
I_0 I_1(x)=(4x-2c)/a,
I_1 I_0(x)=(4x-c)/a,
so [I_0,I_1](x)=x-c/a=x+A.
The center A is exactly the translation of the arithmetic affine commutator. In the observed real chart, [F_0,F_1](x)=x-1/4=x-C'. These are virtual affine group identities with explicit orientation and common chart, not claims that inverses of arbitrary positive-integer steps are legal or that the real factor intertwines inverse maps on all real arguments. For T_(3,1), the arithmetic translation is -1/3, and with a fixed unit the full additive signal is recoverable from A and a. In particular a finite commuting square must not be asserted just because the two individual linear maps commute. A source-independent cosine character or a linear spectrum that forgets A loses this additive discriminator.

## DG-36 — two-place spiral pair separation (PROVED LOCAL)

For actual positive odd endpoint y coprime to 3, take the eligible odd inverse rail x_t=(2^(k0+2t)y-1)/3. For t<u, let k=k0+2t, d=u-t. Then
x_u-x_t=2^k y (4^d-1)/3.
Since y odd and coprime to 3 and 4^d-1 odd, DG-27's elementary lifting identity implies
v_2(x_u-x_t)=k, v_3(x_u-x_t)=v_3(d).
By DG-08 the common chronological parity prefix has length exactly k; after k shortened clocks x_t reaches the odd y while x_u still has even parity (in fact its state there is 4^d y). Thus binary discrimination records the smaller absolute rail clock, whereas ternary discrimination records the relative rail-index separation. The real readout difference from DG-28 is
C_read(x_t)-C_read(x_u)=C_read(y) 2^(-k)(1-4^(-d)).
Here C_read denotes the chronological readout, not the fixed center C=1/2. Since d>=1 and 1/2<=C_read(y)<=1, the ratio of this absolute real difference to |x_u-x_t|_2 lies in [3/8,1]. The real readout is therefore bi-Lipschitz on any such rail relative to the restricted binary causal metric, uniformly in y. This is a quantitative form of reciprocal discrimination, not a statement that the full Z_2 readout is bi-Lipschitz into the circle.

Removing the two local factors from the real arithmetic separation yields the exact positive integer residual
(x_u-x_t) |x_u-x_t|_2 |x_u-x_t|_3 = y (4^d-1)/3^(1+v_3(d)).
It is coprime to 6. The residual retains the endpoint y and the complementary prime content of the rail difference. It is not identically one; e.g. y=1,d=2 gives 5. Thus "all 2" refers to the generator and closure, not to all arithmetic prime content. The ternary phase is induced by 4=2^2=1 mod 3, with v_3(4-1)=1; additional primes enter the differences. No physical information or energy conservation claim follows from this local product identity.

## DG-37 — research verdict and next probe (OPEN)

The author's center/scale identities survive exactly and select the marked source within explicit affine families. They distinguish the prior additive mutants because the centers retain the affine signal. This is a substantive improvement on the slope-only controls, but identification is not a global dynamical theorem. A fixed coordinate, chosen pair of conjugations and literal displacement must be retained; free coordinate normalization can erase the discriminator. The next target is a selected-history constraint that uses the commutator/center together with the complementary-prime residual and the exact odd-return integer gates of DG-30. Any proposed uniform coverage or descent proof must survive translated/scaled controls, preserve real positivity and integer legality, and pay for chronological offsets rather than replacing them with the commuting linear product. For BBP, the authenticated source must produce the actual selected mixed-place observations; an arbitrary binary tape or freely chosen 3-adic lift can reproduce the finite geometric charts. Collatz and pi-normality remain OPEN.

## Validation receipts

Executed spiral_closure_probe.mjs in JS BigInt exact rational arithmetic: 992 odd binary parameter pairs (a=3..63 odd,c=1..63 odd), 1,984 transported-center checks, 992 arithmetic commutator checks, exactly one full closure match (3,1). Also 774 actual inverse-rail displacement checks, 6,579 pair comparisons of binary and ternary valuations, direct common-prefix replay and residual identity. The observed readout commutator and C-rail affine map checked exactly. Executed radix_closure_probe.mjs: 78,368 integer parameter triples (q=2..32,a=q+1..96,c=1..32), 31 squared-center matches, 256 literal-displacement matches, precisely one intersection (2,3,1). Algebraic proofs above extend beyond the tested ranges. Both scripts committed; no independent human referee. Full checkout/root/provenance/observer/ordinal/Lean validation and hosted CI not verified. No core/main/ledger changes, merge or release. No claim of physical geometry or open-problem resolution.
