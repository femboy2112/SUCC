# Validation ledger — PRINCIPIA EXTRUSIONIS

Base: cb46296c49670990eadbfa1249b7b3167e8915b8, tree 05b01a2d7b8d96fe12077a0b9b595b9276d89478, PR #783. Research branch only. Read-only source donors: original October 30 time extrusion, PR #780 #778 and #783; the 3/5 depth theorem is inherited, not claimed here as a new theorem. New derivations EX-01 through EX-07 are given explicitly.

The included archive contains the exact executed Python scripts and raw JSON receipts. SHA-256 of replay.tar.gz: 6a4ca214023e0ecc1c089c83633cae392c8ffb1cd439c434c9ee44feb62a80af. Git blob verified on upload: c3d59b067db555cf88c9f569c88478db724ec78f.

Replay from this directory:

    mkdir -p /tmp/succ-extrusionis
    tar -xzf replay.tar.gz -C /tmp/succ-extrusionis
    cd /tmp/succ-extrusionis
    python arithmetic_probe.py > arithmetic_replay.json
    python geometry_probe.py > geometry_replay.json

Arithmetic is standard library Python 3.8+; geometry needs SymPy, NumPy, SciPy. No external input data. SHA-256 of files inside:
    53373cefcb16a2626a20a08b731f43fafe48b9ab426cbd8bd4d636d2553f06f1 arithmetic_probe.py
    b3b65cd01a340f65740467d3207ecbe74b764583f95bfc3a2a47815991b06176 geometry_probe.py
    b7718695dd39132de85ddef98a885e312acc7273271a4bfa0205ea18275375fa arithmetic_receipt.json
    818437a39d068bb0cd8327854e7555f2e6e79c33454a5f7b46fd40f4e143d83c geometry_receipt.json

Actual local execution, successful:
- 384 full Fraction vs modular stream checks, zero seed, literal four signed lanes.
- 8,000 affine fixed-point counts; 27,900 exact character-support checks.
- 100 genuine prime birth loops (and no-injection identity controls), primes <1500.
- 140,514 exact actual reduced-depth checks over B=625,4096,65536.
- 140,491 safe forward transitions, 248 complete cell checks, 18 exact retarded lag checks.
- 9 conditional joint-bin aperture experiments, including J=5 obstruction control. At B=65536, q3=27, q5=25, J=1, 9 intervals: observed conditional 2x2-bin TV 3277/32768; finite certified bound 460957/737280. J=5 TV 1/2, trivial bound 1, preserved rather than hidden. This is low numerator precision, not full normality.
- Geometry: two exact symbolic Hessian identities, one source jet, four rational tail brackets, one strict sign bound, four exact 4D tensor identities. Eight direct quadrature points (r=2,3.5 and A=128,256,512,1024). At r=2, A=1024, scaled curvature difference -2.3812671370 versus predicted limit -2.4002626585. At r=3.5, A=1024, -2.3259881632 vs -2.3764917799. Numerical quadrature is diagnostic, not interval proof. The analytic strict rank-2 coefficient sign is separately exact.

Claim status within stated models:
- EX-01 Fisher limit/curvature/clock-matched jet: paper proof and exact symbolic plus numerical checks.
- EX-02 reduction and EX-03 stationary spherical obstruction: paper proof plus exact tensor computation; the physical identification remains conjectural.
- EX-04/05 exact trace and prime injection contrast: paper proofs and exact finite validation.
- EX-06/07 native forward precision and corrected lag: paper proofs conditional on inherited actual-depth theorem; exact source-stream checks. Not a bound on selected real fixed harmonics.
- Full GR/QCD transduction, source-selected action deriving actual stress energy, and full signed BBP cancellation: OPEN. No universal proof by finite computation.

Limitations: this was connector-based remote repository research. Only new standalone probes executed in the local sandbox; no local full repo checkout, no root test suite, no CI run asserted, no merges to main, no independent-agent or blind-referee certification. The proofs should receive review, especially uniform differentiated Watson expansions, the inherited depth theorem, and the transport between high and low numerator precision. Distinct tools/implementations provide checks but not independence of reasoner.

Decisions: chose stationary spherical lift as a falsifiable first 4D completion, a positive Fisher quotient of the original triangle (separate from the Lorentzian Oily chart), and a closed finite trace plus forward 3/5 aperture rather than inventing new particle fields. Next gate remains HO-BIRTHFREE and the actual complementary signed pairing. Do not confuse absence of recent conductor births with absence of old-charge mediation.
