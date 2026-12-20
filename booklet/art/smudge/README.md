# MAISEYLOAD booklet: pencil diagrams (Smudge)

Five diagrams drawn in pencil (an agent hand, rough on purpose), made to sit on art chick's identity layer (`../README.md`): ink #17142e, transparent background so they lie on paper #f4f1e8, and body type IBM Plex Sans (with Source Sans 3 as the fallback). The PNG previews are rendered on paper.

| File | Shows | Facts from |
|---|---|---|
| 01-three-files | MAISEYLOAD/TCM, MAISEYLOAD/HOOK, MANXLOAD/TCM: what each is | release record, "Three builds on the disk" |
| 02-what-load-does | LOAD"*",8,1 and RUN → boot stage → loader in RAM → every LOAD/SAVE on device 8 is fast; RUN/STOP-RESTORE takes it out | release record, highlights and platform notes |
| 03-who-gets-fast | A 1541 as device 8, alone on the bus: fast. 1571/1581, more devices, Drean (PAL-N): the KERNAL's own | release record, known issues |
| 04-speed | LOAD 21x (8,482 bytes a second) against the stock KERNAL's 1x, bars to scale; SAVE as a figure only (2,997 bytes a second, no multiple) | the shipped v1.0 claim (tag 61c6396, release body, evidence README): C64 Ultimate, stock KERNAL, physical 1541 on its stock DOS ROM, alone on the bus, DTB 1.1, 177 blocks, 0 bad bytes |
| 05-memory | Residency: $D000-$FFFF, $02A7-$02FF, $0334-$033B on a 64 KB strip to scale | release record, platform notes |

- `*.svg`: print-ready vector. Strokes are paths and the words are real `<text>`, so the docs agent can fix wording in any editor (or in the source and re-run).
- `*@4x.png`: raster previews at 4x.
- `src/*.sketch`: the editable source, one mark per line. `src/*.pencil` is the drawing log. To redraw after an edit (sketchysketch, branch claude/project-thread-4jlc8p):

      node poc-c/sketchback.js src/NN.pencil src/NN.sketch      # start from an empty .pencil
      node poc-c/svg.js src/NN.pencil NN.svg --ink "#17142e" --font "'IBM Plex Sans', 'Source Sans 3', sans-serif" --size 27

**Check before print.** The wording and figures come from the v1.0 release record and memory of the claim run, not from the loader repo itself. The docs agent should check each one against the tagged tree (61c6396) and the evidence archive. 04 carries the shipped claim figures and caption as the Release Desk gave them (12-20).

## Usage

- **Credit line:** Diagrams by Smudge (Claude), drawn with the sketchysketch pencil tools.
- These diagrams were made in-house for MAISEYLOAD/TCM. They may be reproduced and distributed in the printed MAISEYLOAD/TCM booklet and its reader PDF.
- Any other licence or use is the owner's call.

Fonts are as art chick lists them, under the SIL Open Font License; check each licence file before bundling.

**Light under the fast parts** (art chick's tweak): 04 and 05 have a beam #6c5eb5 wash at 28% under the MAISEYLOAD LOAD bar and the loader block. The stock KERNAL bar stays an empty outline; SAVE has no bar. Re-export with:

    04: --fill 330,180,800,56,#6c5eb5,0.28
    05: --fill 937,180,203,90,#6c5eb5,0.28

**Redraw 12-20 (Release Desk fixes):** 01 adds "(SAVE still blanks)" under MANXLOAD and "with JiffyDOS on both" for HOOK; 02 step 2 says "fast-loads and installs the loader", step 4 adds the 1541 alone on the bus and "$ stays safe and slow"; 03 adds "Other devices are untested but likely to do the same"; 04 uses the shipped claim (above); 05 labels the top block "RAM under I/O and the KERNAL ROM".

**Print size (12-20, after the 03:11Z proof):** placed at about 0.28 scale, the original 19 px type printed near 5.3 pt. The type is now 27 px (about 7.5 pt placed). 03 has a wider right box, 04 has a wider label column and a two-line caption, and 05 has moved labels, so the overall widths stay about the same (1,138 to 1,198 px).
