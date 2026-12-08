# Chronology of the four-tap BBP state

Let $F_i=\sum_{j=1}^8 P_j/(8i-8+j)$, with $P=(4,0,0,-2,-1,-1,0,0)$. The physical recurrence has $U_0=0$ and $U_i=16U_{i-1}+F_i$. For $p=37,73$ and $n\ge1$, write $k=\lfloor\log_p(8n)\rfloor$. The denominator loss is $k-\max(0,-v_p(U_n))$. The integrated [forward certificate](../interferentia_nine_clock/UNITS.md) proves sharp maxima of 60 and 1, respectively.

## D1. Reversing the order of arriving forces removes every denominator loss

**Disclosed, by finite-field exhaustion and a reduction valid at every clock.** Fix $n$. Start at zero and feed the *same* update $x\mapsto16x+F_i$ the sequence $F_n,F_{n-1},\ldots,F_1$. Its terminal state is

$$
 W_n=\sum_{i=1}^n16^{i-1}F_i,\qquad v_{37}(W_n)=-\lfloor\log_{37}(8n)\rfloor,\qquad v_{73}(W_n)=-\lfloor\log_{73}(8n)\rfloor.
$$

This experiment fixes every address, force, and cutoff. Reversing the arrival order changes the age assigned to each force. The same $W_n$ can itself be computed in ascending $i$, by adding $16^{i-1}F_i$.

*Proof.* In $p^kW_n\bmod p$ the surviving addresses have the form $p^ka$, $1\le a\le m=\lfloor8n/p^k\rfloor<p$. For integer $s$, put $c_s(b)=P_{1+((b-1)\bmod8)}16^{s\lfloor(b-1)/8\rfloor}\pmod p$. Since $16^9=1\bmod p$, this numerator depends only on $b\bmod72$. Thus

$$
 p^k W_n=H_{p,f,1}(m)\pmod p,\qquad
 H_{p,f,s}(m)=\sum_{a=1}^m c_s(fa)/a\pmod p,\qquad f=p^k\bmod72.
$$

At 37, $f=1,37$ according to the parity of $k$, since $37^2=1\bmod72$. At 73, $f=1$. Starting at zero, add the displayed summand for $a=1,\ldots,p-1$ and test each resulting prefix. The three rows have 36, 36 and 72 prefix values. They occupy respectively 16, 14 and 32 distinct residues, all nonzero. [direction_probe.py](direction_probe.py) implements the complete finite enumeration, including the original $s=-1$ as a positive control. The leading residue of $p^kW_n$ is therefore always a unit. This also covers $k=0$.

Literal rational arithmetic gives a small direction witness at each prime.

| Clock | Prime | $v_p(U_n)$ | $v_p(W_n)$ |
|---:|---:|---:|---:|
| 116 | 37 | 0 | −1 |
| 119 | 37 | +1 | −1 |
| 274 | 73 | 0 | −1 |

The first original loss at 37 occurs at clock 116, and the first at 73 occurs at clock 274. For $k\ge1$ the first leading-zero cells start at multipliers 25 and 30, giving $\lceil25\cdot37/8\rceil$ and $\lceil30\cdot73/8\rceil$. Before the first prime birth the available denominator depth is zero.

## D2. Nine radix phases distinguish the source weighting

Use depth-one witnesses for the signed octave weights $16^{s(i-1)}F_i$ in the same prefix. Only $s\bmod9$ enters this table. Each entry lists the full set of multipliers $1\le m<p$ with $H_{p,f,s}(m)=0$. A dash denotes the empty set.

| Exponent $s\bmod9$ | 37, even $k$ | 37, odd $k$ | 73 |
|---:|---|---|---|
| 0 | — | — | — |
| 1 | — | — | — |
| 2 | — | — | 36 |
| 3 | — | 5, 14, 15, 16, 22, 23, 24 | — |
| 4 | — | — | 9, 10, 11 |
| 5 | 28 | — | — |
| 6 | — | 22, 23, 24 | 29 |
| 7 | — | — | — |
| 8 | 25, 26, 27 | 25, 26, 27 | 30, 31, 32 |

The normalized source $16^{1-n}U_n$ uses $s=-1\equiv8\bmod9$. Among all nine leading-residue weights, it alone admits a loss at both primes and in *both* 37 scale parities. This compares existence in each column, at potentially different clocks. The table concerns top digits. At higher precision, integers congruent modulo nine can yield different weights.

## D3. Reordering a sum, inverting an update, and finite entropy

**Disclosed.** Evaluate the already weighted terms $16^{n-i}F_i$ in any order and their exact rational sum is still $U_n$. Start from $U_n$ and apply $x\mapsto(x-F_i)/16$ for $i=n,n-1,\ldots,1$ and the state returns exactly to zero. D1 instead reverses the order of the forces fed into the forward update.

For either prime, if the entire forcing list up to $n$ is known, every scaled step on $z=p^kx\bmod p^L$ is the permutation $z\mapsto16z+p^kF_i\bmod p^L$, for any $L\ge1$. Each shift is $p$-integral and 16 is invertible. In particular the Shannon entropy of **any distribution on that fixed finite seed ring**, transported through this known list without discarding digits, is preserved. The denominator loss tracks leading zero digits of one state relative to its available depth. Thermodynamic cost or entropy of a random forcing model needs a specified source and observation rule.

See [MEASUREMENT.md](MEASUREMENT.md) for the frequency and first occurrence of maximal loss.

**Replay.** `python direction_probe.py` checks all 1,296 first-digit cells across the nine exponents, the exact direct forward and reweighted states through clock 750, weighted-sum reordering, inverse updates, and the calibrated discrepancies at the clocks above. Rerunning `resolution_probe.py --verify` in the linked source directory recomputes the two deep indices using its two modular summation methods.
