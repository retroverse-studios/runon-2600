; This cartridge's own routines in the fixed slice: what must run while the
; cloth's RAM, or a slice of data, is in the window instead of the program.
;
;   ClKernel  the cloth, and the five lines of words under it
;   TwoLines  the last two of those lines, under the title
;   Peek      A = the byte at sptr, and Y, of slice dslice
;   RowOut    line6 to four lines of the back bank
;   FineOut   A and X, a row of the fine rune, to three lines of the front bank
;   FarStr    half a line of words, from slice dslice
;   QrPut, QrTurn, QrShow  the QR code's, with its bank of RAM in the window
;   Noise, Sound

; A bank of the cloth: eight blocks of 128 bytes, a byte for each of 92 lines, the lowest first.
CL_PF   = $F000                 ; six: the playfield, left to right
CL_FINE = $F300                 ; two: the sprites

        IF (<*) > $E2           ; a table that must not cross a page
            ALIGN 256
        ENDIF
ZoneOf  ds 6, 4                 ; which line of words each of the picture's last 30 rows is in, the lowest first
        ds 6, 3
        ds 6, 2
        ds 6, 1
        ds 6, 0

; 100 lines, counting the one it is entered in, and then rows 50 to 79 of the kit's picture.
        SUBROUTINE
ClKernel
        lda front
        bne .go
        ldx #98                 ; nothing is drawn yet
.dark   sta WSYNC
        dex
        bne .dark
        jmp .give
.go     sta $3E
        lda #5                  ; one copy, twice as wide
        sta NUSIZ0
        sta NUSIZ1
        lda #1                  ; a write to GRP1 waits until GRP0 is written
        sta VDELP1
        lda #C_PAINT
        sta COLUP0
        sta COLUP1
        sta WSYNC
        ldy #LINES-1
        ldx CL_FINE,y
        lda CL_FINE+$80,y
        sta GRP1
        sta WSYNC
        IF (<*) > $B0           ; the loop must not cross a page
            jmp ClLine
            ALIGN 256
        ENDIF
ClLine  sta WSYNC
        stx GRP0                ; 3: and so both sprites
        lda (glow),y            ; 8, or 9
        sta COLUPF              ; 11
        lda CL_PF,y             ; each write lands while its part is not being drawn
        sta PF0                 ; 18
        lda CL_PF+$80,y
        sta PF1                 ; 25
        lda CL_PF+$100,y
        sta PF2                 ; 32
        lda CL_PF+$180,y
        sta PF0                 ; 39
        lda CL_PF+$200,y
        sta PF1                 ; 46
        lda CL_PF+$280,y
        sta PF2                 ; 53
        dey                     ; 55
        bmi ClEnd               ; 57
        ldx CL_FINE,y           ; 61
        lda CL_FINE+$80,y       ; 65
        sta GRP1                ; 68
        jmp ClLine              ; 71, and 3 for the wait
ClEnd   IF >ClLine != >*
            ECHO "the cloth's loop crosses a page"
            ERR
        ENDIF
        lda #0
        sta WSYNC
        sta PF0
        sta PF1
        sta PF2
        sta GRP1
        sta GRP0
        sta GRP1
        sta VDELP1
        sta WSYNC
        sta WSYNC
.give   lda #$10
        sta CTRLPF
        lda #6                  ; the kit's sprites again
        sta NUSIZ0
        sta NUSIZ1
        sta WSYNC
        lda PlaceP0             ; 4
        sta HMP0                ; 7
        lda PlaceP1             ; 11
        sta HMP1                ; 14
        jsr Return              ; 26
        nop                     ; 28
        nop                     ; 30
        sta RESP0               ; 33
        nop                     ; 35
        sta RESP1               ; 38
        sta WSYNC
        sta HMOVE
        jsr Return
        jsr Return
        sta HMCLR
        ldy #29
        .byte $2C               ; skips the next one
TwoLines
        ldy #15
        lda #RAM_PIC
        sta $3E
; falls through
; The kit's scanline picture with a colour for each row. BIORON's, and NUMERON's before that.
        IF (<*) > $94           ; the loop must not cross a page
            jmp .words
            ALIGN 256
        ENDIF
