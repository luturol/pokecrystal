; Type tags: the current types of each battler, shown left of its level.
;
; A tag is 3 tiles wide for one type and 4 for two. Its tiles are composed in
; VRAM bank 1, so its cells in the attribute map must have the bank bit. Tag
; tile IDs are used for nothing else in battle, and they are blank in bank 0:
; every routine here finds out whether a tag is on screen by looking for them
; in wTilemap. Tile and attribute of a cell are written to VRAM in the same
; HBlank, so a tag never shows the wrong tiles.
;
; Anything that draws over a tag must call one of the Hide routines first, and
; RefreshTypeTags after restoring the tilemap.

DEF TYPE_TAG_WIDTH EQU 4 ; tiles

DEF ENEMY_TYPE_TAG_TILE  EQU $c6
DEF PLAYER_TYPE_TAG_TILE EQU ENEMY_TYPE_TAG_TILE + TYPE_TAG_WIDTH

; offsets in EnemyTypeTag and PlayerTypeTag
rsreset
DEF TYPETAG_COORD       RW ; in wTilemap
DEF TYPETAG_BGMAP       RW ; offset from hBGMapAddress
DEF TYPETAG_TILE        RB ; first tile ID
DEF TYPETAG_ATTR        RB ; attribute of the tag
DEF TYPETAG_HUD_ATTR    RB ; attribute of the HUD around it
DEF TYPETAG_TYPES       RW ; address of the two types
DEF TYPETAG_TYPES_BANK  RB
DEF TYPETAG_VRAM        RW ; address of the first tile
DEF TYPETAG_PALETTE     RW ; address in wBGPals1

MACRO type_tag
; x, y, first tile, palette, HUD palette, types
	dwcoord \1, \2
	dw (\2) * TILEMAP_WIDTH + (\1)
	db \3
	db (\4) | BG_BANK1
	db \5
	dw \6
	db BANK(\6)
	dw vTiles4 tile ((\3) - $80)
	dw wBGPals1 palette (\4)
ENDM

EnemyTypeTag:
	type_tag 2, 1, ENEMY_TYPE_TAG_TILE, PAL_BATTLE_BG_ENEMY_TYPE, PAL_BATTLE_BG_ENEMY_HP, wEnemyMonType
PlayerTypeTag:
	type_tag 10, 8, PLAYER_TYPE_TAG_TILE, PAL_BATTLE_BG_PLAYER_TYPE, PAL_BATTLE_BG_PLAYER_HP, wBattleMonType

DrawEnemyTypeTag::
	push bc
	ld bc, EnemyTypeTag
	jr DrawTypeTag

DrawPlayerTypeTag::
	push bc
	ld bc, PlayerTypeTag
DrawTypeTag:
; Put the tag at bc in the HUD. Preserves de.
	push de
	call GetTypeTagTypes
	call GetTypeTagCoordAndTile
rept TYPE_TAG_WIDTH - 1
	ld [hli], a
	inc a
endr
	ld [hl], a
	ld a, d
	cp e
	jr nz, .got_width
	ld [hl], ' '
.got_width
	call LoadTypeTagPalette
	call LoadTypeTagGFX
	call ApplyTypeTagCells
	pop de
	pop bc
	ret

HideEnemyTypeTag::
	push bc
	ld bc, EnemyTypeTag
	jr HideTypeTag

HidePlayerTypeTag::
	push bc
	ld bc, PlayerTypeTag
HideTypeTag:
	push de
	call CheckInBattle
	jr z, .done
	call GetTypeTagCoordAndTile
	ld e, a
	ld d, TYPE_TAG_WIDTH
.loop
	ld a, [hl]
	sub e
	cp TYPE_TAG_WIDTH
	jr nc, .next
	ld [hl], ' '
.next
	inc hl
	dec d
	jr nz, .loop
	call ApplyTypeTagCells
.done
	pop de
	pop bc
	ret

RefreshTypeTags::
; Update the tags that are on screen after a type or the tilemap changed.
	push bc
	push de
	call CheckInBattle
	jr z, .done
	ld bc, EnemyTypeTag
	call .refresh
	ld bc, PlayerTypeTag
	call .refresh
.done
	pop de
	pop bc
	ret

.refresh
	call GetTypeTagCoordAndTile
	cp [hl]
	jp nz, ApplyTypeTagCells
	push bc
	jp DrawTypeTag

LoadTypeTagPalettes::
; For the battle color layout.
	ld bc, EnemyTypeTag
	call LoadTypeTagPalette
	ld bc, PlayerTypeTag
	jr LoadTypeTagPalette

