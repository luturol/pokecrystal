; Phases 1.9.1-1.9.2: party-wide experience (see docs/PARTY_EXP_SHARE.md).
; Called with farcall, so results are returned in b (farcall does not keep a).

GetPartyExpSharePercent:
; Output: b (and a) = the share set in the Party EXP option, in percent.
	ld a, [wPartyExpShareOption]
	and PARTY_EXP_OPTION_MASK
	ld hl, PartyExpSharePercents
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	ld b, a
	ret

PartyExpSharePercents:
; indexed by the PARTY_EXP_* value of the option; unused values give the
; default, 50%
	db 50, 0, 25, 50, 100, 60, 50, 50

GetPartyShareRateForCurMon:
; Output: b = EXP_SHARE_HOLDER_PERCENT if party Pokemon wCurPartyMon holds an
; Exp. Share, else the option's share.
	ld a, [wCurPartyMon]
	ld hl, wPartyMon1Item
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld a, [hl]
	cp EXP_SHARE
	jr nz, GetPartyExpSharePercent
	ld b, EXP_SHARE_HOLDER_PERCENT
	ret

GetPartyShareRecipients:
; Input: c = the participants (bit n = party slot n).
; Output: b (and a) = party Pokemon that get a share: not participants, not
; Eggs, not fainted, below MAX_LEVEL, and either holding an Exp. Share or
; with the option above 0%.
	push bc
	call GetPartyExpSharePercent
	pop bc
	ld b, 0 ; current slot
	ld d, 0 ; recipients
	ld e, 1 ; bit of the current slot
	push af ; option share
.loop
	ld a, [wPartyCount]
	cp b
	jr z, .done
	ld a, c
	and e
	jr nz, .next
	ld hl, wPartySpecies
	ld a, b
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	cp EGG
	jr z, .next
	ld a, b
	ld hl, wPartyMon1
	push bc
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	pop bc
	push hl
	ld a, MON_HP
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hli]
	or [hl]
	pop hl
	jr z, .next ; fainted
	push hl
	ld a, MON_LEVEL
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	pop hl
	cp MAX_LEVEL
	jr nc, .next
	inc hl ; MON_ITEM
	ld a, [hl]
	cp EXP_SHARE
	jr z, .add
	pop af ; option share
	push af
	and a
	jr z, .next ; OFF
.add
	ld a, d
	or e
	ld d, a
.next
	sla e
	inc b
	jr .loop

.done
	pop af
	ld a, d
	ld b, a
	ret
