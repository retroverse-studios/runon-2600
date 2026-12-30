; game.inc: the game, the kit's room 3.
;
; Choose one of three bags. Hold fire and the bag rattles; let go and a stone comes out of
; it. That happens three times: how it is, the snag, and something to try. Then all three
; are on the cloth, and the stick goes back to any of them. Every stone in a bag is there once, and is as
; likely as the others.
;
; Nothing is drawn all at once: see Units. What is asked for is drawn in this order: the cloth, in the bank
; that is not shown; the fine rune, on the stone being read; and the words.

S_PICK  = 0                     ; which bag?
S_BAG   = 1                     ; the bag, waiting to be shaken
S_SHAKE = 2
S_STONE = 3                     ; a blank stone comes out,
S_CUT   = 4                     ; and its rune is cut
S_READ  = 5                     ; its words
S_ALL   = 6                     ; all three,
S_END   = 7                     ; and what next?

C_PAINT = $40                   ; the colour in the cut
LEAST   = 24                    ; frames a shake lasts at least
ALONE   = 112                   ; two minutes with nobody there, 64 frames each

ROW_TICKS  = 24                 ; a row of the cloth: 1,323 cycles were measured
FINE_TICKS = 6                  ; a row of the fine rune: 214
HALF_TICKS = 34                 ; half a line of words: 1,865

        SUBROUTINE
GaInit  lda #1                  ; the random numbers must not all be 0
        ora rnd
        sta rnd
        lda #0
        sta front
        sta loud
        sta spot
        sta idle
        lda state               ; from the title, or back from the QR code: it says where to go
        cmp #S_END
        bne ToPick
        ldx #2                  ; the shapes of the stones have been written over
.form   ldy stone,x
        lda FormOf,y
        sta form,x
        dex
        bpl .form
        jsr Glow
        jsr AllCut
        jsr Cloth
        lda #24
        sta fineat
        jmp ToEnd
; ToPick: which bag?
ToPick  lda #0
        sta drawn
        lda #K_BAG
        sta kind
        sta kind+1
        sta kind+2
        lda #S_PICK
        jsr Go
        jsr Cloth
; falls through
; Chosen: the bag `set`: its number, its colours and its page.
Chosen  ldx set
        txa
        clc
        adc #F_NUMBER
        ldy #8
        jsr Fine
        jsr Glow
        txa                     ; PG_ELDER is 0
        jmp Say

Glow    ldx set                 ; stone, wood or bone
        lda ColLo,x
        sta glow
        lda ColHi,x
        sta glow+1
        rts
ColLo   .byte <Colour0, <Colour1, <Colour2
ColHi   .byte >Colour0, >Colour1, >Colour2

Go      sta state               ; begin state A
        lda #0
        sta clock
        sta tap
        rts

; Cloth: draw what `kind` says. Cloth2: and again with the bag leaning, in the other bank.
        SUBROUTINE
Cloth   lda #0
        beq .c
Cloth2  lda #1
.c      sta twice
        lda #0
        sta pose
Draw    ldx #RAM_A              ; the bank not shown
        cpx front
        bne .to
        ldx #RAM_B
.to     stx back
        lda #ROWS
        sta rowsto
        rts

; Fine: picture A on the stone in place X, Y rows a frame.
Fine    sta finer
        stx goes
        sty speed
        lda #0
        sta fineat
        rts

; Say: page A. A line's colour changes when the line does, in HalfLine.
        SUBROUTINE
Say     sta page
        lda #10
        sta halves
        rts

; ---------------------------------------------------------------- the frame
        SUBROUTINE
GaWork  cmp #0
        bne .under
        ldx spot                ; before the picture: the sprites to their places
        lda SpotX,x
        pha
        ldx #0
        jsr PosObject
        pla
        clc
        adc #16
        ldx #1
        jsr PosObject
        sta WSYNC
        sta HMOVE
        jsr Return              ; the HM registers are left alone for 24 cycles
        jsr Return
        sta HMCLR
        jmp Units
.under  inc clock               ; after it: the thinking
        bne .go
        dec clock               ; it stops at 255
.go     jsr Stir
        jsr Sound
        lda btnNew              ; a press waits here until something looks
        and #$80
        ora tap
        sta tap
        lda btnNew
        lsr
        bcs .title              ; RESET: the title
        lsr
        bcc .play
        jsr ToPick              ; SELECT: which bag?
        jmp Units
