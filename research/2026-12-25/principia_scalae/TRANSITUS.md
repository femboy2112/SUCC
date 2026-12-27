# PRINCIPIA TRANSITUS GEMINORUM

**Research only — exact binary–ternary segment return, carried inverse catalogue, and native BBP twin-rail two-sided dynamics.** Exact parent `9a9e1eb636639190b88aaa11e2e57caad4d0025e`, Claude's `research/principia-scalae-2026-12-25`, draft PR #1061. Inherit [GEMINITATIS](GEMINITATIS.md) GP-01–08, [APHEXI](APHEXI.md) AP-01–09, [OLEI](OLEI.md), [AUREAE](AUREAE.md) AU-05–09. Read-only donor Operation Oily-Macaroni at `1f6c9f327553d59579becea9829306b622662e0a:research/2026-12-11/oily_macaroni_collatz/`: README (blob 452695949329856fd63ad46a0b6d00279743a10d), BRIDGE B0 (36f5760dc87be47b401818264c2054ce88ea6f22), FLUX Z1 (ec0257405bff281a03b5bdcc12ea3fcd117cd2eb), GAINS AG1/2 (14c5027cc8f9d8e78f1226fca9e3c3514e493bda). Use their actual affine-word convention and keep their selected-orbit firewall. The Oily constant in `research/2026-12-14/principia_gammae/OILY_MACARONI.md` is a separately normalized tangent/recurrence observable, not equated to a Collatz drift.

**Result.** The author's elementary unit-division segment has exact exchange (v₂(x+1),v₃(x+1))→(v₂−1,v₃+1). Its complete return is a two-index affine correspondence; its non-linear ternary valuation has an explicit equal-depth carry with unbounded possible amplification. Every finite return word is a uniquely specified binary cylinder and a witnessed affine ternary cylinder. In the reference binary-Haar law the word sequence has independent geometric coordinates, and its ternary component admits exact stationary finite laws. Separately, native twin-lane selection generates a new map k→ceil(3k/2) whose two-adic future and three-adic past form an exact invertible two-sided binary symbolic system. This involves *switching* between endpoints, not a single ordinary Collatz path. Absolute integers, both endpoints, actual BBP force, Gamma path and complementary primary support remain marked. No universal Collatz, twin-prime, or π normality theorem.

## TG-01. Exact elementary binary–ternary exchange [PROVED LOCAL]

Oily's shortened map is T_short(x)=(3^b x+b)/2, b=x mod2. Use the accelerated odd-to-odd map T(x)=(3x+1)/2^v₂(3x+1) on positive odd x. For an exact marked decomposition

    x=2^a 3^b c−1, a≥1,b≥0,c>0 coprime to6,

the first a−1 accelerated edges each have division depth one, yielding

    T^j(x)=2^(a−j) 3^(b+j)c−1, 0≤j≤a−1.          (TG-1)

Indeed when a−j≥2 the next numerator equals 2(3·2^(a−j−1)3^(b+j)c−1), with the parenthesis odd. At the endpoint y=2·3^(a+b−1)c−1, y≡1 mod4 and the next depth is at least two. This is the maximal initial run of depth-one edges: a=1 means zero such edges. In the original unshortened map each such edge takes one 3x+1 and one halving; in the shortened map it is one time step. The pair (a,b) conserves a+b and all prime factors in c are untouched *within the segment*. In the user's form x=A2^n−1 with A odd, T^(n−1)(x)=2A3^(n−1)−1. When n≥2 its endpoint lies on 6k−1 with k=A3^(n−2) odd. The full path retains the original integer, not only these valuation exponents.

For any ordinary accelerated step with depth d≥1, 2^d T(x)=3x+1 gives T(x)≡(-1)^d mod3, hence its odd output is 1 mod6 for d even, 5 mod6 for d odd. Its literal positive inverse I_d(y)=(2^d y−1)/3 exists exactly when this condition holds, with all y positive odd. In particular for k≥1,

    T(4k−1)=6k−1,  T(8k+1)=6k+1,
    I_(d+2)(y)=4 I_d(y)+1.

