# How AI was used

RUNON is made with the help of generative AI models. This page says what they did, what I did, and how the work is checked. It covers the work up to 2026-12-31: a brief, a page, a cartridge that gives a whole reading and sends it to a phone, a manual, things to print, a page that plays it, a trailer, and a book for beginners.

## What generative AI models did

- **The brief.** Looked up the history, suggested the name and how it could work on the console, and wrote [`BRIEF.md`](BRIEF.md).
- **The cartridge.** Drew the 69 runes as strokes, wrote the 207 readings, the 6502 assembly code, the Python programs that make its pictures and tables, and the sounds.
- **The title.** Drew the squirrel in the bag, in code, and wrote the page about how it works.
- **The QR code and the page it opens.** Wrote the code that draws the QR code on the console, and the page with the longer reading: its design, its script, and a paragraph for each of the 69 runes.
- **The manual.** Wrote it, checked its history against what could be found, and took its pictures from the cartridge in an emulator.
- **The box, the labels and the poster.** An image model painted the squirrel on the box, from a description that a language model wrote, and the language model picked it out of eight. [`art/README.md`](art/README.md) has the words. Programs set the lettering, and draw the poster of all 69 runes from the cartridge's own strokes.
- **The trailer.** Wrote its story and chose its shots. Models made its three paintings, its music and its voice. The cartridge in it is the real one, played by a program.
- **The book for beginners.** Looked up more of the history, wrote the words and the story, drew the squirrel that climbs its pages, and wrote the program that lays it out. Its cover is the painting from the box, and it has the trailer's three paintings.
- **The tests.** Wrote the program that plays the cartridge and checks it.
- **The page.** Wrote the words, the HTML, the styles and the script. An image model painted the cabinet, from descriptions that a language model wrote.
- **The documents.** Wrote the README, the journal and this page.

## What I did

I asked what could follow NUMERON, ASTRON and ARCANON, named runes as one of them, and asked for a brief. I agreed to the name. I asked for every one to work on the Atari 2600, and for all three rows of runes to be in this one. When BIORON was finished I said to start it. I looked at the first cartridge, and asked for a title, a page about how it works, and QR codes for the manual and for a longer reading. I said yes to the squirrel, and to a box, labels and a poster, asked for the dust sheet to come off, and said yes to a trailer. I watched it and said yes to publishing it. I like the tree and its squirrel, and asked for them to stay our own. I said yes to a book for beginners. I read the two pages of the book about how runes have been misused (69 and 70).

I have followed the Atari 2600 scene for years and I am not an expert on this machine. The people who worked out how to program it are.

## The song

*Three Stones from the Bag*, the song on the game's page, is not in the cartridge. Generative AI models wrote its words, from the cartridge's README, brief and readings, and made its music and singing. Michael Borck picked it by ear from three takes. [How the song was made](https://third-voice.retroverse.studio/making-of.html) is told in the Third Voice project, which keeps a song for each game.

## What AI did not make

The fonts on the page are Limelight, by Eben Sorkin, and Alegreya Sans, by Juan Pablo del Peral. The runes are the letters of peoples of northern Europe. What we know of their names comes from old rune poems, and from the scholars who edited them. The readings of two rows start from the verses in those poems, in the translation by Bruce Dickins, and none of the translation is copied. The shapes were checked against a typeface that has every rune. The lab kit under the cartridge is this studio's own, made in the same way. dasm assembles the code. On the page the cartridge runs in [6502.ts](https://github.com/6502ts/6502.ts), an emulator by Christian Speckner. The brief lists where the facts came from.

## How the work is checked

- I will play it in Stella, in the browser, and from a Harmony cartridge on a real Atari 2600, early in the build and again when it is finished. I plan to try it on an UnoCart and a Wi-Fi cartridge too.
- I check the work by playing it. I do not review the code line by line; the automated checks below do that job.
- A program plays the cartridge with the joystick, in an emulator of the console's processor that counts every cycle. It draws every one of the 69 runes in each of the three places, and compares the stones, the runes and the words with what they should be. It checks that a stone that is out does not come again, and that every stone in the bag is as likely as the others. It goes in and out of the title, the page about how it works and the QR code, and compares every dot and colour of those with the drawings they came from. It also presses buttons at random, and checks that every frame has the right number of lines.
- It compares the QR code with one made in Python, square by square, for every hand of stones it draws, and a separate program read one off a picture of the screen. Another test compares the report page's stones and words with the cartridge's for 3,000 readings, and feeds the page broken links and files.
- The pages were opened by a program at several screen sizes. It played the cartridge on the page through a whole reading, used the report's buttons and looked for errors.
- The book takes its runes and their sayings from the same files as the cartridge. It is not made if a page is too long, or if a sentence is missing from it. [`book/TO-CHECK.md`](book/TO-CHECK.md) lists what was left out because no good source was found, and what rests on one source.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/runon-2600/issues) or send a pull request.

## The project history

Commits that a model helped with carry a `Co-Authored-By` line. So far that is all of them.
