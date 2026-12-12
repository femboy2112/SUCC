# Validation — executed focused replay, 2026-12-11 author local date

Local isolated directory /mnt/data/instructionis, namespace package containing only the new module and tests. Full clone probe failed: git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main -> Could not resolve host: github.com. Repo operations through GitHub connector. Full repository baseline, package integration, root tests, provenance verification, observer/ordinal probes, Lean, CI and external review NOT run/verified.

Command: python -m unittest discover -s tests -p 'test_cucc_instruction.py' -v

    test_actual_bbp_green_and_controls (test_cucc_instruction.InstructionTests.test_actual_bbp_green_and_controls) ... ok
    test_collatz_and_killing (test_cucc_instruction.InstructionTests.test_collatz_and_killing) ... ok
    test_finite_abel_transport (test_cucc_instruction.InstructionTests.test_finite_abel_transport) ... ok
    test_invalid (test_cucc_instruction.InstructionTests.test_invalid) ... ok
    test_native_compiler (test_cucc_instruction.InstructionTests.test_native_compiler) ... ok
    test_transfer_program_and_collision (test_cucc_instruction.InstructionTests.test_transfer_program_and_collision) ... ok

    ----------------------------------------------------------------------
    Ran 6 tests in 0.934s

    OK

Both files parsed with Python ast feature_version=(3,10); not a Python 3.10 runtime test. Coverage by exact loop counts:
- 48 deterministic five-label program fixtures (random seed 1211; no claim every fixture is distinct). Each of two encodings: 18,000 one-step state/control/core comparisons with direct interpreter and 18,000 marked inverse reconstructions; 17,280 multi-step comparisons each. 36,000 one-step and 34,560 multi-step comparisons across encodings; 36,000 inverse reconstructions.
- 225 actual counter transfer-program input pairs; merging 3 and 10 controls with inverse branch marks.
- 1,000 literal shortened Collatz inputs, inverse/killed checks, and 80 killed histogram steps for 199 seeds compared with direct integer walks.
- 180 finite rational radix orbits including transient cases, exact normalized geometric occupations, shell domination, shift TV, full and primitive Bernoulli kernels compared against independent exact integration of squared CDF primitive.
- 64 literal BBP forcing identities and exact forward recurrence, 4 finite raw BBP Green histograms checked by the independent integration method, plus dyadic-grid blindness and constant-lock controls.
- Illegal branch, target, source and predecessor rejected. Finite tests are integer/Fraction arithmetic, not an independent proof of any asymptotic estimate. IN-04/05/06/07 and the analytic bounds in IN-08 are paper derivations; their complete infinite claims cannot be tested by these finite loops. No claim that an external independent research agent verified them.

Executed Git blob hashes:
- observational_succ/cucc_instruction.py: 1cecaafdb346958fc1bcacff3f59c92dcdaa4d08
- tests/test_cucc_instruction.py: 22402defd0bc4df2e6e093d9f2dda9ebe695553c

SHA-256 respectively:
- 28fbf9128944ff51c65086804b45d7cdb78c57b2ad040e2be9066745d7e64df4
- e78780584d96ea1a06ce75a0594c2c4630acf23b295abd360e28a4f8146d3c6b

Remote files must match these hashes before claiming the tested bytes are committed. No archive, existing production module, historical default, source seed or canonical claim ledger changed.
