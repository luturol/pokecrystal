; Enhanced shiny generation (Phase 1.8, see docs/SHINY_SYSTEM.md)

; Shiny chances are counted out of SHINY_RATE_RANGE. RollShinyChance draws a
; random byte and rejects values >= SHINY_RATE_RANGE, so each value 0-249 is
; equally likely and the chance is exactly rate / 250 (25 = 10%, 35 = 14%).
; Changing a rate only needs a new value here, from 0 (never) to 250 (always).
DEF SHINY_RATE_RANGE EQU 250

DEF SHINY_RATE_WILD      EQU 25 ; 10%: grass, caves, water, fishing, trees, rocks, Contest, swarms, other static encounters
DEF SHINY_RATE_STARTER   EQU 35 ; 14%: Chikorita, Cyndaquil and Totodile from Professor Elm
DEF SHINY_RATE_LEGENDARY EQU 35 ; 14%: static legendary encounters and roaming legendaries (first encounter)
DEF SHINY_RATE_GIFT      EQU 35 ; 14%: Pokemon and Eggs given by NPCs (givepoke, giveegg)
DEF SHINY_RATE_BREEDING  EQU 35 ; 14%: Day-Care Eggs
; The Odd Egg keeps its own table of fixed DVs (data/events/odd_eggs.asm),
; whose shiny entries add up to about 14%. No roll is made for it.
; Guaranteed shiny encounters use BATTLETYPE_FORCESHINY and skip every roll.
