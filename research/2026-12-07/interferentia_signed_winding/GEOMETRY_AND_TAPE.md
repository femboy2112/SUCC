# SW-01–03 — The retained geometric winding and the authentic integer tape

Parent #734 at 239d287addf6b63b60ba91e1c8c157ed3982f6c1. Authorial question: the retained-zero construction must become a constraint on the selected arithmetic execution, not merely identify the source. Gemini's supplied A=B=0, C=1, D-free construction is used as motivation. Read #734 RZ-01–08, #728 ST-01–05, #723 LD-04–08, #708 MP-01–07, #726 AE-07; parallel #732 (f59125c655360ce86ccfdf6a609565835bd770ec) and #735 (048f076540c5e48f0eb65b7f7dab377b1f9f433d) are read-only donors, not integrated. Preserve the literal original P and zero seed. Classical Cayley parameterization and Fourier/dynamical facts are not claimed as new.

## SW-01. One generator, two genuinely different dynamics

In the supplied notation A=B=0 and C=1 fix the numerical identities and scale; D is a free parameter. With the ambient algebra/order/completion operations already permitted, the successor n->n+1 generates N. This does not construct the ambient real field from four independent parameters: A and B have the same scalar value, and the field/completion operations are part of the stated language.

Set J=[[0,-1],[1,0]], so J^2=-I. On projective real slope D=a/b, the rational Cayley point is
    C(D)=(b^2-a^2+2iab)/(a^2+b^2).
The projective point [1:0] maps to -1. Products of Cayley points correspond exactly to
    [a:b] (+) [c:d]=[ad+bc:bd-ac].
The pair is never simultaneously zero for nonzero real input pairs; the second coordinate may vanish, which is the actual antipodal seam. In matrix form this is (I+DJ)(I-DJ)^(-1). At D=0 its value is I and its first derivative is 2J. The oriented derivative is retained information at a zero displacement. The ordinary product J*0 itself remains zero. This is the declared germ instrument, not a new definition of the older SUCC objects.

The continuous flow X'(t)=omega J X(t) preserves the unit radius since J^T=-J. For omega=1 the unit-speed positive turn has period 2*pi. The rational Cayley step D=1 instead gives i, of order four; D is a slope, not the angular velocity or an angle in radians. These are different uses of Gemini's free generator. See classical rational circle parameterization, https://mathworld.wolfram.com/Circle.html . The exact finite group and seam tests are in geometry_probe.js.

## SW-02. Infinite monodromy of the arithmetic winding character

