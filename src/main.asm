; RUNON for the Atari 2600: three bags of runes, and three stones drawn from one of them.
;
; Built on the lab kit (kit/KIT.md): a 3E cartridge of 2K ROM slices with 1K banks
; of RAM. The game is one room, game.inc; the title, title.inc, how it works, how.inc, and the QR code for a
; phone, qr.inc, are the others. The game's picture is a cloth with a place for three
; stones, kept in two banks of RAM so that one is drawn while the other is shown, and its
; kernel is in the fixed slice, cart_fixed.inc. tools/data.py makes the pictures, the words and the tables.

        processor 6502

SLICES          = 32            ; 64K. Each slice is 2K; the last is the kit's fixed slice
SL_GAME         = 0             ; room 3: the game
SL_SAY          = 1             ; the small lines of words
SL_NAMES        = 2             ; each rune's name and meaning
SL_PIC          = 3             ; a stone and the bag in each place, and each rune's letter
SL_FINE         = 4             ; the runes, 16 dots by 24
SL_CARVE        = 5             ; and cut in a stone, in each place: three slices
SL_WORDS        = 8             ; the readings: five slices
SL_QR           = 13            ; room 1: the QR code,
SL_QRPATH       = 14            ; and where its squares are
SL_HOW          = 15            ; room 2: how it works
SL_MENU         = 16            ; room 0: the title, and its other pictures in slices 17 to 21. The rest are empty
ROOM_QR         = 1
ROOM_HOW        = 2
ROOM_GAME       = 3
HOW_BACK        = 0             ; where it goes back to
RAM_A           = 1             ; the two banks the cloth is drawn in
RAM_B           = 2
RAM_QR          = 3             ; and the one the QR code is shown from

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

        include "qr.inc"
        IF * > $F800
            ECHO "the QR code's slice is too long"
            ERR
        ENDIF
        SLICE SL_QRPATH
        include "qr_path.inc"
        SLICE SL_HOW
        include "how.inc"

        SLICE SL_MENU
        include "title.inc"
        ECHO "slice 16, the title:", [$F800 - *]d, "bytes free"
        MAC TITLE_PIC
        SLICE SL_MENU+{1}
        TITLE_KERNEL
        ENDM
        TITLE_PIC 1
        include "title_pic1.inc"
        TITLE_PIC 2
        include "title_pic2.inc"
        TITLE_PIC 3
        include "title_pic3.inc"
        TITLE_PIC 4
        include "title_pic4.inc"
        TITLE_PIC 5
        include "title_pic5.inc"

        SUBROUTINE              ; the kit's local labels start afresh
        include "kit_fixed.inc"
