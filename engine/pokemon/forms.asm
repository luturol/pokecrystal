; Other forms of a species (ROM 2.0, Phase 2.11). They are not species:
; - Armored Mewtwo, 150-B of New Island, is the MEWTWO of a BATTLETYPE_ARMORED battle. It
;   has its own picture, colors, base stats and moves, and no ball can catch it.
; - The copies have the pictures of the species with marks on them (see artwork/clones),
;   and nothing else is different. An enemy is a copy in the battle against MEWTWO_COPIES
;   and in a BATTLETYPE_COPY battle, in the wild. One that belongs to the player has
;   LANDMARK_COPY as the place where it was caught.
; The battle type is cleared when the battle ends.

GetEnemyForm::
; Write the form of the enemy, an index of FormPics, or 0, to wMonFormPic.
	call IsArmoredMewtwo
	ld a, 1
	jr z, WriteForm
	ld a, [wBattleType]
	cp BATTLETYPE_COPY
	jr z, .copy
	ld a, [wOtherTrainerClass]
	cp MEWTWO_COPIES
	ld a, 0
	jr nz, WriteForm
.copy
	ld a, [wTempEnemyMonSpecies]
WriteCopyForm:
; the form of the copy of species a, or 0 if there is none
	ld c, a
	ld b, 2
	ld hl, .Copies
.loop
	ld a, [hli]
	and a
	jr z, WriteForm
	cp c
	ld a, b
	jr z, WriteForm
	inc b
	jr .loop

.Copies:
; in the order of FormPics, from 2
	db CHARIZARD
	db BLASTOISE
	db VENUSAUR
	db PIKACHU
	db WIGGLYTUFF
	db NINETALES
	db 0 ; end

WriteForm:
	ld [wMonFormPic], a
	ret

GetBattleMonForm::
; Write the form of the player's Pokémon in battle. One that used Transform is not a copy.
	ld a, [wCurBattleMon]
	ld hl, wPartyMon1Species
	call GetPartyLocation
	ld a, [wBattleMonSpecies]
	cp [hl]
	ld a, 0
	jr nz, WriteForm
	ld de, MON_CAUGHTLOCATION
	add hl, de
	ld a, [hl]
	and CAUGHT_LOCATION_MASK
	cp LANDMARK_COPY
	ld a, 0
	jr nz, WriteForm
	ld a, [wBattleMonSpecies]
	jr WriteCopyForm

GetTempMonForm::
; Write the form of the Pokémon in wTempMon, of species wCurPartySpecies.
	ld a, [wTempMonCaughtLocation]
	and CAUGHT_LOCATION_MASK
	cp LANDMARK_COPY
	ld a, 0
	jr nz, WriteForm
	ld a, [wCurPartySpecies]
	jr WriteCopyForm

GetFormBackpic::
; Return the bank and address of the picture of the form, seen from behind, in b and hl.
	ld hl, FormBackpics - 2 * 3 ; the armor has none
	ld a, [wMonFormPic]
	jr GetFormPic.got_table

GetFormPic::
; Return the bank and address of the picture of the form in b and hl.
	ld hl, FormPics - 3
	ld a, [wMonFormPic]
.got_table
	ld bc, 3
	call AddNTimes
	ld a, [hli]
	ld b, a
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ret

FormPics:
	dba ArmoredMewtwoPic ; 1
	dba CopyCharizardPic
	dba CopyBlastoisePic
	dba CopyVenusaurPic
	dba CopyPikachuPic
	dba CopyWigglytuffPic
	dba CopyNinetalesPic

FormBackpics:
; from 2
	dba CopyCharizardBackpic
	dba CopyBlastoiseBackpic
	dba CopyVenusaurBackpic
	dba CopyPikachuBackpic
	dba CopyWigglytuffBackpic
	dba CopyNinetalesBackpic