.title  lda #ROOM_MENU
        sta nextroom
        rts
.play   lda state               ; before the first stone, two minutes of nothing are the title again
        cmp #S_SHAKE
        bcs .here
        lda joyNew
        ora btnNew
        ora drawn
        bne .here
        lda frame
        and #$3F
        bne .stay
        inc idle
        lda idle
        cmp #ALONE
        bcs .title
        bcc .stay               ; always
.here   lda #0
        sta idle
.stay   jsr Play
; falls through
; Units: pieces of drawing, while there is time for one.
Units   lda rowsto
        beq .fine
        TIME_LEFT ROW_TICKS
        bcc .out
        jsr ClothRow
        jmp Units
.fine   lda fineat
        cmp #24
        bcs .half
        lda speed
        sta plane
.f      TIME_LEFT FINE_TICKS
        bcc .out
        jsr FineRow
        lda fineat
        cmp #24
        bcs .half
        dec plane
        bne .f
        rts
.half   lda halves
        beq .out
        TIME_LEFT HALF_TICKS
        bcc .out
        jsr HalfLine
        jmp Units
.out    rts
SpotX   .byte 12, 64, 116

        SUBROUTINE
Play    ldx state
        lda PlayHi,x
        pha
        lda PlayLo,x
        pha
        rts
PlayLo  .byte <(Pick-1), <(Bag-1), <(Shake-1), <(Stone-1), <(Cut-1), <(Read-1), <(All-1), <(End-1)
PlayHi  .byte >(Pick-1), >(Bag-1), >(Shake-1), >(Stone-1), >(Cut-1), >(Read-1), >(All-1), >(End-1)

; Fresh: carry set if fire was pressed since the last time anybody asked.
Fresh   asl tap                 ; and that leaves it 0
        rts

        SUBROUTINE
Pick    lda rowsto              ; the bags are not there yet
        ora twice
        bne .r
        jsr Fresh
        bcs ToBag
        lda joyNew
        asl
        bcs .right
        bpl .r
        dec set                 ; left
        bpl .set
        lda #2
        sta set
        bne .set                ; always
.right  inc set
        lda set
        cmp #3
        bne .set
        lda #0
        sta set
.set    lda #6
        ldx #12
        ldy #14
        jsr Noise
        jmp Chosen
.r      rts

; ToBag: the bag in the next place, after the stones already out of it.
ToBag   ldx #2
.k      lda #K_CUT
        cpx drawn
        bcc .k2
        lda #K_BAG
        cpx drawn
        beq .k2
        lda #K_NONE
.k2     sta kind,x
        dex
        bpl .k
        lda drawn
        sta at
        lda #S_BAG
        jsr Go
        jsr Cloth2
        lda #24                 ; no fine rune
        sta fineat
        lda drawn
        clc
        adc #PG_BAG0
        jmp Say

        SUBROUTINE
Bag     lda rowsto              ; it is not on both banks yet
        ora twice
        bne .r
        jsr Fresh
        bcc .r
        lda #PG_SHAKE
        jsr Say
        lda #S_SHAKE
        jmp Go
.r      rts

; Shake: the two banks in turn, with a rattle, until fire is let go. Then one stone.
        SUBROUTINE
Shake   lda clock
        and #3
        bne .same
        lda front
        eor #RAM_A^RAM_B
        sta front
        lda rnd+1               ; stones knocking: each knock its own height
        and #7
        clc
        adc #3
        tay
        lda rnd+2
        and #3
        clc
        adc #5
        ldx #8
        jsr Noise
.same   bit btn
        bmi .r
        lda clock
        cmp #LEAST
        bcc .r
        lda rnd                 ; five bits: a number that is no stone, or one already out, is thrown back
        and #$1F
        ldx set
        cmp Count,x
        bcs .r
        adc First,x             ; carry is clear
        ldx drawn
        beq .new
.old    cmp stone-1,x
        beq .r
        dex
        bne .old
.new    ldx drawn
        sta stone,x
        tay
        lda FormOf,y
        sta form,x
        lda #K_BLANK
        sta kind,x
        lda #S_STONE
        jsr Go
        jsr Cloth
        lda #PG_BLANK
        jsr Say
        lda #12                 ; it lands
        ldx #6
        ldy #22
        jmp Noise
.r      rts

; Stone: when the blank stone is on show, begin its rune. Cut: a row a frame, with a tap at every other one.
        SUBROUTINE
