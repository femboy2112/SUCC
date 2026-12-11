# The zero-seed signed count through clock 2,097,151

**IF-2 · CERTIFIED FINITE.** On the 15 dyadic shells below, the signed far term is positive seven times and negative eight times. The last three signs are $+,-,+$. This extends the controls on the [fixed-width criterion](../../../docs/principia/PROOF_SPINE.md) and [PS-04/05 sweep](../../2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md). It refutes either universal sign on this range. No bound on the eventual sign, scaled magnitude or rate follows. The [other census](BOUNDS.md) measures a different bank.

For each $B$, take $U_0=0$, the four signed poles and $y_n=v_n$ on $B\le n<2B$. The same intervals below hold for the raw $y_n=x_n$. Use the original chronological mask. A block starts at $B$ and at every subsequent clock $n$ with $2n-1$ prime. Ordered pairs are far when their block indices differ by **more than** $K=\lfloor B^{1/5}\rfloor$. Near includes every diagonal pair. With $K_1(t)=16(1-16\|t\|)_+-1$, write

$$
 A_B=B^{-2}\sum_{\rm all}K_1(y_n-y_m),\quad
 C_B=B^{-2}\sum_{\rm near}K_1(y_n-y_m),\quad
 L_B(1)=A_B-C_B .
$$

The table multiplies all three by $B$ to display finite fluctuations. TARGET PS asks for $\limsup L_B(1)\le0$ **without** this multiplier. In particular positive entries need not violate the target. The scaled diagonal by itself is exactly 15. Its apparent proximity to the scaled near column is an observation on these shells.

| $B$ | $B A_B$ | $B C_B$ | $B L_B(1)$ |
|---:|---:|---:|---:|
| 64 | [10.115514, 10.115515] | [13.157588, 13.157589] | [-3.042075, -3.042074] |
| 128 | [16.701203, 16.701204] | [13.367587, 13.367588] | [3.333615, 3.333616] |
| 256 | [17.693660, 17.693661] | [15.274166, 15.274167] | [2.419493, 2.419494] |
| 512 | [13.721923, 13.721924] | [14.356002, 14.356003] | [-0.634080, -0.634079] |
| 1,024 | [14.605486, 14.605487] | [13.861300, 13.861301] | [0.744185, 0.744186] |
| 2,048 | [12.557707, 12.557708] | [15.122446, 15.122447] | [-2.564740, -2.564739] |
| 4,096 | [11.029861, 11.029862] | [15.038252, 15.038253] | [-4.008391, -4.008390] |
| 8,192 | [8.270738, 8.270739] | [14.240990, 14.240991] | [-5.970252, -5.970251] |
| 16,384 | [13.092278, 13.092279] | [14.830763, 14.830764] | [-1.738485, -1.738484] |
| 32,768 | [16.009677, 16.009678] | [15.026363, 15.026364] | [0.983314, 0.983315] |
| 65,536 | [13.941582, 13.941583] | [15.092132, 15.092133] | [-1.150550, -1.150549] |
| 131,072 | [19.100616, 19.100617] | [15.104972, 15.104973] | [3.995644, 3.995645] |
| 262,144 | [20.669416, 20.669417] | [14.977916, 14.977917] | [5.691499, 5.691500] |
| 524,288 | [11.955090, 11.955091] | [15.029195, 15.029197] | [-3.074106, -3.074105] |
| 1,048,576 | [19.620693, 19.620694] | [14.936740, 14.936741] | [4.683952, 4.683954] |

## Enclosure proof

