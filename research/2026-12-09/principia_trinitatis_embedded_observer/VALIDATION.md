# Validation, source pins and limitations

Parent #785 f007b8ef67b5088decd32c7872850cf1664a81cb; base tree 4f6d31545eec62839fd6cc8fd3e7a23b012ed8b9. Ancestor #783 cb46296c49670990eadbfa1249b7b3167e8915b8; #778 5f02a4eb69fbef51e788fdaea178c21b1dc80593. Read-only siblings #781 d55ed578dfea5820499436348259ca5a3a7af750, #782 9e61c4f724dad640d4f0995f168385ee68168d43, #784 003f389870eb606c5c99d8d2fd41063d40c6d54f, #786 048920ba0355d5bbef4f283d35471b1eaef06540, #787 734fc24fc381b6e001849a1c66b7f5dbc97e9f6b. No frozen/production source changes. The source passport and all prior proof obligations are retained. The field ansatz and clock partition are explicitly chosen instruments, not uniquely derived by the author clarification.

## Actual replay

Archive replay.tar.gz includes geometry_probe.py, screen_probe.py and their executed raw JSON receipts. Git blob 0784397c05d9cf23af85e3747283cfe5319191c9 matches local git hash-object. SHA-256:
    00283fc2a09f233d2fe09102d505328f3e6f7705b345b28f7485182ce12b70ae replay.tar.gz
    184d261f2983d8def85a899985f6411651a9222bd0a14bef6294d582922b3eb6 geometry_probe.py
    615f58edc9d4448e3f586301e825f09122eb5497e1c65e1c3b5b4b69bd31181e screen_probe.py
    d73af50a5e3fefe4af355590223b076757403c3fd462c124002829a4ab2921b6 geometry_receipt.json
    1f9f1ee48534a57e0a24ca117ee5ed23c1a6878474308132d236b6278ea27283 screen_receipt.json

    mkdir -p /tmp/succ-trinitatis
    tar -xzf replay.tar.gz -C /tmp/succ-trinitatis
    cd /tmp/succ-trinitatis
    python geometry_probe.py
    python screen_probe.py

Python needs SymPy, NumPy, SciPy. Numerical ODEs/SVDs are floating diagnostics; the asymptotic proofs and exact rational/modular assertions are separate. Exact geometry oracle: 30 symbolic equalities (Ricci, Wronskian, Laurent cancellation, horizon derivatives, three-field normal force, exchange). Rank 2/3/7 horizon radii squared 1/48, 1/240, 1/4368. Three 260-point numerical exterior runs check positive w,Q and negative last-point matter energy with Lambda=0. These runs do not prove global inequalities; TR-05 supplies the independent paper existence argument.

Screen oracle: 64 direct Fraction vs common-denominator comparisons, 36 complete cosets, 288 lag-depth identities, 49 exact rectangle checks, 3076 exact grouped transports, 1538 one-unit mutations, four same-envelope rational changed-seed locks, ten finite driver-survival checks. B=256,1024,4096,16384; h=1,7; diagnostic H=floor(B^.7), deliberately not the theorem's asymptotic optimized schedule. At B=16384,h=1, delta=0.0673489774, selected bias=0.0109356957, lock=0.9999961285; both 90-percent squared singular-value mass ranks are 16 of 18. This confirms that rank is a sufficient route but not a necessary small-bias characterization. The finite conservative analytic bound was often trivial, retained in the receipt. No asymptotic deduction from these diagnostics.

Additional exact JS replays (code evaluated directly in the tool runtime, exact script text stored with its raw result):
    node block_probe.js
    node compass_probe.js
Block: 1316 exact decompositions, 402 Hamming bounds, 32 one-digit mutations; B<=1024. Compass: 43008 actual-depth checks, 42959 safe transitions, 48 complete-cycle checks, 128730 exact measurement margins, 98398 certified forecasts, zero wrong predictions; B<=16384, d=1,2,3, q largest p-power <=B^(2/5), K=5*16^d+1, exact BigInt. For B=16384,p=3,d=3, 14530/16384 starts certified; 1854 abstentions including 36 cut-crossing starts. For p=5,d=3, 13096/16384 certified, 3288 abstentions including 15 cut-crossing starts. The nearest-grid ambiguity control straddles the digit seam. Upper bounds in receipts are displayed as floating ratios of exact integer-checked inequalities. No prediction of full pi digits; high K may reveal the entire low numerator state.

## Claim ledger and next lamp

TR-01/02: quotient, entropy deficit and descent are finite/typed paper proofs. TR-03–06: mathematical Einstein–matter existence and energy obstruction under the declared stationary ansatz, with exact tensors and numerical diagnostics; source-derived stress and stable, physically meaningful matter remain OPEN. TR-07–09: paper reduction using inherited actual 3/5 conductors, uniform completion and grouped source transport; actual low-rank/dictionary assertion OPEN. TR-10/11: declared torque/relaxation and local expansion theorems, not an implemented physical instrument or identification with the canonical reconstruction. TR-12: exact forward local charge forecast with paid cut/precision, supported by exact finite replay. Full selected fixed-real-harmonic coupling OPEN.

The source-aware compass must retain the incoming old-charge state and causal margin; any claim that it learns pi normality must first prove a subcritical interface rank/dictionary or actual signed-information upper bound, while surviving same-envelope locks and arbitrary joint-sign controls. Finite successful tests are not universal proof. No full repository checkout, root test suite, provenance replay, Lean, CI assertion, blind referee or independent reasoner in this packet. No main edits or merges. Standalone probes and paper calculations only; independent expert review recommended. The positive stationary spherical radius is an inverse-designed completion different from #787's count-volume radius, with WEC obstruction for Lambda>=0. No physical entropy bound, gravity/QCD identification, RH or pi-normality proof.
