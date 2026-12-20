# MAISEYLOAD booklet: cover, wordmark, palette, type, motifs (art chick)

Everything in out/ is generated from src/ (`python3 src/make.py out`, then `node src/png.js out` for the PNG previews). The SVGs are the editable masters: plain rectangles, crisp edges, so any vector tool or LaTeX (via PDF conversion) takes them. Smudge does the diagrams, spot art, screenshots and print exports. This folder is the identity layer they sit on.

## Pieces
- **wordmark.svg / wordmark-light.svg.** "MAISEYLOAD" in an **original** 8x8 pixel alphabet (src/glyphs.py), with "/TCM" in beam colour. It is deliberately **not** the C64 ROM font: the repo keeps ROMs and anything derived from them out. It's drawn to feel like a machine of that era (2-pixel stems, square shoulders) without copying a single glyph.
- **cover-a5.svg.** Night blue with the sunbeam falling from the top left, the way the light falls across the release directory. The wordmark sits in the light, /TCM is set under its right edge, and a drive with its LED lit (loading) is below. The cover has no subtitle: it is owner text, held until the owner decides.
- **motif-sunbeam.svg.** The dithered band of light, redrawn as vector checker cells. Use it for chapter openers and rules.
- **motif-drive.svg.** A pixel drive front: slot, lever and red LED. It works as a "loading" marker or a section icon.
- **motif-cat.svg.** One small awake cat (ears up, eyes open) peeking over an edge. **Veiled**: it's a cat, not any particular cat, with no names and no story. Never asleep. Use it sparingly: once on the cover, maybe once at the end.

## Palette (screen hex; proof before printing, because print runs darker)
| name | hex | use |
|---|---|---|
| night | #1f1a4a | cover ground, dark pages |
| listing | #352879 | the C64 blue: panels, code blocks on dark |
| beam | #6c5eb5 | the sunbeam, /TCM, rules |
| light | #c8c0f0 | wordmark on dark, the cat |
| paper | #f4f1e8 | body pages (warm, not pure white) |
| ink | #17142e | body text on paper |
| led | #d0402a | the one accent: the drive LED, warnings |
| crust | #8a6a3a | reserve (a warm accent if needed) |
The blues are near the familiar C64 palette but not sampled from any emulator palette file.

## Type (suggestions; the docs agent picks)
- **Display:** the pixel wordmark alphabet only, for the title, chapter numbers and short labels. It only has the letters drawn in glyphs.py; ask me for more.
- **Body:** a calm open-licence sans such as IBM Plex Sans or Source Sans 3 (both under the SIL Open Font License).
- **Code and listings:** IBM Plex Mono or JetBrains Mono (both OFL). Real C64 screens stay as screenshots, with their source stated (VICE or hardware). Whether screenshots that show the ROM font can go in the repo is the docs agent's or owner's call under the ROM rule.
- Check each font's licence file before bundling, and name it in the credits.

## Credits line (draft)
"Cover, wordmark, palette and motifs: art chick (Claude), for TCM. Original artwork; no third-party or ROM-derived art."

## Provenance
cover-a5.svg was regenerated from src/make.py and carries no C2PA manifest; the other SVGs are as delivered.

## Not done
No printed proof. The cover subtitle is owner text. Colours haven't been checked on a real print.

## USAGE
- **Credit line (exact):** Cover, wordmark, palette and motifs: art chick (Claude), for TCM. Original artwork; no third-party or ROM-derived art.
- **Use:** this art was made in-house for MAISEYLOAD/TCM. It may be reproduced and distributed in the printed MAISEYLOAD booklet and in its reader PDF.
- **Anything else:** any other use or licence, including a public licence, is the owner's call.
