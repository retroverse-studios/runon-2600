; RUNON for the Atari 2600: three bags of runes, and three stones drawn from one of them.
;
; Built on the lab kit (kit/KIT.md): a 3E cartridge of 2K ROM slices with 1K banks
; of RAM. The game is one room, game.inc. Its picture is a cloth with a place for three
; stones, kept in two banks of RAM so that one is drawn while the other is shown, and its
; kernel is in the fixed slice, cart_fixed.inc. tools/data.py makes the pictures, the words and the tables.

        processor 6502

SLICES          = 16            ; 32K. Each slice is 2K; the last is the kit's fixed slice
SL_GAME         = 0             ; room 0: the game
SL_MENU         = SL_GAME       ; which the kit calls the menu
SL_SAY          = 1             ; the small lines of words
SL_NAMES        = 2             ; each rune's name and meaning
SL_PIC          = 3             ; a stone and the bag in each place, and each rune's letter
SL_FINE         = 4             ; the runes, 16 dots by 24
SL_CARVE        = 5             ; and cut in a stone, in each place: three slices
SL_WORDS        = 8             ; the readings: five slices
RAM_A           = 1             ; the two banks the cloth is drawn in
RAM_B           = 2

KIT_SCANLINES   = 1             ; a picture that does not flicker
KIT_NO_MULTIPLY = 1
KIT_NO_MULSA    = 1
KIT_NO_CELLS    = 1
KIT_NO_DOTS     = 1
KIT_NO_HELP     = 1
KIT_KEEP_SELECT = 1

        include "kit_defs.inc"
        include "sizes.inc"

        org ROOMZP
        include "game_zp.inc"
ZPEND
        IF ZPEND > $F4
            ECHO "the variables leave under 12 bytes for the stack"
            ERR
        ENDIF

        seg code

        MAC SLICE               ; slice {1}
        org [{1}] * $800
        rorg $F000
        ENDM

        SLICE SL_GAME
        include "game.inc"
        include "tables.inc"
        ECHO "slice 0, the game:", [$F800 - *]d, "bytes free"
        SLICE SL_SAY
        include "say.inc"
        ECHO "slice 1, the small lines:", [$F800 - *]d, "bytes free"
        SLICE SL_NAMES
        include "names.inc"
        SLICE SL_PIC
        include "pic.inc"
        ECHO "slice 3, the bag and the stone:", [$F800 - *]d, "bytes free"
        SLICE SL_FINE
        include "fine.inc"
        SLICE SL_CARVE
        include "carve0.inc"
        SLICE SL_CARVE+1
        include "carve1.inc"
        SLICE SL_CARVE+2
        include "carve2.inc"
        SLICE SL_WORDS
        include "words0.inc"
        SLICE SL_WORDS+1
        include "words1.inc"
        SLICE SL_WORDS+2
        include "words2.inc"
        SLICE SL_WORDS+3
        include "words3.inc"
        SLICE SL_WORDS+4
        include "words4.inc"

        SUBROUTINE              ; the kit's local labels start afresh
        include "kit_fixed.inc"
