# Rail scrambling, hidden roots, and a reversible history register

## Scope and donor orientation

Read #820 at `3e936ce6e62020e7f18807d886cbf4ac4a0def4a`, including
CHARTS.md and OBSTRUCTION.md, and #821 at
`bf9ab2675a7b0e3288a117328b7de50430cb2634`, TL-02--08.
The former already proves the genuine one-prime chart law, its protected
signed diagonal, and the paid finite entropy aperture. The latter already
identifies the hidden binary fiber and repairs the cofinal observation
family. This packet tests operational consequences of those structures;
it does not relabel those donor results as new proofs.

All tests here use exact integers and Fractions. Finite channel enumeration
is a declared intervention on the input rails, not extra observations of
the actual source. No random clock, independent-observer, or hidden-state
prior is inferred for the literal zero-seed trajectory.

## 1. Redistributing the rails can leave their entire output unchanged

For actual primary and complementary phases P,F, write at resolution M

\[
A=\lfloor MP\rfloor,\quad V=\lfloor MF\rfloor,\quad
C=\lfloor\{MP\}+\{MF\}\rfloor,\quad
D=\lfloor M\{P+F\}\rfloor.
\]

Then `D=(A+V+C) mod M`, with the authentic carry C in `{0,1}`.
For each grid translation u, set

\[
P'=\{P+u/M\},\qquad F'=\{F-u/M\}.
\]

The sub-bin remainders, and hence C, stay fixed. The bins become
`A'=(A+u) mod M`, `V'=(V-u) mod M`. Their sum D is exactly unchanged.
Uniformly enumerating u makes each individual bin marginal uniform, while
preserving every output statistic. This is a reversible transformation
when u is retained. Forgetting u changes the observer's rail description;
it does not change the output law.

The Fourier multiplier of this channel at joint label `(k,l)` is
`1_(k=l mod M)`. With three rails and balanced translations `(u,v,-u-v)`,
it is `1_(k=l=m mod M)`. Thus its protected sector is precisely the signed
diagonal. The probe checks these multipliers by exact cyclotomic
coefficient reduction for power-of-two M, without floating phases.

For comparison, independently enumerating u and v makes the output uniform
on the M-grid, including for a locked source. That is a different channel:
it changes the sum. It cannot be used as a proof of decay of the selected
source's signed diagonal.

### Actual finite arithmetic controls

The probe reconstructs the exact zero-seed CRT split at B=64,128,256,512
and the matched-primary moving-seed lock, then tests resolutions 16 and
256. It checks the output histogram and the full discrete B2 Green energy
before and after each channel. The displayed decimals below are rounded
readings of exact rational values stored in the receipt.

| B, resolution 256 | Authentic original and balanced Green | Lock original and balanced Green | Either source after independent translation |
|---:|---:|---:|---:|
|64|0.001362691323|0.166193524996|0.000002543132|
|128|0.000508465494|0.166084739069|0.000002543132|
|256|0.000411546013|0.166318985323|0.000002543132|
|512|0.000189610446|0.166577434322|0.000002543132|

The independent result is exactly `1/(6*256^2)`, the uniform-grid Green
floor. Subtracting it gives zero excess Green. Balanced translation leaves
the original excess unchanged, including the lock. No asymptotic trend is
inferred from these four shells. The input is the literal grouped CRT
phase; the small terminal-to-completed-orbit transport remains the donor's
separate error budget.

Omitting the carry changes the output histogram in all 16 tested
source/resolution cases. This mutation checks the readout's source phase,
not only its energy: a common spatial translation can preserve Green
energy while still giving the wrong output bins.

## 2. The presently declared hidden binary fiber is forward-inert

For #821's fixed-source affine dynamics,

\[
X_n=16^nX+\iota(R_n),\qquad
p_1(X_n)=16^np_1(X)+R_n\pmod1.
\]

Every hidden binary state `X=[0,(a at 2,0 at odds)]` lies in `ker p_1`.
Therefore all such initial states produce the same forward real orbit as
the zero hidden state. They can be distinguished by additional ports, but
they do not supply an independent input to this output factor. A proposed
feedback from those hidden registers would require a new, specified
dynamical coupling beyond the currently fixed affine equation.

This is a forward statement. Inverse transport can expose different past
branches; neither the proof nor the probe asserts that the hidden fiber is
irrelevant to all observables or to the full invertible carrier.

For 16 binary states, six source clocks, and repair depths k=0,...,4, the
probe finds exactly `2^k` distinct source-corrected records, with exactly
`2^(4-k)` hidden states in each class. Native k=0 records all agree.
Previously retained shallower records add no new distinctions beyond the
deepest retained k. Every real forward output is identical. This checks
the sharp branch alphabet with the actual source offset included.

