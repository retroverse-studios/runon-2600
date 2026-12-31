# RUNON for the Atari 2600. `make` builds the cartridge; `make test` checks
# it. The framework is the lab kit, copied into kit/: see kit/KIT.md.

NAME     := runon
KIT      := kit
ROM      := build/$(NAME).bin
GEN      := build/gen
DASM_INC := $(shell dirname $$(dirname $$(readlink -f $$(which dasm))))/machines/atari2600
PY       := python3
SRC      := $(wildcard src/*.asm src/*.inc $(KIT)/src/*.inc)

all: $(ROM) site/report/data.js

# the words of the page that the QR code opens
site/report/data.js: tools/web_data.py tools/data.py tools/runes.py tools/qr.py words/readings.txt words/runes.txt
	$(PY) tools/web_data.py

$(GEN)/font.inc: tools/font.py $(KIT)/tools/make_font.py
	@mkdir -p $(GEN)
	$(PY) tools/font.py $@
$(GEN)/tables.inc: tools/data.py tools/runes.py tools/font.py tools/ink.py tools/qr.py words/readings.txt
	@mkdir -p $(GEN)
	$(PY) tools/data.py $(GEN)

$(GEN)/title_say.inc: tools/title.py tools/data.py tools/font.py tools/ink.py
	@mkdir -p $(GEN)
	$(PY) tools/title.py $(GEN)
$(GEN)/how_pic.inc: tools/how.py tools/font.py tools/qr.py words/how.txt
	@mkdir -p $(GEN)
	$(PY) tools/how.py $@

$(ROM): $(SRC) $(GEN)/font.inc $(GEN)/tables.inc $(GEN)/title_say.inc $(GEN)/how_pic.inc
	dasm src/main.asm -Isrc -I$(KIT)/src -I$(GEN) -I$(DASM_INC) -f3 -v0 -o$@ -lbuild/$(NAME).lst -sbuild/$(NAME).sym
	@size=$$(wc -c < $@); if [ $$size -ne 65536 ]; then echo "FAIL: ROM is $$size bytes, not 65536"; exit 1; fi

# all 69 runes at both sizes, to look at
sheet:
	$(PY) tools/runes.py build/runes.png

test: $(ROM) site/report/data.js
	$(PY) $(KIT)/tools/vendor.py --check .
	node tests/test_report.mjs
	$(PY) tests/test_title.py
	$(PY) tests/test_how.py
	$(PY) tests/test_ink.py
	$(PY) tests/test_game.py

# The things to print, the manual's tables, and the pages made from the documents. Needs Pillow, pypdf, Node, pandoc, Chrome,
# pdftoppm and the studio's landing-kit
# beside this folder.
site: $(ROM) site/report/data.js
	cp $(ROM) site/runon.bin
	$(PY) tools/manual.py
	$(PY) tools/poster.py site/print
	$(PY) tools/compose_print.py site/print
	node ../landing-kit/pages.mjs
	node ../landing-kit/pages.mjs check

# The book for beginners. Needs Pillow, pypdf, Chrome, pdftotext and pdftoppm.
book:
	$(PY) book/make.py

.PHONY: all test sheet site book
.DELETE_ON_ERROR:
