# From a real return defect to an observer's prediction error

Status: **PROVED PAPER**, by the finite derivation below. This is a
quantitative interface theorem, not a source-selected asymptotic estimate.
It composes the parent's UD-01 and UD-09 while paying the intervening map.
Finite probes are separately labelled; no formal kernel or priority claim.

## CD-01. Exact cost of folding the original phase

Fix integers `b>=2`, `M>=1`, `L>=1`, and an arbitrary probability law on
`z in [0,1)`. Let `Q=b^L`, `A=floor(Qz)`, and
`B=floor(Q{Mz})`. No stationarity, independence or normality is assumed.
Then

    H(B | A) <= log min(M,Q),
    L log b - H(A) <= L log b - H(B) + log min(M,Q).

All logs are natural. If `z=(a+t)/Q`, `0<=t<1`, then
`B=(Ma+floor(Mt)) mod Q`. For fixed `A=a` there are at most `min(M,Q)`
possibilities. This proves the conditional entropy bound. The second bound
follows from `H(B)<=H(A)+H(B|A)`. The half-open radix cells align exactly;
an extra `+1` cell is unnecessary. This is the finite branching/dispersion
mechanism behind classical rational-multiplication normality preservation;
see Doty, Lutz and Nandakumar, *Finite-State Dimension and Real Arithmetic*
(2007), https://arxiv.org/abs/cs/0602032, especially its log-dispersion
argument. The present bound is proved directly for our empirical law.

The more precise, measurable replacement is the actual `H(B|A)`. Using
that replacement requires the authenticated joint digit law; it cannot be
asserted small because the observer does not control the source.

## CD-02. Finite return-to-observer certificate

Use the original BBP source and tail in the parent dossier. Fix
`d,p>=1`, `0<=a<p`, a shell `[B0,2B0)`, and its ordered clock sector

    I={n0+jp: 0<=j<N},  M=16^d-1,
    z_n={16^n pi/16},  V_n={U_(n+d)-U_n},
    R_n={M z_n}.

Let `E_L` be an **upper bound** on an authenticated normalized circular pair
count `16^L C/N^2`, including all ordered pairs and the diagonal. Its padded
raw or corrected coordinates must contain every pair of completed returns
at distance at most `16^-L`. The radius must pay the maximum pairwise
coordinate-to-completed return error.
The original radius `16^-L+2r(B0+1)/15` suffices. The signed-tail refinement
in [ARITHMETIC_TRANSFER](ARITHMETIC_TRANSFER.md) also suffices.

If `p_L` is the empirical distribution of the first `L` digits of `R_n`,
then `Q_L=16^L sum_w p_L(w)^2 <= E_L`: a same-cell completed pair has
circular separation at most `16^-L`, and the radius pays its error.
Shannon entropy dominates order-two Renyi entropy, so

    D_original,L = L log16-H(first L digits of z_n)
                 <= log E_L + log min(M,16^L).                 (1)

Now let `C_n` be the pre-symbol state of any fixed deterministic automaton
with at most `s` states, updated on the original hexadecimal digits.
Include every clock, external policy and other state needed for prediction;
do not count only one tower's state if other towers supply information.
For a future word of `k>=1` original digits put `m=ceil(k/p)` and choose
`L=p*ell`, `ell>=m`. Define

    Delta = TV(law(C_n, next k original digits),
               law(C_n) tensor Uniform(16^k)),   n uniform in I.

Then

    Delta <= min(1, (ell-m)/N
        + sqrt(m [log E_L + log min(M,16^L) + log s]
                    / [2(ell-m+1)])).                         (2)

**Proof.** Regard the chronological sequence along this sector as a stream
of base-`16^p` superdigits: the superdigit at `n` is the next `p` original
digits. Advancing one superdigit advances the original automaton by `p`
legal transitions. The header is its state at the sampled starting time.
It contains at most `log s` nats. Apply UD-01 to `ell` superdigits and
future length `m`; its proof works for any interval of `N` consecutive
starting indices, with endpoint term `(ell-m)/N`. Its block entropy deficit
is exactly the left side of (1). Insert (1), then marginalize the `pm`
digits to the first `k`. Total variation cannot increase under this
marginalization. This proves (2).

For a general sufficient header `Z`, replace `log s` by
`I(W;Z)`, where `W` is the length-`L` original block at the sampled starts.
This is a property of the empirical joint law, not algorithm text length.
The header must reconstruct every intermediate context from past
superdigits. Future `L` digits must belong to the source; circularly
wrapping a finite data file is not legitimate.

For a context-dependent forbidden set of exactly `f` of the `16^k`
possible words, the actual violation fraction satisfies

    violation >= max(0, f/16^k - Delta_bound).                 (3)

In particular, a one-symbol predictor allowing exactly its predicted
digit has error fraction at least `max(0,15/16-Delta_bound)`.
This is uniform over all transition tables and initial states in the
declared state budget. A mask forbidding one digit gives `1/16` instead;
these two model classes must not be confused.

## CD-03. What the finite cost exposes

For fixed `d,p,s,k`, if `liminf_(ell->infty) ell^-1
log(limsup_(B0->infty) E_(p ell))=0`, first take `B0` to infinity at a
fixed `ell`, then take the indicated depths. Equation (2) gives the
parent's conditional-uniformity conclusion without assuming normality
inside the proof. For the **actual normalized collision count**, this is
the parent's normality-equivalent criterion, not a newly proved premise.
When `E` is only a chosen upper bound, its subexponential growth is a
sufficient certificate; a needlessly large upper bound need not satisfy
the condition even on a normal source.

There is a severe finite conditioning cost at `d=16`:
`M=16^16-1=18446744073709551615`. If `N<=M`, the worst-case entropy lower
bound obtained from `log E+log M` cannot be positive, since
`E>=16^L/N`. With the sharper cap, `16^L<=M` is also vacuous immediately.
Thus the practical scalar `d=16` data cannot certify positive original
block entropy by this worst-case bridge. This is a failure product the
qualitative equivalence did not quantify. A small fixed lag, a joint
source-authenticated return bank, or a proved sharper joint branch law
is needed for a useful finite certificate.

## CD-04. Where lack of control enters, and where it does not

A skew product `(x,q)->(Tx,F(q,report(x)))` ensures the observer does not
change the carrier. It does not bound `I(W;Z)`. An exact time-indexed
passive generator of a computable normal stream predicts perfectly.
For example, enumerating the positive integers in base `b` and emitting
their digits gives the classical Champernowne stream; an identical passive
counter/program predicts it with `O(log n)` bits of growing working memory
at output time `n`. The program has no feedback edge into the source.
`O(log n)` memory is sublinear in elapsed time but does not satisfy the
ordered fixed-block header hypothesis: the entire future block is
determined by the header. See the separate adversarial audit.

The lawful conclusion is therefore precise: a restrictive observer with a
paid information budget cannot hide more defects than (2) permits, once
the actual selected-source collision bound is supplied. A uniform model
need not be wrong; a constant report need not expose any distinction.
Worst-case observer lower bounds do not select the actual BBP orbit.
