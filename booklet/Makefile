LATEX ?= lualatex
TEX = main.tex
OUT = build
# DEDICATION=1 adds the owner-held dedication from the untracked
# private/dedication.tex (run `make clean` when switching). Off by default.
DEDICATION ?= 0
TEXPRE = $(if $(filter 1,$(DEDICATION)),\def\withdedication{},)
ART_SVGS = \
	art/art-chick/out/cover-a5.svg \
	art/art-chick/out/wordmark.svg \
	art/art-chick/out/wordmark-light.svg \
	art/art-chick/out/motif-sunbeam.svg \
	art/art-chick/out/motif-drive.svg \
	art/art-chick/out/motif-cat.svg \
	art/smudge/01-three-files.svg \
	art/smudge/02-what-load-does.svg \
	art/smudge/03-who-gets-fast.svg \
	art/smudge/04-speed.svg \
	art/smudge/05-memory.svg

.PHONY: all assets reader print clean check

all: reader print

assets: make_assets.py $(ART_SVGS)
	python3 make_assets.py

reader: $(OUT)/maiseyload-booklet-reader.pdf

print: $(OUT)/maiseyload-booklet-print.pdf

$(OUT):
	mkdir -p $(OUT)

$(OUT)/maiseyload-booklet-reader.pdf: $(TEX) make_assets.py $(ART_SVGS) | $(OUT) assets
	$(LATEX) -jobname=main -halt-on-error -interaction=nonstopmode -output-directory=$(OUT) '$(TEXPRE)\input{$(TEX)}'
	$(LATEX) -jobname=main -halt-on-error -interaction=nonstopmode -output-directory=$(OUT) '$(TEXPRE)\input{$(TEX)}'
	cp $(OUT)/main.pdf $@

$(OUT)/maiseyload-booklet-print.pdf: $(TEX) make_assets.py build_print.py $(ART_SVGS) | $(OUT) assets
	python3 build_print.py
	$(LATEX) -jobname=main-print -halt-on-error -interaction=nonstopmode -output-directory=$(OUT) '$(TEXPRE)\input{$(OUT)/main-print.tex}'
	$(LATEX) -jobname=main-print -halt-on-error -interaction=nonstopmode -output-directory=$(OUT) '$(TEXPRE)\input{$(OUT)/main-print.tex}'
	cp $(OUT)/main-print.pdf $@

check: reader print
	@test "$$(pdfinfo $(OUT)/maiseyload-booklet-reader.pdf | awk '/^Pages:/ {print $$2}')" = 24
	@test "$$(pdfinfo $(OUT)/maiseyload-booklet-print.pdf | awk '/^Pages:/ {print $$2}')" = 24
	@pdfinfo $(OUT)/maiseyload-booklet-reader.pdf | grep -Eq 'Page size:[[:space:]]+419.528 x 595.276 pts'
	@pdfinfo $(OUT)/maiseyload-booklet-print.pdf | grep -Eq 'Page size:[[:space:]]+436.535 x 612.283 pts'
	pdfinfo $(OUT)/maiseyload-booklet-reader.pdf | grep -E 'Pages:|Page size:|File size:'
	pdfinfo $(OUT)/maiseyload-booklet-print.pdf | grep -E 'Pages:|Page size:|File size:'
	pdffonts $(OUT)/maiseyload-booklet-reader.pdf
	pdffonts $(OUT)/maiseyload-booklet-print.pdf
	pdffonts $(OUT)/maiseyload-booklet-reader.pdf | awk 'NR > 2 && $$(NF-4) != "yes" { bad=1 } END { exit bad }'
	pdffonts $(OUT)/maiseyload-booklet-print.pdf | awk 'NR > 2 && $$(NF-4) != "yes" { bad=1 } END { exit bad }'
	pdftotext $(OUT)/maiseyload-booklet-reader.pdf $(OUT)/reader.txt
	! grep -Ei '@[A-Z_]+@|TODO|TBD|PLACEHOLDER' $(OUT)/reader.txt
	pdftotext $(OUT)/maiseyload-booklet-print.pdf $(OUT)/print.txt
	! grep -Fi 'owner to approve' art/cover-final-a5.svg art/cover-final-print.svg
	$(if $(filter 1,$(DEDICATION)),,! grep -Fi 'in memory of' $(OUT)/reader.txt $(OUT)/print.txt)
	! grep -E 'Overfull|Underfull|Undefined|LaTeX Warning|LaTeX Font Warning|Package .* Warning' $(OUT)/main.log $(OUT)/main-print.log

clean:
	rm -rf $(OUT)
