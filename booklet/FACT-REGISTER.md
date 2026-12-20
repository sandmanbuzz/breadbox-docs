# MAISEYLOAD / TCM — source-to-claim register

This is the authority map for booklet claims. Prefer the tagged release, its release notes, and the supplied evidence archive. Do not turn internal backlog notes into product documentation.

## Baseline and repository map

- Product release: MAISEYLOAD/TCM `v1.0`, as tagged in the loader repository (public mirror `sandmanbuzz/maiseyload-tcm`, spelling includes the second `e`). Post-v1.0 commits there are documentation and evidence records, not loader-code changes.
- Product source references: `release/readme.txt`, `release/note.md`, `release/stage.s`, `LICENSE` and `tools/vicetest.py` in the loader repository.
- Booklet home: `sandmanbuzz/breadbox-docs`, branch `c/book-foundation`, under `booklet/`, built by the repository's CI. Pushes to this docs repository are owner-authorized after Release Desk review. The loader repository's mirror is not a booklet target.

## Product behavior claims

- The release disk has **three loader PRGs**: `MAISEYLOAD/TCM`, `MAISEYLOAD/HOOK`, and `MANXLOAD/TCM`. `README` is a fourth PRG (the screen typer); `README TEXT` is a sequential text file. Source: `release/readme.txt` and release directory inventory.
- `MAISEYLOAD/TCM` is the normal boot-stage/installer PRG. `MAISEYLOAD/HOOK` is the JiffyDOS-oriented plain-PRG variant; command: `LOAD"MAISEYLOAD/HOOK",8,1` followed by `RUN`. `MANXLOAD/TCM` leaves the screen on during LOAD, at lower speed, but still blanks during SAVE.
- `MAISEYLOAD/TCM` and `MAISEYLOAD/HOOK` blank the screen during LOAD and SAVE; interrupts/music pause during the critical transfer.
- The product replaces the ordinary KERNAL LOAD/SAVE paths for ordinary CBM DOS files. No special disk format, cartridge, special cable, or replacement ROM is required.
- Fast-path operating condition: a 1541 at device 8, alone on the IEC bus. The resident hook checks drive identity and bus conditions on each LOAD. A 1571, 1581, second drive, printer, or mixed IEC bus uses the KERNAL path. Other IEC devices are untested; release notes expect the same fallback, so do not promise compatibility.
- The installer has a separate PAL-N check and refuses to install on a Drean PAL-N C64. The boot stage's own LOAD can still be fast there; subsequent LOAD/SAVE use the KERNAL path because the resident hook is not installed. Do not conflate this with the resident hook's per-LOAD drive/bus checks. Do not claim PAL-N support.
- The boot stage transfers the hook over a two-bit link and accumulates an XOR while bytes arrive. It checks the expected XOR **after the last block has transferred**. A valid transfer enters the hook; a failed check falls back to an ordinary KERNAL LOAD by filename.
- If the fallback hook file is absent, BASIC reports the normal `?FILE NOT FOUND ERROR`. This is documented and may be included.
- A missing-filename LOAD hang appeared in internal backlog discussion, not in the shipped release documentation. It is intentionally omitted from the booklet.
- Installer scratch: `$C000-$C0F1`, temporary only. Approved user advice: install MAISEYLOAD before loading a program that lives at that address range; do not describe it as resident footprint.
- Resident hook RAM: `$D000-$FFFF`, `$02A7-$02FF`, and `$0334-$033B`. Programs using any of those ranges can overwrite the hook.
- `docs/design/release.md:170-174` lists additional transient overwrites/side effects (sprite pointer, zero-page state, CIA timer latch, drive buffers, and other bytes). The booklet names the `$C000-$C0F1` receiver range only; do not imply it is the only transient effect if expanding this section.
- `RUN/STOP-RESTORE` resets/disables the installed hook; reinstall after using it.
- SAVE is not read back or automatically verified. Recommend `VERIFY` for important saves. After an interrupted SAVE, run DOS validate before relying on the disk.

## Performance evidence