Write b=16, e(t)=exp(2*pi*i*t), x=pi/16. Inherited #707/#734:
    P(t)=4-2t^3-t^4-t^5,
    Z(t)=8-8t-4t^2-8t^3-2t^4-2t^5+t^6,
    C_0(t)=(1+i(t-1))/(1-i(t-1)),
    L(t)=(2-t^2)/(t^2-2t+2),
    P/(16-t^8)=(1/(8i)) (C_0'/C_0)+(1/8) (L'/L),
    Z/(16-t^8)=(1/2) (L'/L).
On t in [0,1], L>0 and L(0)=L(1)=1. The normalized angular path z(t)=i C_0(t) goes from 1 to i through the positive quarter-turn; its derivative of angle is 2/[1+(t-1)^2]>0. Its lifted complex logarithm l therefore ends at i*pi/2. The radial log returns to zero, and the source period is x=l/(8i). This is exactly the original period construction, with the orientation supplied, not a generic circle path fitted to a numerical pi.

Under a geometric loop the lift changes l->l+2*pi*i*k, k in Z. For the arithmetic character of this lifted period,
    e(h l/(8i))=exp((pi*h/4) l),
the corresponding branch multiplier is
    e((pi*h/4) k).
For nonzero integer h this multiplier has infinite order by irrationality of pi. In particular no function on a finite-sheeted algebraic covering of the punctured complex plane can agree with this branch expression on ALL continuations of a regular open patch. Indeed a nonzero polynomial relation over C(z) would, at a regular z, admit only finitely many branch values, whereas repeated continuation along the loop gives infinitely many distinct values. Even retaining the winding modulo a fixed integer M>0 does not suffice to recover all possible arithmetic characters: the values on k0+M Z are dense by the ordinary irrational-rotation geometric sum. This is an observation-fiber obstruction, not a construction of new exact BBP source rows or a lower bound on every algorithm computing pi.

For the actual radix observation, the lift is repeated b^n times. Its geometric endpoint is i^(b^n)=1 for n>=1, and the retained integer winding is
    w_n=b^n/4,   b^n x=(pi/4) w_n.
The angular quotient is a constant report, but the arithmetic character e((h*pi/4) w_n) is precisely the selected digit mode. The winding has a simple exact integer program w_(n+1)=16 w_n. The question is not whether the irrational additive rotation k->k+1 of (pi/4)k modulo one equidistributes (it does), but whether its restriction to these exponential winding indices equidistributes. No ergodicity of one action is attributed to the other.

There is a genuine positive joint result for the ADDITIVE winding clock. Let X_i(n) be any fixed finite bank of the literal prime-power-address return atoms of #723 LD-04, on its stride-four shell. Then
    (X_1(n),...,X_m(n), {n*pi/4})
has empirical Haar limit on T^(m+1), unconditioned on the growing address labels. For a mixed integer character with nonzero atom frequency vector, apply LD-05 on each actual address fiber: the extra term k*n*pi/4 is linear in the fiber progression parameter and does not change the nondegenerate degree-(m+1) leading coefficient. Average the resulting saving over fibers. If only the winding frequency is nonzero, the sum on n=0 mod4 is a geometric progression of ratio e(k*pi)!=1, so its normalized mean is O_k(1/B). Weyl's criterion proves the claim. No assertion is made that the pure additive mode mixes uniformly on the growing address fibers themselves. This construction uses genuine source-address atoms, but it does not substitute the additive clock n for the selected exponential winding w_n.

## SW-03. The actual signed integer carry tape and return borrow

For W=P+mu Z, with any FIXED rational mu, the genuine zero-seeded recurrence is
    U^W_0=0, U^W_(n+1)=b U^W_n+r_W(n+1).
It computes the same completed endpoint x, by I(Z)=0, with exact binary zero anchor by BP-02. The two retained reciprocal jet reports are (-mu,1+6mu); the angular normalization J''+6J'=1 is retained, whereas the full normalization J'=0 would require mu=0. In the later moving-shell family mu is fixed for the ENTIRE history at each chosen shell, never silently changed within one run. At every dyadic block rank the row is S_k(P+mu Z) by #734 RZ-08.

Use the completed prefix integer J_n=floor(b^n x), raw winding M^W_n=floor U^W_n, and signed seam s^W_n=J_n-M^W_n. The authentic digit and raw affine carry are
    d_(n+1)=J_(n+1)-b J_n in {0,...,b-1},
    c^W_(n+1)=M^W_(n+1)-b M^W_n.
Exactly
    d_(n+1)=c^W_(n+1)+s^W_(n+1)-b s^W_n.              (SW-1)
This extends the original one-bit seam of #728: for arbitrary signed mu there is no general one-bit bound on s^W_n. The finite calibration includes negative seams and a positive seam of size two. The real tail of W is T^P+mu T^Z; a late shell with |mu|=o(B) gives absolute tail o(1), so then s^W_n is in {-1,0,1}. Exact carries are not inferred from this error alone.

Fix d=16 and denote the completed return R_n=frac((b^d-1)b^n x), z_n=frac(b^n x). The exact length-r base-b word of R_n is
    C_(n,r) = floor(b^r R_n)
            = [J_(n+d+r)-J_(n+r)
                - 1_{z_(n+d+r)<z_(n+r)}]_(b^r).         (SW-2)
Indeed the difference of the two unwrapped completed prefix integers must be corrected by the floor of the difference of their fractional parts. The borrow is an essential signed boundary report. The geometry probe obtains certified original prefixes from 160 positive BBP terms and the monotone tail, not from a numerical pi digit file, and finds genuine omitted-borrow discrepancies. This supplies an actual port from the authenticated source, through the winding and the carry tape, to the digit-word reports. It does not bound their statistical occupancy.

For raw return D^P_n=U^P_(n+d)-U^P_n we have D^P_n=(b^d-1)b^n x+T^P_n-T^P_(n+d). The positive original source gives the uniform signed error O_d(n^-3), as in #704/#723. Thus at a growing bin count q=o(B^3) each raw bin admits at most three completed bins and conversely on B<=n<2B; the resulting entropy discrepancy is at most log 3. This is a paid link between the signed winding observer and actual tape, rather than an identification of real and binary arithmetic digits.

Status: SW-01–03 are exact scoped geometry, carry and distribution deductions for the stated readouts; no world-priority or selected pi normality claim. The additive-winding theorem is a direct use of the earlier source-atom Weyl proof. The selected exponential-winding estimate remains open.

