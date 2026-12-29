; The Pokémon that the rival abandons and the player can take (ROM 2.0, Phase 2.1).
;
; It is recognized by its trainer ID and by the rival's name as its trainer, which
; every copy of it keeps in the party, the PC and the Day-Care, evolved or not.
; No gift or trade of the game uses this ID.
DEF RIVALS_MON_OT_ID EQU 02002

GiveRivalsMon:
; Give the player the rival's Pokémon, of the species in wScriptVar and at the
; level in wCurPartyLevel.
; Return TRUE in wScriptVar, or FALSE if the party is full (nothing changes then).
	xor a ; PARTYMON
	ld [wMonType], a
	ld a, [wScriptVar]
	ld [wCurPartySpecies], a
	predef TryAddMonToParty
	ld a, FALSE
	jr nc, .done

	ld b, CAUGHT_BY_UNKNOWN
	farcall SetGiftPartyMonCaughtData

	ld a, [wPartyCount]
	dec a
	push af
	ld hl, wPartyMon1ID
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld a, HIGH(RIVALS_MON_OT_ID)
	ld [hli], a
	ld [hl], LOW(RIVALS_MON_OT_ID)
	pop af
	ld hl, wPartyMonOTs
	call SkipNames
	ld de, wRivalName
	call CopyName2
	ld a, TRUE
.done
	ld [wScriptVar], a
	ret

NameRivalsMon:
; Ask for the nickname of the Pokémon that was just given. The Name Rater never
; changes it, since its trainer is not the player.
	ld a, [wPartyCount]
	dec a
	ld [wCurPartyMon], a
	ld a, [wCurPartySpecies]
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld a, [wCurPartyMon]
	ld hl, wPartyMonNicknames
	call SkipNames
	ld d, h
	ld e, l
	farcall InitNickname
	ret

FindRivalsMon:
; Return where the rival's Pokémon is, a RIVALS_MON_* constant, in wScriptVar.
; If found, its present species is in wCurPartySpecies and, if it is in the
; party, its position in wCurPartyMon.
	ld a, [wPartyCount]
	ld d, a
	ld hl, wPartyMon1
	ld bc, wPartyMonOTs
	ld e, PARTYMON_STRUCT_LENGTH
	call SearchListForRivalsMon
	jr nc, .daycare
	ld a, [wPartyCount]
	sub d
	ld [wCurPartyMon], a
	ld a, RIVALS_MON_IN_PARTY
	jr .done

.daycare
; The data of a Pokémon stays there after it leaves: check that it is still in.
	ld a, [wDayCareMan]
	bit DAYCAREMAN_HAS_MON_F, a
	jr z, .lady
	ld d, 1
	ld hl, wBreedMon1
	ld bc, wBreedMon1OT
	call SearchListForRivalsMon
	ld a, RIVALS_MON_IN_DAYCARE
	jr c, .done
.lady
	ld a, [wDayCareLady]
	bit DAYCARELADY_HAS_MON_F, a
	jr z, .pc
	ld d, 1
	ld hl, wBreedMon2
	ld bc, wBreedMon2OT
	call SearchListForRivalsMon
	ld a, RIVALS_MON_IN_DAYCARE
	jr c, .done

.pc
	ld e, BOXMON_STRUCT_LENGTH
	ld a, BANK(sBox)
	ld hl, sBox
	call .SearchBox
	jr c, .in_pc
	ld c, 0
.box
; The saved copy of the current box may be older than the box itself.
	ld a, [wCurBox]
	and $f
	cp c
	jr z, .next_box
	ld b, 0
	ld hl, .Boxes
	add hl, bc
	add hl, bc
	add hl, bc
	ld a, [hli]
	push af
	ld a, [hli]
	ld h, [hl]
	ld l, a
	pop af
	push bc
	call .SearchBox
	pop bc
	jr c, .in_pc
.next_box
	inc c
	ld a, c
	cp NUM_BOXES
	jr c, .box
	ld a, RIVALS_MON_NOT_FOUND
	jr .done

.in_pc
	ld a, RIVALS_MON_IN_PC