Omitting the offset fails 400 of the 480 tested equations. The probe also
checks the affine character pullback with its exact source phase. Projecting
onto odd-denominator characters before and after k forward steps differs
exactly for binary denominator depths 1 through 4k. The cutoff is a change
in which transported characters are observed, not spontaneous noise.

## 3. Positive operational content: a reversible digit-history register

In the canonical chart `0<=x<1`, the natural-extension step is

\[
d=\lfloor16x\rfloor,\qquad
(x,z)\longmapsto(16x-d,16z-d).
\]

It is invertible when z is retained. From `(x',z')`, compute
`d=[-z']_16`, then `x=(x'+d)/16`, `z=(z'+d)/16`.
For an integer initial register z0, telescoping gives

\[
z_n=16^nz_0-\lfloor16^nx_0\rfloor.
\]

Consequently the low L hexadecimal digits of `-z_n` record the latest L
output digits once n>=L. The initial register has then vanished from this
finite aperture. This forgetting occurs even on the all-zero output,
where the observed register stays zero; forgetting an initial condition
does not imply a uniform stationary input.

The tests cover six rational real states, 16 hidden integer roots, 16
forward steps, and memory depths 1 through 4. Every inverse recovers the
preceding state exactly. Distinct hidden roots have identical forward real
orbits, but their one-step inverses span all 16 real predecessor branches.

There is also an authentic finite certificate. An exact leader at clock 80
and the positive tail bound enclose beta=15*pi/16 tightly enough to certify
all its first 64 fractional hexadecimal digits, with zero ambiguous floors.
Their negative integer history registers satisfy the same recurrence and
250 recent-word checks. No imported pi digits or floating evaluation of pi
is used. This confirms that the proposed history register can store actual
source digits; it gives no theorem about their limiting frequencies.

For a general orbit, normality of x0 is equivalent to uniform temporal
frequencies in this memory for every fixed L. The registers enumerate the
same sliding digit words, with only the first L-1 endpoints omitted and an
invertible sign permutation. The quantifiers are fixed L, then observation
length tending to infinity. Taking L to infinity at a fixed finite horizon
instead produces sample saturation.

## 4. Finite depth and computability controls

A cyclic base-16 de Bruijn word of order two has 256 positions. The probe
constructs it by an Eulerian cycle on the digit graph and counts words
exactly:

| Word depth | Alphabet size | Occupied words | TV from uniform |
|---:|---:|---:|---:|
|1|16|16|0|
|2|256|256|0|
|3|4096|256|15/16|

The last deficit is a finite-horizon counting effect. It is not evidence
against normality of every continuation of that observed word.

For an explicit computable normal continuation, let D_k be a cyclic
de Bruijn word of order k and concatenate `16^(k^2)` repetitions of D_k
for k=1,2,... . This sequence is normal: for each fixed word length L,
every complete cycle of D_k, k>=L, has exactly uniform cyclic L-word
counts. Stage boundaries cost O(Lk) symbols through stage k. A final
incomplete cycle costs at most `16^k`, while the preceding stage alone
has length `16^(k^2-k)`. Both relative errors tend to zero. The finitely
many stages below L contribute a fixed error. The Eulerian construction
is a finite algorithm at every k, so the continuation is computable.

Any prescribed finite prefix W may precede this normal continuation, or
may instead precede zeros forever. The former stays normal; the latter is
nonnormal. The probe supplies both constructions after the 64 certified
source digits and after a fixed synthetic irregular word, and verifies
that every observation within W agrees exactly. A finite irregular-looking
prefix cannot decide which continuation occurred. This does not construct
an alternative authenticated zero-seed BBP future: the continuations are
controls on the inference from finite observations alone.

The exact net-information fixtures, including uniform output with
`I(A;F)=0` but `I(A;F|output)=log M`, are owned by the companion entropy
audit. They are not claimed as additional runs of this script.

## Verification receipt

`rails_probe.py --out results` completed with assertions enabled. It uses
only the Python standard library. Major counts:

- 1025 literal source steps; 1920 CRT vertices; 3840 authenticated carry
  vertices; 522240 balanced-channel and 491520 independent-channel images.
- 710022 exact Green histogram pairs; 340 each balanced/independent
  character projectors; 64 three-rail diagonal projectors.
- 480 corrected hidden ports and forward-factor checks; 30 exact binary
  partitions; 9984 affine-character pullbacks; 624 projection cutoffs.
- 1536 reversible history steps; 5568 finite-aperture forgetting checks;
  96 distinct predecessor branches; 64 completed digit certificates and
  250 authentic memory-word checks.
- 16 carry-drop mutation rejections, 400 missing-offset failures, two
  normal/nonnormal continuation pairs, and three word-depth controls.

The complete exact histograms, rational energies, finite hidden-state
partition counts, and certified digit/history records are retained in
`rails_receipt.json` (the replay writes `results/rails_receipt.json`). No full repository test suite, hosted CI,
physical experiment, source-specific mixing estimate, or pi-normality
proof is claimed by this probe.
