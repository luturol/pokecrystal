GetPartyShareRecipients:
; Phase 1.9.1 (see docs/PARTY_EXP_SHARE.md).
; Input: c = party Pokemon that already got experience (bit n = party slot n).
; Output: b (and a) = party Pokemon that get the party-wide share (in b
; because farcall does not return a): not in c, not an
; Egg, not fainted, below MAX_LEVEL. Always 0 if PARTY_EXP_SHARE_PERCENT is 0.
if PARTY_EXP_SHARE_PERCENT == 0
	xor a
	ld b, a
	ret
else
	ld d, 0 ; recipients
	ld e, 1 ; bit of the current slot
	ld b, 0 ; current slot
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
	ld a, MON_LEVEL
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	cp MAX_LEVEL
	jr nc, .next
	ld a, d
	or e
	ld d, a
.next
	sla e
	inc b
	jr .loop

.done
	ld a, d
	ld b, a
	ret
endc
