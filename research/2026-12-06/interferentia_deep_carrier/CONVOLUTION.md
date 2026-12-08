# DC-01/02 — literal BBP convolution and recursive denominator layers

Parent #718 at f92f37bbf1623eb07b7a8309e9d749e5bda18809. Authorial hypothesis: the high mantissa should have a BBP-shaped convolution plus a latent global signal. Retain the original P=(4,0,0,-2,-1,-1,0,0), r(n), U_0=0, U_n=16U_(n-1)+r(n), d=16 return (proofs allow fixed d>=1). No changed canonical source. Read #718 MV-01–09, #710 SL-03, #703 AC-07; use inherited #713/#717 occupied-depth loss bounds and #646/#717 source isometries. No scholarly priority claim.

## DC-01. Exact recursive source convolution

For the positive address a=8(m-1)+j with j in 1..8 let W(a)=P_j. For any integer T>=1 set
    r_T(m)=sum_(j=1..8, T|8(m-1)+j) P_j/(8(m-1)+j),
    U_T(n)=sum_(m=1)^n 16^(n-m) r_T(m).
The radix Green kernel K(j)=16^j for j>=0 (zero otherwise) gives U_T=K*r_T, and U=U_1. For odd T, writing a=T(8i+j) gives the precise BBP-shaped finite form
    16^-n U_T(n) =
      (1/T) sum_(i>=0,1<=j<=8,T(8i+j)<=8n)
      (16^T)^(-i) 16^(-ceil(Tj/8)) W(Tj)/(8i+j).
This is #710 SL-03 in direct unnormalized coordinates, with the actual partial octave and changed radix. No approximation or endpoint oracle. At a prime p the exact differences r_(p^j)-r_(p^(j+1)) retain valuation exactly j, and telescoping recovers every finite prefix. This is a denominator-layer recursion, not the chronological substitution n->p n. The Green convolution is in time; the filter is in denominator address.

Let rho_p be the canonical p-primary map Q->Q/Z represented by a fraction in [0,1), as in MV-02. It is a homomorphism modulo one and commutes with integer multiplication. Write D_n=U_(n+d)-U_n, V_n=frac D_n. For a fixed shell and threshold T=p^j define
    X_(p,T,n)=rho_p(U_T(n+d)-U_T(n)),
    Y_(p,T,n)=frac(D_n-X_(p,T,n)).
Thus V_n=frac(X+Y) exactly. X is the projected deep-denominator BBP carrier; Y contains the shallow p-primary contributions AND the other prime components, including those of U_T. It is not an independently random process. The identity X_(p,p^j)=X_(p,p^(j+1))+rho_p(D_(p^j)-D_(p^(j+1))) mod1 recursively transfers one actual layer to the signal. All layers have the same literal zero seed and exact weighting.

## DC-02. Choose a shell-native depth so the known low mantissa is retained

Fix S={5,37,73}, B<=n<2B, K_p(n)=floor(log_p(8n)), ell_p=floor(theta log_p B), and T_p=p^(K_p(B)-ell_p+1), for sufficiently large B. Use these FIXED thresholds through the entire finite history for that shell. This is a family of observers, not a time-dependent rewrite of the source. Denote X_p=X_(p,T_p,n), Y_p=Y_(p,T_p,n). Because every omitted address has p-valuation <=K_p(B)-ell_p, its p-primary denominator divides p^(K_p(B)-ell_p). At every shell return the lower ell_p digits of [p^K_p(n+d) D_n] are thus exactly those of the deep carrier:
    Z_(p,n)=frac(p^(K_p(n+d)-ell_p) X_p)
           =frac(p^(K_p(n+d)-ell_p) rho_p(D_n)).
This is exactly the moving low-mantissa observable of #718. Retain the full deep numerator, NOT merely the low ell_p bits. The shallow p-component has denominator at most p^(K_p(B)-ell_p), but its real amplitude need not be small. Replacing it by zero is not a justified approximation.

Cut state clocks in [B,2B+d) at any change in K_p or any octave containing an address divisible by T_p, for any p in S (even if its tap vanishes). The number C of plateaus is O(sum p^ell_p)=O(B^theta), by counting multiples in an interval of length O(B) and T_p>8B/p^ell_p. A return start n is good if n,n+d lie on the same plateau. There are at most d C bad starts. On a good plateau every deep state has no new retained injection. Its full p-primary numerator at fixed available depth K therefore rotates by 16 at each step. In particular
    X_p(n)=frac((16^d-1)rho_p(U_T(n)))
and the numerator follows the exact same rotation. The inherited original occupied-depth loss bounds (0,60,1) at (5,37,73) and the exact low-label agreement give, once ell_p exceeds the fixed constants,
    nu_p=v_p([p^K D_n]_(p^ell_p))=v_p(p^K rho_p(D_T))
         <= C_p(d)=L_p+v_p(16^d-1),  L_p=(0,60,1).
Here valuation of the residue is the truncated valuation; it is strictly below ell_p for large B. This follows from the original free low rotation on a plateau as in MV-07, not an assertion of full U rotation. The deep carrier reduced denominator is p^(K-nu_p), comparable to B with constants depending on p,d. This is the new opening: we have a sparse BBP convolution whose actual FULL real mantissa rotates with a large conductor, while the remaining exact signal can still modulate it.

The following quantitative theorem uses only these cuts, the actual inherited depth/isometry bounds, and an elementary Fourier completion. See FOURIER.md. No selected global real cancellation asserted.
