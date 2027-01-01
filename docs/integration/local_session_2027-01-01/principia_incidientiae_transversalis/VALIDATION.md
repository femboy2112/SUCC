# Local validation — completed scope

Completed exact runs at B=128,256,512,1024,2048; B=256 is a fresh epoch not used in parent CT, B=2048 larger incidence holdout. The B=4096 exhaustive attempt was stopped before completion because full two-lane direction enumeration was expensive. No B=4096 result is reported; optional `python probe.py --extended` includes it. All five completed epoch receipts were retained, then independently replayed. No repo suite/Lean compilation.

`python probe.py` (default five epochs; equivalent recorded separate runs) and `python validate.py`: standard library, integer common-conductor state, literal full signed source, exact old-conductor offsets, independent pole-table replay. Good-prime criterion evaluated using 24-term rational outward enclosures of log, no unresolved prime classification. Exact field labels checked at every visited clock for original and matched alternative; no statistical prime independence. Local direction bank filters order≥L; K=4 for the rectangle diagnostic, K=32 for the separate renewal diagnostic. These fixed small tags do not test the asymptotically moving aperture, proven only as a scale inequality in CT/IT. Integer ray normalization, content, signed carry, full pair IDs, and checkpoint windings preserved; receipt vectors reconstructible from exact source and carry tape.

| B | L | M | direction-active primes | original scalar paid pairs | original rectangular pairs | original mixed pairs | locked rectangular pairs | locked mixed pairs | locked mixed triangle checks |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 128 | 8 | 16 | 18 | 21 | 10 | 3 | 336 | 156 | 18 |
| 256 | 8 | 256 | 31 | 2 | 0 | 0 | 480 | 236 | 31 |
| 512 | 16 | 256 | 63 | 4 | 0 | 0 | 2912 | 1929 | 63 |
| 1024 | 16 | 256 | 115 | 20 | 4 | 1 | 5824 | 3363 | 115 |
| 2048 | 16 | 256 | 216 | 37 | 7 | 4 | 11648 | 6528 | 216 |
| Total | | | | 84 | 21 | 8 | 21200 | 12212 | 443 |

Every one of the 21 original rectangular return rays and 21,200 locked rectangular return rays passed independent direction-to-panel/lag decoding. The 8 original mixed directions and 12,212 locked mixed directions were all distinct *within their cells* in this run; multiplicity one is not a universal theorem. 16,181 locked mixed pair-prime projective incidences checked; 443 mixed nonzero triangles verified in locked rectangles, including exact DD_J determinant divisibility. The actual data did not contain any mixed triple in one tested rectangle; therefore no direct original-history mixed triangle check claimed. The lock and field calibration are appropriate positive controls for such triples. There were 603,136 per-clock/per-prime checks of the actual source formula, each additionally compared with its matched lock residue, and 888 negative bank overflow values. 3,963 signed transitions persisted and replayed with original entry and alternative entry, including raw sums, C/D word impulses and seam. No resets between cells within an epoch. The different comparison offset at each epoch is explicit and is not a global single alternative zero-origin sequence.

Actual source witness B=2048: p=8297, birth b_p=2075, clocks a=2073 and b=2076 (lag 3, both paid in the same L=16 cell). Native M=256 scalar word 188 at both ends, K=4 transverse prefix tag 0 at both ends. Primary (U,A) residues are (5056,0) and (64,8281), respectively. The primitive sheared chord coordinates (e_V,e_A) mod p are (3496,3897); 4 e_A/e_V=4096=16³ mod 8297. Thus a real original-source mixed angular return is explicitly lag-decoded by IT-5, not just a synthetic stage witness.

## Hostile and calibration outcomes

All exact old grid primes were admitted in both historical conductors at B. Their products had bit lengths 695, 1412, 2857, 5803, 11627, versus 4B bits required to absorb a full epoch's radix expansion (512, 1024, 2048, 4096, 8192), before polynomial margin. This is not a claim of independently generated bank phases. The alternative uses the same bank low rail and same signed future forcing. Every one of its 21,200 paid pairs lands in joint scalar/reflected lock and passes the explicit real cone bound. Original F_B at these epochs: 21/32, 1/2, 1/4, 5/8, 37/64. Wrong-entry F_B: 21/2, 120, 182, 182, 182, respectively. These large locked charges arise despite exact ray distinction and second-birth rank. True requirement original-zero distinction remains unproved.

`python calibrate.py`: a deliberately field-label-only finite fixture constructs two parallel, unequal mixed chords on distinct lines with one lag. This tests multiplicity >1 so the observed multiplicity-one is not promoted. Erased reflected component and different-lag mutation rejected. The fixture does not claim literal future source force.

## Independent temporal renewal probe

`python validate.py` independently reconstructs the common-grid source from alternate literal coefficient expression, verifies every interior signed low bank overflow and full integer word/seam carry, then tests IT-13/14 at B=256,512 and K=32 with separate high-precision completed tail enclosures, no digit oracle. Each proximity comparison either resolves by exact rational enclosure or fails the script. For high-resolution full square counts, ambiguous bin labels would be conservatively duplicated (upper bounds), not assigned arbitrarily; observed comparisons and bin classifications were resolved. j=1,2,3 thinner-cylinder budgets.

| B | history | raw returns | completed proximity hits | runs | max run | thin counts j=1,2,3 |
|---:|---|---:|---:|---:|---:|---|
| 256 | actual | 0 | 0 | 0 | 0 | 0,0,0 |
| 256 | lock | 480 | 480 | 160 | 5 | 480,480,480 |
| 512 | actual | 0 | 2 | 2 | 1 | 0,0,0 |
| 512 | lock | 2912 | 2912 | 416 | 13 | 2912,2912,2912 |

The two proximity hits at B=512 but zero raw joint returns explicitly demonstrate the one-way seam-safe comparison. The lock maintains all thin hits while the original finite sample does not; that is a finite discriminator, not a proof of an eventual decay rate. The selected innovation and persistence bounds remain OPEN. No claim that the formal finite calculations prove the downstream infinite statement.
