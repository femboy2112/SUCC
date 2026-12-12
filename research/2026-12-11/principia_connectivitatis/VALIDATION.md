# Scope, reproduction and execution record

Executed in the container:

    python probe.py > receipt_pretty.json
    python symbolic_probe.py

The JSON receipt is the actual stdout data reserialized compactly (no values changed). Probe: 44,209 exact integer/rational checks and 1,704 explicitly floating conditional-entropy diagnostics. Counts include checks per edge/clock, not independent theorem witnesses. Certified 1080 hexadecimal digits of pi/16 by outward-rounded fixed-point integer sums of the positive BBP split through 1088 terms and separately by Machin alternating arctangent interval enclosures (8 hex guard digits). For the positive BBP split the omitted scaled tail is <1 by the canonical bound. Machin uses the next omitted alternating term <1 scaled unit plus per-term outward rounding. Algorithms share the same session, no blind investigator or external referee. Actual shells B=32,64,128,256,512 at L=0,1,2,3,4,6. Ordered bounded-lag matching compared with exhaustive Hall subsets for every 6-bit cyclic binary tape, multiple depths/lags. Full cycle exponent/echo, short-lag spacing, partition and interval Hall bounds, exact local collision inequalities and de Bruijn controls; native colored separation checked at n=32..47 and spans up to 6. Entropy tests are floating diagnostics only. Some collision bounds are vacuous at fine resolution; all raw rows retained. The sharp de Bruijn examples use the standard necklace generator and exact matchings, including b=16,k=3, B=4096. No claim that their empirical minimum full lag is universal at finite B.

SymPy script independently forms Christoffel symbols and Ricci for the static round sphere chart, checks embedding norm, pullback metric and sphere eigenmap, and checks both Einstein components with stated rho,p and parameters. Six symbolic assertion groups passed; stdout preserved verbatim. The wave-map tensor-product identity and arbitrary unitary Hall/speed bounds are paper derivations, not claimed as separate numerical tests. The finite exact model does not certify a spatially local physical coupling, selected asymptotic cancellation or quantum gravity.

An initial large V8 probe failed at the tool boundary with a transport error; a smaller V8 attempt timed out. Neither returned a successful execution receipt or is counted. Switched to the container Python implementation above; successful stdout and checked Git blob hashes are retained. No full root/provenance/Lean suite, hosted CI verification or external referee, no manual CI dispatch. No changes to existing source or canonical ledger. New research IDs scoped to this packet.

Executed local blob hashes:
- probe.py c80a6aa9f2e38091088457470044b79255ba1712
- symbolic_probe.py ce497e5ea82614534c1bbd9eb000148f34f22ddd
- receipt.json (compact actual output) a8713c71a5478c1f512352f25fbb371d08a945ce
- symbolic_receipt.txt 1d8c96dfcf08c72bf4d89436312f6a345ba80295
