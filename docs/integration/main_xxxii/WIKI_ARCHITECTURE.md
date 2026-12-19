# WIKI_ARCHITECTURE — the human-facing encyclopedia and its synchronization

Source: B3 `wiki_audit.md`, `wiki_status_sample.jsonl`, `architecture_inputs.md`. Wiki snapshot a88e32c (57 pages, about 151k words, 25 commits).

## 1. State today

- Healthy: 0 broken links; all 302 commit-pinned links resolve to ancestors of main; every page reachable from Home; 0 unbalanced math delimiters. Main holds a rendered copy (`docs/wiki`) and the Main XXXI renderer reproduces it exactly from wiki@a88e32c.
- Not reproducible from main alone: the incremental bundles need commits that exist only in the wiki repo, and edits flow wiki → main, the reverse of the repo's own "repository wins" rule. The math checker the manifest cites (`math_guard.py`) is not on main.
- 48-statement status sample: 41 MATCH, 4 MINOR, 2 MISMATCH, 1 FRAMING. MISMATCH: two tables call the TARGET PS equivalence "PROVED" while PROOF_SPINE.md:17 says "conditional paper theorem" (the equivalence is proved; the wording needs one decision); the log-moat entry cites PSF-14 (the open normality row) and the superseded 15/2 exponent (ledger: 8). FRAMING: about 20 pages say flatly "RH is OPEN" while RH_HANDOFF records an external proof.
- Duplication: `Glossary.md` repeats 199 of 206 long sentences of `Glossary-and-Notation`; a redirect stub exists; the Main XXX/XXXI headline is restated on six or more pages. Five Dec-10 pages use bare `$…$` with 19 spans containing backslash escapes that GitHub is known to mangle (live rendering not checked).
- The open PRs #933–#973 change no wiki page; the wiki cannot reflect them until main does.

## 2. Authoritative-copy rules

1. `docs/wiki/*.md` on main becomes the **source**; the GitHub wiki is a published build and is never hand-edited.
2. Status on wiki pages is an include block generated from STATUS.json / frontier docs (`<!-- status:<fqid> -->`), so the duplicated headline tables become one template.
3. On disagreement the repository wins; remove the "(authoritative)" wording on Frontier-Ladder §8.
4. Pinned `/blob/<sha>/` links only to frozen donor heads that are ancestors of main (already true).

## 3. Build and publish

`scripts/wiki_build.py` on main (replacing the per-edition `wiki.py` copies): read `docs/wiki/`; expand status blocks; validate links, pinned-object existence, crosswalk completeness against PACKETS.md, reachability, math portability (vendor `math_guard` into `scripts/`), status lint, duplicate-page detector (> 50% shared long sentences); emit `build/wiki-native/`; publish by fast-forwarding the wiki repo's `master`; record `{edition, main_sha, wiki_sha, tree}` in WIKI_PUBLICATION_MANIFEST. Trigger only from an integration PR, never from open research PRs.

## 4. Main XXXII edition (batch B13, needs Leah's separate yes because publishing is outward-facing)

Using the existing renderer flow, after B11:
1. New page "Main XXXII: Bibliotheca Alexandrina" — what landed (#933–#973), what the audit found, the one-inequality frontier, links to the registry.
2. Update the four frontier pages' status lines: π (add the Rigiditatis frontier paragraph from CURRENT_FRONTIER §1.3, with "not on the TARGET PS spine"), RH (two-field wording), Collatz (A.1 is equivalent; CP-05 proved), CUCC (prior formal results).
3. Fix the two MISMATCH rows and the FRAMING lines; retire `Glossary.md` as a redirect; convert the five bare-`$` pages to `$\`…\`$`.
4. Verify: renderer checks pass; links 0 broken; spot-check the live rendering of every changed page.

## 5. Learning paths (existing pages, no new mathematics)

| Path | Audience | Sequence | Exit check |
|---|---|---|---|
| A Orientation (1 h) | lay | Home → Start-Here → The-Finite-Observer → What-SUCC-Has-and-Has-Not-Proved → Glossary-and-Notation | can state the four open problems and what "PROVED LOCAL" means |
| B Author's intuition | collaborators | Genesis-Intuition → Blind-Men-and-the-Ladder → Strategy-Yoneda-Bricks → Oily-Macaroni-Principle → Why-Pi-The-Forge → RH Mountain I, II | can separate intuition from theorem |
| C Foundations | mathematicians | Foundations-and-Prerequisites → Observer-and-Observation → Carriers-and-Lawful-Transport → Knowledge-Volume → docs/CUCC.md → Bookset Vol IV → METHOD.md | can define SUCC/FUCC/CUCC, objective observer, receipt |
| D Collatz | researchers | Bookset Vol VI → COLLATZ_FRONTIER → main_xxxi CLAIM_AUDIT RN/OR/SX → (new) November Collatz packet map | proved local certificates vs the open universal step |
| E π normality | researchers | Authenticated-BBP → Pi-Normality-Program → Frontier-Ladder → PROOF_SPINE → SELECTED_PAIR_ESTIMATE → (new) Main XXXII frontier | can state TARGET PS, R0, R1, (CH) and the selected coherent work bound |
| F RH | researchers | Riemann-Connection → RH_HANDOFF → main_xxxi CLAIM_AUDIT #928 → AGENTS rule 7 | what a source-derived completed Weil form must contain |
| G Geometry/EHHS | physicists | Bookset Vol V → Observational-GR → Observer-Relative-QM → GEOMETRY_FRONTIER → EHHS_PONTIS_FRONTIER | why the Collatz-driven conclusions are vacuous unless an orbit diverges |
| H Agent onboarding (15 min) | AI agents | AGENTS.md → README → MODEL_RETRIEVAL_ARCHITECTURE §3 recipe | answers "what is proved about X" with ID, status, source line |

Each page gets a generated "Path X, step n/N · prev · next" footer.

## 6. Diagrams worth drawing (only where they aid understanding)

The genealogy timeline (Era 0–IX); the π proof spine with TARGET PS and the side branch to the selected coherent work bound; the CUCC renaming lineage (eight names, one theorem); the merge topology of #933–#973.