RestoreTypeTags::
; For the battle color layout, which rewrites wAttrmap. The grayscale layout
; (lost battles) does not call this, so it hides the tags.
	call CheckInBattle
	ret z
	ld bc, EnemyTypeTag
	call .restore
	ld bc, PlayerTypeTag
.restore
	call GetTypeTagCoordAndTile
	cp [hl]
	call z, LoadTypeTagGFX
	jp ApplyTypeTagCells

CheckInBattle:
; Return z if not in battle.
	ld hl, wBattleMode
	ld a, BANK(wBattleMode)
	call GetFarWRAMByte
	and a
	ret

GetTypeTagByte:
; Return byte l of the tag at bc in a.
	ld h, 0
	add hl, bc
	ld a, [hl]
	ret

GetTypeTagWord:
; Return the word at byte l of the tag at bc in hl.
	ld h, 0
	add hl, bc
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ret

GetTypeTagCoordAndTile:
; Return the wTilemap address of the tag at bc in hl, and its first tile in a.
	ld l, TYPETAG_TILE
	call GetTypeTagByte
	push af
	ld l, TYPETAG_COORD
	call GetTypeTagWord
	pop af
	ret

GetTypeTagTypes:
; Return the types of the tag at bc in d and e, as indexes of the tag data.
	ld l, TYPETAG_TYPES_BANK
	call GetTypeTagByte
	ld d, a
	ld l, TYPETAG_TYPES
	call GetTypeTagWord
	ld a, d
	call GetFarWRAMByte
	call .index
	ld e, a
	inc hl
	ld a, d
	ld d, e
	call GetFarWRAMByte
	call .index
	ld e, a
	ret

.index
	cp UNUSED_TYPES_END
	ret c
	sub UNUSED_TYPES_END - UNUSED_TYPES
	ret

LoadTypeTagPalette:
; Load white, type 1, type 2 and black. If that changes the palette, update the
; palettes on screen too.
	call GetTypeTagTypes
	ld l, TYPETAG_PALETTE
	call GetTypeTagWord
	ldh a, [rWBK]
	push af
	ld a, BANK(wBGPals1)
	ldh [rWBK], a
	push bc
	push hl
	ld b, 0 ; set if a color changes
	ld a, LOW(PALRGB_WHITE)
	call .load
	ld a, HIGH(PALRGB_WHITE)
	call .load
	ld a, d
	call .load_type
	ld a, e
	call .load_type
	xor a
	call .load
	xor a
	call .load
	pop hl
	ld a, b
	and a
	jr z, .done
	ld d, h
	ld e, l
	ld bc, wBGPals2 - wBGPals1
	add hl, bc
	ld c, 1 palettes
.copy
	ld a, [de]
	inc de
	ld [hli], a
	dec c
	jr nz, .copy
	ld a, TRUE
	ldh [hCGBPalUpdate], a
.done
	pop bc
	pop af
	ldh [rWBK], a
	ret

.load_type
	push de
	add a
	add LOW(TypeTagPalettes)
	ld e, a
	adc HIGH(TypeTagPalettes)
	sub e
	ld d, a
	ld a, [de]
	call .load
	inc de
	ld a, [de]
	pop de
.load
	cp [hl]
	jr z, .next
	ld [hl], a
	inc b
.next
	inc hl
	ret

LoadTypeTagGFX:
; Compose the tiles of the tag at bc.
	push bc
	call GetTypeTagTypes
	ld l, TYPETAG_VRAM
	call GetTypeTagWord
	ld a, d
	cp e
	jr nz, .two_types

	push hl
	ld hl, TypeTagGFX
	ld bc, 3 * TILE_1BPP_SIZE
	call AddNTimes
	ld d, h
	ld e, l
	pop hl
	lb bc, %01111111, 0
	call .tile
	lb bc, %11111111, 0
	call .tile
	lb bc, %11111110, 0
	call .tile
	pop bc
	ret

.two_types
	push de
	call .get_small
	lb bc, %01111111, 0
	call .tile
	lb bc, %11111111, 0
	call .tile
	pop de
	ld a, e
	call .get_small
	lb bc, %11111111, 1
	call .tile
	lb bc, %11111110, 1
	call .tile
	pop bc
	ret

.get_small
	push hl
	ld hl, TypeTagSmallGFX
	ld bc, 2 * TILE_1BPP_SIZE
	call AddNTimes
	ld d, h
	ld e, l
	pop hl
	ret

