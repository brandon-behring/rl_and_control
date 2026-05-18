# URL Freshness Report

Generated: 2026-05-17
Target: ~/rl_and_control/references/

## Summary

- total: 170
- ok: 170
- broken: 0
- bot-blocked: 0
- redirected: 0 (not separately tracked — curl `-L` followed redirects silently; all chains terminated in 2xx)

## Broken URLs (hard 404s)

(none)

## Bot-blocked URLs (flagged for manual review)

(none — no URLs from the allowlist domains were checked)

## Redirected URLs

Not tracked separately in this run. The HEAD-check used `curl -L --max-time 8`, which transparently follows 3xx chains and records only the final status code. All 170 URLs resolved to 2xx after redirect following.

## Notes — URLs that required GET retry

Two URLs failed HEAD/curl initially but returned 200 on GET retry. These are healthy; the failure was protocol-level, not a broken link.

- `https://aleksandarhaber.com/` — refused HEAD (returned 406 Not Acceptable). Returned 200 to GET with `Range: bytes=0-1024`. Site is live.
- `http://www0.cs.ucl.ac.uk/staff/d.silver/web/Teaching.html` — initial HEAD timed out (concatenated `000` codes suggest a redirect chain hung within the 8s window). Returned 200 to GET with a 15s timeout. Page is live; the host is slow.

## Files scanned

- `~/rl_and_control/references/paper_index.md`
- `~/rl_and_control/references/wish_list.md`
- `~/rl_and_control/references/books_to_acquire.md`
- `~/rl_and_control/references/evidence_matrix.md`
- `~/rl_and_control/references/courses.md`
- `~/rl_and_control/references/upstream_repos.md`
- `~/rl_and_control/references/cloned_repos.md`

## Recommendation

No action required. Existing `references/` URL hygiene is in excellent shape — likely because the curation post-dates W10's "all robotics papers acquired via arXiv/Nature OA" work (latest commit `c049dcd`, 2026-05-17).
