# Validation — 2026-12-11

Local isolated working directory, Python standard library only, namespace package containing the new module and new focused test file (not the repository's full package initializer). Full Git clone could not run because github.com did not resolve in the execution container; repository read/write performed via GitHub connector. Base main confirmed 129234acb83f00ba3f25647b67b89bcedcc143a2. No root baseline or full suite, provenance verifier, observer/ordinal probes, Lean, hosted CI, external independent review claimed.

Command: python -m unittest discover -s tests -p 'test_cucc.py' -v

Raw local output:

    test_actual_seed_holdout (test_cucc.CuccTests.test_actual_seed_holdout) ... ok
    test_all_small_supports (test_cucc.CuccTests.test_all_small_supports) ... ok
    test_collatz_group_generators (test_cucc.CuccTests.test_collatz_group_generators) ... ok
    test_exact_word_and_memory (test_cucc.CuccTests.test_exact_word_and_memory) ... ok
    test_reject_mutants (test_cucc.CuccTests.test_reject_mutants) ... ok
    test_same_marginal_collatz_worlds (test_cucc.CuccTests.test_same_marginal_collatz_worlds) ... ok

    ----------------------------------------------------------------------
    Ran 6 tests in 1.098s

    OK

Coverage: 1,365 words (length 0..5, letters 1..4), three positive seed lifts each (4,095 trajectories), all cuts of each word, independent direct numerator formula, 1,000 distinct positive odd input seeds for seven steps, 511 nonempty subgraphs of K_{3,3} checked by exact independent rational matrix elimination vs union-find, 81 affine unit-conjugation cases, explicit rectangle/forest/full-word controls and source mismatch, float, negative seed, invalid suffix and invalid denominator controls. All-one moving prefixes checked through length 29. These are exact finite tests with int/Fraction; no extrapolation to a universal proof. The direct integer iteration/numerator and incidence elimination are independent methods within one local test implementation, not independently authored research agents.

Local git blob hashes:
- observational_succ/cucc.py: 86186c2d0d9bc02498674f57b7ca02462954e7fa
- tests/test_cucc.py: d44c8f73aac68ef40bac1945df3188e134e8b9a1

Local SHA-256:
- observational_succ/cucc.py: e71199101a33be97868aaacd55dc102cce424c26ad4bf37ec5bb2df83e60e380
- tests/test_cucc.py: 36a6bdd5e9dc29e755e716bf4998aacc745d1038a4aad358d1978fe5187e511a

Remote blobs must match these before asserting the tested bytes were published. Graph Green projector, relative Hamiltonian, full group generation and irrational winding are paper derivations only beyond the finite checks specified. Next run all four required AGENTS.md commands from full checkout, compare same source/basis, and review mathematical proofs before mainline merge.