.tile
; Draw the letters at de to the tile at hl, on a background of color 1 (c = 0)
; or color 2 (c = 1). b is the shape of the top and bottom rows of the tag.
; The last row of the tile is left blank.
	push bc
	ld a, l
	and (TILE_HEIGHT - 1) * 2
	jr z, .got_shape
	cp (TILE_HEIGHT - 2) * 2
	jr z, .got_shape
	ld b, %11111111
	jr c, .got_shape
	ld b, 0
.got_shape
	bit 0, c
	ld a, [de]
	inc de
	ld c, a
	jr z, .got_planes
	ld c, b
	ld b, a
.got_planes
	di
.wait
	ldh a, [rSTAT]
	and STAT_BUSY
	jr nz, .wait
	ld a, BANK(vTiles4)
	ldh [rVBK], a
	ld a, b
	ld [hli], a
	ld [hl], c
	xor a ; BANK(vTiles1)
	ldh [rVBK], a
	ei
	inc hl
	pop bc
	ld a, l
	and TILE_SIZE - 1
	jr nz, .tile
	ret

ApplyTypeTagCells:
; Give every cell of the tag at bc the attribute that its tile needs, in
; wAttrmap and on screen.
	ld l, TYPETAG_BGMAP
	call GetTypeTagWord
	ldh a, [hBGMapAddress]
	add l
	ld e, a
	ldh a, [hBGMapAddress + 1]
	adc h
	ld d, a
	ld l, TYPETAG_COORD
	call GetTypeTagWord
	ld a, TYPE_TAG_WIDTH
.loop
	push af
	push de
	ld d, [hl] ; tile
	push hl
	ld l, TYPETAG_TILE
	call GetTypeTagByte
	ld e, a
	ld a, d
	sub e
	cp TYPE_TAG_WIDTH
	assert TYPETAG_ATTR == TYPETAG_TILE + 1
	assert TYPETAG_HUD_ATTR == TYPETAG_ATTR + 1
	inc hl
	ld a, [hli]
	ld e, a ; attribute of the tag
	jr c, .got_attr
	ld a, [hl]
.got_attr
	pop hl
	push hl
	push de
	ld de, wAttrmap - wTilemap
	add hl, de
	pop de
	cp e
	jr z, .write
	; Not a tag tile. Replace the attribute of a tag, but leave any other one
	; alone, because this may be another screen.
	push af
	ld a, [hl]
	cp e
	jr z, .remove
	pop af
	jr .next
.remove
	pop af
.write
	ld [hl], a
	ld e, a
	ld hl, sp + 2
	ld a, [hli]
	ld h, [hl]
	ld l, a
	di
.wait
	ldh a, [rSTAT]
	and STAT_BUSY
	jr nz, .wait
	ld a, BANK(vAttrmap0)
	ldh [rVBK], a
	ld [hl], e
	xor a ; BANK(vTilemap0)
	ldh [rVBK], a
	ld [hl], d
	ei
.next
	pop hl
	inc hl
	pop de
	inc de
	pop af
	dec a
	jr nz, .loop
	ret

ListMoveTypeCodes::
; Print the 3-letter type of each move in wListMoves_MoveIndicesBuffer, right
; of its name in the battle move menu.
	hlcoord 15, 17 - NUM_MOVES
	ld de, wListMoves_MoveIndicesBuffer
	ld b, NUM_MOVES
.loop
	ld a, [de]
	inc de
	and a
	ret z
	push bc
	push de
	push hl
	dec a
	ld hl, Moves + MOVE_TYPE
	ld bc, MOVE_LENGTH
	call AddNTimes
	ld a, BANK(Moves)
	call GetFarByte
	call GetTypeTagTypes.index
	ld c, a
	ld b, 0
	ld hl, TypeCodes
	add hl, bc
	add hl, bc
	add hl, bc
	ld d, h
	ld e, l
	pop hl
	push hl
	ld c, 3
.copy
	ld a, [de]
	inc de
	ld [hli], a
	dec c
	jr nz, .copy
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	pop de
	pop bc
	dec b
	jr nz, .loop
	ret

TypeCodes:
	db "NOR", "FIG", "FLY", "PSN", "GRD", "RCK"
	db "   " ; BIRD
	db "BUG", "GHO", "STL"
	db "FIR", "WAT", "GRS", "ELE", "PSY", "ICE", "DRG", "DRK"

TypeTagPalettes:
INCLUDE "gfx/battle/type_tags.pal"

TypeTagGFX: ; 3 tiles per type
INCBIN "gfx/battle/type_tags.1bpp"
TypeTagSmallGFX: ; 2 tiles per type
INCBIN "gfx/battle/type_tags_small.1bpp"
