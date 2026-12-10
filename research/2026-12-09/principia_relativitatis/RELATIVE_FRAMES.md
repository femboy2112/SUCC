# RV-07–08. Relative Lorentz frames of the scalar shuffle

Pinned donors: #758 OBSERVER_INFORMATION (54341a59a9de6c85453c936c9d4425e6b32cd351), #761 SCALAR_SHUFFLE (dea76c7754b8c3da4869f2fd80805b5ef2457fe0), #766 Oily clock and Weyl metrology (d32a9c22f8e81d7ada284b404fa03ee9060b0cf0). The following is a mathematical lift on unwrapped coordinates; it is not an assertion of physical relativity or a Lorentz action on a torus lattice.

## RV-07. The obstruction in 1+1, the exact 2+1 lift

Write b=16, X=(b-1)Y+I on the unwrapped plane (the original moment readouts are rational). Let S(Y,I)=(bY+I,I) and A_a(Y,I)=(aY,I) for a>1. In coordinates (u,x)=(I,X), S:(u,x)->(u,bx), A_a:(u,x)->(u,ax-(a-1)u). If a common nondegenerate symmetric quadratic form were conformally preserved by S with positive factor, taking determinants forces factor b, and comparison of coefficients forces the form to be a nonzero multiple of ux. But A_a changes ux to a ux-(a-1)u^2. Hence no common nondegenerate 1+1 conformal Lorentz form exists on these two coordinates. Merely assigning a boost matrix to the two existing charts is not valid.

Add a third unwrapped coordinate v and use Q(u,x,v)=uv-x^2=(T^2-Z^2-x^2), T=(u+v)/2, Z=(v-u)/2. Let
    D_lambda(u,x,v)=(u/lambda,x,lambda*v),
    M_lambda=lambda D_lambda= (u,lambda*x,lambda^2*v),
    N_c(u,x,v)=(u,x+c*u,v+2c*x+c^2*u).
D_lambda (lambda>0) and N_c preserve Q exactly; M_lambda scales Q by lambda^2. D_lambda is a genuine light-cone Lorentz boost of rapidity log lambda; N_c is a unipotent null rotation (its action fixes the null direction along v). They obey M_lambda N_c M_lambda^-1=N_(lambda*c), N_c N_d=N_(c+d). Lift S to M_b and A_a to N_(1-a) M_a. Then
    S A_a=N_(-b(a-1)) M_(ab),
    A_a S=N_(-(a-1)) M_(ab),
    A_a S=N_((a-1)(b-1)) S A_a.                     (RV-HOLONOMY)
Both paths scale Q by (ab)^2, and their common similarity scale can be stripped off to obtain actual Lorentz transformations. The relative holonomy is an exact null rotation, not a generic difference of frequencies. For b=16,a=3 its parameter is 30. The extra coordinate v is a lift variable, not a measured physical momentum; any choice gives the same projected identity, and a null-cone lift Q=0 can be used on u!=0. The algebra does not require such a division at u=0.

To observe the two paths using the same scalar projection take
    L_a=(x+b(a-1)u)/a
        = ((b-1)/a)Y+[b-(b-1)/a]I.
When integer a divides b-1, this readout is well-defined modulo one on the ORIGINAL (Y,I) torus. The lifted v is not taken modulo one and the noninteger boost is not claimed to descend to the torus. Then exactly
    L_a(S A_a)=bX,
    L_a(A_a S)=bX+((a-1)(b-1)/a) I.
For a=3,5,15 the relative scalar coefficients are c=10,12,14 respectively. The original TS-06 pair is a=3. Their equality in law remains a selected-source question. A lock X=0, I Haar satisfies all the same affine dynamics and unit marginal, yet gives first readout delta_0 and second Haar for each nonzero integer c. Every valid Lorentz identity still holds in that control. This disproves deducing statistical covariance from the group law.

## RV-08. A three-frame Bessel budget on the actual observer

On actual moment-shell rational data X_k,I_k, use the inherited exact recursion X_(k+1)-b X_k=I_(k+1)-I_k modulo one, v_B=max circle distance of adjacent I_k over B..2B+R, v_B->0, and asymptotic Haar I on the shells (#758). Set W_B(h)=mean e(h X_k), C_B(h,l)=mean e(h X_k+l I_k), and
    Delta_c,B(q)=mean [e(q b X_k)-e(q(b X_k+c I_k))],
    c in {10,12,14}.
For each fixed R>=1 and 0<=j<R, by the exact same radix reindexing as TS-07,
    |Delta_c,B(b^j h)-(W_B(h)-C_B(h,c b^j h))|
       <=4(j+1)/B +2pi[2|h|(b^(j+1)-1)/(b-1)+|c b^j h|(j+1)]v_B.
Call the maximum epsilon_B. This follows by telescoping the recurrence to clock k+j+1, paying each shifted shell boundary, then replacing I at its old clock by the later I using the triangle inequality. No fast-clock approximation of unwrapped integers.

The m=3R innovation frequencies l=c b^j h are all distinct for fixed h!=0 (ratios of 10,12,14 are not powers of b). Let eta_B be the maximum absolute empirical innovation character at their nonzero differences (zero if the set has size one). By Haar, eta_B->0 at fixed R,h. The Gram row-sum bound for the m unit innovation vectors and Cauchy/Bessel give sum_l |C_B(h,l)|^2<=1+(m-1)eta_B. The Euclidean triangle inequality across the frame bank now gives
    |W_B(h)| <= (m^-1 sum_(c,j)|Delta_c,B(b^j h)|^2)^(1/2)
                    +epsilon_B + sqrt((1+(m-1)eta_B)/m).             (RV-FRAME)
This is a three-frame quantitative enhancement of TS-07's single-frame finite test. First B->infinity at fixed R, then R->infinity; no uniform growing-frequency claim. A persistent witness forces a positive mean-square frame discrepancy on some fixed finite bank. It does not establish any frame equality on the actual zero seed. The same selected Oily tail and Lorentz geometry persist under the changed seed, so a proof must constrain the actual joint winding/innovation, not a source-only density.

Next: derive an upper estimate on one actual signed frame difference, using the authentic coupled phase and paid clock-label or maximal frame projection. RV-09 supplies a separately calibrated Oily boost on the same dilation group, not a claimed identity between the endpoint and I. RV-10 shows how to remove slowly varying frame weights on the actual primary chirps. No source-to-source intertwiner has yet been proved that identifies the Oily endpoint phase with the full scalar shuffle residual. Keep these charts separate until that map is derived.