Stone   lda rowsto
        bne .r
        ldx at
        lda form,x
        ldy #1
        jsr Fine
        lda #S_CUT
        jmp Go
Cut     lda fineat
        cmp #24
        bcs .done
        and #1
        bne .r
        lda #4
        ldx #8
        ldy #2
        jmp Noise
.done   inc drawn
        lda #8
        ldx #4
        ldy #14
        jsr Noise
; falls through
; Reading: the words of the stone `at`.
Reading lda #S_READ
        jsr Go
        lda at
        clc
        adc #PG_READ0
        ldx drawn
        cpx #3
        bne .page
        ldx at                  ; all three are out: the stick goes between them
        cpx #2
        beq .page
        adc #PG_AGAIN0-PG_READ0 ; carry is clear: X is under 2
.page   jmp Say
.r      rts

        SUBROUTINE
Read    jsr Fresh
        lda drawn
        bcs .on
        cmp #3
        bne .r
        lda joyNew
        asl
        bcs .right
        bpl .r
        dec at                  ; left
        bpl ToRead
        bmi ToAll               ; always
.right  inc at
        lda at
        cmp #3
        bne ToRead
        beq ToAll               ; always
.on     cmp #3
        beq ToAll
        jmp ToBag
.r      rts

; ToRead: back to the stone `at`. ToAll: all three on the cloth.
ToRead  jsr Turn
        jsr AllCut
        ldx at
        lda #K_BLANK
        sta kind,x
        jsr Cloth
        ldx at
        lda form,x
        ldy #6
        jsr Fine
        jmp Reading
ToAll   jsr Turn
        jsr AllCut
        jsr Cloth
        lda #24
        sta fineat
        lda #S_ALL
        jsr Go
        lda #PG_ALL
        jmp Say
AllCut  lda #K_CUT
        sta kind
        sta kind+1
        sta kind+2
        rts
Turn    lda #6
        ldx #12
        ldy #14
        jmp Noise

        SUBROUTINE
All     jsr Fresh
        bcs ToEnd
        ldx #0
        lda joyNew
        bmi .to                 ; right: the first
        asl
        bpl .r
        ldx #2                  ; left: the last
.to     stx at
        jmp ToRead
.r      rts

; ToEnd: what next? `at` is the choice.
ToEnd   lda #S_END
        jsr Go
        sta at                  ; Go leaves 0
EndSay  lda at
        clc
        adc #PG_END0
        jmp Say

        SUBROUTINE
End     jsr Fresh
        bcs .do
        ldx at
        lda joyNew
        asl
        bcs .right
        bpl .r
        dex                     ; left
        bpl .put
        ldx #2
        bne .put                ; always
.right  inx
        cpx #3
        bne .put
        ldx #0
.put    stx at
        jsr Turn
        jmp EndSay
.do     ldx at
        beq .phone
        dex
        beq .again
        jmp ToPick
.again  stx at                  ; from the first stone
        jmp ToRead
.phone  lda #ROOM_QR
        sta nextroom
.r      rts

; ---------------------------------------------------------------- the units of drawing
; ClothRow: the next row of the cloth, from the top, to the bank not shown.
        SUBROUTINE
ClothRow
        ldx #6
        lda #0
.none   sta line6,x
        dex
        bpl .none
        ldx #2
.place  stx slot
        lda kind,x
        beq .next
        cmp #K_CUT
        bne .plain
        lda #ROWS-RUNE_AT       ; is the rune in this row?
        sec
        sbc rowsto
        bcc .stone
        cmp #RUNE_ROWS
        bcs .stone
        tay
        lda form,x              ; block 3 times form and slot, of 42 in a slice
        asl
        adc form,x
        adc slot
        ldx #SL_CARVE
        jsr Block48
        lda #RUNE_ROWS
        bne .planes             ; always
.plain  cmp #K_BAG
        bne .stone
        lda pose                ; the bag, or the bag leaning
        asl
        adc pose
        adc #3
        bne .block              ; always
.stone  lda #0
.block  clc
        adc slot
        tax
        lda BlockLo,x
        sta sptr
        lda BlockHi,x
        sta sptr+1
        lda #SL_PIC
        sta dslice
        lda #ROWS
        sec
        sbc rowsto
        tay
        lda #ROWS
.planes sta bi                  ; from one plane to the next
        lda slot
        asl
        sta dest
        lda #3
        sta plane
