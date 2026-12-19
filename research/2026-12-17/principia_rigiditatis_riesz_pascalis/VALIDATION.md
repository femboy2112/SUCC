# Validation receipt

Base: f7020038d4eb0ef03703664ac7bbcb935fa4cf2e (CO, PR #970).
The packet is additive; no inherited source or test is changed.

## Executed

- New suite: 5/5 passing, including exact rational expansion, signed
  mask decomposition, the period-five control, signed Green seams,
  and byte-for-byte reconstruction of the checked-in JSON receipt.
- Inherited dated suites: 223/223 passing across 24 suites.
- Provenance verifier, observer foundations probe and ordinal SUCC
  report probe all exited 0.
- Root-wide test discovery hit the 60-second time limit (exit 124);
  no full root-wide pass is claimed.

The first development replay omitted the current clock in the Mahler
difference; that indexing error was corrected (include m+1 terms).
The first receipt test compared JSON lists with Python tuples; this
was corrected to compare the serialized receipt, then the exact
original-numerator decoder was added and the new suite rerun.

The canonical receipt records 850 exact P/Q clocks, eight bank
cases (two native words, four windows, two harmonics), 18 Mahler
cut checks including repeated harmonic cases, and exact numerator
recovery. The arithmetic tests use finite depth even where the
asymptotic logarithmic Riesz horizon has not become nontrivial:
they validate identities, not the asymptotic decay rate. Degree
bounds can be coarse and only four bank cases have a certified
cofactor error squared below one.

Proof duties and remaining source-specific far signed stress are
separated in MANUSCRIPT.md. Finite tests do not prove the literal
selected decay, pi normality, or physical claims.
