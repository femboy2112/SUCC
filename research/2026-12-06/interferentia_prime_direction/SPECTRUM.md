# Negative half-steps and the first surviving reflected address

The prime filters have an exact spectral reversal at the unit-radius boundary of the BBP coefficient field. Its two channels distinguish a value from the derivative at a zero. At negative even orders the original P and Q values agree within each prime. The two primes return algebraic conjugates, their ratio has negative sign, and its magnitude decays as a power of three.

## The source and its functional equation

Use the [authenticated eight-lane coefficients and decimation theorem](../interferentia_sparse_lane_gamma/THEOREMS.md). For a lane vector W, let v_W(n) be its periodic normalized coefficient, equal to 2^(j/2) W_j for j the representative of n modulo 8 in 1 through 8. Let A=P+Q and Y=P-Q. Define

$$
H_{p,W}(s)=p^s D_p F_W(s,1)=\sum_{n\ge1}v_W(pn)n^{-s}.
$$

Here D_p keeps addresses divisible by p, and the series initially converges absolutely for real part of s greater than one. Its continuation follows by the finite residue-class sum of Hurwitz zeta functions. The factor p^s measures the exponent on the rescaled address n. Write σ=+1 for 73, σ=−1 for 37 and a=2^(−s). The source coefficients in SL-02/06 give

$$
H_{p,Y}=\sigma 4\sqrt2 L_8-(8a+16a^2)(1-a)\zeta,
\qquad H_{p,A}=\sigma 4\sqrt2 L_{-8}+8aL_{-4}.
$$

The subscript on L denotes the primitive real quadratic character's discriminant. The sign σ multiplies the odd-address coefficients. It follows from multiplication by p modulo eight. The even-address coefficients are identical across the two primes.

Let t=1−s, and write [b] for (8k+b)^(−t) in the following table. Each entry is summed over k from zero to infinity, grouping the displayed differences before summing.

| Prime | Radial reflected series S_p(t) | Angular reflected series T_p(t) |
|---|---|---|
| 73 | [1]−[4]+[7]−[8] | [1]−[7] |
| 37 | [3]−[4]+[5]−[8] | −[3]+[5] |

The grouped series converge locally uniformly for real part of t greater than zero. Indeed each difference of nearby powers is the integral of t x^(−t−1) on a bounded interval. The reversal holds throughout real part of s less than one, with reciprocal gamma at its zeros,

$$
\begin{aligned}
H_{p,Y}(s)&=32\,8^{-s}\pi^{s-1/2}
\frac{\Gamma((1-s)/2)}{\Gamma(s/2)} S_p(1-s),\\
H_{p,A}(s)&=32\,8^{-s}\pi^{s-1/2}
\frac{\Gamma((2-s)/2)}{\Gamma((s+1)/2)} T_p(1-s).
\end{aligned}
$$

