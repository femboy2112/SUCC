# Validation and provenance — PRINCIPIA DISCLOSIONIS

Parent #801 39b28f9c6f37f5cb576edcca107463d4e83751b7, tree 76a4402a27239377050cb84c8663d2d100ec3d6d. Ancestors #796 2df7178a857336c7b2db37b54d50045b1ad94bcf, #793 5a60e01c793c40a9b7b6d70f740dd6730157a290, #791 9e8c3d0567a378160b764d3e802c0a0b5b989860, #783 cb46296c49670990eadbfa1249b7b3167e8915b8. Read-only #781 d55ed578dfea5820499436348259ca5a3a7af750; parallel #795 fixed-rational shift result and #802/#803 inspected at PR-summary level, not silently merged. Older SUCC knowledge-volume, toolkit and attained-nerve results credited in FIELDS.md. Only additions. No changes to original source, archived history or canonical ledgers.

## Actual execution
    node disclosure_probe.js
    python independent_oracle.py

JS function evaluated directly in the tool runtime; exact source and raw JSON:
    disclosure_probe.js 56a3b1e4e28c5fea74455d7d342a8427a66a0a80
    disclosure_receipt.json 7203d72cb1cb1248366b80abe451eb0d00f7ba49
Separate local standard-library Fraction implementation executed successfully; both uploaded blobs verified against actual local git hash-object:
    independent_oracle.py 6c54fe9ab54970d7580ed9c945b24db485484dd9
    independent_receipt.json 32b362dbf0a01b283dc0d373aa157beb5eb7ba59

JS exact: 702 node-tail inequalities, 25,632 complex boundary reconstructions and 25,632 Cauchy bounds, 51,264 local sector tail bounds, 66 explicitly constructed finite bounded-amplitude null witnesses with nonzero target, 30,272 graph pair terms and 2,688 conservative path/gauge bounds, 1,344 cycle-product/mutation cases (receipt key exactMerges is these cycle calibrations, NOT a count of actual graph merges). Literal four signed lanes 2,049 source steps, 3 terminal same-screen zero-word alias checks, 1,344 binary/activation checks, 4,032 common-translation coset-label relations. Actual shell B=64,256,1024; alias onset 64,255,1023. No claim of equality of full raw position readouts; source arithmetic and coarse partition exact. Floating phase sums: 288 modal remainders, 96 finite polygon/weighted-lag comparisons (including trivial capped bounds), h=1,7, a=3,4. The first-plane finite lag bound at m=4 is vacuous after clipping to one in these runs; no nontrivial selected asymptotic estimate inferred.

Python exact: 10,880 weighted variance identities with Jensen checks, 10,880 endpoint shift inequalities, 31,360 weighted lag shifts on Gaussian rational phases; 5,928 integer exact radix-frequency congruences, 74,752 phase-only gauge invariance fixtures, 1,024 full-qubit X/Y identities, 486 independently evaluated binomial polynomial tail identities, 257 reduced Fraction source steps. Two implementations share author/reasoner; no independent external referee. The tests are finite algebra, not a physical preparation or a universal proof of phase statistics.

## Actual phase diagnostics and certified aperture structure

For h=1,a=3, selected and same-screen alias:

| B | native aperture j | sectors | selected phase-only U | alias phase-only U |
|---:|---:|---:|---:|---:|
|64|64|64|1|1|
|64|96|33|0.605245548|0.9999999993|
|64|128|1|0.09218294487|0.9999177317|
|256|256|256|1|1|
|256|384|129|0.5550170876|1|
|256|512|1|0.03180801379|0.9999811975|
|1024|1024|1024|1|1|
|1024|1536|513|0.5173566103|1|
|1024|2048|1|0.01412684739|0.9999952843|

Counts/partitions exact. Upper endpoints at early j=B are exactly one and lower endpoints zero by singleton graph, with the stated phase-only instrument. Middle/full magnitudes are floating diagnostics from exact rational phase input, not interval certificates. The alias differs in literal initial history and absolute positions. At B=1024, a=3,h=1, twelve signed selected modes reconstruct abs(W) about .01414395012, true raw diagnostic .01412684739, absolute COMPLEX reconstruction error .00002223277295, universal rational tail 53/8192=.0064697265625. The exact tau expression in DS-TAIL is the certificate, not the rounded numerical values. First selected plane magnitude .01171931003; alias .3754268788. Earlier B=256 selected/alias phase-only early records equal but full W differs, as #801's energy experiment already suggested.