TryCopyEncounter::
; Once the copies are free, a wild Pokémon may be one of them, in some places. Called with
; the wild Pokémon already chosen.
	ld de, EVENT_FREED_THE_COPIES
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	ret z
	call Random
	cp 8 percent
	ret nc
	ld a, [wPlayerTileCollision]
	call GetTilePermission
	ld b, a
	ld hl, CopyHabitats
.loop
	ld a, [hli]
	cp -1
	ret z
	ld c, a
	ld a, [wMapGroup]
	cp c
	jr nz, .skip4
	ld a, [wMapNumber]
	cp [hl]
	jr nz, .skip4
	inc hl
	ld a, [hli]
	cp b
	jr nz, .skip2
	ld a, [hli]
	ld [wTempWildMonSpecies], a
	call Random
	and %11
	add [hl]
	ld [wCurPartyLevel], a
	ld a, BATTLETYPE_COPY
	ld [wBattleType], a
	ret

.skip4
	inc hl
	inc hl
.skip2
	inc hl
	inc hl
	jr .loop

MACRO copy_habitat
; map, LAND_TILE or WATER_TILE, species, lowest level (up to three more)
	map_id \1
	db \2, \3, \4
ENDM

CopyHabitats:
	copy_habitat ROUTE_45,           LAND_TILE,  CHARIZARD,  60
	copy_habitat VICTORY_ROAD,       LAND_TILE,  CHARIZARD,  60
	copy_habitat ROUTE_20,           WATER_TILE, BLASTOISE,  60
	copy_habitat LAKE_OF_RAGE,       WATER_TILE, BLASTOISE,  60
	copy_habitat ILEX_FOREST,        LAND_TILE,  VENUSAUR,   60
	copy_habitat ROUTE_14,           LAND_TILE,  VENUSAUR,   60
	copy_habitat ROUTE_2,            LAND_TILE,  PIKACHU,    55
	copy_habitat ROUTE_38,           LAND_TILE,  PIKACHU,    55
	copy_habitat ROUTE_3,            LAND_TILE,  WIGGLYTUFF, 55
	copy_habitat NATIONAL_PARK,      LAND_TILE,  WIGGLYTUFF, 55
	copy_habitat ROUTE_7,            LAND_TILE,  NINETALES,  58
	copy_habitat ROUTE_37,           LAND_TILE,  NINETALES,  58
	db -1 ; end

IsArmoredMewtwo::
; Return z if the enemy is Armored Mewtwo.
	ld a, [wBattleType]
	cp BATTLETYPE_ARMORED
	ret nz
	ld a, [wTempEnemyMonSpecies]
	cp MEWTWO
	ret

LoadArmoredBaseStats::
; Called by LoadEnemyMon between GetBaseData and CalcMonStats. The enemy's stats and
; wEnemyMonBaseStats both come from wBaseStats.
	call IsArmoredMewtwo
	ret nz
	ld hl, .BaseStats
	ld de, wBaseStats
	ld bc, NUM_STATS
	jp CopyBytes

.BaseStats:
	table_width 1
	db 106,  75, 150,  99, 100, 150
	;   hp  atk  def  spd  sat  sdf
	assert_table_length NUM_STATS

LoadArmoredMoves::
; Called after LoadEnemyMon, before the wild Pokémon's moves are saved.
	call IsArmoredMewtwo
	ret nz
	ld hl, .Moves
	ld de, wEnemyMonMoves
	ld bc, NUM_MOVES
	call CopyBytes
	ld de, wEnemyMonPP
	ld bc, NUM_MOVES
	jp CopyBytes

.Moves:
	db PSYCHIC_M, THUNDERBOLT, ICE_BEAM, RECOVER
	db 10, 15, 10, 20 ; PP

CheckArmoredPicForAnim::
; Return carry if the enemy's picture is the armored one: the entrance animation of the
; species does not fit it.
	call IsArmoredMewtwo
	scf
	ret z
	and a
	ret
