# Source hierarchy & drift invariant

Three layers hold bibliographic state in this repo. Keeping them consistent
prevents the dossier↔index drift this document exists to stop (patterned on
`post_transformers/references/SOURCE_HIERARCHY.md`).

## The three layers

1. **`references/paper_index.md`** — the broad literature *map* (~135 papers, 15+
   thematic sections). Wide net; tracks acquisition/ingestion status
   (`[needed]`/`[downloaded]`/`[in-kb]`/…). Not all of these are cited.
2. **`references/dossiers/<NN>_<family>/bib_ledger.yml`** — the per-method-family
   *curated evidence*, with a `status:` per entry (`unverified` → `verified` after
   URL/primary-source confirmation) and a `claim_family`. The dossiers are the
   substrate chapters cite *from*.
3. **`guides/web/bibliography.bib`** — the *citable subset*: only entries a chapter
   actually cites, in BibTeX, with bibkeys per STYLE.md §5
   (`<firstauthor><year><firstword>`). Drives `<Cite>` via `npm run build:bib`.

Flow: `paper_index` (discover) → `dossier ledger` (curate + verify) →
`bibliography.bib` (cite). Verification happens **just-in-time per family**, the
week before a chapter cites it (not front-loaded).

## Invariant (what must stay true)

- Every bibkey in `bibliography.bib` **traces to a dossier `bib_ledger.yml` entry**
  with the same bibkey (or is explicitly noted as a direct add).
- A `<Cite>`d entry whose dossier `status:` is still `unverified` is a **debt** —
  verify it (URL/primary source) and flip the ledger to `verified` in the same PR.
- Bibkeys are **byte-identical** across the ledger and `bibliography.bib`.

## Drift detection

- `make check-bibkeys` enforces bibkey *format* + `<Cite>` resolution (mechanical).
- The `citation-link-auditor` subagent does the *semantic* sweep: unused entries,
  ledger↔bib bibkey mismatches, and URL freshness (cross-checking
  `references/dossiers/*/url_check_report.md` where present).
- Run the auditor before a release/deploy and on each `bibliography.bib` change.
