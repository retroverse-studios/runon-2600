; The program's variables, from the kit's ROOMZP. Eight more sit in the kit's
; multiply pointers, which nothing uses in a cartridge with KIT_NO_MULTIPLY.
sptr    = pSL                   ; two bytes: what Peek reads
dslice  = pSH                   ; and the slice it reads it from
slot    = pSH+1                 ; scratch, for drawing
plane   = pDL
dest    = pDL+1
bi      = pDH
bj      = pDH+1

rnd     ds 4                    ; 32 bits, never 0
state   ds 1
clock   ds 1                    ; frames since the state began, up to 255
tap     ds 1                    ; bit 7: fire has been pressed, and nothing has answered it yet
loud    ds 1                    ; the sound, dying away

set     ds 1                    ; which bag: 0 Elder, 1 Younger, 2 Anglo-Saxon
drawn   ds 1                    ; how many stones are out of it, 0 to 3
at      ds 1                    ; the stone being drawn, or read
stone   ds 3                    ; which runes they are, 0 to 68
form    ds 3                    ; and their shapes

; The cloth. Two banks of RAM hold it, and the one not shown is drawn a row at a time.
front   ds 1                    ; the bank on show: 0 for none yet
back    ds 1                    ; and the one being drawn
kind    ds 3                    ; what is in each place:
K_NONE  = 0
K_BAG   = 1
K_CUT   = 2                     ; a stone, with its rune cut in it
K_BLANK = 3                     ; a stone whose rune is the fine one
rowsto  ds 1                    ; rows still to draw
pose    ds 1                    ; how the bag stands: 0, or 1 leaning
twice   ds 1                    ; 1: when this bank is done, draw the other with the bag leaning
line6   ds 7                    ; a row of the playfield, being put together

; The fine rune, 16 dots by 24, is the two sprites. Its rows come from the top.
finer   ds 1                    ; which picture
fineat  ds 1                    ; the next of its rows, 24 when all are there
speed   ds 1                    ; rows a frame
spot    ds 1                    ; which place it is in,
goes    ds 1                    ; and is going to
glow    ds 2                    ; the colour of each line of the cloth

; The words: five lines, drawn half a line at a time.
page    ds 1
halves  ds 1                    ; halves still to draw
zc      ds 5                    ; the colour of each line
