# The native radix map between 37 and 73

## The two directions give different hexadecimal operations

Use a fixed-width period with leading zero digits retained. For an odd denominator
$n>1$, multiplication of a fraction by $16^j$ modulo one shifts its repeating
hexadecimal word left by $j$ places. Sending a nonzero numerator $a\bmod n$ to
$-a\bmod n$ complements every digit $u$ to $15-u$. These statements follow
from multiplying the repeating word by its geometric denominator $16^L-1$,
with $L=\operatorname{ord}_n(16)$ for a coprime numerator.

Here $73=2\cdot37-1$. Thus $37\equiv2^{-1}\equiv16^2\bmod73$, while
$73\equiv-1\bmod37$. The orders of 2 are 9 modulo 73 and 36 modulo 37.
The order of 16 is 9 in both cases. In hexadecimal the four nine-place words are

| Fraction modulo one | Repeating word | Operation |
| --- | --- | --- |
| $1/73$ | 0381c0e07 | Starting word |
| $37/73$ | 81c0e0703 | Shift the first word left two places |
| $1/37$ | 06eb3e453 | Starting word |
| $73/37$ | f914c1bac | Complement all digits in the preceding word |

The last operation cannot be a rotation: the order-nine subgroup modulo 37
contains no element of order two. A direct comparison of the two unit-fraction
words also rules out identifying one with the digit-reversal of the other,
even up to rotation or complementation. For example the word for 73 has three
zero digits and only one e, whereas the word for 37 has one zero and two e's.
Neither word contains an f to complement to the needed zero count. The decimal numeral reversal and the hexadecimal modular transport are
different verifiable properties of this pair.

## Signed transport at every ternary level

Use the actual factors in the parent [ternary descent](../interferentia_reciprocal_descent/DESCENT.md).
Set $m=3^k,\ q=3m,\ e=(-1)^k,\ x=2^m,\ d=2^{(m-1)/2}$, and
$H=2d(x+1)$. Write $M_m=2^m-1$ and $D_m=2^m+1-e\,2d$ with this
level's sign. The following integer quotients compare the new angular
and radial factors of the endpoint formulas:

$$
B=\frac{M_{3m}}{M_m}=x^2+x+1=1+dH,\qquad
A=\frac{D_{3m}}{D_m}=B+eH=1+(d+e)H .
$$

Indeed $(x+1-e\,2d)(x^2+x+1+e\,2d(x+1))=x^3+1+e\,2dx$ since
$(2d)^2=2x$. Conjugating the sign gives the companion $A'=B-eH$.
In particular $A+A'=2B$, and each numerator is coprime to $B$ because
$B$ is odd and $\gcd(x+1,B)=1$. The signed Bézout identity is

$$
(d+e)B-dA=e,\qquad A\equiv-e\,d^{-1}\pmod B.
$$

**All-level radix law.** The order of 16 modulo $B$ is $q$. Choose the
unique $j\bmod q$ solving $4j\equiv-(m-1)/2\bmod q$. Then $A/B$ modulo one
is the $j$-place rotation of $1/B$ if $k$ is odd, and the hexadecimal
digitwise complement of that rotation if $k$ is even. The companion $A'/B$
always has the opposite sign at the same rotation. The two integer factors of $x^4-x^2+1$ therefore give an exact pair
of complementary words at the same radial denominator. The source endpoint
uses $A$; $A'$ is obtained by the opposite sign in the integer factorization. This statement includes composite factors.

*Proof.* Since $B=(x^3-1)/(x-1)$, the order of 2 modulo $B$ divides $3m$.
It cannot divide $m$ since $0<x-1<B$. The number $3m$ is a power of 3,
so the order is precisely $q$. As 4 is coprime to $q$, the powers of 16
and 2 generate the same subgroup modulo $B$. The stated rotation is precisely
$d^{-1}$ in that subgroup. Now apply the Bézout identity and $A'\equiv-A\bmod B$.
When $A,A'>1$ they also have native period $q$. To see this note
$$
AA'=x^4-x^2+1,\qquad(x^4-x^2+1)(x^2+1)=x^6+1 .
$$
These two factors are coprime: a common prime would divide 3, and
$x^2+1\equiv2\bmod3$. At each prime of $AA'$, the order of 2 divides
$12m$ but not $6m$, hence has the form $4\cdot3^i$. If it divided $4m$,
then $x^2$ would be $-1$ modulo that prime (its square is one and $x^6=-1$),
contradicting coprimality. Thus its order is $12m=4q$. Since $AA'$ divides
$2^{12m}-1$, the same order holds for each composite factor $>1$, including
its full prime powers.

| $m$ | $A$ | $B$ | $A'$ | Shift $j$ | Sign of $A/B$ |
| ---: | ---: | ---: | ---: | ---: | :---: |
| 1 | 13 | 7 | 1 | 0 | $-$ |
| 3 | 37 | 73 | 109 | 2 | $+$ |
| 9 | 279073 | 262657 | 246241 | 26 | $-$ |

The exceptional reverse-direction complement at $m=3$ uses $d+e=1$.
There are two related cross-operations at this level: $37/73$ rotates and
$109/73$ complements the same rotated word. At $m=9$ the opposite fraction
$B/A$ gives neither a rotation nor a complemented rotation of $1/A$, since
$B^{27}\bmod A=228072$ is neither $1$ nor $A-1$. This supplies a direct
control against extending the exceptional reverse-direction claim.

## The nine-clock at the four primitive primes

The complete factorization is
$$
\Phi_9(16)=16^6+16^3+1=3\cdot19\cdot37\cdot73\cdot109.
$$
The prime 3 already has period one. The four remaining primes give the
following distinct unit-fraction repetends; the columns split each period
into three blocks in exactly the $16^3=4096$ radix of ternary decimation.

| $p$ | $\operatorname{ord}_p(2)$ | $\operatorname{ord}_p(16)$ | Three hexadecimal blocks of $1/p$ |
| ---: | ---: | ---: | --- |
| 19 | 18 | 9 | 0d7 943 5e5 |
| 37 | 36 | 9 | 06e b3e 453 |
| 73 | 9 | 9 | 038 1c0 e07 |
| 109 | 36 | 9 | 025 93f 69b |

Each row's three block values add to 4095. The general digit-sum constraint
is elementary: if $n>1$ divides $X^2+X+1$ with $X=16^m$, then
$a(X^3-1)/n$ is divisible by $X-1$ for any $0<a<n$. Its three base-$X$
digits sum to either $X-1$ or $2(X-1)$, since the endpoints 0 and $3(X-1)$
would require the all-zero or maximum integer. The table evaluates which
multiple occurs for these four unit fractions. For arbitrary numerators both
values occur, as complementation illustrates. This is a three-block instance
of the classical Midy digit-sum phenomenon. [Lewittes (2007)](https://arxiv.org/abs/math/0605182)

At the literal selected clock the [finite prime boundary calculation](BOUNDARY.md)
gives $4\cdot2701\,U_N^P\equiv110\cdot16^N\bmod2701$ for $10\le N\le18$.
Here $110=37+73$ has residues $-1\bmod37$ and $16^2\bmod73$.
The all-level rotation law applies to the rational repetends of the endpoint
factors. The displayed finite Chinese-remainder identity specifies where the
same relative phases can be read in the original source.
