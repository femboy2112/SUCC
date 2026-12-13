# ST15–ST18 · Gaussian fluctuations at every depth, with the lattice phase intact

**Claim and provenance.** This strengthens the question raised by [#894 VG-04](https://github.com/femboy2112/SUCC/blob/30737706cdebd4b50ea9ce9b2074e6cd5e58ece2/research/2026-12-11/principia_vacui_generationis/NOISE.md). For **both split** [ST11](BOUNDARY.md) lotteries we prove variance divergence along the entire sequence, a uniform local central limit estimate, and describe the surviving resonances of that same distribution. For the **unsplit** VG-04 instrument we prove linear mean variance on all polynomial windows, strengthening the previous mean estimate. The every-depth theorem below uses connected denominator pairs and does not assert that result for the unsplit case. No physical independence is inferred.

## ST15 · A pair of clocks that cannot both go quiet

Let $b=16$, $s=8k+1$. At row $k<n$ either split circuit uses reciprocal gaps $1/D$ for edges on the vertices $s,\ldots,s+5$. The adjacent lottery joins all neighbors, the gap lottery joins $s$ to $s+3,s+4,s+5$. Edges have $D$ equal to the product of their endpoints. Use one copy of each edge for lower bounds. Both connected graphs contain the four vertices

$$
 \mathcal V_k=\{8k+1,8k+4,8k+5,8k+6\}.
$$

For an arbitrary integer $h$ coprime to 7, consider

$$
 W_n^*(h)=\sum_{k<n}\sum_{\text{distinct edges }D\text{ at }k}
    v(\{h b^{n-k-1}/D\}), \qquad v(x)=x(1-x).
$$

For **each** prime $p>7$ with $p\equiv2\bmod3$, $p\le n/8$, choose

$$
 k=(p-1)/2+i p,\qquad l=k+p,\qquad 0\le i\le6
$$

so both $\mathcal V_k,\mathcal V_l$ contain a multiple of 7. This works because the allowed clock residues modulo 7 are $S=\{1,2,3,6\}$, and $S\cap(S-p)$ is nonempty by cardinality. Both clocks are below $n$ and both have $8k+4$ or $8l+4$ divisible by $p$.

For each of these rows $j$, take centered integer remainders of $h b^{n-j-1}$ modulo its edge products. Suppose all have magnitude less than $p/18$. Two adjacent edges in a row agree modulo their common vertex, which is at least $4p-3$. They must have identical remainders as integers. By connectivity write $R_k,R_l$ for the two common values. Since $l-k=p$,

$$
 R_k\equiv b^p R_l\pmod{p},\qquad R_k\equiv b^p R_l\pmod{7}.
$$

Fermat gives $b^p\equiv b\bmod p$, and $|R_k-bR_l|<17p/18$. Hence $R_k=bR_l$ exactly. But $b\bmod 7=2$ has order three and $p\equiv2\bmod3$. Thus $b^p\not\equiv b\bmod7$, and $R_l$ is a unit modulo 7. Contradiction. Even $p\mid h$ causes no exception.

At least one edge has distance from the nearest integer at least $(p/18)/(61p)^2$, since $8l+6\le60p+2$. Its variance is at least half this distance. Each row can be charged by at most eight primes, since $2j+1=(2i'+1)p$ for $0\le i'\le7$. It follows with an absolute $c>0$ that

$$
 \boxed{ W_n\ \ge W_n^*(1),\qquad
 \inf_{7\nmid h} W_n^*(h)\ \ge\
 c\sum_{\substack{7<p\le n/8\\p\equiv 2\ (3)}}1/p
 \ \gg\log\log n .}
$$

The fixed modulus 7 is load-bearing. Under the mutation $h=\operatorname{lcm}\{D:k<n\}$ all remainders vanish. The uniform result includes joint unit multipliers on these denominators, the identity included. It requires no Galois averaging.

**Elementary prime estimate.** For $z=1+1/\log X$ use the character $\chi$ of modulus 3, equal to $1,-1,0$ on residues $1,2,0$. Its series lies between 0 and 1 by alternating terms. The absolutely convergent Euler products follow by unique factorization. Subtracting logs gives
$2\sum_{p\equiv2\ (3)}p^{-z}=\log\zeta(z)-\log L(z,\chi)+O(1)\ge \log\log X-O(1)$
by the integral bound on $\zeta$ and summability of prime powers of degree at least two. The tail over $p>X$ is $O(1)$ by the dyadic prime bound in ST12. On $2^j X<p\le2^{j+1}X$ it is $O((2^j X)^{-1/\log X}/\log X)$, a summable geometric series of bounded total cost. This proves the claimed lower bound without a prime distribution hypothesis.

**Unsplit variant on windows.** In VG-04 put $V_n=v(T_n)+\sum_{k<n} v(\{b^{n-k-1}t_k\})$. The single-slot proof of ST11 applies without change to $t_k$. The witness prime survives the signed numerator as checked in ST12, and the available denominator is $\le(6B)^4$. Thus $H^{-1}\sum_{n=B}^{B+H-1}V_n\asymp_\delta B$ for $B^\delta\le H\le B$. The pointwise argument used identical small remainders on incident edges, a property lost when the whole row is first combined.

## ST16 · Local Gaussian law, all large depths

At depth $n$, independently complete one fresh tape inside **each** unresolved prefix cell of the split circuit, conditional on its prefix. Let $C_n$ count accepted cells, $m_n={\bf E}C_n$ and $\sigma_n^2=W_n$. This is the independent continuation experiment of VG-04 with the chosen split. Every cell has its actual conditional probability $p$. Summing them gives $m_n\equiv b^n\alpha\bmod1$ since fully resolved cells contribute integers. Put $Z_n=C_n-m_n$ and $\phi_n(t)={\bf E}e^{itZ_n}$. Independently of the conditioning schedule across different depths,

$$
 \sup_{j\in\mathbb Z}
 \left|\sigma_n\Pr(C_n=j)-\frac1{\sqrt{2\pi}}
 \exp\left(-\frac{(j-m_n)^2}{2\sigma_n^2}\right)\right|
 \ \ll\ \sigma_n^{-1}\ \ll\ (\log\log n)^{-1/2}.
$$

In particular $Z_n/\sigma_n$ converges in law to the standard Gaussian. The rate in the local estimate improves to $O_\delta(B^{-1/2})$ on a positive fraction of every ST11 window, and the same local estimate holds on the high-variance dates of the unsplit experiment.

**Proof.** A Bernoulli factor has squared modulus $1-4v(p)\sin^2(t/2)$. Thus
$|\phi_n(t)|\le\exp(-2W_n\sin^2(t/2))$.
For small real $t$ the logarithm of its centered characteristic function is $-v(p)t^2/2+O(v(p)|t|^3)$, uniformly, by Taylor with third absolute central moment at most $v(p)$ and the series for $\log(1+w)$ near zero. Multiplication and ST15 give convergence of the scaled characteristic functions. For $|u|\le c\sigma_n$ with a sufficiently small absolute $c$, the log error is at most $C|u|^3/\sigma_n\le u^2/4$. Consequently

$$
 |\phi_n(u/\sigma_n)-e^{-u^2/2}|
 \le C|u|^3 e^{-u^2/4}/\sigma_n .
$$

Up to $\pi\sigma_n$ the complementary range has exponentially small integral by the sine bound. Fourier inversion of the finite probability polynomial, changing variables to $u=\sigma_n t$, and Gaussian inversion on the entire line prove the uniform local assertion. Weak convergence also follows by summing over bounded standardized intervals and using Chebyshev outside.

## ST17 · What survives the Gaussian limit?

For every integer $h$, uniformly for $u$ in compact sets,

$$
 \phi_n(2\pi h+u/\sigma_n)
 = e^{-2\pi i h b^n\alpha}\big[e^{-u^2/2}+O_u(\sigma_n^{-1})\big].
$$

This is immediate from integrality and ST16. The scalar phase is exact at $u=0$. Off these windows the sine bound controls the entire line. In particular, **the Gaussian envelope survives at each reciprocal lattice point with a phase equal to the BBP orbit**. The central peak has phase one whatever the digits. A phase-blind measurement misses this distinction even at arbitrarily high precision.

A further pathwise test needs no expectation over replicas. At any fixed real $u$, record $e^{i(2\pi h+u/\sigma_n) Z_n}$ once per depth, using independent continuations across depths. Its shell averages differ almost surely from
$e^{-u^2/2} B^{-1}\sum_{B\le n<2B} e^{-2\pi i h b^n\alpha}$
by $o(1)$ by ST15–16 and the bounded fourth-moment argument of ST8. The sign convention here gives the conjugate of ST6. The hypothetical cancellation of all nonzero fixed integer peaks in these averages would prove base-16 normality. The estimates on the central peak cannot be reused there.

## ST18 · A calibrated counterexample with Gaussian behavior at every depth

Reserve **one** of the five $j=6$ copies in the gap lottery. Apply [VC6](VACUUM.md) to that copy only, choosing a terminating hexadecimal susceptibility in its permitted interval. Preserve any prescribed finite set of early rows. All unmodified edges used by ST15 are still present, including four copies of the reserved edge. A rational threshold in the modified slot still has at most one partial suffix cylinder and its fractional variance is nonnegative. The future zero cylinder has the modified remaining conditional probability. Therefore the full ST15–17 argument applies to the changed probability, apart from the choice of target constant. Its nonzero reciprocal peaks at $u=0$ are eventually **identically one**. A computable normal choice by the same construction instead has all corresponding nonzero averages tending to zero. Both can have identical initial digits, identical passive vacuum law, and the same limiting standardized Gaussian density.

This refutes the inference from Gaussian limits, passive noise and arbitrarily close calibration alone. It keeps the precise source-selection problem alive. The terminating control changes the programmed gaps. It is not an example of the original BBP formula producing a different constant. A proof for that formula must use the exact wiring lost by the mutation.

[resonance.py](resonance.py) checks congruences, deliberate failure at a forbidden multiplier, full finite probability polynomials, and a terminating finite modification. This last regression changes the fifth row then drops the tail, checking the lattice identity only. The infinite calibrated control in ST18 instead uses the construction in VC6. The prime estimate and limit arguments are analytic proofs.

## ST15b · Every fixed multiplier and the signed momentum trace

The witness mechanism extends to **every fixed nonzero integer** $h$ with constant depending only on $\nu_7(h)$. Put $D_0=7^{1+\nu_7(h)}$. For $p\equiv2\bmod3$, $7<p\le n/(4D_0+1)$, take $1\le c\le3D_0$ with $8cp\equiv1\bmod D_0$ and $3\nmid c$, possible by shifting the representative by multiples of $D_0$. Choose $0\le i<D_0$ so that $k=(p-1)/2+ip$ has $8k+5\equiv0\bmod D_0$. Then $l=k+cp$ has $8l+4\equiv0\bmod D_0$. Both rows remain below $n$. Again $p$ divides each vertex of the form $8j+4$ on these two rows.

If all their remainders have magnitude below $p/(16^{3D_0}+2)$ the same connectivity argument forces common values satisfying $R_k=16^cR_l$ by reduction modulo $p$. But $R_k\equiv16^{cp}R_l\bmod D_0$, where $16^{cp}-16^c$ is a unit at 7 and $\nu_7(R_l)=\nu_7(h)$. This is impossible. The edge products are $O_{D_0}(p^2)$ and row multiplicities $O(D_0)$, so $W_n^*(h)\gg_{\nu_7(h)}\log\log n$.

For the adjacent tape let $f$ denote its acceptance indicator on the unit interval. At each row and slot its interval starts at the prefix endpoint $a$ and has length $\ell=b^{-k-1}q_{k,j}$. Write $\widehat f(M)=\int f(x)e^{-2\pi iMx}dx$. As in [#895 IV-05](https://github.com/femboy2112/SUCC/blob/dd56262346d875c7d8fe264d1d08c8163d6d3085/research/2026-12-11/principia_impulsus_vacui/README.md), for $M=rhb^n$ with $r\ge1$, the first $n$ rows give

$$
 2\pi iM\widehat f(M)=
 \sum_{k<n,\ \text{slots}}(1-e^{-2\pi i M\ell})
 + O(r|h|/(8n+1)^2)
$$

since all their start phases equal one and the remaining intervals have total length $b^{-n}T_n$. From $\sum_{r\ge1}(1-\cos(2\pi rx))/r^2=\pi^2 v(\{x\})$ by Fourier expansion, weighting real parts by $1/r^2$ through $r=R$ gives a lower bound

$$
 \pi^2 W_n^*(h)-30n/R-O(|h|(1+\log R)/n^2).
$$

Choose $R=\lceil C_h n/\log\log n\rceil$ for sufficiently large $C_h$. Since the weights have bounded sum, at **every sufficiently large** depth some $1\le r\le R$ has
$\mathrm{Re}(2\pi i M\widehat f(M))\gg_h\log\log n$.
This is a signed lower bound on a family of momentum readings at the actual selected depth. The witnessing harmonic can move with $n$. It does not establish cancellation of the product of the marked eigenvalues.

**Rational implementation of ST16–17.** The zero prefix can be left out of the replica experiment. This removes $T_n$ from the mean and $v(T_n)$ from the variance, preserving the lower bound ST15. The phase then reads $e^{-2\pi i hU_n}$ with error at most $2\pi |h| T_n$ from the completed one. The local law and the same moving-frequency estimate apply with that rational experiment's own variance. No completed digits are needed as inputs.
