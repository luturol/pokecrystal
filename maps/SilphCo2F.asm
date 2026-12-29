	object_const_def
	const SILPHCO2F_ROCKET
	const SILPHCO2F_EXECUTIVE
	const SILPHCO2F_POKE_BALL

SilphCo2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, SilphCo2FRocketsCallback

SilphCo2FRocketsCallback:
	checkevent EVENT_FOUND_CLUE_TANKS
	iftrue .Hide
	clearevent EVENT_SILPH_CO_2F_ROCKETS
	endcallback

.Hide:
	setevent EVENT_SILPH_CO_2F_ROCKETS
	endcallback

TrainerGruntM32:
	trainer GRUNTM, GRUNTM_32, EVENT_BEAT_ROCKET_GRUNTM_32, SilphCo2FGruntSeenText, SilphCo2FGruntBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext SilphCo2FGruntAfterText
	waitbutton
	closetext
	end

SilphCo2FExecutiveScript:
	faceplayer
	opentext
	writetext SilphCo2FExecutiveText
	waitbutton
	closetext
	winlosstext SilphCo2FExecutiveWinText, 0
	loadtrainer EXECUTIVEF, EXECUTIVEF_3
	startbattle
	reloadmapafterbattle
	opentext
	writetext SilphCo2FExecutiveAfterText
	waitbutton
	closetext
	setevent EVENT_FOUND_CLUE_TANKS
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear SILPHCO2F_EXECUTIVE
	disappear SILPHCO2F_ROCKET
	waitsfx
	special FadeInFromBlack
	opentext
	writetext SilphCo2FSlipText
	waitbutton
	closetext
	end

SilphCo2FMaxRevive:
	itemball MAX_REVIVE

SilphCo2FCrates:
	jumptext SilphCo2FCratesText

SilphCo2FGruntSeenText:
	text "Hey! This floor is"
	line "closed for, uh…"
	cont "cleaning!"
	done

SilphCo2FGruntBeatenText:
	text "I told her that"
	line "story was no good!"
	done

SilphCo2FGruntAfterText:
	text "A normal job for"
	line "three years. Then"
	cont "the phone rang."

	para "…I'm an idiot."
	done

SilphCo2FExecutiveText:
	text "Well, well. The"
	line "child from the"
	cont "RADIO TOWER."

	para "He disbanded us."
	line "I kept my uniform."
	cont "It still fits."

	para "We're not a gang"
	line "anymore. We're a"
	cont "company."

	para "And you're not on"
	line "the guest list."
	done

SilphCo2FExecutiveWinText:
	text "Always a child…"
	line "Why is it always a"
	cont "child?"
	done

SilphCo2FExecutiveAfterText:
	text "Keep the empty"
	line "crates."

	para "The six tanks went"
	line "on the last boat."

	para "When the boss sees"
	line "what we're growing"

	para "in them, you'll be"
	line "begging to join."
	done

SilphCo2FSlipText:
	text "There's a delivery"
	line "slip on the floor."

	para "'GLASS TANKS, 6."
	line "Big enough for a"
	cont "person.'"

	para "'Deliver by boat."
	line "At night.'"
	done

SilphCo2FCratesText:
	text "The crates are"
	line "empty."
	done

SilphCo2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  9,  2, SILPH_CO_1F, 3

	def_coord_events

	def_bg_events
	bg_event  2,  3, BGEVENT_READ, SilphCo2FCrates
	bg_event  3,  3, BGEVENT_READ, SilphCo2FCrates
	bg_event  2,  6, BGEVENT_READ, SilphCo2FCrates
	bg_event  3,  6, BGEVENT_READ, SilphCo2FCrates
	bg_event  4,  6, BGEVENT_READ, SilphCo2FCrates
	bg_event  5,  6, BGEVENT_READ, SilphCo2FCrates

	def_object_events
	object_event  6,  4, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerGruntM32, EVENT_SILPH_CO_2F_ROCKETS
	object_event  2,  5, SPRITE_ROCKET_GIRL, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, SilphCo2FExecutiveScript, EVENT_SILPH_CO_2F_ROCKETS
	object_event  6,  7, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, SilphCo2FMaxRevive, EVENT_SILPH_CO_2F_MAX_REVIVE
