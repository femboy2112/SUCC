# Wiki publication and coverage

## Main XXXI · edition

[Read the encyclopedia](wiki/Home.md) · [Bookset](wiki/The-Complete-PRINCIPIA-Bookset.md) · [Manuscript crosswalk](wiki/Bookset-Origin-Crosswalk.md) · [Research sources](principia/REGISTRY.md) · [Dossier](integration/main_xxxi/README.md)

The Main XXXI edition descends from the Main XXX edition `f68d4d27b14939c81cfa93c0ebee566dd7bd610f` by a single commit, so it also carries the Main XXX and Main XXIX pages. Its links into the repository point at `main`, now the Main XXXI merge `0a31450f`. It was published to the GitHub Wiki `master` on 2026-12-15 as a fast-forward over the Main XXX edition.

| Object | Verified value |
|---|---|
| Native revision in the [bundle](integration/main_xxxi/wiki.bundle) | `a88e32c5a4e9e7140cefded2ae6fee932bfb9292` |
| Native tree | `e5a83d20c89a1188151111fd6ecc7219901ed54a` |
| Bundle range | `72256e15..a88e32c5`, 12 commits (10 from Main XXIX, 1 from Main XXX, 1 from Main XXXI) |
| Structure | 57 Markdown files including the sidebar and footer. No page was added or removed. Eight pages were updated for Main XXXI |
| Navigation | 1,033 links between pages. All pages reachable from the home page and shared navigation |
| Provenance | 292 registered entries across 284 origins, all present on the crosswalk, including origins #928, #929, #930 and SYNTHESIS XXXI. 407 historical references resolve against pinned commits |
| Checks | SMPTeX `math_guard.py --strict-portable` reports 0 issues on every changed page. Two independent adversarial reviews — one for status inflation, one for factual and numerical drift — returned clean; two low wording items (two crosswalk titles and one lay gloss) were corrected before publication, and the same-model audit caveat was carried onto the summary pages |

The [renderer](integration/main_xxxi/wiki.py) is the Main XXX renderer with the revision updated. It converts wiki links for repository browsing and checks connectivity, historical references and crosswalk completeness. To check or publish from a full SUCC clone:

```sh
set -eu
wiki=../SUCC-wiki-xxxi-check
git clone https://github.com/femboy2112/SUCC.wiki.git "$wiki"
bundle="$PWD/docs/integration/main_xxxi/wiki.bundle"
git -C "$wiki" bundle verify "$bundle"
git -C "$wiki" fetch "$bundle" refs/heads/master
test "$(git -C "$wiki" rev-parse FETCH_HEAD)" = a88e32c5a4e9e7140cefded2ae6fee932bfb9292
git -C "$wiki" merge --ff-only FETCH_HEAD
python docs/integration/main_xxxi/wiki.py "$wiki" --write
```

Publication was a fast-forward push of `a88e32c5` to `master` over the Main XXX edition `f68d4d27`, verified live with `git ls-remote origin refs/heads/master`. The authoritative statements for Main XXXI results remain the repository's [claim ledger](CLAIM_LEDGER.md), the [Main XXXI dossier](integration/main_xxxi/README.md), its [claim audit](integration/main_xxxi/CLAIM_AUDIT.md) and its [frontier](integration/main_xxxi/FRONTIER.md).

## Main XXX · edition

[Read the encyclopedia](wiki/Home.md) · [Bookset](wiki/The-Complete-PRINCIPIA-Bookset.md) · [Manuscript crosswalk](wiki/Bookset-Origin-Crosswalk.md) · [Research sources](principia/REGISTRY.md) · [Dossier](integration/main_xxx/README.md)

The Main XXX edition descends from the public wiki commit `72256e15ae3dacafd9c2e2de3ea4bc8b62b8b0d2`, through the unpublished Main XXIX edition `57f3a9b83cf072b7a5bcf67bf737f3bc47e19089`. It therefore also carries the Main XXIX pages. Its links into the repository point at `main`, so the edition is published only after the Main XXX merge.

| Object | Verified value |
|---|---|
| Native revision in the [bundle](integration/main_xxx/wiki.bundle) | `f68d4d27b14939c81cfa93c0ebee566dd7bd610f` |
| Native tree | `e3b675c484f7e1695b2196e5e9f11167995b9167` |
| Bundle range | `72256e15..f68d4d27`, 11 commits (10 from Main XXIX, 1 from Main XXX) |
| Structure | 57 Markdown files including the sidebar and footer. No page was added or removed. Thirteen pages were updated for Main XXX |
| Navigation | 1,026 links between pages. All pages reachable from the home page and shared navigation |
| Provenance | 288 registered entries, all present on the crosswalk, including origins 912, 914–926 and REDITUS. 388 historical references resolve against pinned commits |
| Checks | SMPTeX `math_guard.py --strict-portable` reports 0 issues on every changed page. An adversarial review found four overclaims or wrong facts, all corrected before the commit |

The [renderer](integration/main_xxx/wiki.py) is the Main XXIX renderer with the revision updated. It converts wiki links for repository browsing and checks connectivity, historical references and crosswalk completeness. To check or publish from a full SUCC clone:

```sh
set -eu
wiki=../SUCC-wiki-xxx-check
git clone https://github.com/femboy2112/SUCC.wiki.git "$wiki"
bundle="$PWD/docs/integration/main_xxx/wiki.bundle"
git -C "$wiki" bundle verify "$bundle"
git -C "$wiki" fetch "$bundle" refs/heads/master
test "$(git -C "$wiki" rev-parse FETCH_HEAD)" = f68d4d27b14939c81cfa93c0ebee566dd7bd610f
git -C "$wiki" merge --ff-only FETCH_HEAD
python docs/integration/main_xxx/wiki.py "$wiki"
```

Publication is a fast-forward push of that revision to `master`. Compare `git -C "$wiki" ls-remote origin refs/heads/master` with the revision above before recording it as live.

## Main XXIX · staged edition (contained in the Main XXX edition)

[Read the encyclopedia](wiki/Home.md) · [Bookset](wiki/The-Complete-PRINCIPIA-Bookset.md) · [Manuscript crosswalk](wiki/Bookset-Origin-Crosswalk.md) · [Research sources](principia/REGISTRY.md)

The main-repository edition is browsable directly. **Separate GitHub Wiki publication is pending.** The public wiki was readable at `72256e15ae3dacafd9c2e2de3ea4bc8b62b8b0d2`. The authenticated repository API could not address the wiki repository, Git HTTPS lacked write credentials and the available browser was signed out. The staged commit descends from that public commit. Do not identify the two versions.

| Object | Verified value |
|---|---|
| Native revision in the [incremental bundle](integration/main_xxix/wiki.bundle) | `57f3a9b83cf072b7a5bcf67bf737f3bc47e19089` |
| Native tree | `40113582fc6b3b1d04e5d27db7efba06779288a1` |
| Structure | 57 Markdown files including the sidebar and footer. All previous pages survive. Volumes IV–VII add the fellowship, geometry, Collatz and selected π |
| Navigation | 1,006 links between pages. All pages reachable from the home page and shared navigation |
| Provenance | 273 registered entries across 265 origins. 356 historical links resolve against pinned commits. The other 375 links resolve against this edition |
| Rehearsal | Fetched the bundle into a second clean public clone, fast-forwarded, then checked the repository rendering and links |

The [renderer](integration/main_xxix/wiki.py) converts the wiki links for repository browsing. The native commit retains GitHub Wiki syntax. To check the publication using an independent wiki clone, run from the root of a full SUCC clone. Choose an unused destination. A changed remote tip needs reconciliation before publication.

```sh
set -eu
wiki=../SUCC-wiki-xxix
git clone https://github.com/femboy2112/SUCC.wiki.git "$wiki"
test "$(git -C "$wiki" rev-parse HEAD)" = 72256e15ae3dacafd9c2e2de3ea4bc8b62b8b0d2
bundle="$PWD/docs/integration/main_xxix/wiki.bundle"
git -C "$wiki" bundle verify "$bundle"
git -C "$wiki" fetch "$bundle" refs/heads/master
test "$(git -C "$wiki" rev-parse FETCH_HEAD)" = 57f3a9b83cf072b7a5bcf67bf737f3bc47e19089
git -C "$wiki" merge --ff-only FETCH_HEAD
python docs/integration/main_xxix/wiki.py "$wiki"
```

With wiki write access, publish the checked tree using `git -C "$wiki" push origin HEAD:master`. Compare `git -C "$wiki" ls-remote origin refs/heads/master` with the staged revision and check the live Home page before recording publication. Keep the historical record below scoped to its own revision.

## Main XXVIII · historical publication

| Field | Value |
|---|---|
| Repository main | `40a202864ff718d6b09cfa8765c636d49a64b394` (Main XXVIII, PR #855) |
| Wiki remote | `github.com/femboy2112/SUCC.wiki.git` (`master`) |
| Wiki revision (Main XXVIII) | `6a0025100d9d9261ac5ff2a9c7ef01c59a8333d5` |
| Previous wiki revision | `ed0b1717f62eb11e890a42a847d7348ca67b5d56` |
| Pages published | 53 |
| Portability | all pages pass SMPTeX `math_guard.py --strict-portable` (0 issues) |
| Internal links | 0 broken (502 links) |
| Truth-boundary audit | 6 adversarial auditors; firewall intact (1 low label-consistency nit fixed) |

### Coverage
- **Encyclopedia:** 20 articles across the 9 Observational domains + domain index entrances.
- **Complete PRINCIPIA bookset:** Vol 0 (Ancestral Root) · Vol I (Principia Observatoris) ·
  Vol II (Genesis → Proof Spine) · Vol III (Gamma-coupled program) · physics-metaphor supplement ·
  210-origin crosswalk. Every registry origin is accounted for through a volume/chapter/supplement
  (see the wiki page `Bookset-Origin-Crosswalk`).
- **Truth boundary:** keystone `What-SUCC-Has-and-Has-Not-Proved` + `Theorem-Status-and-Open-Problems`.

### Standing frontier (unchanged by publication)
base-16 π normality, RH, general physical ER=EPR, and quantum gravity remain **OPEN**;
TARGET PS is **OPEN** (its equivalence to normality is a conditional theorem); SP3 is sharp
but insufficient; physics-named manuscripts are declared **MODELS**.

### Concept map
The machine-side dependency/concept crosswalk is `docs/integration/main_xxviii/CONCEPT_CROSSWALK.md`.
