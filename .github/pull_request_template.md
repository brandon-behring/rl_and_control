<!--
Thank you for the PR! Please confirm the relevant boxes below. The
STYLE.md authoring checklist is the canonical pre-commit gate.
-->

## Summary

<!-- Two or three sentences on what changed and why. Link to the issue
this resolves if applicable. -->

## Authoring checklist (chapter / prose PRs)

- [ ] Frontmatter has the required fields (week, part, title, status, description)
- [ ] KaTeX macros declared per STYLE.md
- [ ] Section ordering follows STYLE.md (Exercises / Solutions / Companion positions)
- [ ] All `<Theorem>` / cross-reference blocks have valid `id=` anchors (STYLE.md)
- [ ] All `<Cite key="...">` keys exist in `guides/web/bibliography.bib`
- [ ] All `<Figure>` captions describe the *actual* figure content
- [ ] Exercises + inline solutions per STYLE.md (or a documented exception)
- [ ] Companion references are narrative; python/julia invocation examples included
- [ ] Port-credit headers on any companion file derived from another repo
- [ ] No emojis (project-wide preference)

## Companion-code checklist (only for `experiments/` PRs)

- [ ] Real assertions in `test_*.py` / `runtests.jl`, not smoke wraps
- [ ] Tier marker present (experiments/conftest.py enforces tier1-4)
- [ ] Cross-language parity holds where the same object is computed twice (STYLE.md §8)
- [ ] Magnitudes in captions / docstrings match measured output

## Local verification

```bash
make check          # guide: lint + status-check + build
make test-unit      # tier1 companion tests
make test-julia     # Julia companion suites
```

Confirm the relevant gates exit 0 before merging.
