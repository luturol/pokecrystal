	object_const_def
	const CELADONPOKECENTER1F_NURSE
	const CELADONPOKECENTER1F_GENTLEMAN
	const CELADONPOKECENTER1F_PHARMACIST
	const CELADONPOKECENTER1F_COOLTRAINER_F
	const CELADONPOKECENTER1F_EUSINE
	const CELADONPOKECENTER1F_RIVAL

CeladonPokecenter1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, CeladonPokecenter1FRivalCallback

CeladonPokecenter1FRivalCallback:
; Phase 2.3: after his battle in Mt. Moon, and before he sees Giovanni (2.9)
	checkevent EVENT_CONFRONTED_GIOVANNI
	iftrue .Hide
	checkevent EVENT_RIVAL_HEARD_ABOUT_GIOVANNI
	iftrue .Hide
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iffalse .Hide
	clearevent EVENT_RIVAL_CELADON_POKECENTER
	endcallback

.Hide:
	setevent EVENT_RIVAL_CELADON_POKECENTER
	endcallback

CeladonPokecenter1FRivalScript:
	opentext
	writetext CeladonPokecenter1FRivalQuietText
	waitbutton
	closetext
	turnobject CELADONPOKECENTER1F_PHARMACIST, RIGHT
	pause 15
	opentext
	writetext CeladonPokecenter1FPharmacistBossText
	waitbutton
	closetext
	pause 30
	showemote EMOTE_SHOCK, CELADONPOKECENTER1F_RIVAL, 15
	opentext
	writetext CeladonPokecenter1FRivalEnoughText
	waitbutton
	closetext
	faceplayer
	pause 15
	opentext
	writetext CeladonPokecenter1FRivalStaringText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONPOKECENTER1F_RIVAL
	waitsfx
	special FadeInFromBlack
	setevent EVENT_RIVAL_HEARD_ABOUT_GIOVANNI
	opentext
	writetext CeladonPokecenter1FPharmacistWonderText
	waitbutton
	closetext
	turnobject CELADONPOKECENTER1F_PHARMACIST, DOWN
	end

CeladonPokecenter1FNurseScript:
	jumpstd PokecenterNurseScript

CeladonPokecenter1FGentlemanScript:
	jumpstd HappinessCheckScript

CeladonPokecenter1FCooltrainerFScript:
	jumptextfaceplayer CeladonPokecenter1FCooltrainerFText

CeladonPokecenter1FPharmacistScript:
	jumptextfaceplayer CeladonPokecenter1FPharmacistText

CeladonEusine:
	faceplayer
	opentext
	writetext CeladonEusineText1
	promptbutton
	setval SUICUNE
	special MonCheck
	iffalse .NoSuicune
	special BeastsCheck
	iftrue .HoOh
	writetext NoBeastsText
	waitbutton
.NoSuicune:
	closetext
	end

.HoOh:
	writetext EusineLeavesCeladonText
	waitbutton
	closetext
	readvar VAR_FACING
	ifequal UP, .Location1
	applymovement CELADONPOKECENTER1F_EUSINE, .Movement1
	sjump .Continue

.Location1:
	applymovement CELADONPOKECENTER1F_EUSINE, .Movement2
.Continue:
	disappear CELADONPOKECENTER1F_EUSINE
	playsound SFX_EXIT_BUILDING
	waitsfx
	end

.Movement2:
	step LEFT
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step_end

.Movement1:
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step_end

CeladonPokecenter1FCooltrainerFText:
	text "ERIKA is a master"
	line "of grass #MON."

	para "She'll make you"
	line "pay if you don't"
	cont "watch yourself."
	done

CeladonPokecenter1FPharmacistText:
	text "TEAM ROCKET's"
	line "hideout is in the"

	para "basement of the"
	line "GAME CORNER."

	para "Oh, wait. That was"
	line "three years ago."
	done

CeladonEusineText1:
	text "EUSINE: Hi!"

	para "I'm back visiting"
	line "my hometown."

	para "It's been quite a"
	line "while."
	done

EusineLeavesCeladonText:
	text "<PLAYER>, have you"
	line "heard?"

	para "There have been"
	line "fresh rumors of a"

	para "rainbow-colored"
	line "#MON appearing"
	cont "at TIN TOWER."

	para "I've just had my"
	line "party healed, so"

	para "now I'm headed to"
	line "ECRUTEAK."

	para "I'll be seeing"
	line "you, <PLAYER>!"
	done

NoBeastsText:
	text "Oh, by the way,"
	line "<PLAYER>."

	para "Have you caught"
	line "the legendary"

	para "#MON RAIKOU and"
	line "ENTEI?"

	para "<……><……><……>"

	para "Okay…"

	para "If you catch even"
	line "one, I hope that"
	cont "you'll inform me."

	para "I'm counting on"
	line "you, <PLAYER>!"
	done

CeladonPokecenter1FRivalQuietText:
	text "<RIVAL>: Quiet."
	line "I'm listening."
	done

CeladonPokecenter1FPharmacistBossText:
	text "As I was saying,"
	line "the boss of TEAM"
	cont "ROCKET…"

	para "GIOVANNI! That was"
	line "his name."

	para "He lost to a kid"
	line "and walked out on"

	para "everything. Even"
	line "his family, they"
	cont "say."
	done

CeladonPokecenter1FRivalEnoughText:
	text "<RIVAL>: …That's"
	line "enough."
	done

CeladonPokecenter1FRivalStaringText:
	text "<RIVAL>: What are"
	line "you staring at?"
	done

CeladonPokecenter1FPharmacistWonderText:
	text "He's the one who"
	line "asked me!"

	para "…Did I say some-"
	line "thing wrong?"
	done

CeladonPokecenter1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  7, CELADON_CITY, 5
	warp_event  4,  7, CELADON_CITY, 5
	warp_event  0,  7, POKECENTER_2F, 1

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  1, SPRITE_NURSE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonPokecenter1FNurseScript, -1
	object_event  1,  5, SPRITE_GENTLEMAN, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonPokecenter1FGentlemanScript, -1
	object_event  0,  3, SPRITE_PHARMACIST, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, CeladonPokecenter1FPharmacistScript, -1
	object_event  8,  6, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, CeladonPokecenter1FCooltrainerFScript, -1
	object_event  4,  3, SPRITE_SUPER_NERD, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, CeladonEusine, EVENT_SET_WHEN_FOUGHT_HO_OH
	object_event  1,  3, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonPokecenter1FRivalScript, EVENT_RIVAL_CELADON_POKECENTER
