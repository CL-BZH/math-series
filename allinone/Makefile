# make          fetch the published Essentials volumes, then build main.pdf
# make offline  build from the PDFs already in pdfs/
LATEXMK = latexmk -pdf -interaction=nonstopmode -halt-on-error
.PHONY: all offline clean
all:
	python3 ../tools/assemble.py
	$(LATEXMK) main.tex
offline:
	python3 ../tools/assemble.py --offline
	$(LATEXMK) main.tex
clean:
	latexmk -C main.tex
	rm -rf pdfs volumes.tex
