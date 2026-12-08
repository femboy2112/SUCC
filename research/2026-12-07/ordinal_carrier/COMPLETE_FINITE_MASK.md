# Even the observed sum and its carry can agree exactly

**Finite observational equivalence.** Fix a hexadecimal word depth r≥1 and a finite integer frequency bound H. There is an invariant additive model (a,c,y=a+c mod 1) whose joint histogram of all three r-digit words, including the bin carry, exactly equals that of independent Haar input strands. Every joint character of the two input strands with frequencies in [−H,H]² also agrees. Yet y is periodic at every point in the constructed model, and the two input strands share four bits per tick in the entropy-rate limit. The independent Haar model has a Haar sum and zero input mutual-information rate. This strengthens the two-input measurement construction in [Stationary witnesses](STATIONARY_WITNESSES.md).

## Match the mass and center of mass in every digit bin

Put Q=16^r, t={Qy}, u=floor(Qy). It suffices to arrange that u is uniform on 0,…,Q−1 and E[t|u]=1/2. Indeed take an independent Haar a=(i+z)/Q. Conditional on its bin i, z is uniform and independent of y. The residual bin j=floor(Q{y−a}) equals u−i modulo Q with probability t conditional on y, and u−i−1 otherwise. Thus at each u and i both options occur with probability 1/2 after averaging over t. This is exactly the full three-bin experiment for Haar a and Haar y, equivalent to independent Haar a and c. Its sub-bin carry (u−i−j) mod Q is recorded by the same triple.

Construct two stationary periodic digit laws with uniform u and opposite slopes in their conditional centers. In the first, choose two independent uniform r-digit words u,v. For each digit position pick the unique hexadecimal digit of a third word w satisfying u_i+v_i+w_i≡1 mod 16. Repeat the concatenation uvw forever. A one-digit cyclic shift permutes the admissible length-3r strings: equivalently the three digits at spacings r sum to 1 at every position. The uniform law on these strings is stationary. Both v and w separately have uniform conditional distribution given u. Constant strings of all 0 or all 15 violate the constraint. The real phase is (Q²u+Qv+w)/(Q³−1) and

    E[t | u] = 1/2 + (u−(Q−1)/2)/(Q³−1).

For the second law repeat u followed by its digitwise complement Q−1−u, with u uniform. One tick again permutes the admissible strings. Its phase is (u+1)/(Q+1), strictly inside its bin, with

    E[t | u] = 1/2 − (u−(Q−1)/2)/(Q+1).

Mix the first law with weight (Q³−1)/(Q³+Q) and the second with weight (Q+1)/(Q³+Q). The two slopes cancel exactly. This matches the integral of every function affine on each half-open Q-bin with the integral for Lebesgue measure, allowing a different affine function in each cell. In particular direct output words, individual strand words, and their joint histograms all pass the finite experiment. Shorter word banks follow by projection.

## Hide the finite Fourier bank simultaneously

Choose any odd integer M>H. Given a periodic output value y from that mixture, select uniformly among its M real preimages (y+d)/M, d=0,…,M−1. Write y' for the resulting output. The new finite law is still invariant: multiplication by 16 maps each M-point fiber bijectively to the next fiber since gcd(16,M)=1. Every support point is periodic, since the original rational denominators and M are coprime to 16. All nonzero output characters through H have exact expectation zero by the geometric sum over d.

The three-word result survives this change. For any test g affine on each Q-bin, the function M⁻¹Σ_d g((y+d)/M) is also affine on each Q-bin. Its possible breaks occur at y≡Mj/Q mod 1. The old law integrates this function exactly as Lebesgue does, and the average of the M inverse branches preserves Lebesgue. Take a fresh independent Haar a, put c=y'−a, and apply the preceding bin argument. For joint characters use ua+vc=(u−v)a+vy'; Haar kills the unequal frequency case and the M-lift kills every nonzero equal frequency in the bank. For every individual rival some finite additional test detects its finite periodic output; for example any common multiple of the support denominators gives output character one.

**What is resolved.** Coverage and exclusivity of two explanations impose no uniform finite resolution for distinguishing their stationary laws. The example permits the observer to read both inputs, their sum, and its carry. The rival depends on the prescribed word and frequency bounds. The construction is on the circle; using its finite periodic law in place of the BBP source would change the research question. [Independent exact integer counts](complete_mask_probe.py) · [Receipts](complete_mask_receipt.json)
