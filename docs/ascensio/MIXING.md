# ASC-F8. Simultaneous binary refinements of the BBP label

**PROVED LOCAL.** With the exact original-zero source, unique forced permutation
and real first-cover cost of [ASC-F7](JETS.md), put
$K=k^2(1+\lfloor\log_2 k\rfloor)^2$. Then

$$
 \beta_k+2^{-k}\ \ge\ 2^{-41}/K\quad(k\ge16),\qquad
 \beta_k\ \ge\ 2^{-42}/K\quad(k\ge64).
$$

The asymptotic improvement over the cubic length bound comes from a
family of commutators whose parameters supply several random bits at
once. The constants here are conservative. This is a pointwise lower
bound for the specified lift. The [cross-depth obstruction](DECK.md)
uses a different argument. Neither rules out $\beta_k\to0$.

## 1. One family per block

Work with integral restricted series as in ASC-F7. Write products of
maps rightmost first and $[L,R]=LRL^{-1}R^{-1}$. The three generators
are $P_i=T^{-i}JT^i$ for $i=0,1,2$. A type at depth $m$ means a map
$x+2^m a(x)$ with normalized displacement $a$ of the indicated type
in ASC-F7. In particular, type A has odd displacement after normalization
at every point. Use the following results of ASC-F7, §§1–2.

* For each type $X$ there is a fixed word $W_X(m)$ at every depth
  $m\ge12$, of length at most $C m^2$ with $C=2^{15}$.
* For types $(X,Y)=(A,B),(B,C),(A,C)$ the commutator has type
  $Z=A,C,B$ respectively at the sum of depths plus
  $\sigma=0,0,1$ respectively.

A conjugation by any map here congruent to the identity modulo four
preserves type and depth. Indeed in
$V(x+2^m a(x))-V(x)$ the normalized difference is $a(x)$ modulo four
when $V(x)=x+4h(x)$. Substitution of $V^{-1}$ preserves that congruence.
Inversion negates the normalized field modulo four, preserving type.
Products of two maps of the **same** type at distinct depths keep
the shallower type. The deeper map contributes zero modulo two and,
for A and C, still contributes no odd-degree terms modulo four after
normalization at the shallower depth. All these are coefficientwise
statements.

**Family lemma.** For a power of two $b\ge1$ and $d\ge16b$, there are
words $U_Z(d,b,z)$ with $0\le z<2^b$, each the identity modulo $2^d$.
The zero parameter gives the identity. For distinct parameters the ratio
$U(z)U(z')^{-1}$ has type $Z$ at depth $d+v_2(z-z')$.

For $b=1$ use the identity and $W_Z(d)$. Otherwise put $a=b/2$,
choose the type pair above producing $Z$, and set

$$
 m=\lfloor(d-1-\sigma+a)/2\rfloor,\qquad
 n=d-1-\sigma-m.
$$

Then $m,n\ge12$ and both $m+1,n+1+a\ge16a$. With
$z=u+2^a v$ and $0\le u,v<2^a$, use

$$
 L_u=U_X(m+1,a,u)W_X(m),\quad
 R_v=U_Y(n+1+a,a,v)W_Y(n),\quad
 U_Z(d,b,z)=[L_u,R_v][L_0,R_0]^{-1}.
$$

Both leaders are fixed. In particular $L_u$ and $R_v$ always have types
$X,Y$ at depths $m,n$, even when a parameter is zero. The rightmost
inverse makes the zero parameter the identity and cancels in ratios.

Changing only $u$ gives a ratio of type $Z$ at
$m+1+v_2(u-u')+n+\sigma=d+v_2(u-u')$. Indeed for
$L_{u'}=L_u A$ the ratio $[L_{u'},R_v][L_u,R_v]^{-1}$
equals $L_u[A,R_v]L_u^{-1}$, and the inductive hypothesis applies to
$A$ up to conjugation. Changing only $v$ similarly gives depth
$d+a+v_2(v-v')$. For $R_{v'}=R_v B$, use
$[L_u,R_v B]=[L_u,R_v]R_v[L_u,B]R_v^{-1}$.
When both change the two depths lie in disjoint ranges. Factor the
ratio through the intermediate parameter and apply the product rule.
This proves the lemma, including the congruence by comparison with zero.

For any fixed address $x$, $U_A(d,b,z)x$ ranges exactly once over
all lifts of $x\bmod 2^d$ to depth $d+b$. Indeed any two images
first differ at bit $d+v_2(z-z')$, numbering from zero. This conclusion
uses the constant leading parity of A. Neither B nor C alone would
work at an even address.

## 2. Length and uniformity

Begin with a uniform power of $P_0$ between 0 and $2^{16}-1$. The
low sixteen bits are then uniform for every starting address by the
binary clock conjugacy. At scale $D=2^r$ for $r\ge4$ choose

$$
 b=D/2^{\max(4,\lceil\log_2(r+1)\rceil)}.
$$

For $d=D,D+b,\ldots,2D-b$ apply an independent uniform member of the
type A family at $(d,b)$. Continue through increasing scales until
reaching or exceeding depth $k$. Conditional on each incoming address,
the next $b$ bits are uniform and lower bits are untouched. Consequently
the output modulo $2^k$ is exactly uniform for **every** fixed input.
The entire random word is chosen independently of the input.

At each internal node of depth parameter $d'$ the fixed costs,
including the inverse of the fixed bracket, are at most
$4C(m^2+n^2)\le4C(d')^2$. Each variable child occurs twice.
At recursion level $t$ there are at most $4^t$ occurrences, each of
width $b/2^t$. Its depth parameter satisfies

$$
 d_t\le d/2^t + t b/2^{t+1}+4\le 7D/2^t.
$$

The first inequality follows by iterating
$d_{t+1}\le d_t/2+(b/2^t)/4+2$. The second uses $t\le r$,
$b\le D/(r+1)$ and $d<2D$. Including leaves, the cost of a block
is at most $196 C D^2(r+1)$. There are at most $4(r+1)$ blocks at
that scale. Summing $4^r$ through $\lfloor\log_2 k\rfloor$, the
whole word costs at most
$2^{16}+784 C(4/3)K\le2^{26}K$.

## 3. Price on the actual real phase

By ASC-F7 §3, for $g=f\circ T^3$ the mean circular change under
each generator or inverse is at most $4096(\beta_k+2^{-k})$.
All intermediate maps of each fixed word are permutations.
Telescoping and then averaging over the family gives

$$
 \tfrac12-8\beta_k\le 2\,\mathbb E d(f(x),f(y))
 \le 2^{39} K(\beta_k+2^{-k})
$$

for independent uniform $x,y$, where the first inequality is the
eight-step half turn of ASC-F7. This implies the displayed bounds
since $K2^{-k}\le k^3 2^{-k}\le2^{-46}$ for $k\ge64$.

**Control and next test.** The [finite checks](../../tests/test_deck_mixing.py)
evaluate actual words by lifting the four-pole clock. Omitting the
left fixed leader collapses the entire upper parameter when the lower
one is zero. The powers never change the chosen input measure by
themselves. The next problem is whether shorter families can still
fill every fiber uniformly, or whether one can exploit the particular
real phase without filling every fiber.
