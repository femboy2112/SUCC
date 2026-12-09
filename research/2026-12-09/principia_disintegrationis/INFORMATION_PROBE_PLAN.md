# Exact entropy bookkeeping probe plan

The objects and expected outcomes below are fixed before execution.

1. Uniform A, F=-A: output constant, full net information consumption.
2. Uniform A, F=2A on M=16^L: output 3A uniform, extensive input and
   output mutual information with F, exactly zero net consumption.
3. Independent uniform A,S, F=S-A: unconditional coupling zero;
   conditioning on the recorded output S makes coupling log M, while the
   observer-corrected output deficit stays zero.
4. Appending an independent hidden register changes its entropy but leaves
   the output law and information balance unchanged.
5. Literal zero-seed CRT windows B=32,64,128 and word lengths L=1,2,3:
   verify the carry and all conditional information identities for empty,
   mod-4, full-clock and output transcripts. Deep finite words may saturate
   the sample; no asymptotic law is inferred from them.

Shannon entropies of rational empirical laws are represented exactly as
rational linear combinations of logarithms of primes. Identity checks use
exact Fraction coefficients, not numerical logarithms. Any displayed bit
values are labeled floating diagnostics. Universal inequalities are carried
by the proofs, not promoted from the finite scan.