1. **Original input.** In [focal_census.cpp](focal_census.cpp), the segment $[a,b)$ sends $u$ to $16^{b-a}u+p/q$. At a leaf the fraction is $(120n^2-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)]$, by common denominator in the four poles. For a split at $m$, use $p=16^{b-m}p_L q_R+p_R q_L$ and $q=q_L q_R$. The root starting at 1 gives the exact $U_N$ where $N=2^{21}+32$. Only one large integer quotient is needed. This is forward evaluation of a rational map at the required seed.
2. **One shared endpoint.** Let $G=2^{56}$. For each clock $n$ extract the low 56 bits of $\lfloor U_N\rfloor$ shifted right by $4(N-n)-56\ge0$. This is the grid floor of $U_N/16^{N-n}$ modulo one in units of $1/G$. Subtract $\lfloor G16^{-i}r_P(n+i)\rfloor$ for $1\le i\le12$ and wrap the result. The exact pre-floor argument is $U_n+\sum_{i=1}^{N-n}16^{-i}r_P(n+i)$. The coordinate floor and 12 kick floors together cost at most $13/G$. The remaining positive tail is below $16^{-12}(8(n+12)+1)^{-2}<1/G$. For snapping add $1/H_n\le1/H_{64}<1/G$ by integer lcm. Thus $16/G$ is a common upper radius in circle distance. No binary digit away from this tolerance is assumed exact.
3. **Counting.** Put $R=G/16$. For integer circular distances $d$ the weight numerator is $16(R-d)_+-R$. Sort and duplicate the points by adding $G$. For each left index sum all forward neighbors less than $R$ away using a running integer sum and monotone end index. For an unordered pair at distance less than $R$ there is exactly one such orientation in this scan, including ties by sorted order. Double it and add the diagonal. For the near count, use block indices from an integer sieve, a moving left boundary and explicit earlier-neighbor accumulation. Subtract near from full. The [CSV](focal_census.csv) gives full, near and far integer numerators, each over $R B^2$, before enclosure. The near pair count includes both orders. The fixed machine integers are adequate here. Grid and shifted coordinates occupy 64 unsigned bits after masking, and shifts for the source prefix use two limbs. For $n<2^{21}+13$, the shifted tap numerator is below $2^{103}$ and its denominator below $2^{95}$. Accumulators even before cancellation are bounded by $64 G B^2<2^{103}$, within signed 128 bits. The anchor uses arbitrary precision.
4. **Error.** The kernel has Lipschitz constant 256 even at the seam. For every fixed mask its normalized error is at most $512\cdot16/G$, or $512B^2$ numerator units. This applies to far directly, since the mask is determined by clocks alone. [winding_probe.py](winding_probe.py) expands each numerator in both directions, scales by $B$, rounds out to millionths and verifies signs with integers. See [the receipt](winding_receipt.json). The numerical ODE and DFT controls recorded alongside it supply no premise to these intervals.

## Independent checks and mutations

[endpoint_audit.cpp](endpoint_audit.cpp) uses the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, obtained from $\tan(4\arctan(1/5))=120/119$ and the subtraction formula in the first quadrant. Integrating the geometric series for $1/(1+x^2)$ gives the alternating arctangent series. With $P=4N+80$, choose an even number $m$ of terms with $m r>P$ at $q=5,239$ and $r=4,15$ respectively. Since $q^2>2^r$ the first omitted term is less than $2^{-P}$. The integer floors of the scaled even sums therefore have upper error less than two units. The independent split stores a segment's sum relative to its initial term and the ratio to the next segment, composed by multiplication and addition.

Expand the resulting interval for $\pi$ by $16^{1-N}$ on both sides to enclose $16^{1-N}U_N$ by the BBP tail. Its endpoints have the same grid floor after multiplication by $G16^{2^{21}-2}$. This certifies the pre-kick prefix through the latest mark and all earlier marks by right shifts. At 30 shell endpoints, independently subtracting the four separate rational taps as a combined fraction before each floor reproduces the [endpoint table](endpoint_audit.csv). Increasing the last post-kick mark by one unit in a test copy was rejected. This cross-check shares the BBP evaluation and verifies endpoints, not all pair accumulations.

The Python check separately iterates four exact poles and computes both charts and the full ordered quadratic sums for $B=64,128,256,512$. Its own grid flooring costs one additional unit. Shrinking $K$ by one changes the far score beyond tolerance at $B=128$. The C++ program checks the sorted sweep on duplicates, wraparound and a radius tie, and compares with the direct count on the first four shells. An undefined-behavior sanitizer replay produced the same full CSV.

**Next arithmetic test.** Estimate the signed surplus on the actual distant pairs uniformly in $B$. A sign model that averages independent residues drops the common chronology. The last two displayed shells alone give a finite test against that shortcut if it predicts zero exactly for each shell.