- Evidence archive supplied by the product rep; archive checksum: `0a288b01d6d5a26d25eb1dad60c3ae1ed417f0fff2fe8ea8fd0da4db5cb5b1e7`.
- DTB 1.1 test file: 44,956 bytes, 177 blocks.
- No-hook KERNAL LOAD baseline: 112.5 seconds, approximately 400 B/s.
- Slowest completed MAISEYLOAD LOAD: 5.3 seconds, 8,482 B/s, approximately 21× the 400 B/s reference.
- Slowest completed SAVE: 15.0 seconds, 2,997 B/s. **No SAVE multiplier is claimed.**
- Nine completed post-fix hardware runs: LOAD 5.1–5.3 seconds; SAVE 14.6–15.0 seconds; zero bad bytes in every completed run. Incomplete Sony r1 attempt excluded.
- Actual record rig: C64 Ultimate in its NTSC-50 system mode (PAL timing, NTSC video), stock C64 KERNAL, physical 1541 with stock DOS ROM at device 8 and alone on the bus; Sony and Memorex disks.
- Do not claim a physical breadbin/stock C64 run. The measured host was a C64 Ultimate; the drive was a physical stock 1541.
- Scope: MAISEYLOAD is a general-purpose KERNAL LOAD/SAVE path for ordinary CBM DOS files. Specialized loaders such as Transwarp can load faster, but require pre-encoded files and do not provide SAVE. The broad cover subtitle remains an owner-held wording decision; product review flags it as wider than the measured general-purpose claim.

## Artwork and permissions

- Art Chick and Smudge created the artwork for TCM. Permission covers reproduction/distribution in the printed booklet and reader PDF only. There is no public license for raw source art; do not publish/reuse raw source assets without a new owner decision.
- Art Chick exact credit: “Cover, wordmark, palette and motifs: art chick (Claude), for TCM. Original artwork; no third-party or ROM-derived art.”
- Smudge exact credit: “Diagrams by Smudge (Claude), drawn with the sketchysketch pencil tools.”
- Smudge's latest SVGs are the source of truth; regenerate derived `0N-*.pdf` files with `make assets`. Current diagrams are to be placed at full text width. Review page breaks after regeneration.
- Art Chick requires crop marks to stop 1 mm short of the trim corner. The cover subtitle's wording is owner-held; its placement should remain clear of the sunbeam edge.
- Dedication names from the release disk: [names held in the untracked private/dedication.tex]. The page is a local draft only until the owner explicitly signs off on these exact names; do not include it in a public build before then.

## Credits and licensing

- Trotting Cat Manor's own MAISEYLOAD code, disk, and text are public domain.
- Krill / Gunnar Ruthenberg (2022): studied read-loop design. The BSD-3 notice applies only to the studied material; it does not license MAISEYLOAD itself.
- Shrydar: half-step-between-tracks idea, by way of Krill's loader.
- Michael Steil: fastboot1541 two-bit boot-stage wire. Exact source terms: “Do anything you want with it.” Credit is appreciated; the source header also appreciates an email about its use.
- `tools/vicetest.py`: MIT License, Copyright (c) 2026 Konstantinos Patronas.
- Hoshi font: CC0. IBM Plex Sans/Mono: SIL Open Font License 1.1, Reserved Font Name “Plex”. Only embedded subsets are in the PDFs; font software files are not bundled.
- Greets in the release README: Krill, Shrydar, Obliterator918, FLT, Triad, ESI, TCC, Elk; everyone who made the C64 scene; everyone who ever waited for a 1541.
- Courtesy email to Michael Steil has not been sent; the owner intends to write personally. It is not a licensing condition.

## Evidence handling / claims to avoid

- The evidence archive lives under ignored `booklet/evidence/`, is read-only, and must not be committed or publicly redistributed.
- Do not claim a SAVE speed multiplier, physical stock-C64 measurement, PAL-N support, fast-path support for 1571/1581/other IEC devices, a special disk format, a cartridge/cable/ROM requirement, or a documented missing-filename hang.
- Do not use old fast2/LAB benchmark rows, local dry-run logs, or incomplete runs as release evidence.
