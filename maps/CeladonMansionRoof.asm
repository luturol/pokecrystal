	object_const_def
	const CELADONMANSIONROOF_FISHER
	const CELADONMANSIONROOF_GREEN
	const CELADONMANSIONROOF_BLUE

CeladonMansionRoof_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, CeladonMansionRoofGreenCallback

CeladonMansionRoofGreenCallback:
; Phase 2.6: after Silph Co., with five badges of Kanto. Then, in Phase 2.7, while
; the investigation lasts, once Kanto has its power back
	setevent EVENT_BLUE_CELADON_MANSION
	checkevent EVENT_BEAT_GREEN
	iffalse .Battle
	checkevent EVENT_SOLVED_ROCKET_INVESTIGATION
	iftrue .Hide
	checkevent EVENT_RETURNED_MACHINE_PART
	iffalse .Hide
	clearevent EVENT_GREEN_CELADON_MANSION
	endcallback

.Battle:
	checkevent EVENT_MET_GREEN
	iffalse .Hide
	readvar VAR_BADGES
	ifless 13, .Hide
	clearevent EVENT_GREEN_CELADON_MANSION
	endcallback

.Hide:
	setevent EVENT_GREEN_CELADON_MANSION
	endcallback

CeladonMansionRoofGreenScript:
	checkevent EVENT_BEAT_GREEN
	iffalse .NotBeaten
	farsjump GreenInvestigationScript

.NotBeaten:
	faceplayer
	opentext
	checkevent EVENT_MET_GREEN_ON_THE_ROOF
	iftrue .Again
	writetext CeladonMansionRoofGreenText
	promptbutton
	checkevent EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN
	iffalse .View
	checkevent EVENT_TOLD_THE_GUARD_ABOUT_GREEN
	iffalse .Quiet
	writetext CeladonMansionRoofGreenToldText
	promptbutton
	sjump .View

.Quiet:
	writetext CeladonMansionRoofGreenQuietText
	promptbutton
.View:
	writetext CeladonMansionRoofGreenViewText
	setevent EVENT_MET_GREEN_ON_THE_ROOF
	sjump .Ask

.Again:
	writetext CeladonMansionRoofGreenAgainText
.Ask:
	yesorno
	iffalse .Refused
	writetext CeladonMansionRoofGreenFightText
	waitbutton
	closetext
	winlosstext CeladonMansionRoofGreenWinText, CeladonMansionRoofGreenLossText
	setlasttalked CELADONMANSIONROOF_GREEN
	loadtrainer GREEN, GREEN1
	readvar VAR_BADGES
	ifless NUM_BADGES, .StartBattle
	loadtrainer GREEN, GREEN2
.StartBattle:
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_GREEN
	opentext
	writetext CeladonMansionRoofGreenAfterText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONMANSIONROOF_GREEN
	waitsfx
	special FadeInFromBlack
	end

.Refused:
	writetext CeladonMansionRoofGreenRefusedText
	waitbutton
	closetext
	end

CeladonMansionRoofFisherScript:
	jumptextfaceplayer CeladonMansionRoofFisherText

CeladonMansionRoofGraffiti:
	jumptext CeladonMansionRoofGraffitiText

CeladonMansionRoofFisherText:
	text "High places--I do"
	line "love them so!"

	para "I'd say the only"
	line "thing that loves"

	para "heights as much as"
	line "me is smoke!"
	done

CeladonMansionRoofGraffitiText:
	text "There's graffiti"
	line "on the wall…"

	para "<PLAYER> added a"
	line "moustache!"
	done

CeladonMansionRoofGreenText:
	text "GIRL: Well, look"
	line "who climbed all"
	cont "the way up here."
	done

CeladonMansionRoofGreenToldText:
	text "You told the guard"
	line "about me."

	para "I'm not mad. He"
	line "didn't believe it."
	done

CeladonMansionRoofGreenQuietText:
	text "You kept quiet"
	line "about me. I don't"
	cont "forget things like"
	done

CeladonMansionRoofGreenViewText:
	text "See that roof? The"
	line "GAME CORNER."

	para "People go in there"
	line "at night. They"

	para "don't play. They"
	line "don't come out."

	para "You look strong."
	line "Are you quick?"
	done

CeladonMansionRoofGreenRefusedText:
	text "No? Then enjoy the"
	line "view. It's free."
	done

CeladonMansionRoofGreenAgainText:
	text "Back for more?"
	line "I like people who"
	cont "don't give up!"

	para "Shall we?"
	done

CeladonMansionRoofGreenFightText:
	text "Catch me if you"
	line "can!"
	done

CeladonMansionRoofGreenWinText:
	text "Oh my. You really"
	line "did catch me!"
	done

CeladonMansionRoofGreenLossText:
	text "Too slow! Do you"
	line "want a hint?"

	para "Next time, win."
	done

CeladonMansionRoofGreenAfterText:
	text "That was fun. You"
	line "battle like a boy"
	cont "I know."

	para "He doesn't talk"
	line "much either."

	para "Here's your prize:"
	line "a secret."

	para "TEAM ROCKET wants"
	line "what was in that"
	cont "drawer."

	para "So do I, and I'm"
	line "ahead of them."

	para "My name? Ask me"
	line "when you catch up!"

	para "I'm up here a lot,"
	line "if you hear some-"
	cont "thing."
	done

CeladonMansionRoof_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  1,  1, CELADON_MANSION_3F, 1
	warp_event  6,  1, CELADON_MANSION_3F, 4
	warp_event  2,  5, CELADON_MANSION_ROOF_HOUSE, 1

	def_coord_events

	def_bg_events
	bg_event  6,  1, BGEVENT_LEFT, CeladonMansionRoofGraffiti

	def_object_events
	object_event  7,  5, SPRITE_FISHER, SPRITEMOVEDATA_WALK_UP_DOWN, 0, 1, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, CeladonMansionRoofFisherScript, -1
	object_event  3,  8, SPRITE_GREEN, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonMansionRoofGreenScript, EVENT_GREEN_CELADON_MANSION
	object_event  6,  6, SPRITE_BLUE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, ObjectEvent, EVENT_BLUE_CELADON_MANSION
