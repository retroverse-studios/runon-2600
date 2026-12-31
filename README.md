# RUNON

A rune toy for the Atari 2600. Choose a bag of stones: the Elder Futhark, the Younger Futhark of the Vikings, or the Anglo-Saxon runes. Shake it, and draw three.

**[Play it in your browser](https://runon-2600.retroverse.studio/)**, or read [the book for beginners](https://runon-2600.retroverse.studio/runon-book.pdf).

**Status, 2026-12-31:** a cartridge that can be played from start to finish. Choose a bag, shake it, and draw three stones: how it is, the snag, and something to try. It has a title screen, a page on how it works, and a code that sends the reading to a phone. [Its page](https://runon-2600.retroverse.studio/) plays it, and has a trailer. There is a [manual](MANUAL.md), and [a box, labels and a poster to print](https://runon-2600.retroverse.studio/print.html). It began with a [brief](BRIEF.md), and the [journal](JOURNAL.md) tells how it goes.

The draw will be fair. Runes were letters. Reading them for yourself, as people do now, is mostly modern, and the pages here will say so. It is for fun: there is no scientific evidence that it tells anybody anything, and nothing here predicts anything.

## Playing it

[Its page](https://runon-2600.retroverse.studio/#play) plays it, with nothing to install, and has the cartridge file to download. Or build it, then open `build/runon.bin` in [Stella](https://stella-emu.github.io/):

    make
    stella -bs 3E build/runon.bin

The arrow keys are the stick and the space bar is fire. Left and right choose a bag, and fire takes it. Hold fire to shake the bag, and let go to draw a stone. When all three are out, left and right go back to any of them, and fire goes on to a QR code that opens the reading on a phone, with more about each rune. Down on the title is how it works, and down again is a code for [the manual](MANUAL.md). F2 is RESET.

Three stones, one at a time, because of Tacitus. In about 98 AD he wrote that people in Germany cut signs on strips of wood, threw them on a white cloth, and picked up three, one after another. Nobody can say whether the signs were runes.

## How it is built

A 64K cartridge of the 3E kind, on the studio's lab kit, which is copied into `kit/`. It needs [dasm](https://dasm-assembler.github.io/) and Python 3. The cloth is kept in two banks of the cartridge's RAM: one is drawn while the other is shown, and showing them in turn shakes the bag. `tools/runes.py` has the strokes of all 69 runes, `words/readings.txt` has the 207 readings, and `make sheet` draws every rune on one sheet. `words/runes.txt` has the longer words for the report page and the manual. `make test` plays the cartridge and checks it.

## The bigger one

[RUNON for the web](https://runon.retroverse.studio/) tips the whole bag out on a blanket, and opens this cartridge's readings too. It is [a project of its own](https://github.com/retroverse-studios/runon).

## What these are not

Runes are letters that belong to history, and hate groups misuse some of them. This project does not. A rune is always shown with its name and its place in its row, and none is used as an emblem.

## The family

RUNON is one of the Fortune Machines, with [NUMERON](https://github.com/retroverse-studios/numeron-2600), [ASTRON](https://github.com/retroverse-studios/astron-2600), [ARCANON](https://github.com/retroverse-studios/arcanon-2600), [HEXON](https://github.com/retroverse-studios/hexon-2600), [ESPERON](https://github.com/retroverse-studios/esperon-2600), [SABLON](https://github.com/retroverse-studios/sablon-2600) and [BIORON](https://github.com/retroverse-studios/bioron-2600), which are finished. This is the last of the eight.

## The page

`site/` is the page. `index.html` plays the cartridge, with [6502.ts](https://github.com/6502ts/6502.ts), an emulator by Christian Speckner, in `site/player/`. `report.html` is the page that a reading's code opens, and keeps readings in the visitor's own browser. `make site` copies the cartridge in, and makes the manual's tables, the rows of runes on the front page, the things to print and the pages of the documents. [`art/`](art/README.md) has the painting on the box, and the words that asked for it.

## The book

`make book` writes `site/runon-book.pdf`, *Shaking things up*, 84 pages of A5. The words are in `book/pages.py`, and `book/draw.py` draws the runes and the squirrel. The runes, their names and their sayings come from `tools/` and `words/`, so the book and the cartridge cannot disagree. It stops if a page is too long. [`book/TO-CHECK.md`](book/TO-CHECK.md) lists what was left out because no good source was found.

## Who made this, and how

RUNON is made with the help of generative AI models, under the direction of Michael Borck. [`AI-USE.md`](AI-USE.md) says which parts, and how the work is checked.

## Licence

The code and the cartridge are under the MIT licence ([`LICENSE`](LICENSE)). The words, pictures and documents are under CC BY-NC-SA 4.0 ([`LICENSE-DOCS`](LICENSE-DOCS)).
