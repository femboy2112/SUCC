# Every finite accelerated word can hide beyond exhaustion

**SA-3 through SA-5 · proved on finite positive trajectories.** Use
positive odd accelerated T, with the root loop left available. A
letter a is the exact valuation in (3x+1)/2^a. At a cut i a lag-L
witness means a smaller positive odd source reaching the very same
state by at most i+L accelerated letters. This includes the empty
right path. It tests a possible **least** counterexample.

> For any nonnegative L and any finite positive valuation word W,
> there are infinitely many ordinary positive starts which have
> already exhausted the original quotient before executing W,
> and have **no** lag-L witness at **any** cut through the end of W.

This quantifies over all legal competing words and exponents, including
different lengths and arbitrary earlier departures. The constructed
start depends on W and L. There is no infinite positive survivor
constructed by passing to a limit.

## 1. A finite signed problem

For an accelerated word v of length k and binary cost D=sum(v) write

    F_v(t) = (3^k t+C_v)/2^D,     p(v)=F_v(−1).

The letters here may act as formal affine functions. Legality is a
separate requirement on positive paths. Call v trimmed when its first
letter is at least 2. Delete all initial ones when taking a formal
image of −1. On the first remaining letter the numerator is −2.
It stays 2 modulo 4 since each later update is z←3z+2^d at current
cost d≥2. Thus a trimmed representation of p(v) necessarily has the
same D and length at most D−1. Its numerator is never zero.

The exact inverse test in [tail.py](tail.py) starts from Z=2^D p(v).
If the preceding cost is b≥2, test (Z−2^b)/3 for integrality and
residue 2 mod 4. Recurse with that numerator at cost b. A branch
may end at −2 with its remaining cost as the first letter. Short
branches are pruned by the upper length b−1. This is finite even
when the original positive input is far too large to materialize.

## 2. Exact transfer to a selected path

Take a trimmed v, E=D−k, a lag L≥0 and

    x+1 = 2^r c,   c positive odd,   r ≥ 6E+3L+4,
    x ≡ 1 (mod 3^L),   actual word 1^(r−1) v,   N=r−1+k.

Then a lag-L witness at the terminal exists **iff** p(v) has a
strictly longer trimmed representation. Such a witness may always be
chosen at lag zero. Existence at an earlier cut also implies existence
at N by extending with the shared suffix.

**Sufficiency.** Suppose the longer word has length u. The source

    z=(x+1)/2^(u−k)−1

is positive odd and strictly smaller. Use 1^(N−u) and the longer
word. Equal formal image and the powers of two give the same
terminal y. An integral odd terminal and this integral positive source
ensure all steps are legal. Indeed at every cut, computing from the
start gives a rational with power-of-two denominator, while reversing
from the end gives the same rational with power-of-three denominator.
It is integral, odd by reverse iteration, and positive by forward
iteration. This direction only needs enough initial ones, even
without the size and ternary hypotheses above.

**Necessity.** Suppose the alternative has length j≤N+L. Set
m=min(j,N), ℓ=j−m. By the exact affine formula

    y=(3/2)^N 2^(−E)(x+1)+p(v),       −1≤p(v)≤(3/2)^k.

The bounds follow by starting at −1 and using the one-step maps.
On every positive letter the plus coordinate grows by at most 3/2,
so y+1≤(3/2)^j(x−1). It follows N−m<2E, using (3/2)^2>2.
Discard N−m initial ones on the left, arriving at X≥x. On the right
discard the first ℓ letters, arriving at z. The remaining right word
has length m and cost m+b, b≥0. Its formal inverse applied to p(v) is

    σ = z−2^(b−E)(X+1).

This is an odd integer because ν₂(X+1)=r−(N−m)>E. Each inverse
step t↦(2^a t−1)/3 sends t≥−H, H≥1, to a number ≥−2^(a−1)H.
Thus σ≥−2^b. Together with z+1≤(3/2)^ℓ(x−1) this gives
2^(b−E−1)(x+1)≤z and b≤E+L+1. On the other side

    σ ≤ 2^b (2/3)^(m−k) < 1

by discarding the nonnegative inverse carry and using m−k>2b.
Hence σ=−h, h≥1.

During the first 3b letters of the remaining right word this shadow
is a genuine negative odd orbit. At time i≤3b its difference from
the positive path retains binary valuation at least

    r−(N−m)+b−E−(i+b) ≥ r−3E−i > 0.

Here b≤E+L+1 gives r−3E−3b≥1. There are enough letters since
m−k≥r−1−2E>3b. If the magnitude
h_i≥3, then h_(i+1)=(3h_i−1)/2^a≥(4/3)h_i / 2^(a−1).
The reverse bound on the remaining suffix is h_i≤2^(b−b_i),
where b_i is the excess spent by time i. Failure to hit −1 for 3b
steps would imply (4/3)^(3b)≤2^b, impossible when b>0. For b=0
the initial magnitude is already one.

Skip subsequent ones at −1. A departure must occur because p(v) has
nontrivial dyadic denominator. Its trailing trimmed word has cost D
and some length u. If no longer representation exists, u≤k. Before
that departure the excess is b₀=b−(D−u)≤b−E. Reversing from −1
gives 1≤h≤2^b₀. Consequently

    t=b−E ≥ 0,     z=2^t(X+1)−h ≥ X.

For ℓ=0 this contradicts saving. Otherwise X=x and, modulo 3^ℓ,

    z ≡ z₀=2^(t+1)−h,    2^t≤z₀<2^(t+1).

The entry word of length ℓ and cost B has a positive odd inverse p₀
at z₀ by the image lattice. The original competing source is

    p₀ + λ(x−1),       λ=2^(B+t)/3^ℓ.

If p₀≥3 then λ≥2^t p₀/z₀>1 by the affine carry. If p₀=1,
deterministic root dynamics force z₀=1, t=0 and B=2ℓ. Again λ≥1.
This finishes the proof. This last step is the MC-4 ancestor argument
applied **after** recovering the negative integral shadow.

The height condition depends on excess E, even for an arbitrarily
long v. The constructor uses the larger 10(D+L+1) for convenience.
In particular every least candidate starting with 1^p followed by
a trimmed v with a longer representation by s letters and p≥s has
an immediate contradiction, regardless of its initial ternary phase.
For p=s the formula still gives an odd source since r=p+1.

## 3. An infinite winning family

The trimmed words (2,6,1) and (4,1,1,3) both give Z=250 at cost 9.
For every r≡95 mod 128, r>0, take x=2^r−1. The left word is
1^(r−1),(2,6,1). Indeed 3^r mod 512 equals 3^95 mod 512,
which gives these labels by the affine test at the last three steps.
The right word is 1^(r−2),(4,1,1,3) from 2^(r−1)−1. The lengths
agree and both paths reach the same terminal. Thus x cannot be a
least counterexample. At every fixed lag L there are infinitely
many of these r also satisfying r≡1 mod 2·3^L by CRT. At large
such r the preceding trimmed words (2) and (2,6) have no longer
representation. For the latter, Z=−2 modulo 4 as required and its
actual numerator is −2. Any trimmed length ≥3 has positive
numerator by the lower bound below. Hence this is a **first** win
at the displayed cut even allowing the full lag L. The previous
growth and first exit survive the MC-4 obstruction. At x=2^991−1
the receipt supplies a literal example for L=3.

## 4. Arbitrary continuation after saturation

Let W have length l, carry C, and normalized nonnegative offset
B=C/3^l. Take any h≥6 with B(2/3)^h≤1/2 and use

    v=(2),1^h,W,         k=1+h+l.

After the first 2 and h ones the formal state is (3/2)^h/2−1.
Consequently

    Z/3^(k−1) = 2+4(2/3)^h(B−1) < 4.

For any trimmed word of length u the first contribution to the
numerator is −2·3^(u−1), and before each subsequent letter i+1 the
cost is at least i+1. Hence

    Z ≥ −2·3^(u−1)+Σ_{i=1}^{u−1} 2^(i+1)3^(u−1−i)
      = 2·3^(u−1)−2^(u+1).

For u≥k+1, k≥7, this increasing lower bound exceeds 4·3^(k−1).
There can be no longer representation.

It remains to **construct the positive source**. Set c=13. The odd
state z after the 2 must follow 1^h,W. Its unique odd residue modulo
2^(D−1) is obtained by inverse steps from terminal 1 in the binary
residue ring (divide by the unit 3). The first one forces z≡3 mod 4.
We need 13·3^r≡1+2z mod 2^D, whose right side is 7 mod 8.
At r=1 the congruence holds modulo 8. Each further bit lifts uniquely
by choosing whether to add 2^(d−2) to r at modulus 2^d before lifting
to 2^(d+1). Indeed ν₂(3^(2^i)−1)=i+2 for i≥1 by squaring.
The period at depth D is 2^(D−2). Simultaneously require
13·2^r≡2 mod 3^L. Odd r already works mod 3, and adding multiples
of the binary period lifts one trit at a time by ν₃(4^j−1)=1+ν₃(j).
This constructs infinitely many r, as large as required, in one
arithmetic progression. The same recipe for other trimmed words
beginning with 2 uses c=1 for target 3 mod 8.

In PP's odd index the original m=13·2^(r−1)−1 is smaller than
2^(r+3). At cut r+2 the consumed binary width is r+3. The original
q is then zero and stays zero. At least four padding ones still
remain before W begins. The theorem of §2 prevents any saving at
the terminal, hence at all earlier cuts. No descent or bounded-lag
merger can be forced by the presence of **any particular finite
late word** without a further constraint on how that word was reached.

## 5. Consequence for the reserve and the next test

Take W=(1,2)^m. Its normalized offset is 5(1−(8/9)^m), so h=6
works for every m. After the first exit of W, the remaining m−1
returns are (a,e)=(2,1) with actual growing inputs, slope 9/8 and
5d−a=3. At least m−2 edges also have a'=2 and w=3. All J vanish.
Thus the recurring-edge reserve of I really is needed **inside**
the surviving, exhausted language. The repeated return map is
x+5↦(9/8)(x+5). On expanding tracks the bipolar normalized channel
can decrease while the integer grows.

There is also a constraint on the *ability to start* such a long
track. In this construction h=6 and the first return has a=r,
so increasing m also increases the allowed cost of the initial
history. The theorem refutes every fixed deadline after exhaustion
and every fixed finite late-word forcing argument. It gives no
counterexample for fixed x, for an unbounded adaptive lag, or for
a rule exploiting a bound in terms of the consumed initial height.

The lag can itself grow. With W=(1,2)^m and L=m we have D=8+3m.
The first lifted r above threshold is less than
10(D+m+1)+2^(D−2)3^(m−1). Consequently along these starts
log₂ log₂(x+1) ≤ (3+log₂3)m+O(1). The required lag exceeds m
through the final cut. In particular any uniform o(log log x)
allowance fails on a growing post-exhaustion horizon. There is no
deduction about an algorithm free to continue beyond this cut.

**Next target.** Fix one ordinary x. At each late cut price the
minimum extra length of an actual smaller co-terminal source, or
infinity if none exists. Look for a bound charging long intervals
of infinite or large minimum length to the initial bit length and
to previously unspent switch quotients. Test it first on the
explicit lifts above with m growing and the 3,2,3 switch bound of I.
A terminal-only spectral moment with the labels dropped cannot
distinguish the two equal-pole representations in §3.