.done
	ld [wScriptVar], a
	ret

.SearchBox:
; Search the box at a:hl. Return carry if found.
	call OpenSRAM
	ld d, [hl]
	ld bc, sBoxMonOTs - sBox
	push hl
	add hl, bc
	ld b, h
	ld c, l
	pop hl
	push de
	ld de, sBoxMons - sBox
	add hl, de
	pop de
	call SearchListForRivalsMon
	push af
	call CloseSRAM
	pop af
	ret

.Boxes:
	table_width 3
for n, 1, NUM_BOXES + 1
	dba sBox{d:n}
endr
	assert_table_length NUM_BOXES

SearchListForRivalsMon:
; Search d Pokémon at hl, e bytes each, with their trainers' names at bc.
; Return carry if found, with its species in wCurPartySpecies. d then counts it
; and those after it.
	ld a, d
	and a
	ret z
.loop
	call IsRivalsMon
	jr c, .found
	push de
	ld d, 0
	add hl, de
	push hl
	ld hl, NAME_LENGTH
	add hl, bc
	ld b, h
	ld c, l
	pop hl
	pop de
	dec d
	jr nz, .loop
	and a
	ret

.found
	ld a, [hl]
	ld [wCurPartySpecies], a
	scf
	ret

IsRivalsMon:
; Return carry if the Pokémon at hl, with its trainer's name at bc, is the one
; that the rival abandoned. Keep all other registers.
	push hl
	push de
	push bc
	ld de, MON_OT_ID
	add hl, de
	ld a, [hli]
	cp HIGH(RIVALS_MON_OT_ID)
	jr nz, .no
	ld a, [hl]
	cp LOW(RIVALS_MON_OT_ID)
	jr nz, .no
	ld hl, wRivalName
	ld d, NAME_LENGTH
.loop
	ld a, [bc]
	cp [hl]
	jr nz, .no
	cp '@'
	jr z, .yes
	inc bc
	inc hl
	dec d
	jr nz, .loop
.yes
	scf
	jr .done
.no
	and a
.done
	pop bc
	pop de
	pop hl
	ret

RecordRivalsMonKnockout:
; Called when an enemy faints. If the rival's own abandoned Pokémon was fighting
; one of his, remember it, and whether that was his last Pokémon in the list: his
; ace. Poison, recoil, Perish Song and Destiny Bond count for who is fighting.
	ld a, [wBattleMode]
	cp TRAINER_BATTLE
	ret nz
	ld a, [wOtherTrainerClass]
	cp RIVAL1
	jr z, .rival
	cp RIVAL2
	ret nz
.rival
	ld a, [wCurBattleMon]
	ld hl, wPartyMonOTs
	call SkipNames
	push hl
	ld a, [wCurBattleMon]
	ld hl, wPartyMon1
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	pop bc
	call IsRivalsMon
	ret nc
	ld de, EVENT_RIVALS_MON_KNOCKED_ONE_OUT
	ld b, SET_FLAG
	call EventFlagAction
	ld a, [wOTPartyCount]
	dec a
	ld b, a
	ld a, [wCurOTMon]
	cp b
	ret nz
	ld de, EVENT_RIVALS_MON_BEAT_HIS_ACE
	ld b, SET_FLAG
	jp EventFlagAction

RivalWonBattle:
; Called when the player loses a trainer battle. Return carry if the winner has
; something to say: the rival, which is remembered, Green, Giovanni or 150-B.
	ld a, [wOtherTrainerClass]
	cp RIVAL1
	jr z, .rival
	cp RIVAL2
	jr z, .rival
	cp GREEN
	jr z, .words
	cp GIOVANNI
	jr z, .words
	cp MEWTWO_COPIES
	jr z, .words
	and a
	ret

.rival
	ld de, EVENT_LOST_TO_RIVAL
	ld b, SET_FLAG
	call EventFlagAction
.words
; without words for this battle, there is nothing to show
	ld hl, wLossTextPointer
	ld a, [hli]
	or [hl]
	ret z
	scf
	ret