.words  sta WSYNC
NuS     ldx ZoneOf,y            ; 4
        lda zc,x                ; 8
        sta COLUP0              ; 11
        sta.w COLUP1            ; 15
        lda COL0,y              ; 19
        sta GRP0                ; 22
        lda COL2,y              ; 26
        sta GRP1                ; 29
        ldx COL8,y              ; 33
        lda COL4,y              ; 37
        sta GRP0                ; 40
        lda COL6,y              ; 44
        sta GRP1                ; 47
        stx GRP0                ; 50
        lda COL10,y             ; 54
        sta GRP1                ; 57
        lda #$80                ; 59
        sta HMP0                ; 62
        sta HMP1                ; 65
        sta WSYNC
        sta HMOVE               ; 3
        lda COL1,y              ; 7
        sta GRP0                ; 10
        lda COL3,y              ; 14
        sta GRP1                ; 17
        ldx COL9,y              ; 21
        jsr Return              ; 33: time to pass. The stack is empty here
        bit frame               ; 36
        lda COL5,y              ; 40
        sta GRP0                ; 43
        lda COL7,y              ; 47
        sta GRP1                ; 50
        stx GRP0                ; 53
        lda COL11,y             ; 57
        sta GRP1                ; 60
        lda #0                  ; 62
        sta HMP0                ; 65
        sta HMP1                ; 68
        dey                     ; 70
        sta HMOVE               ; 73: late, so 0 is 8 dots left
        bpl NuS                 ; 76, the next line's 0
        IF >NuS != >*
            ECHO "the loop of the lines of words crosses a page"
            ERR
        ENDIF
        jmp HiOff

; Peek. Keeps Y. Changes X.
        SUBROUTINE
Peek    ldx dslice
        stx $3F
        lda (sptr),y
        ldx curslice
        stx $3F
        rts

; RowOut: line6 to the back bank, on four lines from line Y up, with no fine rune there.
        SUBROUTINE
RowOut  lda back
        sta $3E
        ldx #4
.up
.n      SET 0
        REPEAT 6
        lda line6+.n
        sta CL_PF+WOFF+[.n*$80],y
.n      SET .n+1
        REPEND
        lda #0
        sta CL_FINE+WOFF,y
        sta CL_FINE+WOFF+$80,y
        iny
        dex
        bne .up
AsBack  lda curslice
        sta $3F
        rts

; FineOut: A the left eight dots, bi the right, on three lines from line Y up.
        SUBROUTINE
FineOut ldx front
        stx $3E
        ldx bi
.n      SET 0
        REPEAT 3
        sta CL_FINE+WOFF+.n,y
.n      SET .n+1
        REPEND
        txa
.n      SET 0
        REPEAT 3
        sta CL_FINE+WOFF+$80+.n,y
.n      SET .n+1
        REPEND
        jmp AsBack

; FarStr: 12 characters at tptr, in slice dslice, to column tcol and row trow.
        SUBROUTINE
FarStr  lda #12
        sta tlen
        lda curslice
        pha
        lda dslice
        jsr .in
        jsr DrawStr
        pla
.in     sta curslice
        sta $3F
        rts

; The QR code's, HEXON's.
;   QrPut   A to the RAM at wp, and Y        QrTurn  the dots qmask of byte X, turned over
;   QrShow  the kernel, in the RAM
QrPut   ldx #RAM_QR
        stx $3E
        sta (wp),y
        jmp AsBack
QrTurn  lda #RAM_QR
        sta $3E
        lda $F000,x
        eor qmask
        sta $F000+WOFF,x
        jmp AsBack
QrShow  lda #RAM_QR
        sta $3E
        jmp $F100               ; QrKern's copy

        SUBROUTINE
Noise   sta loud                ; A how loud, X what kind, Y how high
        stx AUDC0
        sty AUDF0
        rts
        SUBROUTINE
Sound   lda loud
        beq .off
        lda frame
        and #1
        bne .off
        dec loud
.off    lda loud
        sta AUDV0
        rts

        include "colours.inc"
