# Validation receipt — 2026-12-14

Base: 4830c1eecf1cbe99955fafebd6b47a60b9930053 (Main XXX). Standalone scripts only; no repository checkout or root suite executed.

## Exact BigInt probe

Run: node probe.mjs

Executed the run function in the JavaScript tool isolate, then uploaded its serialized source plus a console-print wrapper; fetched the file and compared every character. Git blob 531bd41394f971b577eb78feba7955968d197d0b. The committed Node wrapper was not separately invoked in a local checkout. Raw returned record:

```json
{
  "sources": 65536,
  "carry": 65536,
  "peeledSquares": 65535,
  "blockReplay": 65536,
  "ternaryShortcuts": 21845,
  "sectors": [
    32768,
    16384,
    16384
  ],
  "endpointFibers": 4126,
  "nonminimalSources": 4066,
  "expandingMinimal": 1566,
  "expandingMinimalExamples": [
    [
      7,
      13,
      3,
      1
    ],
    [
      27,
      31,
      2,
      1
    ],
    [
      31,
      121,
      5,
      1
    ],
    [
      39,
      67,
      3,
      1
    ],
    [
      43,
      49,
      2,
      1
    ],
    [
      63,
      91,
      6,
      3
    ],
    [
      75,
      85,
      2,
      1
    ],
    [
      79,
      101,
      4,
      2
    ],
    [
      91,
      103,
      2,
      1
    ],
    [
      103,
      175,
      3,
      1
    ],
    [
      111,
      283,
      4,
      1
    ],
    [
      123,
      139,
      2,
      1
    ]
  ],
  "mersenneControls": 31,
  "haarOneCells": 66,
  "haarTwoCells": 495,
  "mutationControls": 3
}
```

Sources: all positive odds <=131071. Inverse minimum oracle: all 8192 positive odds <=16383, grouped into 4126 distinct B endpoints; modular lift minimum exactly matches enumeration in every group. The Mersenne checks use odd r=3,5,...,63. Haar reference count cells: all odd residues modulo 8192, one/two block total clock lengths <=12. Controls include 5n+1 arithmetic mismatch and literal 31/5 block endpoints. These are finite exact checks, not independent proof of termination. The carry/peeling identities and infinite Mersenne obstruction have separate algebraic proofs.

## Independent literal shortened-clock Python probe

Run: python multiblock_probe.py

Executed locally with Python 3 standard library, using the shortened step recurrence rather than valuation, affine formula, or modular lifting. Uploaded and fetched the exact source; remote Git blob matches the executed file's computed Git blob d4f3461f65557021f6efc1bf445adff0d0529c45. Raw stdout:

```json
{
  "git_blob": "d4f3461f65557021f6efc1bf445adff0d0529c45",
  "sources": 65536,
  "columns": [
    "depth",
    "equal_fibers",
    "equal_live",
    "async_live",
    "31_endpoint",
    "31_equal_min",
    "31_async_owner"
  ],
  "rows": [
    [
      1,
      32981,
      12507,
      10394,
      121,
      31,
      27
    ],
    [
      2,
      20785,
      5258,
      4151,
      91,
      31,
      27
    ],
    [
      3,
      15782,
      3297,
      2242,
      103,
      31,
      27
    ],
    [
      4,
      12133,
      2249,
      1406,
      175,
      31,
      27
    ],
    [
      5,
      9641,
      1566,
      926,
      445,
      31,
      27
    ],
    [
      6,
      7774,
      1132,
      644,
      167,
      31,
      27
    ],
    [
      7,
      6369,
      819,
      453,
      283,
      31,
      27
    ],
    [
      8,
      5224,
      613,
      327,
      319,
      31,
      27
    ],
    [
      9,
      4331,
      478,
      248,
      911,
      31,
      27
    ],
    [
      10,
      3597,
      362,
      191,
      577,
      31,
      27
    ],
    [
      11,
      3006,
      278,
      154,
      433,
      31,
      27
    ],
    [
      12,
      2535,
      216,
      118,
      325,
      31,
      27
    ]
  ],
  "31_path": [
    31,
    121,
    91,
    103,
    175,
    445,
    167,
    283,
    319,
    911,
    577,
    433,
    325,
    61,
    23,
    5,
    1
  ]
}
```

The methods differ (closed-form block compiler and ternary lift versus direct shortened replay). Both authored by the same model; not blind independent reasoners. Neither proves universal convergence. The prior conversational probe-count claims are not used as validation evidence.

## Unexecuted gates / integration notes

AGENTS.md required provenance, root unittest suite, observer foundations, ordinal probe, and any applicable integration checks were not run here because no authenticated full local checkout was established. No Lean proof or hosted CI result asserted. No modifications to historical source, core code, main, sibling branches or workflows. Draft PR only. Review RN-05 bit-length guard, RN-07 source firewall, and RN-09 equivalent-criterion boundary before integration.
