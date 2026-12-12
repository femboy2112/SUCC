# NC-04 — Exact removal of the trivial-cycle transport (PROVED LOCAL)

Use u=(x-1)/2>=0, with u=0 the trivial cycle. For u>0 the centered accelerated branch is
    u'=(3u+2-2^(a-1))/2^a.
It is a=2 iff u is divisible by 4 (3x+1=2(3u+2)). In that case u'=3u/4. If u is odd, a=1 and u'=(3u+1)/2; if v2(u)=1 then a>=3. Hence the maximal all-2 run from any u>0 has exactly k=floor(v2(u)/2) steps, ends at
    N(u)=3^k u/4^k,
and cannot hit zero (the homogeneous map preserves positivity). This is a finite exact compression, not statistical removal of events. Set N(0)=0 and define no neutral run at the absorbed reference.

## Charge and full finite fibers

Define the neutral signature charge
    Q(u)=4^s u/3^s,  s=v3(u), u>0,
and Q(0)=0. If a=2 then v2 decreases by 2 and v3 increases by 1, so Q is invariant. Equivalently for u=2^r 3^s z, gcd(z,6)=1,
    Q(u)=2^(r+2s) z.
Its nonzero values are exactly positive integers not divisible by 3. For q=2^t z, with gcd(z,6)=1, the entire fiber is
    { 2^(t-2j) 3^j z : 0<=j<=floor(t/2) }.
Proof: prime factorization gives precisely these solutions. The consecutive terms are exactly the legal forward neutral transitions until the canonical endpoint
    u_q=2^(t mod 2) 3^floor(t/2) z.
The largest element q is the opposite endpoint of the chain. Thus Q and the position j (or remaining run length) determine the original state exactly. A normalized neutral path is a finite arithmetic chain, not a source erasure. Distinct fibers are disjoint. No claim of a genuine Hamiltonian conserved by all Collatz steps.

The defect-only macro map on q>0 not divisible by 3: take u_q, execute its actual non-2 branch, obtaining v; if v=0 absorb, otherwise set q'=Q(v), and retain holding time 1+floor(v2(v)/2), plus source word/label. Then canonical u_q' is reached after that many actual accelerated steps. Initial neutral run length is paid separately; define q=0 absorbing. Actual termination iff this induced trajectory reaches 0. No nonterminal orbit can stay in a single neutral run forever, since v2(u) finite. A cycle in the induced graph lifts to a genuine accelerated cycle when its canonical states and intervening actual branches are retained, and conversely every nontrivial positive accelerated cycle meets the defect gates. Different initial states in one fiber may have different elapsed times, but share the same forward tail after neutral normalization.

**Killed analytic mirror.** Let tau(u) be first hitting time of 0 in accelerated steps (possibly infinity). For real 0<z<1 define G_z(u)=z^tau when finite and 0 otherwise. For nonzero q, let v(q) be the result of the actual non-2 step from u_q. Define
    (A_z f)(q)= z^(1+k(v)) f(Q(v))  if v>0, otherwise 0,
    r_z(q)=z  if v=0, otherwise 0.
Here k(v)=floor(v2(v)/2) for v>0. On bounded functions ||A_z||<=z, so the exact hitting-generating function restricted to canonical states is
    H_z=(I-A_z)^(-1) r_z,
by the convergent Neumann series and deterministic first passage. For arbitrary u>0,
    G_z(u)=z^k(u) H_z(Q(u)).
This is an exact held-clock version of SPECULI SP-04 after removing neutral transport, not a proof that H_z->1 pointwise. Marking the original clock is necessary; treating every macro as one original step changes the time law.

## Crucible: neutral charge is not a global Lyapunov function

For s>=2, take u=16*3^(s-1)+2. This is a canonical endpoint (v2=1), v3(u)=0. Its next accelerated valuation is 4, giving v=3^s, also canonical, and hence
    Q(u)=16*3^(s-1)+2, Q(v)=4^s.
The real state decreases strictly, but Q(v)/Q(u)->infinity. Thus replacing neutral contraction with a conserved charge does not justify global monotone descent on that charge. Also u=1 (x=3) has the actual a=1 branch to u=2 (x=5), increasing charge 1 to 2 before termination. The quotient simplifies the computational signature without proving well-foundedness. Need a genuine global ranking or source-dependent bound on defect-only paths, not a neutral-only invariant.

Validation: exact finite chain and macro replay for 50,000 centered integers; independent backward/forward chain enumeration matches; explicit unbounded-charge family tested at s=2..30. Infinite class and amplification statements follow analytically.
