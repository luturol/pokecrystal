	object_const_def
	const SILPHCO1F_RECEPTIONIST
	const SILPHCO1F_OFFICER
	const SILPHCO1F_GREEN

SilphCo1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, SilphCo1FGreenCallback

SilphCo1FGreenCallback:
; Phase 2.7: the guard lets the player go upstairs
	checkevent EVENT_SILPH_CO_GUARD_LET_PLAYER_UP
	iffalse .AtHisPost
	moveobject SILPHCO1F_OFFICER, 12, 1
.AtHisPost:
; Phase 2.6: the first meeting with Green, once
	checkevent EVENT_MET_GREEN
	iftrue .Hide
	clearevent EVENT_GREEN_SILPH_CO
	endcallback

.Hide:
	setevent EVENT_GREEN_SILPH_CO
	endcallback

SilphCo1FGreenScript:
	faceplayer
	opentext
	writetext SilphCo1FGreenText
	waitbutton
	closetext
	setevent EVENT_MET_GREEN
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear SILPHCO1F_GREEN
	waitsfx
	special FadeInFromBlack
	end

SilphCoReceptionistScript:
	faceplayer
	opentext
	checkevent EVENT_GOT_UP_GRADE
	iffalse .Usual
	farscall SilphRemembersScript
	iftrue .Remembered
.Usual:
	writetext SilphCoReceptionistText
	waitbutton
	closetext
.Remembered:
	end

SilphCoOfficerScript:
	faceplayer
	opentext
	checkevent EVENT_MET_GREEN
	iffalse .Usual
	checkevent EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN
	iftrue .Usual
	setevent EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN
	writetext SilphCoOfficerSearchedText
	yesorno
	iffalse .No
	setevent EVENT_TOLD_THE_GUARD_ABOUT_GREEN
	writetext SilphCoOfficerNobodyPassesText
	waitbutton
	closetext
	end

.No:
	writetext SilphCoOfficerInTroubleText
	waitbutton
	closetext
	end

.Usual:
	farscall SilphGuardInvestigationScript
	iftrue .Investigation
	checkevent EVENT_GOT_UP_GRADE
	iftrue .GotUpGrade
	writetext SilphCoOfficerText
	promptbutton
	verbosegiveitem UP_GRADE
	iffalse .NoRoom
	setevent EVENT_GOT_UP_GRADE
.GotUpGrade:
	writetext SilphCoOfficerText_GotUpGrade
	waitbutton
.NoRoom:
	closetext
.Investigation:
	end

SilphCoReceptionistText:
	text "Welcome. This is"
	line "SILPH CO.'s HEAD"
	cont "OFFICE BUILDING."
	done

SilphCoOfficerText:
	text "Only employees are"
	line "permitted to go"
	cont "upstairs."

	para "But since you came"
	line "such a long way,"

	para "have this neat"
	line "little souvenir."
	done

SilphCoOfficerText_GotUpGrade:
	text "It's SILPH CO.'s"
	line "latest product."

	para "It's not for sale"
	line "anywhere yet."
	done

SilphCo1FGreenText:
	text "GIRL: Shh!"

	para "You didn't see me,"
	line "all right?"

	para "<……>"

	para "You don't yell. I"
	line "like that."

	para "What was I doing"
	line "upstairs?"

	para "Nothing at all. I"
	line "got lost."

	para "Bye-bye!"
	done

SilphCoOfficerSearchedText:
	text "Somebody searched"
	line "our old files!"

	para "Nothing's missing."
	line "But one drawer was"
	cont "left wide open."

	para "CINNABAR LAB, it"
	line "says. That place"

	para "burned down years"
	line "ago…"

	para "Did you see any-"
	line "body come down?"
	done

SilphCoOfficerNobodyPassesText:
	text "A girl? Come on."
	line "Nobody gets past"
	cont "me!"
	done

SilphCoOfficerInTroubleText:
	text "No? Me neither…"
	line "I'm in trouble."
	done

SilphCo1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, SAFFRON_CITY, 7
	warp_event  3,  7, SAFFRON_CITY, 7
	warp_event 13,  0, SILPH_CO_2F, 1

	def_coord_events

	def_bg_events

	def_object_events
	object_event  4,  2, SPRITE_RECEPTIONIST, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, SilphCoReceptionistScript, -1
	object_event 13,  1, SPRITE_OFFICER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, SilphCoOfficerScript, -1
	object_event 10,  4, SPRITE_GREEN, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, SilphCo1FGreenScript, EVENT_GREEN_SILPH_CO