The paired shortest depth predecessors satisfy x_+=2x_-+3. This is an exact twin-candidate conjugacy at the inverse-branch level, not a primality test. For any ternary unit y and any r≥1, 2^d y≡1 mod3^r prescribes exactly one period class of d modulo 2·3^(r−1). Proof: the order of 2 mod3 is 2, and v₃(4^m−1)=1+v₃(m) by binomial induction; therefore the order reaches the full unit group size at every depth. The 3-adic valuation of the inverse I_d(y) is v₃(2^d y−1)−1. This is the genuine binary exponent/ternary depth coupling, not a replacement of 2^d by 2·3^(d−1).

## TG-02. Full segment return in the exit coordinate [PROVED LOCAL]

Induce on odd y≡1 mod4, writing y=2C−1 with C a positive odd integer. This is the end of each maximal depth-one run, including the initial trivial run. The next accelerated edge is a jump of depth e+1≥2, where

    e=v₂(3C−1)≥1,
    z=(3C−1)/2^e,
    α=v₂(z+1)≥1,
    D=3C+2^e−1=2^e(z+1).

After that edge run α−1 depth-one edges. The new exit is y'=2C'−1 with exact return

    C'=R_(e,α)(C)=3^(α−1)(3C+2^e−1)/2^(e+α)
       = (3^α/2^(e+α)) C + 3^(α−1)(2^e−1)/2^(e+α).   (TG-2)

Here C' is positive odd; the return has α odd-to-odd steps and S=e+α shortened times (total binary divisions), or S+α ordinary unshortened steps. The branch indices are observed from the specified integer, not independently assigned. In Oily BRIDGE B0 notation the inverse-order accelerated word is (1,...,1,e+1), with α−1 ones; its forward time order is (e+1,1,...,1). With W=3^α/2^(e+α), in y coordinates the return is

    y'=W y + 3^(α−1)(2^(e+1)+1)/2^(e+α)−1,

precisely the corresponding Oily affine offset, not just its multiplier. Each segment can be expanded back to the original steps exactly.

