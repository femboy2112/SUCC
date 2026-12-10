# Predeclared complementary-spectrum probe

Parent: SUCC #818, `8ff7af641e65c45b4503fa99e7cefb8444503dc2`.

Train shells B=128,256; untouched evaluation shells B=512,1024,2048.

Rivals:

1. A cheaply predictable / temporally sparse complementary tape is the useful
   mechanism. It predicts strong small-dictionary concentration and a digit
   predictor that improves on trivial empirical majority on held-out shells.
2. Broad marginals occur in both actual and locked tapes. Only their signed
   registration differs. This predicts comparable broad Fourier spectra but a
   large selected Green interaction for the locked tape and a small one for the
   actual tape. Circularly re-registering a tape preserves every marginal power
   spectrum exactly while altering the interaction.

Controls are the literal zero seed, matched-primary moving dyadic-seed lock,
and an explicitly synthetic SHA-256 digit word. A circular shift of each echo
tape is a registration control, not a different authenticated source. None is
a random sample from the actual source.

Exact observations: source recurrence, CRT split, digit/carry recurrences,
digit prediction error counts. All-mode B2 signed registration energies are
computed on the 2^48 phase grid with explicit absolute error <=2/2^48.
Threshold census at 1/48 uses interval comparisons, retaining ambiguity.
Floating observations: phasor FFT concentration, participation ratios, and
FFT Parseval identities checked only to a stated numeric tolerance. No finite
spectral diagnostic is an asymptotic theorem.

Model choices are fixed before results: previous-digit majority and
(previous digit, t mod 4, native birth flag) majority, training on the two
declared shells and freezing for holdout evaluation. Unknown labels fall back
to the pooled training majority. Report actual error counts; no significance
or universality claim.

The symbolic result sought independently of the computations is a cyclic
relative-delay census using CM-TILT and exact finite Parseval. It bounds the
density of coherent registrations, without asserting the selected registration
avoids them.
