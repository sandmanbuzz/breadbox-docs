# MAISEYLOAD / TCM — review tracker

Updated 2026-12-19, after first product/art/Hater feedback.

## Review sources

- Fresh-context Hater report: Status: **not ship-clear**; concrete corrections required, then fresh re-review.
- Product-side technical review: Status: benchmark figures, rig, archive checksum, and most technical facts accepted conditionally; final sign-off after corrections.
- Art Chick visual review: Status: identity/cover art PASS; crop-mark clearance required; subtitle and dedication are owner-held decisions.
- Smudge asset handoff: Status: revised diagram SVGs/working files delivered; regenerate PDFs and reflow pages 5/6.
- Owner repo authorization clarification: Book-repo pushes are authorized; no push to product mirror. The owner expects local consolidation Tuesday.
- Release Desk courtesy-email status: not sent; owner intends to write Michael Steil personally. Not a blocker.

## Hater / product corrections

| Item | Status | Notes |
|---|---|---|
| Replace “three PRGs” with “three loader PRGs”; identify README as fourth PRG | Done in source | README TEXT remains sequential text. |
| Add explicit JiffyDOS `LOAD"MAISEYLOAD/HOOK",8,1` command | Done in source | Follow with `RUN`. |
| Replace undefined “fastest/standard build” labels with actual filenames | Done in source | `MAISEYLOAD/TCM`, `MAISEYLOAD/HOOK`, `MANXLOAD/TCM`. |
| Distinguish installer PAL-N check from resident hook's per-LOAD drive/bus checks | Done in source, verify after build | Drean PAL-N installer refusal; hook probes drive/bus per LOAD. |
| Remove internal missing-filename hang claim | Done in source | Product rep says it is not in release documentation; intentionally omitted despite Hater request to register it. |
| Add documented `?FILE NOT FOUND ERROR` fallback | Done in source and fact register | Normal KERNAL error if fallback hook file is absent. |
| Add installer scratch `$C000-$C0F1` warning | Done in source and fact register | Product-approved wording: install before loading a program that lives at this range; temporary scratch, not resident footprint. |
| State resident RAM ranges exactly | Done in source and fact register | `$D000-$FFFF`, `$02A7-$02FF`, `$0334-$033B`; distinct from installer scratch. |
| Explain NTSC-50 and actual measurement rig | Done in source and fact register | Product confirmed; described as C64 Ultimate in its NTSC-50 system mode (PAL timing, NTSC video). |
| Record 112.5 s no-hook baseline / ~400 B/s | Done in source and fact register | 44,956-byte / 177-block DTB 1.1 file. |
| Correct boot-stage XOR sequence | Done in source | Accumulate during transfer; compare after last block; then install or KERNAL fallback. Verify rendered flow. |
| Scope LOAD claim against Transwarp | Done in source | Transwarp can load faster with pre-encoded files but does not provide SAVE. Cover subtitle remains owner-held. |
| Move “STOCK C64, STOCK 1541” up front | Done in source | Introduction page heading. |
| Remove unsourced “DO NOT PULL THE DISK” warning | Done in source | Replaced with validate-before-reuse advice. |
| Clarify Krill BSD-3 scope | Done in source and fact register | Applies to studied read-loop material, not MAISEYLOAD itself. |
| Add `tools/vicetest.py` MIT / Konstantinos Patronas attribution | Done in source | Copyright year 2026 per source license. |
| Add Michael Steil terms exactly | Done in source | “Do anything you want with it.” |
| Add release greets and two community acknowledgements | Done in source | Krill, Shrydar, Obliterator918, FLT, Triad, ESI, TCC, Elk; C64 scene; 1541 waiters. |
| Remove bold-label prefixes from Art Chick / Smudge credits | Done in source | Exact artist-approved credit lines. |
| Regenerate stale `build/reader.txt` | Pending next `make check` | Makefile now writes fresh extraction before placeholder scan. |
| Clean path/status inconsistencies in PLAN and FACT-REGISTER | Done | Rewritten with repo-relative paths and current review/landing status. |

## Art and production corrections

- Smudge supplied new SVGs, @4x PNGs, `.sketch` and `.pencil` working files. The five `0N-*.pdf` outputs in the booklet tree were stale relative to the SVGs. Regenerate via `make assets` / `make check`.
- Place diagrams at 100% text width and verify pages 5 and 6 still fit. Source now uses `\textwidth`; the previous SVG/PDF content area looked closer to 75%.
- Art Chick requires crop marks to stop 1 mm short of the trim corner. `build_print.py` and the back-cover overlay have been shortened to leave the gap; verify after build.
- Cover subtitle wording remains exactly as the owner supplied. Its derived placement was moved lower and enlarged slightly to keep it clear of the sunbeam edge; Art Chick re-review still required.
- Dedication still reads [names held in the untracked private/dedication.tex]. Keep it in the local proof only; do not include in a public build until owner explicitly approves those exact names.

## Owner-held decisions

1. [cover subtitle: held for the owner; text kept out of the repository]
2. Dedication: owner asked for three memorial names but did not explicitly approve the exact on-disk names [names held in the untracked private/dedication.tex]. Keep the page local until the owner confirms.
3. Courtesy email to Michael Steil: owner plans to write personally; do not draft or send.

## Landing / authority

- Owner authorized local book-repository pushes, not public mirror pushes. Product rep was told the target is `breadbox-docs/maiseyload/` on new local branch `docs/maiseyload-booklet`, based on `c/book-foundation`.
- Release Desk was asked to hold signed commit/landing until corrections are complete and a final tree hash is supplied. Preserve the original `maiseyload-manual/booklet/` tree until the copy is verified.
- No commit, no merge, no push to `origin`, no product `main` changes at this point.

## Next gates

1. Regenerate all Smudge-derived PDFs from the new SVGs and rebuild both PDFs.
2. Verify page count, page 5/6 breaks, all LaTeX warnings, crop-mark 1 mm gaps, cover subtitle placement, credits/notices fit, and extracted text.
3. Run Aspell and full-book raster proof; inspect high-risk pages individually.
4. Send updated proof to Hater, product rep, Art Chick, and Smudge for re-review.
5. Only after review clears, ask Release Desk for signed local commit on `breadbox-docs/docs/maiseyload-booklet`; no origin push.

## Moved to breadbox-docs (art desk, 2026-12-20)

- Home is now `breadbox-docs/booklet/` on `c/book-foundation`, with its own CI job. The `maiseyload-manual` worktree is frozen as it was.
- Dedication: out of every tracked file. The page builds only with `make DEDICATION=1` and an untracked, gitignored `private/dedication.tex`; the default build leaves page 2 blank (inside front cover), so the booklet stays 24 pages. `make check` fails a default build that contains the dedication.
- Cover subtitle: held for the owner. The cover is wordmark, cat, drive and sunbeam only; `art-chick/src/make.py` draws no subtitle and `make_assets.py` refuses subtitle text in the cover master. `make check` fails if the artist placeholder reaches the derived cover.
- p19 headline "World-record KERNAL fastloader.": closed, stays as is. It is the owner's own shipped v1.0 wording, and house rule reads the world-record subhead as a flex, not a challenge for the crown. Still open for the owner: the cover subtitle and the dedication only.
- Derived PDFs (covers, motifs, Smudge's five diagrams) are no longer tracked: `make` rebuilds them from the SVG masters, so the stale diagram PDFs are gone. The evidence tarball stays out of this repository.
