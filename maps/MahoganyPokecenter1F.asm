	object_const_def
	const MAHOGANYPOKECENTER1F_NURSE
	const MAHOGANYPOKECENTER1F_POKEFAN_M
	const MAHOGANYPOKECENTER1F_YOUNGSTER
	const MAHOGANYPOKECENTER1F_COOLTRAINER_F
	const MAHOGANYPOKECENTER1F_RIVAL

MahoganyPokecenter1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, MahoganyPokecenter1FRivalCallback

MahoganyPokecenter1FRivalCallback:
; Phase 2.3: between Team Rocket's hideout and the Radio Tower
	checkevent EVENT_CLEARED_RADIO_TOWER
	iftrue .Hide
	checkevent EVENT_CLEARED_ROCKET_HIDEOUT
	iffalse .Hide
	clearevent EVENT_RIVAL_MAHOGANY_POKECENTER
	endcallback

.Hide:
	setevent EVENT_RIVAL_MAHOGANY_POKECENTER
	endcallback

MahoganyPokecenter1FRivalScript:
	opentext
	checkevent EVENT_TALKED_TO_RIVAL_IN_MAHOGANY
	iftrue .Again
	writetext MahoganyPokecenter1FRivalText
	yesorno
	writetext MahoganyPokecenter1FRivalNoHelpText
	waitbutton
	closetext
	pause 30
	faceplayer
	opentext
	writetext MahoganyPokecenter1FRivalQuestionText
	yesorno
	iffalse .No
	writetext MahoganyPokecenter1FRivalYesText
	sjump .Done

.No:
	writetext MahoganyPokecenter1FRivalNoText
.Done:
	promptbutton
	writetext MahoganyPokecenter1FRivalMineText
	waitbutton
	closetext
	setevent EVENT_TALKED_TO_RIVAL_IN_MAHOGANY
	turnobject MAHOGANYPOKECENTER1F_RIVAL, LEFT
	end

.Again:
	writetext MahoganyPokecenter1FRivalAgainText
	waitbutton
	closetext
	end

MahoganyPokecenter1FNurseScript:
	jumpstd PokecenterNurseScript

MahoganyPokecenter1FPokefanMScript:
	jumptextfaceplayer MahoganyPokecenter1FPokefanMText

MahoganyPokecenter1FYoungsterScript:
	jumptextfaceplayer MahoganyPokecenter1FYoungsterText

MahoganyPokecenter1FCooltrainerFScript:
	jumptextfaceplayer MahoganyPokecenter1FCooltrainerFText

MahoganyPokecenter1FPokefanMText:
	text "What's this? TEAM"
	line "ROCKET has come"
	cont "back?"

	para "I saw some men in"
	line "black at LAKE OF"
	cont "RAGE…"
	done

MahoganyPokecenter1FYoungsterText:
	text "I stop my #MON"
	line "from evolving too"
	cont "early."

	para "I make them learn"
	line "certain moves be-"
	cont "fore I let them"
	cont "evolve."
	done

MahoganyPokecenter1FCooltrainerFText:
	text "#MON do become"
	line "stronger when they"

	para "evolve, but they"
	line "also learn moves"
	cont "more slowly."
	done

MahoganyPokecenter1FRivalText:
	text "The nurse says it"
	line "will take all"
	cont "night."

	para "I pushed them too"
	line "hard…"

	para "What? Did you come"
	line "to help me?"
	done

MahoganyPokecenter1FRivalNoHelpText:
	text "I don't need help."
	line "Least of all from"
	cont "you."
	done

MahoganyPokecenter1FRivalQuestionText:
	text "…Hey."

	para "When you call your"
	line "#MON, do they"
	cont "come right away?"
	done

MahoganyPokecenter1FRivalYesText:
	text "…Right. Of course"
	line "they do."
	done

MahoganyPokecenter1FRivalNoText:
	text "…Huh. Yours too?"
	done

MahoganyPokecenter1FRivalMineText:
	text "Mine check my face"
	line "first. Every time."

	para "…Forget I asked."
	done

MahoganyPokecenter1FRivalAgainText:
	text "Keep it down."

	para "They're sleeping."
	done

MahoganyPokecenter1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  7, MAHOGANY_TOWN, 4
	warp_event  4,  7, MAHOGANY_TOWN, 4
	warp_event  0,  7, POKECENTER_2F, 1

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  1, SPRITE_NURSE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, MahoganyPokecenter1FNurseScript, -1
	object_event  7,  2, SPRITE_POKEFAN_M, SPRITEMOVEDATA_WANDER, 1, 1, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, MahoganyPokecenter1FPokefanMScript, -1
	object_event  1,  3, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, MahoganyPokecenter1FYoungsterScript, -1
	object_event  2,  3, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, MahoganyPokecenter1FCooltrainerFScript, -1
	object_event  9,  5, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, MahoganyPokecenter1FRivalScript, EVENT_RIVAL_MAHOGANY_POKECENTER
