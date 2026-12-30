; The kit's table of rooms: there is one.
RoomSlice  .byte SL_GAME
RoomInitLo .byte <(GaInit-1)
RoomInitHi .byte >(GaInit-1)
RoomWorkLo .byte <(GaWork-1)
RoomWorkHi .byte >(GaWork-1)
RoomKernLo .byte <(ClKernel-1)
RoomKernHi .byte >(ClKernel-1)
