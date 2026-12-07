# RO-01–04 — the rotated real/2-adic observer and shared causal history

Parent #723 at 5c35462d2e7815661a0e7f6235ce5213dbbbd253. Authorial direction: the continuum observer may be a rotated evaluation of the same forward computational history, with differently oriented causal resolution axes. The construction is classical solenoidal dynamics specialized to the literal BBP affine forcing. It is not a claim of a Euclidean rotation or a physical ontology. Preserve original P, literal zero seed, original chart tacks, and earlier real Weyl target.

## RO-01. The common reversible carrier and the paid carry

Let b=16, r(n) the original four-pole forcing, U_0=0, U_n=b U_(n-1)+r(n). The r(n) are 2-integral, as seen either by combining the two even denominators or from the inherited source formula. Define the classical 2-solenoid with same-sign diagonal convention
    Sigma=(R x Q_2)/diag Z[1/2].
Every coset has a unique representative (x,z) with x in [0,1), z in Z_2: first subtract a dyadic representative of the negative-power part of the 2-adic coordinate, then subtract the real integer part. Two such representatives differ by a dyadic integral at 2, hence an integer, which must be zero. The compact group carries normalized Haar, represented by Lebesgue on [0,1) times Haar on Z_2. Classical reference: Simion Filip, Dynamics and Rigidity, Prop. 9.3.4, https://math.uchicago.edu/~sfilip/teaching/2020_01_11_dynamics_and_rigidity.pdf (the diagonal convention agrees).

The original forcing gives the exact automorphism followed by translation
    F_r([x,z])=[b x+r,b z+r].
Its canonical representative is
    c=floor(b x+r),
    x'=b x+r-c, z'=b z+r-c.
