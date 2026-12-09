# OR-02–03 — causal primordial-charge action and its source-native boundary projectors

Inherit #791 APX-01–05 and #790 NU-01–12. The exact source is R_0=0, R_n=16 R_(n-1)+g(n) with the original four signed lanes scaled by 15, D_n the common odd forcing denominator. Fix N=2B+1, R_N=A/q reduced. Work with fixed integer h!=0 and 0<gamma<1/2. All comparison configurations below are explicitly altered seeds; they are not the literal selected history.

## OR-02. A large bank whose first birth is already in the past

Let Q be any retained complete-primary divisor of q with log Q=o(B), including 3 and 5. Define P_B to contain the primes p>B, p>5, p^2>8N, p|q, p not dividing Q, p|D_B, and ord_p(16)>=B^gamma. The exponent at such p is exactly one because the denominator addresses through N are <=8N. The first possible active pulse is
    n_p=(p+7)/8 for p=1 mod8,
    n_p=(p+3)/8 for p=5 mod8,
    n_p=(p+1)/4 for p=3 mod4.
The last case is the address 2p on lane 6. Before this clock there is no active address divisible by p; at it the unique p-pole has coefficient a p-unit since p>5. Thus D_(n_p-1) is a p-unit and p|D_(n_p). This is the exact source birth, not an externally chosen event clock.

For all sufficiently large B, the PF-05 surviving-prime theorem (2026-11-04/frobenius_prime_saturation/PROOFS.md) guarantees p|q for every prime p>B with n_p<=B, since p>epsilon N for e.g. fixed epsilon=1/3. Multiplication by 15 does not change these valuations. The condition p^2>8N eventually holds for all p>B. The first-birth address ranges are p=1 mod4 up to 8B+O(1) (with exact residue endpoints above) and p=3 mod4 up to 4B+O(1).

To exclude the small-order primes, put L=ceil(B^gamma). Their product divides prod_(d=1)^L(16^d-1). Therefore their total log-prime mass is O(B^(2gamma))=o(B), and there are o(B/log B) of them because p>B. Removing primes in Q also costs o(B) logarithmic mass and o(B/log B) prime count. Classical fixed-modulus PNT and partial summation, already used in PF-05, now give
    sum_(p in P_B) log p = (5+o(1))B,
    |P_B| = (5+o(1))B/log B,
    S_B:=sum_(p in P_B)(p-2) = (39/2+o(1))B^2/log B.           (OR-BANK)
For the last formula use sum p over [B,cB] in either specified mod-4 class ~ (c^2-1)B^2/(4 log B), c=8,4. The removed primes cost o(B^2/log B) since each is <=8B+O(1). No assertion that all such primes survive at a particular small B. The finite replay applies the exact actual conductor and order checks.

## OR-03. A local admission defect equals the primordial charge

Take independent coordinates k_p in Z/p for p in P_B, with seed perturbation
    s(k)=sum_p k_p/p mod1.
The use of a seed mod 1 suffices for all phase observations and fractional primary conditions; a representative real lift fixes the corresponding unwrapped history R_n(s)=R_n+16^n s. From clock B onward every such perturbation is in the native activated grid after division by 16^n, because prod_p p divides D_B. The source forcing is unchanged. All other odd primary coordinates, including Q, and the full elapsed binary register are unchanged. There is no claim that these states obey the native grid before B.

At clock n_p-1 the literal source's p-primary fractional part is zero. The changed state has p-primary fractional part 16^(n_p-1) k_p/p mod1. Thus zero prebirth p-charge is equivalent to k_p=0. For each p this is a specific local source-admission test, independent of other k's. Requiring all these tests selects exactly the literal seed s=0 within this bank family. More generally for a finite old odd-prime-power seed subgroup, the full p-primary pre-first-birth absence condition excludes its entire primordial p-component; applying this to every prime factor selects zero in that subgroup. This is an equivalence to the original native activation/initial condition, not an explanation of why the prepared vacuum realizes it.

Finite path-operator derivation: work in the single prepared terminal grid G_N of #790 NU-02, with basis of position residues. Start on the subset of primordial bank configurations, and translate by the original source increments delta_n=g(n)/16^n. At n_p-1 insert the diagonal projector P_p onto positions with zero p-primary part. Under pullback through the actual translations to the initial boundary, P_p becomes exactly the projector onto k_p=0 (the native prebirth translation is p-integral). These pullback projectors commute. Product of all P_p is the hard causal origin projector on this family. Replacing each projector by P_p+t(1-P_p), 0<=t<=1, defines an exact positive Euclidean WEIGHT for a history,
    t^H, H=H_origin(k)=sum_p 1_(k_p!=0), t=exp(-beta), beta>=0.
Equivalently H is a sum of commuting positive projection operators in the prepared seed representation; e^(-beta H/2) on a uniform coherent preparation gives squared amplitudes proportional to t^H. This is a dimensionless declared soft regularization of the actual admission tests, not a derived physical Hamiltonian or temperature. The chronological placement of the projector is source-derived; the choice of equal penalty and exponential weighting is explicitly a modeling choice. No randomization of the literal selected path.

### Separate chronological filtering from retrospective terminal calibration

Define the actual terminal p-charge
    c_p=[A(q/p)^-1]_p.
The perturbation changes it to c_p+16^N k_p mod p. Thus the exact terminal reduced denominator remains q iff
    k_p != f_p := [-16^-N c_p]_p, for every p in P_B.
The forbidden value is nonzero since p||q. All other prime-primary depths and the binary register agree. This follows by CRT; an integer change in the representative of s does not affect these statements. The forbidden root is a truly source-dependent charge, computable without importing digits:
    -f_p = [sum_(n=n_p)^N 16^-n (p g(n))]_p,
where evaluation is p-integral and terms with p not dividing den g(n) vanish. This is p times the rescaled original recurrence; p^2>8N ensures the stated integral domain.

It would be incorrect to claim this terminal-unit restriction is itself a locally generated prebirth action, since it uses the terminal condition. For a fixed declared bank form the prebirth reference prior on ALL k_p, independently, with zero weight factor 1 and each nonzero weight t. The finite bank in OR-02 itself uses terminal survival and is a retrospective choice of experiment. For an advance-specified bank one may instead choose primes by their first-birth address, p>B, p^2>8N, order cutoff, and an explicitly excluded list of retained prime names. PF-05 guarantees survival of every such prime at N for all sufficiently large B. The local projector and its weight require no terminal residue f_p; terminal calibration is a separate final operation. This distinction prevents promoting a retrospectively selected finite bank into an actual autonomous prehistory. Its partition is prod_p [1+(p-1)t]. The probability of the terminal forbidden root at each p is
    t/[1+(p-1)t] <= 1/p   (0<=t<=1).
Hence total probability of ANY terminal rejection is <=sum_(p in P_B)1/p=O(1/log B), uniformly in beta>=0. Conditioning on all terminal unit constraints yields exactly the independent allowed-charge ensemble with partition
    Z_B(t)=prod_(p in P_B)[1+(p-2)t].                        (OR-PARTITION)
The TV distance between the prebirth prior and the conditioned law on the original finite set equals the rejection probability. Thus terminal calibration is retrospective and its cost is paid, not silently built into a prior that knows the future. At the hard t=0 boundary there is no rejection; the literal zero seed is the unique minimum. No prior is inferred to be physically realized.

The next dossier couples this explicit causal action to signed BBP winding. The probability/weight interpretation is a reference experiment only. A source-derived GR action that makes the prior, beta or boundary constraint dynamically necessary is still open.
