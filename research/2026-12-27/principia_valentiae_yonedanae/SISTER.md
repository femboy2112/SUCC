# Read-only sister-work crosscheck

The following are GitHub connector reads of private repositories at their
main refs, pinned by returned content blob SHA. No changes, ledger promotion,
or formal reproduction in either old repository were attempted.

| source | Git blob |
|---|---|
| femboy2112/collatz: HANDOFF.md | f6a0b97efa83648e4540a14f20cd33f05ff5be8b |
| femboy2112/collatz: docs/RESEARCH_INDEX.md | 7a07f313fbc4ae1a72e2404b374c58da3fed9b7e |
| femboy2112/collatz: research/aletheia_source_locked_cofinality_ten_round_2026_07_28/README.md | 48fd06dac5b71a1891c15695f4870cfecbdda893 |
| femboy2112/collatz: research/aletheia_q21_terminal_fibre_rounds_10_to_12_2026_07_29/README.md | 3c9b9c2fe76968a5f9ef10494f935038191d77bb |
| femboy2112/collatz: research/aletheia_q21_independent_certification_2026_07_30/README.md | 421763574075979f4e88bff0e609634ca6d2327e |
| femboy2112/collatz: research/C0390_SHARPENED_REDUCTION.md | 42d07fe03ee79c9624eadd24a049f4129cd1530e |
| femboy2112/collatz-proof: STATE.md | bcc8a03ae0cffc9a787f47d5ad4e2b5fe8a32cc9 |

These are source-family leads, not independent validators of every theorem.
In particular C-0390's dependencies remain subject to that campaign's
formalization/audit gates. The present packet does not depend on C-0366 or
any reported external exhaustive class-record searches.

## The exact cospan bridge

The July source-locked campaign identifies the common-future goal:
for every x>1 find m<x with checked positive paths to a common endpoint.
This is equivalent to Collatz by induction, since reaching a common future
with an already rooted m roots x; conversely use m=1 when x is rooted.
The valence projection supplies such a cospan *inside each triad*, but
if x is already the smallest slot it need not supply a smaller integer.
The arithmetic shell quotient is not the induction map: F(x)=m/3 has
the explicit 4-cycle from the main packet. What is missing is a
source-preserving comparison cospan, not an abstract category equivalence.

Two words u,v with native affine coordinates P_u,H_u,C_u and P_v,H_v,C_v
give a lawful common-future pair precisely when the same positive odd y
satisfies both integral inverse congruences and yields positive seeds.
The source constraint fixes y=(H_u x+C_u)/P_u. Terminal compiler freedom
over y disappears at that point. In particular enlarging the prime bank,
or choosing a more distant phase lift, cannot be silently used to alter
the fixed seed. This is the same obstruction as the old campaign's
source-locked coverage/properness target, now expressed as h_r(x) tightness.

## Ordered carry decoder (positive-word domain)

The q21 dossier notes that terminal integrality is already automatic
after source matching, and that carry alone misses the last valuation
(C of (1,1) and (1,2) is 5). There is nevertheless an exact injectivity
theorem for the *complete* positive-word coordinates (n,V,C).
For n≥2, C−3^(n−1)=2^a1 C_tail with C_tail positive odd, hence
a1=v2(C−3^(n−1)). Divide by 2^a1, subtract the next power of 3,
and repeat until the terminal length-one carry 1. The last label is
V−sum of the recovered labels and must be positive. For n=1 require
C=1,V>0; the empty word is (0,0,0). Thus ordered finite positive
words are fully recoverable from the exact affine triple, not C alone.
This says nothing about group-completion uniqueness of raw signed
histories, nor does it authenticate the seed. The constructive replay
still needs the source mark.

## Re-route around the two doors

The August handoff identifies the first coefficient crossing sign
problem with the open coefficient stopping-time conjecture, and notes
that short-cycle finiteness is not emptiness. Our direct finite compiler
makes those distinctions vivid: arbitrarily deep deficient prefixes may
belong to rooted trajectories, and a phase count is not a source height
bound. C-0390's candidate cycle/permanent-deficiency decomposition is
compatible with the new positive subsolution target but is not used as
a premise. A successful certificate would cover both doors at once.
A failed certificate can be decomposed into cycle and deficient-tail
controls for diagnosis. The 4-cycle of the *compressed* map is a hostile
control for any attempt to confuse compression dynamics with chronology.

Next: attempt explicit seed-relative reserve certificates against the
inequality f(x) ≤ p(x)f(Tx). A globally strictly decreasing function
of x alone cannot work even for 3→5: since p<1 and T(x)>x,
f(x)≥f(Tx)>p(x)f(Tx). A growing rail requires a state or history
sensitive certificate. At r successive a=1 edges the inequality requires
f(x) ≤ (3/4)^r f(T^r x); long but ultimately rooted growth chains are
essential holdouts. Do not claim that chronological Gamma invertibility
or the finite masked Talisman ports imply the required boundedness.