The original selected rational state is [U_n,U_n], with representative (frac U_n,U_n-floor U_n). The second coordinate of this representative is NOT U_n mod 2^k unless the integer winding is retained. The inverse is explicit: given x',z', r, choose the unique integer c in [r-x',r-x'+b) with residue c=r-z' mod b (computed in Z_2). Then x=(x'+c-r)/b and z=(z'+c-r)/b. This proves reversibility without treating the real radix map as invertible alone. The signed affine carry is essential.

Within a common carry branch real differences are multiplied by b, 2-adic distances by b^-1. Multiplication by b is an automorphism of the quotient and its Haar measure is preserved; equivalently, the real expansion and 2-adic contraction exactly balance the product Haar scaling. Translations also preserve Haar, so every time-dependent source transition does. In additional odd-primary places the same b is an isometry, not an expanding or contracting direction. One may use partial solenoids with additional primes retained. Beware quotienting the FULL adelic product by diagonal Q: the actual diagonal rational BBP states would all map to zero there. For source discrimination the restricted quotient or additional retained relative data are indispensable. This is a precise observer-relative null, not literal destruction of rational information.

## RO-02. Exact finite transfer of one resolution digit

For any L>=1,K>=0 take the finite set of input pairs x=a/b^L, a=0,...,b^L-1, and z mod b^K. Fix any 2-integral rational r (including literal source values). The output real coordinate is the translated grid x'=frac(r+j/b^(L-1)), j=0,...,b^(L-1)-1. For each output j the b possible inputs have carries which are b consecutive integers. Consequently for each such x' the output z'=b z+r-c mod b^(K+1) visits all b^(K+1) residue states exactly once: its lowest digit fixes c, and the remaining K digits fix z. This is also the direct inverse formula above. Thus a bijection
    b^L x b^K -> b^(L-1) x b^(K+1)
holds on these labeled, translated grids. It is not a fixed-precision bijection after truncating both coordinates to the same resolution. For the uniform finite input the entropy total is (L+K) log b, and exactly one log b resolution unit changes which register holds it. In the unforced sign-adjusted register w=-z, the usual digit relation is w'=b w+c, where c is the outgoing first real digit. For the true forcing the shifts and affine carry must remain. This provides a finite conservation example tied to the BBP recurrence, separate from LD-01's probabilistic model comparison.

## RO-03. The reflected rational digit history and the spectral transport

For a fixed rational x=a/D in [0,1) with D odd, multiplication by b modulo one permutes the D-grid and has a unique two-sided orbit x_j. Let c_j=floor(b x_j), x_(j+1)=b x_j-c_j. Telescoping forward in R and backward in Q_2 gives respectively
    x_0=sum_(j>=0)c_j b^(-j-1) (real convergence),
    x_0=-sum_(j>=0)c_(-1-j) b^j (2-adic convergence).
The second holds because x_-ell is always 2-integral and b^ell x_-ell tends to zero 2-adically. Both are evaluations of the same periodic cyclic rational carry history. Thus the real expansion is the future-directed readout while the 2-adic expansion, with the minus sign, records the past-directed readout. In a symbolic two-sided radix shift, time reversal is reversal of the digit indexing (up to the usual convention at ambiguous endpoint expansions). The actual affine trajectory has varying forcing and is not this periodic orbit. For it the exact finite telescoping includes r terms; one must not silently use unforced reversed digits to decode the original future. The two coordinate spaces are not asserted to be canonically isomorphic, nor are the directions Euclidean-orthogonal.

For a dyadic frequency a in Z[1/2], write chi_a([x,z])=e(a x-rho_2(a z)), where e(t)=exp(2 pi i t) and rho_2 is the canonical 2-primary fractional part in Q_2/Z_2. This is well-defined under the same-sign diagonal quotient: rho_2(a l)=a l mod 1 for l dyadic. These are the classical dual characters; for integer h, chi_h([U_n,U_n])=e(h U_n), because U_n is 2-integral. The exact affine frequency transport is
    chi_a(F_r(s))=chi_(b a)(s) chi_a([r,r]).
Hence for a fixed positive integer ell and integer h
    chi_(h/b^ell)([U_(n+ell),U_(n+ell)])
       =chi_h([U_n,U_n]) product_(j=1)^ell chi_(h/b^j)([r(n+j),r(n+j)]).
The extra phasors are known source forcing, not arbitrary rotations. This is a spectral reflection/shift relation for the common carrier. The real mode and the increasingly fine 2-adic modes are linked through the same causal transcript, but the relation is NOT a signed estimate on the selected orbit. The finite tests verify equality as exact rational phase classes rather than approximate complex exponentials.

## RO-04. What the rotation buys, and what it cannot buy

For any fixed deterministic sequence of translations on Sigma (in particular the actual original source), starting from Haar s, the time observations chi_a(s_n) for fixed nonzero a are pairwise orthogonal in L2 of initial s: after n steps they are unit phases times chi_(b^n a)(s), and the frequencies are distinct. Their averaged squared norm is 1/N. On N=j^2, Markov's inequality and Borel–Cantelli imply almost-sure vanishing; interpolate between squares using magnitude <=1. Countably many characters gives Haar equidistribution for almost every initial s under the deterministic forcing. This is an ensemble theorem, not a theorem about the selected zero point. The actual completed real endpoint is x=pi/16; an arbitrary real restart with shift -x has a locked completed orbit. The exact selected recurrence is not changed in this analysis.

A stronger useful boundary: any two compatible RATIONAL restart values under the SAME full future source have the SAME normality truth. Their completed endpoints differ by a rational, and base-b normality is invariant under rational translation. For completeness, normality is equivalent to normality of any nonzero integer multiple: if the latter is Haar, any weak subsequential radix-orbit limit mu for the former is b-invariant and its image under the finite covering x->q x is Haar. A Haar-null Borel set has Haar-null image under this Lipschitz finite covering, so mu is absolutely continuous (complete measures or compact-null exhaustion can be used). The Fourier coefficients of mu vanish at infinity; b-invariance implies each nonzero coefficient equals its coefficients at b^j h, hence vanishes. The other direction follows from pushing Haar forward. For rational translation multiply both endpoints by a common denominator. Base16 normality and base16^4 on the stride-four orbit are related by the standard base-power normality theorem. Thus finite odd rational tack alternatives under a fixed full future forcing can alter the finite carries but cannot supply opposite-normality rivals. Opposite truth in the next construction requires the explicitly enlarged source class, not merely an alternative integer representative.

Verdict: the mirror structure is exact and carries finite information across a stable/unstable pair. It does not by itself convert Haar-typical behavior into normality of the literal zero seed. The next discriminating question is whether the exact source prevents a residual from hiding at unretained places, rather than whether this rotation exists.