The actual real log gain is

    log(C'/C)=α log3−(e+α)log2+log(1+δ),
    δ=(2^e−1)/(3C)=(2^e−1)/(2^e z+1),    0<δ<1/z≤1.

Thus on a selected orbit all real carry corrections have a definite sign. A cycle of m returns must satisfy 2^S>3^A (S=sum(e+α), A=sum α) and log(2^S/3^A)=sum log(1+δ). A single return necessarily grows if (e+α)log2≤α log3, descends if (e+α)log2−α log3≥log2; the intermediate regime depends on the literal D. This is a local exact gain test and cycle obstruction, not an exclusion of all cycles or escape. The authentic Oily floor/record estimates retain the same offsets and need not be replaced by this segmentation.

## TG-03. Nonlinear ternary carry and complete inverse branch catalogue [PROVED LOCAL]

The elementary segment preserves its shifted primary ledger; the boundary jump adds 2^e−1, which can change every prime in the remaining cofactor. Put v=1+v₃(C), h=v₃(2^e−1). The exact ternary loss/gain rule is

    h=0 if e odd,  h=1+v₃(e) if e even;
    v₃(C')=α−1+β,
    β=v₃(D)=
      min(v,h)                                  if v≠h,
      h+v₃(3C/3^h+(2^e−1)/3^h)                  if v=h.  (TG-3)

The h formula is the same order/LTE computation in TG-01. The equal-depth branch needs the literal residual numerator. E.g. C=23,e=2,α=1 gives D=72 and C'=9: both summands have valuation one but their sum has valuation two. When e is odd the ternary valuation resets to α−1; when e is even it is at least α. No replacement by an independent noise variable.

The extra carry is not uniformly bounded by e,α. For ANY fixed even e≥2 and fixed α≥1, put h=v₃(2^e−1) and choose any s≥1. Impose

    C≡(1+2^e(2^α−1))/3 mod 2^(e+α+1),
    C≡−(2^e−1)/3 +3^(h+s−1) mod3^(h+s).

The first quotient is modular division by 3, the second uses the exact integer quotient. CRT gives infinitely many positive odd C. They have the exact e,α branch (TG-04 below), v₃(C)=h−1, v₃(D)=h+s and v₃(C')=α−1+h+s. Thus binary branch selection permits arbitrary ternary carry amplification even with fixed e,α. This rules out all finite uniform carry-depth bounds unless the additional residue witness is observed.

For a positive odd target C', the witnessed inverse return is

    C=(2^(e+α)C'−3^(α−1)(2^e−1))/3^α,              (TG-4)

valid precisely on the ternary coset C'≡3^(α−1)(2^e−1)2^(-(e+α)) mod3^α. It is then a positive odd integer: C' is divisible by 3^(α−1), so z=2^α C'/3^(α−1)−1 is positive odd, and C=(2^e z+1)/3 is positive odd. This also proves that e,α are exactly the extracted forward witnesses. Writing t=v₃(C'), the inverse catalogue is exactly

    e even: 1≤α≤t;
    e odd:  α=t+1 and C'/3^t≡(-1)^t mod3.          (TG-5)

Proof: if e even the coset is zero mod3^α; if e odd its valuation is exactly α−1 and its final unit sign is (-1)^(α+1)=(-1)^t. Therefore all higher exponent choices with the appropriate parity are legal, with full integer winding. For t=0 and C'≡2 mod3 there is no predecessor; otherwise the catalogue exhibits the actual permitted branches. The raw image cannot identify e itself, and overlapping ternary cylinders are not a partition. The witness remains required.

## TG-04. Exact coherent finite words and integral realization [PROVED LOCAL]

The two positive indices e,α define the unique odd binary cylinder

    C≡3^(-1)(1+2^e(2^α−1)) mod2^(e+α+1).           (TG-6)

Indeed z≡2^α−1 mod2^(α+1) is precisely the α condition, with z odd ensuring e. On this cylinder the affine map TG-2 takes its entire two-adic cylinder bijectively onto the odd two-adic units: varying C by 2^(e+α+1) changes C' by twice a unit. In Z₃ that same affine polynomial takes the full space bijectively onto the ternary coset in TG-4. Its difference multiplier has absolute values 2^(e+α) at 2, and 3^(−α) at 3. This is exact expansion/contraction, not a continuous homomorphism between the different local fields.

For a finite forward-ordered return word w=((e₁,α₁),...,(e_m,α_m)), write A=sum α_i,S=sum(e_i+α_i). Its full composition is

    C_m=(3^A C₀+B_w)/2^S,
    B_empty=0,
    B_(w,(e,α))=3^α B_w+2^S 3^(α−1)(2^e−1).       (TG-7)

The binary domain is a unique residue C₀≡(2^S−B_w)3^(-A) mod2^(S+1); its one-step derivation extends inductively by the inverse affine map on odd Z₂. Specifying a terminal binary mark C_m≡r mod2^u (u≥1,r odd) refines the initial modulus to 2^(S+u) and replaces the 2^S in that numerator by 2^S r. At the ternary place, a terminal mark at depth A+v is legal precisely if it lies in the affine coset with C₀ mod3^v; inversion requires the *carried* quotient by 3^A. In particular specifying the word, terminal binary mark, and source ternary mark mod3^v yields exactly one CRT class mod2^(S+u)3^v with infinitely many positive odd integer representatives. Every chosen representative executes the prescribed finite word and exact integer affine output. Winding and original integer carry recover the same source, not a guessed Archimedean lift.

Consequently a marked category of finite return words (composition by concatenation and carried B) with these source/target charts realizes the same exact local transitions in the two windows. The charts are witness-preserving, not an isomorphism of their bare completions. Varying the integer by a multiple of the combined modulus leaves the prescribed reports fixed but changes real heights and potentially future words. For example the constant word e=2,α=1 has the unique stationary binary coding C=3/5 (solve C=3C/8+3/8), not an actual positive integer. Thus finite realizability for arbitrary word prefixes cannot certify a selected infinite positive orbit.

## TG-05. Exact reference renewal law and ternary stationarity [PROVED LOCAL]

On the odd 2-adic units with normalized Haar, TG-6 has probability 2^(-(e+α)), and its conditional output R has normalized odd Haar. All finite return words consequently have product mass 2^(-S); this is simply the exact binary cylinder count. In this reference probability space e and α are independent geometric variables with masses 2^(-j), j≥1, and successive pairs are iid. Eα=Ee=2, giving mean logarithmic slope 2 log3−4 log2=2 log(3/4)<0. A single fixed positive integer is not Haar-distributed; no claim that its empirical word law or logarithmic gain has this average. The affine carry δ in TG-02 remains, and the reference negativity is not a proof of Collatz.

On Z₃, each return contracts differences exactly by 3^(−α). On the product of the binary Haar space and independent initial ternary law, the binary cylinder determines the branch and its future is again Haar; hence the coherent ternary reference process uses those iid branch probabilities. Two ternary inputs driven by the same branch word agree modulo 3^A as soon as their inputs agree modulo 1; after m returns at least m ternary digits forget the initial seed. This gives uniqueness of a stationary ternary measure: for any finite residue depth r, all initial ternary laws have the same output law at that depth after ≥r returns, and those coherent finite laws define the stationary law. This is reference contraction, not a deletion of source/winding.

It is also exactly the Oily/Syracuse affine reference law in new coordinates. Let F_d(y)=(3y+1)/2^d over Z₃ and ν its stationary probability with weights 2^(-d). Existence/uniqueness follow from the same depth-one contraction. The stationarity equation ν=(1/2)(F₁)_*ν+sum_{d≥2}2^(-d)(F_d)_*ν iterates as

    ν=sum_{α,e≥1}2^(-(α+e)) (F₁^(α−1)∘F_(e+1))_*ν.

The leftover weight tends to zero by geometric summation. Conjugation y=2C−1 yields exactly the TG-2 stationary measure ν_C. This is the genuine return-block compression of the donor's affine word reference, not a new unrelated stochastic model. Its finite law is computed exactly: at depth r use P=2·3^(r−1), aggregate d≡j modP (j=1..P) with weight 2^(P−j)/(2^P−1), and apply F_j to the depth r−1 law. TG-01 proves period P suffices. Exact rational checks independently apply the full return-block operator (α≤r plus geometric tail α>r all landing at zero mod3^r) and reproduce the same distribution.

In particular ν_C(C≡0 mod3)=2/3, ν_C(C≡1)=1/3, ν_C(C≡2)=0, inherited from the ordinary exponent parity. At deeper r its residue law is not Haar. This calculation concerns the stationary reference, not the real selected trajectory or an assumed uniform ternary seed. The explicit joint cylinder obstruction in TG-04 persists.

## TG-06. Native twin-rail switch, not an ordinary one-seed orbit [PROVED LOCAL]

GP-01 supplies literal BBP twin candidates y_±=6k±1, marked by the offset-4 lane at clocks n=3k,n+1. Exactly one endpoint is 3 mod4, hence has accelerated binary division depth one: choose y_- when k even and y_+ when k odd. Put b=k mod2. Then

    T(6k+2b−1)=6K(k)−1,
    K(k)=(3k+b)/2=ceil(3k/2), k≥1.                 (TG-8)

Direct expansion proves it. This is a canonical *switching* rule on paired candidates: after the selected ordinary Collatz edge, attach its native twin partner two units away. When b=1 the selected endpoint is the positive partner, not the previous negative one. In particular this is NOT a reduction of a single Collatz trajectory; the new pairing edge is a separate recorded action. K(k)>k on positive integers. From k=1 the centers begin 1,2,3,5,8,12,18,27,41, with paired candidates

    (5,7)→(11,13)→(17,19)→(29,31)→(47,49)
         →(71,73)→(107,109)→(161,163)→(245,247).

This explains a striking portion of the early twin sequence, then immediately refutes any assertion of primality preservation (49=7²). The switch is a valid geometric arithmetic transport, not evidence for new prime counts. At even k it is genuinely a depth-one Collatz segment on the negative rail, carrying k→3k/2; at odd k it is a partner switch. Retain both candidate factorizations, the GP-04 square-root cutoff and actual prime-birth marks. Numerical prime order and actual BBP first birth remain distinct (GP-01).

The corresponding BBP clock motion is n'=3K(k)=(3n+3b)/2. The pair marks are (n,n+1) and (n',n'+1), with n'>n. All intermediary literal source forces are retained through

    U_(n')=16^(n'−n)U_n + sum_(j=n+1..n')16^(n'−j) r(j).

Include U_(n+1), U_(n'+1), the full literal four lane histories and Γ ages. This is a source-defined chronological reindexing with exact carry, not equality of Collatz and BBP state values, Gaussian/Eisenstein phases or their completed analytic endpoints.

## TG-07. The exact two-sided 2/3 symbolic coherence of the twin switch [PROVED LOCAL]

Extend K to Z₂ by b=k mod2 and K(k)=(3k+b)/2. Each branch maps its binary parity cylinder bijectively onto the full Z₂. For future word b₀,...,b_(m−1) the uniquely legal input residue is

    k≡−sum_(i=0..m−1) b_i 2^i 3^(-(i+1)) mod2^m.  (TG-9)

This follows from multiplying the m iterates by 2^m; conversely back-substitution proves the word and its exact class. So parity coding Z₂→{0,1}^N is a homeomorphism, with K the left shift and equal independent bits under binary Haar.

At 3 the same branch is F_b(k)=(3k+b)/2, an affine contraction with unit-normalized slope 3/2. Its two images are disjoint ternary residues 0 and 2 modulo3. The compatible infinite past is exactly the compact set

    C₃={sum_(j≥1) 3^(j−1) 2^(-j) b_(-j): b_(-j)∈{0,1}} ⊂ Z₃. (TG-10)

This follows by composing F_b from earliest to most recent, with initial ternary value forgotten after m digits. Conversely to decode a past bit, b=2k mod3 must be 0 or1, then replace k by (2k−b)/3. Thus the first m past bits give exactly 2^m distinct residue cylinders modulo3^m. The first differing past bit at j yields exact distance 3^(-(j−1)) by the unique leading unit difference. C₃ is homeomorphic to Cantor space, has Haar measure zero since (2/3)^m→0, and has 3-adic Hausdorff dimension log2/log3: the 2^m disjoint radius-3^(-m) cylinders give the upper bound, and the equal-bit measure assigns mass 2^(-m) to each, giving the matching lower bound by the ball covering estimate. This is a literal Cantor-shaped arithmetic completion, not just a drawing or a claim about physical space.

Define the joint marked map

    B(k₂,k₃)=(K(k₂),(3k₃+b)/2), b=k₂ mod2,
    for (k₂,k₃)∈Z₂×C₃.                            (TG-11)

It is an invertible homeomorphism: read b=2k₃' mod3 (0 or1), then (k₂,k₃)=((2k₂'−b)/3,(2k₃'−b)/3), preserving both domains. The inverse in the first coordinate has parity b; the second inverse is the unique branch within C₃. Under future coding TG-9 and past coding TG-10 this is **exactly the two-sided full binary shift**: one bit leaves the binary future and enters the ternary past. The product of binary Haar and the equal-bit Cantor measure is invariant, by the two-sided Bernoulli coding. Nothing is imported from or assumed about the real Collatz trajectory's ergodicity. This is an exact natural symbolic extension of the specifically declared twin switch.

The finite joint reports (m future bits, r past bits) determine one class mod2^m3^r, by CRT of TG-9 and TG-10. Any such cell has infinitely many positive integer representatives; choose large enough to realize all r actual backward switch steps and m forward switches. Attach winding k=bar k+2^m3^r w. On the full completion, however,

    C₃∩Z = {0,−1}.                                (TG-12)

For positive integers with infinite legal past, the unique inverse (2k−b)/3 is a strictly smaller positive integer, impossible indefinitely (zero has only the fixed orbit 0). For k≤−2 it is a strictly greater negative integer, eventually forced to −1, whose forward orbit is fixed; hence no such k can have an infinite legal past. Both 0 and −1 are actual fixed points. The positive integer sequence has finite ancestry in this switched map; its infinite completion does not identify a positive ordinal. This is the same source-vs-completion warning seen in APHEXI and GEMINITATIS, now with an exact binary-to-ternary past/future mechanism. Every finite future and past cell is realizable, yet the full positive integral intersection is empty. For an actual positive k any finite future advances its 3-place address into successively deeper Cantor cylinders, without making that integer have an actual infinite past.

## TG-08. Carry-preserving connection to selected BBP phases [PROVED LOCAL / INHERITED]

Take GP-07 and AP-08's actual B-row shell, selected paired 5/11 born-primary phase Z, original Γ weights, and finite report period J. On the literal lane clock n=3k query one specified finite twin-switch future/past cell as in TG-07, including its entire address mark (with original n and winding saved). This is periodic in n with period 3·2^m3^r, and has complete-period mass 1/(3·2^m3^r); clip the original shell without renormalizing lost rows. It is a finite formal preview of the prescribed switching rule, not an observed future prime factorization or a replacement path.

Adjoin it to the allowed report by J'=lcm(J,3·2^m3^r), apply GP-12/13 to the *identical* phase Z. In particular when AP-08's depths have J=O(B^(1/4)), k₂=O(log B), and m,r=o(log log B), the cell mass is (1+o(1))/(3·2^m3^r) by periodic counting. Its reciprocal is (log B)^o(1), so every term in the inherited selected-power estimate divided by that mass tends to zero (including AU's exceptional logarithmic decay and the axes' J'/Q_min cost). This proves cancellation of the chosen primary characters even conditional on each prescribed growing finite binary-future/ternary-past switch cell. The same argument works for an actual finite return-word cylinder of TG-04 whenever its CRT period and reciprocal mass obey the same budget, with compatible n marking. It is not a selected full-cofactor estimate, and cannot take unbounded-depth exact integer lifts as free predictors. At full accounting the origin, intervening r(j), all primary deliveries, Γ convolution and analytic tail remain untouched. GP-08's hidden composite controls survive every finite cell, and AU-08's changed-origin matched-phase controls remain admissible as countermodels to dropped-origin estimates.

## TG-09. What is complete, what is still dark [OPEN]

Disclosed: the segment decomposition, full affine return with exact gain, all local two/three-adic witnesses and their finite word realization, nonlinear resonance and unrestricted extra carry, inverse catalogue, reference Haar and stationary ternary contraction, native twin-switch conjugacy with precise two-sided shift, Cantor stable geometry and signed integral-realization obstruction, selected cancellation on growing finite clock cells. These are exact, locally checkable statements about specified objects.

Not disclosed: control of the successive e,α words of every single positive Collatz start, quantitative exclusion of every nontrivial positive cycle or escape, constraints excluding composite arrivals at the moving square-root sieve, or cancellation of the full selected BBP cofactor. The switched pair system is not an ordinary single Collatz path; its Bernoulli law does not transport through the partner switches into that path. C₃ is a specific twin-switch stable set, not the entire ternary stationary distribution of ordinary Collatz. The reference ν_C from TG-05 is different (at depth 1 it has mass at 1, while C₃ uses digits 0,2). Neither may replace the authentic positive integer source.

Next discriminator: use the equal-depth ternary carry in TG-03 to examine actual chronological return-word correlations with the full marked BBP prime-jet receivers. Test true first incidence, matched finite past/future CRT composite controls and original zero-origin carry. A Collatz argument must bound the real gain and accumulated nonlinear debt for one selected orbit, not average the Bernoulli world; a twin argument must pay the lower-bound/parity obstruction; a π argument must pay the paired full complementary interference. They are distinct remaining gates.

## Reproduction

Run `python transitus_probe.py > TRANSITUS_RESULTS.json` and dedicated unittest. The receipt checks actual odd starts and literal accelerated steps, exact return/real gain, finite word CRT and inversion, all tested inverse catalogue branches, arbitrary extra-carry constructions, two independent stationary-law recurrences, binary future/ternary past enumeration, actual twin switch/composite mutation, and literal BBP recurrence across all skipped clocks in sample. Exact Fraction results use finite certificates; reported decimal TV is only a display. [Claim ledger](TRANSITUS_CLAIMS.md) and [receipts](TRANSITUS_RESULTS.json).
