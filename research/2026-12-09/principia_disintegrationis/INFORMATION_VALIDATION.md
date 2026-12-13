# Validation and claim scope

Executed:

```sh
python /workspace/scratch/b33154e4ed0b/rails_information/entropy_probe.py
```

Result: passed. `entropy_receipt.json` is the actual emitted receipt, not an
invented or reconstructed run. The finite test used Python integers and
Fraction arithmetic. Shannon entropies are exact rational combinations of
logarithms of primes: `H(X)=log N-sum_c (c/N)log c`. Prime-log coefficient
vectors are compared exactly. Displayed bit values use floating logarithms
only for human-readable diagnostics and are not used for any assertion.

The run checked:

* 49 conditional information balance identities;
* 49 observer-output corrections;
* 49 single-carry information decompositions;
* 49 transcript-change identities;
* 24,256 record-level carry equations, including controls and repeated
  views under different transcripts;
* 13 exact closed-form entropy controls;
* 257 literal Fraction recurrence steps;
* 224 direct CRT proxy identities across B=32,64,128;
* 9 full-clock conditioning controls with exactly zero conditional
  primary and output entropy.

The arithmetic controls verify exact finite information bookkeeping.
They do not establish the primary aperture, any infinite entropy rate,
normality, or an external stochastic law for the source. Deep histograms
in these small shells deliberately demonstrate sample saturation and are
not treated as growing-resolution arithmetic evidence.

The focused source-current chart audit read the complete RC proof and
its #820 donor proof, checked its stride-two reduction, alphabet costs,
Fejer coupling, exceptional-prime quantifiers, and conditional entropy
continuity. It found no gap relative to the stated classical
Bourgain–Chang input. The root separately checked that primary input.
No numerical value for the theorem's asymptotic saving exponent was
certified by this probe.

No shared repository files, branch state, remote state, full root suite,
or CI were modified or run by this subtask. Agreement among the agents
is same-model corroboration with different derivations, not a blind
external referee.
