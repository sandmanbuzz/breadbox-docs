# MAISEYLOAD / TCM booklet plan

## Current status

A separate 24-page A5 utility-booklet proof exists, with reader and 3 mm bleed/crop-mark print PDFs. The first Hater review returned actionable blockers; the product rep's technical review is conditional; Art Chick passed the identity/cover art with a crop-mark correction and owner-held wording/dedication decisions; Smudge delivered revised diagrams. The current source is being revised against those reviews. No commit/landing, public build, or physical print proof yet.

## Editorial contract

- This is a user-facing manual for the shipped MAISEYLOAD / TCM v1.0 fast KERNAL LOAD/SAVE utility, not a Breadbox OS chapter.
- Preserve the owner's exact cover subtitle for now; product review flags its breadth because specialized Transwarp LOAD can be faster. Do not silently rewrite an owner-held claim.
- The dedication uses the on-disk names [names held in the untracked private/dedication.tex] only as a draft. Keep it out of any public build until the owner explicitly approves those exact names.
- Do not invent cat biographies, personal histories, an afterword, or unsupported compatibility claims.
- The manual must distinguish the C64 Ultimate measurement rig from a physical stock C64, and LOAD evidence from SAVE evidence.

## 24-page map

1. Front cover: MAISEYLOAD / TCM; owner subtitle retained verbatim, placed clear of the sunbeam edge.
2. Dedication: local draft only; owner sign-off required before public build.
3. Introduction: “STOCK C64, STOCK 1541” up front; no cartridge/cable/ROM/special disk format; ordinary files.
4. First session: exact KERNAL load/run sequence.
5. Install: `MAISEYLOAD/TCM`; distinguish the first READY from the READY after installation; fallback `?FILE NOT FOUND ERROR`.
6. Release files: three loader PRGs, plus README as a fourth PRG and README TEXT as a sequential file.
7. JiffyDOS path: explicit `LOAD"MAISEYLOAD/HOOK",8,1` then `RUN`.
8. Screen behavior: name `MAISEYLOAD/TCM`, `MAISEYLOAD/HOOK`, and `MANXLOAD/TCM` explicitly.
9–12. Everyday LOAD/SAVE, ordinary CBM DOS files, directory path, and user workflow.
13. Drive/bus setup: resident hook's per-LOAD checks.
14. Compatibility: 1541 fast path; 1571/1581/mixed IEC fallback; other devices untested; installer PAL-N check is separate.
15. SAVE safety: VERIFY and validate after interrupted writes; no unsourced “do not pull disk” advice.
16. Memory: resident ranges `$D000-$FFFF`, `$02A7-$02FF`, `$0334-$033B`; separate temporary installer scratch `$C000-$C0F1` warning.
17. Troubleshooting: documented `?FILE NOT FOUND` fallback; no internal missing-filename hang claim; Drean PAL-N installer refusal.
18. FAQ: actual filenames, no undefined “standard/fastest build” labels.
19. Performance: 21× LOAD result, 2,997 B/s SAVE, no SAVE multiplier; scope against specialized encoded-file LOAD-only systems.
20. Measurement: 112.5 s no-hook baseline, DTB 1.1 file, nine completed runs, exact C64 Ultimate in its NTSC-50 system mode (PAL timing, NTSC video) + physical 1541 setup.
21. Under the hood: two-bit transfer, XOR accumulated during transfer and checked after the last block, then install or KERNAL fallback; separate hook per-LOAD checks and installer PAL-N check.
22. Credits: exact Art Chick/Smudge lines, Krill/Shrydar, Michael Steil exact terms, `tools/vicetest.py` MIT attribution, release greets/community acknowledgements.
23. Third-party notices: Krill BSD-3 scope clarification; font notices.
24. Back cover: release v1.0 line and concise product description.

## Design and production

- A5 portrait, 24 pages including covers; period utility-cartridge booklet styling.
- Art Chick's identity, wordmark, palette and motifs remain intact. Keep subtitle clear of sunbeam edge; preserve exact owner wording until owner decides otherwise.
- Smudge's latest SVGs are authoritative. Regenerate stale `0N-*.pdf` outputs from SVGs; place diagrams at 100% text width; verify pages 5/6 and all page breaks.
- Crop marks must stop 1 mm short of trim corners. Dark covers use white marks; interior uses Ink marks.
- Reader PDF: A5. Print PDF: 154 × 216 mm with 3 mm bleed. Embed fonts; do not bundle font software files.
- Raw art source permission is limited to printed booklet and reader PDF; no public source-art redistribution.

## Reviews and acceptance

- Hater review: first pass returned blockers; apply corrections and request a fresh-context re-review.
- Product rep: technical facts/measurement accepted conditionally; request final review after corrections.
- Art Chick: identity/cover PASS; crop-mark 1 mm gap and owner-held subtitle/dedication remain.
- Smudge: revised diagrams delivered; final visual review after PDF regeneration.
- `make clean && make check` must pass: 24 pages each, exact A5/bleed page sizes, embedded fonts, extracted text regenerated before placeholder scan, no LaTeX warnings/overfull boxes.
- Aspell on extracted reader text should leave only expected technical/product terms and proper names.
- Rasterize all pages for a full-book contact proof; inspect high-risk pages individually at print scale. Use PDF bounds and clean logs as overflow checks.
- Physical print/color proof and final owner approval remain outstanding.

## Repository / landing

- Temporary source tree: `maiseyload-manual/booklet/` in the adjacent product worktree; preserve it until the copy is verified.
- Authorized book landing: `breadbox-docs/maiseyload/`, local branch `docs/maiseyload-booklet` based on `c/book-foundation`.
- Product rep may make a signed local commit after the corrections and final tree hash are approved. Do not push to `origin`, merge to the Breadbox book branch, or touch product `main` without separate review/owner approval.