For the proof, apply the primitive real character functional equation separately to the components at conductors 1, 4 and 8. Their completed functions have root number +1. After extracting the gamma ratio, each conductor contributes its power f^(1/2−s). The even dyadic coefficient divided by 16·8^(−s) becomes 1−2^(−t)−2·4^(−t). Its product with ζ(t) has coefficient 1 on odd integers, −2 on multiples of four, and zero elsewhere. Adding σχ_8 and dividing by two gives the radial column. Adding the characters χ_−4+σχ_−8 and dividing by two gives the angular column. This proves the two equations first for real part of s below zero, then throughout the stated domain by continuation. The classical functional equations are [NIST DLMF 25.15.5](https://dlmf.nist.gov/25.15.E5) and [25.4.2](https://dlmf.nist.gov/25.4.E2).

## What survives at negative even orders

For real t>0 both S values are strictly positive term by term in the displayed pairs. T_73 is strictly positive, and T_37 strictly negative. Thus, for real s<1, the zeros of the radial field are precisely s=0,−2,−4,… and those of the angular field are −1,−3,−5,…. All are simple. At m=0,1,2,… the radial slope is

$$
H'_{p,Y}(-2m)=16(-1)^m(2m)!\left(\frac4\pi\right)^{2m} S_p(2m+1).
$$

This follows by differentiating the simple reciprocal gamma zero and also covers t=1 since the grouped expression converges there. At those same points the original P and Q each equal one half of the angular field. For t→+∞ the first contributing address gives

$$
S_{73}(t)\sim1,\quad S_{37}(t)\sim3^{-t},
\quad T_{73}(t)\sim1,\quad T_{37}(t)\sim-3^{-t}.
$$

For example, the absolute tail beyond a fixed first nonzero address b, divided by b^(−t), tends to zero by domination by the summable series of squared reciprocal addresses at t≥2. Consequently the radial slope ratio at −2m is asymptotic to +3^(−2m−1), while the P-value ratio there is asymptotic to −3^(−2m−1), always dividing the 37 output by the 73 output. For the raw filters D_p, both ratios acquire the additional factor (37/73)^(2m).

The same radial ratio exists between integer samples. At s=−j/2 the normalized field ratio, extended through their common zeros by the slope ratio, equals S_37(1+j/2)/S_73(1+j/2). It is asymptotic to 3^(−1−j/2) and its ratio at consecutive half-steps tends to 1/√3. Reflection here maps the exponent to 1−s. The half-steps choose a sampling grid for this continuous relation.

## The integer pair behind the conjugate observations

Put E_(2m) equal to the even derivative at zero of sech(u), with E_0=1, E_2=−1. There are integers

$$
X_m=4^m E_{2m},\qquad
Y_m=\left.\frac{d^{2m}}{du^{2m}}\frac{\cosh u}{\cosh 2u}\right|_{u=0}
=\sum_{j=0}^m{2m\choose2j}4^j E_{2j}
$$

such that

$$
H_{73,P}(-2m)=H_{73,Q}(-2m)=2(X_m+\sqrt2 Y_m),\qquad
H_{37,P}(-2m)=H_{37,Q}(-2m)=2(X_m-\sqrt2 Y_m).
$$

To see this, the character heat generators at u<0 sum to e^u/(1+e^(2u)) for χ_−4 and e^u(1+e^(2u))/(1+e^(4u)) for χ_−8. These equal sech(u)/2 and cosh(u)/cosh(2u), respectively. Their derivatives at zero are L_−4(−2m) and L_−8(−2m), from the residue-class Bernoulli formula for Hurwitz zeta. Multiplying the Taylor series for sech and cosh gives integer E_(2m) inductively and the displayed expression for Y_m, which is always odd. Substitution in the angular formula proves the claim. See [NIST DLMF 25.11.14](https://dlmf.nist.gov/25.11.E14).

The trace and the difference divided by √2 therefore give integer coordinates. The first (X,Y) pairs are (1,1), (−4,−3), (80,57), (−3904,−2763). Their norms X²−2Y² start −1,−2,−98,−27122. For every m the ratio X_m/Y_m is positive, since the two odd character values at −2m have the same sign by their functional equations and positive Euler products at 2m+1 (at m=0 use the displayed initial pair). The opposite signs of T_37 and T_73 put X_m/Y_m below √2. The reflected first addresses give the convergence rate exactly to leading order,

$$
\sqrt2-\frac{X_m}{Y_m}\sim 2\sqrt2\,3^{-(2m+1)}.
$$

Indeed the normalized chart ratio is (X−√2Y)/(X+√2Y), so the preceding asymptotic determines the error. This is an explicit arithmetic consequence of the reflected channels.

## Exact prime depth of the spectral integer norm

The conjugate values give a direct test of whether a prime erases information at a negative even sample. Define the integer norm N_m=X_m²−2Y_m². The product of the two normalized P samples is 4N_m, so its 37- and 73-adic depths are the same as those of N_m. For all m≥0,

$$
v_{37}(N_m)=0,\qquad
v_{73}(N_m)=
\begin{cases}
2(1+v_{73}(m)), &m>0\text{ and }36\mid m,\\
0,&\text{otherwise}.
\end{cases}
$$

In fact both X_m and Y_m, and both conjugate samples at each of the two embeddings into the 73-adic numbers, vanish to exactly 1+v_73(m) powers when m is a positive multiple of 36. At the concrete negative even order s=−72·73^a that depth is a+1 for every a≥0.

**Finite moment rule.** With z=e^u, the rational generating functions for the derivatives yielding X_m and Y_m are 2z²/(1+z⁴) and z(1+z²)/(1+z⁴). Let p be an odd prime, M=p^L, n=2m and

$$
W_b(n,M)=\sum_{j=0}^{M-1}(-1)^j(4j+b)^n.
$$

Then X_m≡W_2(n,M) and 2Y_m≡W_1(n,M)+W_3(n,M) modulo M. To prove this multiply 1/(1+z⁴) by the finite alternating expansion with residual denominator 1+z^(4M). At u=0 this residual denominator has reciprocal 1/2; all its positive derivatives lie in M times the rationals with power-of-two denominator. The latter fact follows by differentiating (1+e^(4Mu))^(−1), since each positive derivative has a factor M from the scale and an odd-prime-integral value from the unscaled rational function. Leibniz's rule gives the congruences for every n including zero.

**Complete first digit.** At positive n, terms divisible by p disappear, and unit terms depend only on n modulo p−1 by Fermat's theorem. The following finite table therefore settles every positive m at both primes. It is obtained by applying the moment rule with M=p to each m=1,…,(p−1)/2. The code independently checks the same table from the integer cosh recurrences.

| Prime | Number of positive m classes | Classes with N_m=0 mod p | (X_m,Y_m) mod p on those classes |
|---|---:|---|---|
| 37 | 18 | none | — |
| 73 | 36 | 0 modulo 36 | (0,0) |

At m=0 the initial norm equals −1. In the residue field at 37, 2 is a nonsquare. At 73 its two square roots are 32 and 41.

**Every higher digit on the surviving class.** Write m=36c>0, a=v_73(c), p=73 and M=p^(a+2). For b=1,2,3 the indices j with p dividing 4j+b have least residues 18b modulo p. Their alternating signs sum to +1 on 0≤j<M because each such first index is even, the stride p is odd and M/p is odd. The total alternating sign sum on all j is also +1. Thus the sum of the signs over the unit addresses is exactly zero for each b.

For a unit x, x^72≡1 modulo p. The binomial theorem gives

$$
x^{72c}\equiv1+c(x^{72}-1)\pmod {p^{a+2}}.
$$

Indeed the term of degree j≥2 has valuation at least a+j−v_p(j)≥a+2, from j times the binomial coefficient identity. In W_b(72c,M) all nonunit powers vanish modulo M because 72c≥a+2. Also c times any nonunit 72nd power vanishes there. Cancel the constant over units and sum the congruence to obtain

$$
X_{36c}\equiv c X_{36},\qquad Y_{36c}\equiv cY_{36}\pmod {p^{a+2}}.
$$

The integer recurrences give X_36/p≡59 and Y_36/p≡70 modulo 73. Both are nonzero. For the roots 32 and 41 of 2 the corresponding reduced residues 59+32·70 and 59+41·70 equal 36 and 9 modulo 73. Accordingly, after dividing X_m±√2 Y_m by p^(a+1), its two 73-adic evaluations are the nonzero residues 36(c/p^a) and 9(c/p^a), in an order set by the embedding and sign. This proves the two exact local valuations and their sum for the norm.

This observable exhibits unbounded 73-adic divisibility and zero 37-adic divisibility. It belongs to the continued boundary samples of the original normalized chart. The chronological denominator theorem and this spectral norm theorem measure separate explicit functions of the same source coefficients.

## Which samples extend between 73-adic orders?

Fix p=73 and use the usual p-adic distance |x|_p=p^(−v_p(x)). On positive integer c consider one of the coordinates V(c)=X_(36c), Y_(36c), or X_(36c)±rY_(36c), where r is the square root of 2 in the p-adic integers reducing to 32. For either conjugate, exchanging the root for the one reducing to 41 exchanges the two outputs. Each of the four functions

$$
G_V(c)=\frac{1-p^{72c}}p\,V(c)\qquad(c=1,2,\ldots)
$$

extends uniquely to an analytic, surjective isometry of the p-adic integers onto themselves, with G_V(0)=0. In contrast, the raw coordinates V(c) are discontinuous even on the positive integers in their p-adic topology. The factor separating those observations can be invisible to very high finite precision.

For the proof give the cylinder j+p^L Z_p the signed mass (−1)^j for its unique representative 0≤j<p^L. Its p children have alternating signs whose sum is the parent sign. These bounded p-adic masses integrate every continuous p-adic function by uniform approximation by locally constant functions: the integral has norm at most the supremum norm. Under the change j=j_0+ph on one residue class the measure becomes (−1)^(j_0) times the same signed measure in h.

For b in {1,2,3} and x=4j+b, the full integral of x^n is the p-adic limit of W_b(n,p^L). On the nonunit class j=18b+ph, the sign multiplier is +1 and x=p(4h+b). Removing that class therefore multiplies every full moment at n>0 by the factor 1−p^n. The union of the unit residue classes has total signed mass zero. This accounts for the factor at every positive integer c and its changed constant at c=0.

For c in Z_p and x a unit, define x^(72c)=exp(c log(x^72)); the logarithm lies in p Z_p. Uniform convergence allows integration of its power series term by term. Apply the same linear combinations of the three unit integrals that gave X, Y and their conjugates, and divide by p. The constant term is zero. For coefficient degree k≥2 its valuation is at least k−1−v_p(k!)≥1, tending to infinity. Thus G_V(c)=u c+p H(c) with H an integral power series converging on Z_p. The coefficient u modulo p equals G_V(1) modulo p and is 59, 70, 36 or 9 respectively for X, Y, X+rY or X−rY. Each is a unit. Integral convergent power series are 1-Lipschitz on Z_p by factoring differences of powers. Hence v_p(G_V(c)−G_V(d))=v_p(c−d) for every distinct c,d. Each induced map modulo p^L is injective and therefore surjective on that finite ring. The compatible inverses lift every p-adic target, proving surjectivity. Density of the positive integers gives uniqueness. The underlying definitions of exponential and logarithm are reviewed in [Conrad, Infinite series in p-adic fields, §§4 and 8](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf).

At a fixed integer c>0 let d_k=c+p^k. Then d_k→c p-adically while p^(72 d_k)→0. Consequently V(d_k)→p G_V(c)=(1−p^(72c))V(c), which differs from V(c). The exact norm theorem gives v_p(V(c))=1+v_p(c) for each coordinate here. The difference has depth 72c+1+v_p(c); at c=1 the two integers first differ at the coefficient of p^73 (for the split coordinates, two p-adic numbers differ at that digit). This supplies an arithmetic explanation for apparently smooth finite data with no continuous raw extension. Restricting to unit addresses gives the continuous field explicitly. It uses the p-adic topology on spectral order and does not determine the real interpolation of the selected chronological state.

## Discriminators and scope

Multiplication by any odd integer congruent to 1 modulo eight gives the normalized 73 field; every odd integer congruent to 5 gives the normalized 37 field. Thus the continued complex fields are invariant under changing the prime within its residue class after removing p^(−s). Taking a p-adic valuation of their integer norm introduces a specified prime as a second input. Neither operation identifies the chronological denominator recursion.

The physical coefficient radius is ρ=1/√2. There D_p F_W(s,ρ) includes the weight ρ^(pn) on every rescaled address. At any finite chronological cutoff there is also the upper limit n≤⌊8N/p⌋. Both enter before spectral continuation. The separate [native-radius calculation](NATIVE.md) treats the first change of observable. The classical reflection proved above explains a two-channel spectral effect, while the 60-versus-1 bound concerns the reduced denominator of the zero-seeded rational state.

The [probe](spectral_probe.py) checks the closed integer pairs against exact rational Bernoulli evaluations from the original P and Q taps, then tests the negative-odd chart sign. It evaluates all 54 first-digit norm classes by two methods, and checks the higher-digit law from finite moments through modulus 73³. Four full first-digit permutations and eight second-digit holdouts test the p-adic isometry. Its optional analytic mode evaluates original Hurwitz sums against the reflected formulas at real half-steps and off-axis complex arguments, and checks radial slopes including the removable t=1 case. Both methods replay the same analytic object. Run `python spectral_probe.py` for the exact checks and `python spectral_probe.py --analytic` with mpmath for the numerical cross-check.

### Holdout at the first differing 73-adic digit

The [deep-digit probe](deep_digit_probe.py) independently evaluates the original rational heat kernels at derivative orders $72$ and $72(1+73^{74})$ modulo $73^{75}$. For each kernel $f(z)$, the coefficient of $(z-1)^j$ is $73$-integral since its denominator at 1 is 2. The operator $(z\partial_z)^N$ at 1 weights that coefficient by $j!S(N,j)=\Delta^j(x^N)|_{x=0}$. Consequently the sum stops before $j!$ becomes divisible by $73^{75}$, regardless of the size of $N$. The two signed differences have their first nonzero digit at position 73 (units position zero). The digits there are 14 for $X$ and 3 for $Y$. The code checks the full residue, not only this digit.