.p      jsr Peek
        ldx dest
        ora line6,x
        sta line6,x
        inc dest
        tya
        clc
        adc bi
        tay
        dec plane
        bne .p
.next   ldx slot
        dex
        bpl .place
        dec rowsto
        lda rowsto              ; its lowest line is four times this
        asl
        asl
        tay
        jsr RowOut
        lda rowsto
        bne .r
        lda pose                ; it is done. Show it, unless it is the bag leaning
        bne .r
        lda back
        sta front
        lda twice
        beq .r
        dec twice
        inc pose
        jmp Draw
.r      rts

; Block48: where block A of 48 bytes is, 42 to a slice from slice X on, to sptr and dslice. Keeps Y.
Block48
.s      cmp #IN_SLICE
        bcc .here
        sbc #IN_SLICE
        inx
        bne .s                  ; always
.here   stx dslice
        tax
        lda By48Lo,x
        sta sptr
        lda By48Hi,x
        sta sptr+1
        rts

; FineRow: the next row of the fine rune, three lines of the bank on show.
        SUBROUTINE
FineRow lda fineat
        bne .on
        lda goes
        sta spot
.on     lda finer
        ldx #SL_FINE
        jsr Block48
        lda fineat
        clc
        adc #24
        tay
        jsr Peek
        sta bi
        ldy fineat
        jsr Peek
        pha
        lda fineat
        asl
        adc fineat
        eor #$FF                ; its lowest line
        sec
        adc #LINES-FINE_TOP-3
        tay
        inc fineat
        pla
        jmp FineOut

; HalfLine: the next half of a line of words.
        SUBROUTINE
HalfLine
        lda #10
        sec
        sbc halves
        dec halves
        pha
        lsr                     ; the line, and carry: its right half
        sta slot
        bcs .right
        lda page                ; its left half: the line's colour too
        asl
        asl
        adc page                ; carry is clear
        adc slot
        tax
        lda PageInks,x
        ldx slot
        sta zc,x
        lda #0
        beq .col                ; always
.right  lda #12
.col    sta tcol
        lda slot
        asl
        adc slot
        asl
        adc #50
        sta trow
        lda page                ; ten to a page
        asl
        asl
        adc page
        asl
        sta slot
        pla
        clc
        adc slot
        tax
        lda PageCodes,x
        cmp #$F0
        bcs .three
        cmp #$E0
        bcs .stone
        ldx #0                  ; plain words
        beq .name               ; always
.three  and #$0F                ; the names and meanings of all three
        lsr
        tay
        lda #0
        adc #1                  ; 1 the name, 2 the meaning
        tax
        lda stone,y
        jmp .name
.stone  sbc #$E0                ; something of the stone at `at`
        ldy at
        cmp #3
        bcs .reading
        tax                     ; the name, the meaning, or its letter
        inx
        lda stone,y
.name   sta tptr                ; 12 times A, from the start of list X
        ldy #0
        sty tptr+1
        asl
        rol tptr+1
        adc tptr                ; carry is clear while A is under 128
        bcc .n
        inc tptr+1
.n      asl
        rol tptr+1
        asl
        rol tptr+1
        clc
        adc ListLo,x
        sta tptr
        lda tptr+1
        adc ListHi,x
        sta tptr+1
        lda ListIn,x
        sta dslice
        jmp FarStr
.reading
        sbc #3                  ; which quarter of its words
        pha
        lda stone,y
        asl
        adc stone,y
        adc at
        ldx #SL_WORDS
        jsr Block48
        pla
        asl                     ; 12 times
        asl
        sta bi
        asl
        adc bi
        adc sptr
        sta tptr
        lda sptr+1
        adc #0
        sta tptr+1
        jmp FarStr
ListLo  .byte <Halves, <Names, <Means, <Where
ListHi  .byte >Halves, >Names, >Means, >Where
ListIn  .byte SL_SAY, SL_NAMES, SL_NAMES, SL_PIC

        SUBROUTINE
Stir    ldy #11                 ; eleven steps of a 32-bit shift register, ARCANON's
.step   lsr rnd+3
        ror rnd+2
        ror rnd+1
        ror rnd
        bcc .no
        lda rnd+3
        eor #$80
        sta rnd+3
        lda rnd+2
        eor #$20
        sta rnd+2
        lda rnd
        eor #$03
        sta rnd
.no     dey
        bne .step
        rts
