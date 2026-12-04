; Enhanced shiny generation (Phase 1.8, see docs/SHINY_SYSTEM.md)
;
; Shininess is still only a property of the DVs (engine/gfx/color.asm,
; CheckShininess): Defense, Speed and Special 10, Attack 2, 3, 6, 7, 10, 11,
; 14 or 15. These routines only choose DVs. Each one makes a single shiny
; decision, then draws DVs from the shiny or the non-shiny set, so the final
; chance is the configured one and not an extra bonus on top of 1/8192.

GenerateDVsWithShinyRate::
; Input: b = shiny chance out of SHINY_RATE_RANGE (a SHINY_RATE_* constant).
; Output: b = Attack/Defense DVs, c = Speed/Special DVs.
; Preserves de and hl.
	call RollShinyChance
	jr c, GenerateShinyDVs
	; fallthrough

GenerateNonShinyDVs::
; Output: bc = uniformly random DVs that are not shiny. Preserves de and hl.
.loop
	call Random
	ld b, a
	call Random
	ld c, a
	call CheckShinyDVsBC
	jr c, .loop
	ret

GenerateShinyDVs::
; Output: bc = random shiny DVs. The Attack DV is one of the 8 shiny values,
; each equally likely; Defense, Speed and Special are 10.
; Preserves de and hl.
	call Random
	or %0010 << 4 ; Attack 0-15 -> 2, 3, 6, 7, 10, 11, 14, 15 (two values each)
	and $f0
	or 10 ; Defense
	ld b, a
	ld c, SPDSPCDV_SHINY
	ret

RegenerateDVsKeepShininess::
; Input: bc = DVs that must be replaced (Unown letter or Magikarp length
; filters). Output: new bc with the same shininess. Preserves de and hl.
	call CheckShinyDVsBC
	jr c, GenerateShinyDVs
	jr GenerateNonShinyDVs

RollShinyChance::
; Input: b = chance out of SHINY_RATE_RANGE.
; Returns carry with probability b / SHINY_RATE_RANGE.
; Preserves bc, de and hl.
; Random returns hRandomSub, which the caller's earlier checks often
; constrain (for example "Random >= 150" for the Day-Care step counter), and
; the next value depends on it. hRandomAdd, updated by the same call, is not
; constrained by those checks, so the roll uses it.
.loop
	call Random
	ldh a, [hRandomAdd]
	cp SHINY_RATE_RANGE
	jr nc, .loop
	cp b
	ret

CheckShinyDVsBC::
; Returns carry if bc are shiny DVs, as CheckShininess decides.
; Preserves bc, de and hl.
	ld a, c
	cp SPDSPCDV_SHINY
	jr nz, .not_shiny
	ld a, b
	and $f
	cp 10
	jr nz, .not_shiny
	bit 1 + 4, b
	jr z, .not_shiny
	scf
	ret
.not_shiny
	and a
	ret

GenerateWildDVs::
; Wild battles (wBattleMode = WILD_BATTLE), species in wTempEnemyMonSpecies.
; Output: bc = DVs. Preserves de and hl.
	ld a, [wTempEnemyMonSpecies]
	call GetWildShinyRate
	jr GenerateDVsWithShinyRate

GenerateRoamingDVs::
; First encounter with a roaming legendary. Output: bc = DVs.
	ld b, SHINY_RATE_LEGENDARY
	jr GenerateDVsWithShinyRate

GenerateGiftDVs::
; Pokemon and Eggs given by NPCs, species in wCurPartySpecies.
; Output: bc = DVs. Preserves de and hl.
	ld a, [wCurPartySpecies]
	call GetGiftShinyRate
	jr GenerateDVsWithShinyRate

GetGiftShinyRate::
; Input: a = species of a Pokemon given by an NPC.
; Output: b = SHINY_RATE_STARTER for the Johto starters, else SHINY_RATE_GIFT.
; Preserves de and hl.
	ld b, SHINY_RATE_STARTER
	cp CHIKORITA
	ret z
	cp CYNDAQUIL
	ret z
	cp TOTODILE
	ret z
	ld b, SHINY_RATE_GIFT
	ret

GetWildShinyRate::
; Input: a = species of a wild Pokemon.
; Output: b = SHINY_RATE_LEGENDARY for the species in LegendaryShinySpecies,
; else SHINY_RATE_WILD. Preserves de and hl.
	push hl
	push de
	ld hl, LegendaryShinySpecies
	ld de, 1
	call IsInArray
	pop de
	pop hl
	ld b, SHINY_RATE_LEGENDARY
	ret c
	ld b, SHINY_RATE_WILD
	ret

INCLUDE "data/pokemon/legendary_shiny_species.asm"
