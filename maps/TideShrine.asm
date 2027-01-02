	object_const_def
	const TIDESHRINE_LUGIA
	const TIDESHRINE_BELL_OF_FIRE
	const TIDESHRINE_BELL_OF_ICE
	const TIDESHRINE_BELL_OF_THUNDER

; The song is THUNDER, FIRE, ICE, THUNDER: the three stones of the isles say so. These
; flags count the rings that were right; leaving the shrine starts again.
DEF EVENT_TIDE_SONG_1 EQU EVENT_TEMPORARY_UNTIL_MAP_RELOAD_1
DEF EVENT_TIDE_SONG_2 EQU EVENT_TEMPORARY_UNTIL_MAP_RELOAD_2
DEF EVENT_TIDE_SONG_3 EQU EVENT_TEMPORARY_UNTIL_MAP_RELOAD_3

TideShrine_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, TideShrineCallback

TideShrineCallback:
	setevent EVENT_TIDE_SHRINE_LUGIA
	clearevent EVENT_TIDE_SONG_1
	clearevent EVENT_TIDE_SONG_2
	clearevent EVENT_TIDE_SONG_3
	endcallback

BellOfThunderScript:
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue TideBellQuietScript
	writetext BellOfThunderText
	yesorno
	iffalse TideBellLeaveScript
	closetext
	scall TideBellRingScript
	checkevent EVENT_TIDE_SONG_3
	iftrue TideSongScript
	checkevent EVENT_TIDE_SONG_1
	iftrue TideBellWrongScript
	setevent EVENT_TIDE_SONG_1
	sjump TideBellRightScript

BellOfFireScript:
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue TideBellQuietScript
	writetext BellOfFireText
	yesorno
	iffalse TideBellLeaveScript
	closetext
	scall TideBellRingScript
	checkevent EVENT_TIDE_SONG_1
	iffalse TideBellWrongScript
	checkevent EVENT_TIDE_SONG_2
	iftrue TideBellWrongScript
	setevent EVENT_TIDE_SONG_2
	sjump TideBellRightScript

BellOfIceScript:
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue TideBellQuietScript
	writetext BellOfIceText
	yesorno
	iffalse TideBellLeaveScript
	closetext
	scall TideBellRingScript
	checkevent EVENT_TIDE_SONG_2
	iffalse TideBellWrongScript
	checkevent EVENT_TIDE_SONG_3
	iftrue TideBellWrongScript
	setevent EVENT_TIDE_SONG_3
	sjump TideBellRightScript

TideBellRingScript:
	playsound SFX_HEAL_BELL
	waitsfx
	end

TideBellLeaveScript:
	closetext
	end

TideBellQuietScript:
	writetext TideBellQuietText
	waitbutton
	closetext
	end

TideBellRightScript:
	opentext
	writetext TideBellRightText
	waitbutton
	closetext
	end

TideBellWrongScript:
	clearevent EVENT_TIDE_SONG_1
	clearevent EVENT_TIDE_SONG_2
	clearevent EVENT_TIDE_SONG_3
	opentext
	writetext TideBellWrongText
	waitbutton
	closetext
	end

TideSongScript:
	special FadeOutMusic
	pause 30
	opentext
	writetext TideSongText
	waitbutton
	closetext
	playsound SFX_WHIRLWIND
	earthquake 60
	waitsfx
	turnobject PLAYER, UP
	appear TIDESHRINE_LUGIA
	cry LUGIA
	waitsfx
	pause 30
	opentext
	writetext TideLugiaText
	waitbutton
	closetext
	cry MOLTRES
	waitsfx
	cry ARTICUNO
	waitsfx
	cry ZAPDOS
	waitsfx
	pause 30
	opentext
	writetext TideBirdsText
	waitbutton
	closetext
	cry LUGIA
	waitsfx
	playsound SFX_AEROBLAST
	special FadeOutToWhite
	special ReloadSpritesNoPalettes
	disappear TIDESHRINE_LUGIA
	setevent EVENT_RANG_THE_TIDE_BELLS
	waitsfx
	pause 30
	special FadeInFromWhite
	opentext
	writetext TideCalmText
	waitbutton
	closetext
	special RestartMapMusic
	end

TideShrineLugiaScript:
	end

BellOfThunderText:
	text "The BELL OF"
	line "THUNDER has its"
	cont "tongue again."

	para "Ring it?"
	done

BellOfFireText:
	text "The BELL OF FIRE"
	line "has its tongue"
	cont "again."

	para "Ring it?"
	done

BellOfIceText:
	text "The BELL OF ICE"
	line "has its tongue"
	cont "again."

	para "Ring it?"
	done

TideBellQuietText:
	text "The bell is still"
	line "trembling a"
	cont "little."
	done

TideBellRightText:
	text "The note stays in"
	line "the air. The water"
	cont "is listening."
	done

TideBellWrongText:
	text "The note fell"
	line "flat, and the"
	cont "water went still."

	para "The song must"
	line "start again."
	done

TideSongText:
	text "Four notes became"
	line "one."

	para "Something very big"
	line "moved under the"
	cont "water."
	done

TideLugiaText:
	text "It doesn't look"
	line "angry. It looks"
	cont "like someone woken"
	cont "by a friend."

	para "It lifted its head"
	line "and began to sing."
	done

TideBirdsText:
	text "Far above, fire,"
	line "ice and thunder"
	cont "answered. First"
	cont "one by one, and"
	cont "then together."
	done

TideCalmText:
	text "Light is coming in"
	line "through the door."

	para "The storm is over."
	done

TideShrine_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  9, 19, TRINE_ISLES, 1
	warp_event 11, 19, TRINE_ISLES, 1

	def_coord_events

	def_bg_events

	def_object_events
	object_event  9,  7, SPRITE_LUGIA, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, TideShrineLugiaScript, EVENT_TIDE_SHRINE_LUGIA
	object_event  6, 10, SPRITE_TIDE_BELL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, BellOfFireScript, -1
	object_event 13, 10, SPRITE_TIDE_BELL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, BellOfIceScript, -1
	object_event  9,  9, SPRITE_TIDE_BELL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, BellOfThunderScript, -1