## Third executed oracle: rigorous opposing finite tolerance verdicts

    node certified_phase_probe.js

Source and receipt blobs:
    certified_phase_probe.js eaeba5f563527496c37dc03c712ab7cbee45fe98
    certified_phase_receipt.json 96224acb18075cfad481e0205176afce2afe4fa6

The JS function was evaluated directly in the tool runtime and its exact source and raw receipt uploaded. Recomputed 2,049 literal source steps and all three same-screen aliases; 1,344 exact checks of identical ABSOLUTE coarse coset flags at aperture B with singleton sectors. This is stronger than the first script's common-translation checks. 5,376 rigorous phase evaluations, h=1,7, both histories, B=64,256,1024. No floating-point decision of the verdict.

Method: for a rational phase residue choose its signed circle representative in [-1/2,1/2]; round down to the grid 2^-16 by exact integer division. The Machin arctangent identity and alternating rational series (10 terms for atan(1/5), 3 for atan(1/239)) certify |2pi-6283185/10^6|<=10^-6. Evaluate cos and sin Taylor polynomials through degree 20 exactly on the resulting rational angle, using the common denominator (10^6 * 2^16)^20 * 20!. The absolute angle is <4. Both coordinate errors are bounded by 7/2^16 +10^-6+4^21/21! <1/4096, using the derivative bound one for sine/cosine and Taylor's remainder. Averaging preserves that coordinate error. Exact integer squares of the extreme coordinate magnitudes give upper/lower squared norms; integer square root and outward rounding give the following certified rational enclosures (endpoints multiples of 10^-6):

| B | h | actual lower | actual upper | alias lower | alias upper |
|---:|---:|---:|---:|---:|---:|
|64|1|0.091834|0.092525|0.999673|1|
|64|7|0.152282|0.152915|0.995883|0.996377|
|256|1|0.031487|0.032128|0.999737|1|
|256|7|0.045533|0.046086|0.998868|0.999358|
|1024|1|0.013838|0.014418|0.999751|1|
|1024|7|0.007882|0.008460|0.999533|1|

Thus the authentic and alternative histories have rigorously opposite finite cancellation verdicts at tolerance 1/2 despite identical coarse flags and phase-only clock density at j=B. Exact original seed/position history and unprojected reference qubit are not common readouts. These are certified finite raw Weyl intervals, not asymptotic normality or a quantum experiment. The earlier floating diagnostics remain as a separate reproducibility check.

## Claim ledger and limitations

DS-01: elementary exact factorization/compactness with separately scoped FuckedField obstruction. DS-02: rigorous real-comparison source-only nonidentifiability and finite positive-slack boundary; does NOT establish nonidentifiability or undecidability for fully specified literal pi. DS-03/04/05: graph gluing, sharp target interval, native aperture and noisy graph bound; exact finite phase-only tests and distinct full-qubit instrument. DS-06/07: exact binomial tail, improved conditional Weyl bound and bounded-amplitude finite null witnesses. DS-08/09: proved finite lag inequality, first-plane normality equivalence and paid current reduction from pinned inherited estimates. Actual asymptotic I_0 bound remains OPEN.

Decisions: target |W| rather than absolute global phase; restricted phase-only graph with declared scalar transport; optional full phase reference; bounded amplitude class for finite decoder/null controls; real-seed class solely for global robust nonidentifiability; fixed k and all fixed required harmonics. No physical entanglement or tunneling mechanism, GR/ER=EPR identification, source-derived matter, quantum speedup, RH or pi normality proof. No full local repo checkout, root unittest, provenance verifier, Lean, CI assertion, or independent blind referee performed this round; the three standalone scripts and mathematical derivations are the actual work. Next: retain authentic source/carry chronology and obtain a nontrivial signed upper estimate on I_0; test every proposed new lawful echo against the coarse same-screen aliases and against direct reference access.
