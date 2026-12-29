	object_const_def
	const CINNABARLABB2F_ROCKET
	const CINNABARLABB2F_VOSS
	const CINNABARLABB2F_DR_HALE
	const CINNABARLABB2F_COLLEAGUE1
	const CINNABARLABB2F_COLLEAGUE2
	const CINNABARLABB2F_POKE_BALL

CinnabarLabB2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CinnabarLabB2FRocketsCallback
	callback MAPCALLBACK_TILES, CinnabarLabB2FDoorCallback

CinnabarLabB2FRocketsCallback:
	checkevent EVENT_RESCUED_DR_HALE
	iftrue .Hide
	clearevent EVENT_CINNABAR_LAB_ROCKETS
	clearevent EVENT_CINNABAR_LAB_PRISONERS
	endcallback

.Hide:
	setevent EVENT_CINNABAR_LAB_ROCKETS
	setevent EVENT_CINNABAR_LAB_PRISONERS
	endcallback

CinnabarLabB2FDoorCallback:
	checkevent EVENT_BEAT_DR_VOSS
	iffalse .Closed
	changeblock 16, 10, $07 ; floor
.Closed:
	endcallback

TrainerGruntM34:
	trainer GRUNTM, GRUNTM_34, EVENT_BEAT_ROCKET_GRUNTM_34, GruntM34SeenText, GruntM34BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntM34AfterText
	waitbutton
	closetext
	end

CinnabarLabB2FVossScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_DR_VOSS
	iftrue .Beaten
	writetext LabVossText
	waitbutton
	closetext
	winlosstext LabVossWinText, 0
	loadtrainer SCIENTIST, VOSS
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_DR_VOSS
	opentext
	writetext LabVossAfterText
	waitbutton
	closetext
	playsound SFX_ENTER_DOOR
	changeblock 16, 10, $07 ; floor
	refreshmap
	waitsfx
	opentext
	writetext LabVossDoorText
	waitbutton
	closetext
	end

.Beaten:
	writetext LabVossAfterText
	waitbutton
	closetext
	end

CinnabarLabB2FColleague1Script:
	jumptextfaceplayer LabColleagueText

CinnabarLabB2FColleague2Script:
	jumptextfaceplayer LabColleague2Text

CinnabarLabB2FPPUp:
	itemball PP_UP

CinnabarLabB2FTankSmall:
	jumptext LabTankSmallText

CinnabarLabB2FTankFire:
	jumptext LabTankFireText

CinnabarLabB2FTankSeed:
	jumptext LabTankSeedText

CinnabarLabB2FTankShell:
	jumptext LabTankShellText

CinnabarLabB2FTankEmpty:
	jumptext LabTankEmptyText

CinnabarLabB2FTankLabel:
	jumptext LabTankLabelText

CinnabarLabB2FArchive:
	jumptext LabArchiveText

GruntM34SeenText:
	text "The boss of this"
	line "floor doesn't like"
	cont "noise!"
	done

GruntM34BeatenText:
	text "Shh… Ow!"
	done

GruntM34AfterText:
	text "The little ones"
	line "move at night."

	para "They look at you"
	line "through the glass."
	done

LabVossText:
	text "Don't tap on the"
	line "glass."

	para "Do you know what"
	line "MEWTWO cost? A"
	cont "lab. A mansion."

	para "They built one and"
	line "it walked away."

	para "I don't build one."

	para "I build a hundred,"
	line "and I start with"
	cont "small ones."

	para "Stand still. You"
	line "may be useful."
	done

LabVossWinText:
	text "My calculations…"
	line "were beautiful!"
	done

LabVossAfterText:
	text "Take them, then."
	line "The weak ones. The"
	cont "ones who cry."

	para "The work is done."
	line "It left on the"
	cont "last boat."
	done

LabVossDoorText:
	text "The door behind"
	line "VOSS opened!"
	done

LabTankSmallText:
	text "Something small is"
	line "asleep in there."

	para "It has marks on"
	line "its face."
	done

LabTankFireText:
	text "A little flame"
	line "burns under the"
	cont "water!"
	done

LabTankSeedText:
	text "A bulb opens and"
	line "closes, as if it"
	cont "were breathing."
	done

LabTankShellText:
	text "A shell. It turned"
	line "around to look at"
	cont "you."
	done

LabTankEmptyText:
	text "This tank is emp-"
	line "ty. The glass is"
	cont "broken…"

	para "…from the inside."
	done

LabTankLabelText:
	text "The tank is empty."
	line "The label says:"

	para "'150-B. No armor"
	line "for it yet.'"
	done

LabArchiveText:
	text "'150 looked at us"
	line "and knew what we"
	cont "were.'"

	para "'We were afraid of"
	line "it. That was our"
	cont "mistake.'"
	done

LabColleagueText:
	text "I said no. They"
	line "locked me up with"
	cont "the good company."
	done

LabColleague2Text:
	text "I said yes, at"
	line "first. I'm ashamed"
	cont "of that."
	done

CinnabarLabB2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  2, CINNABAR_LAB_B1F, 2

	def_coord_events

	def_bg_events
	bg_event  6,  3, BGEVENT_READ, CinnabarLabB2FTankSeed
	bg_event  7,  3, BGEVENT_READ, CinnabarLabB2FTankSeed
	bg_event  8,  3, BGEVENT_READ, CinnabarLabB2FTankSeed
	bg_event  9,  3, BGEVENT_READ, CinnabarLabB2FTankSeed
	bg_event 12,  3, BGEVENT_READ, CinnabarLabB2FTankFire
	bg_event 13,  3, BGEVENT_READ, CinnabarLabB2FTankFire
	bg_event 14,  3, BGEVENT_READ, CinnabarLabB2FTankFire
	bg_event 15,  3, BGEVENT_READ, CinnabarLabB2FTankFire
	bg_event 18,  3, BGEVENT_READ, CinnabarLabB2FTankShell
	bg_event 19,  3, BGEVENT_READ, CinnabarLabB2FTankShell
	bg_event 20,  3, BGEVENT_READ, CinnabarLabB2FTankShell
	bg_event 21,  3, BGEVENT_READ, CinnabarLabB2FTankShell
	bg_event  6,  7, BGEVENT_READ, CinnabarLabB2FTankSmall
	bg_event  7,  7, BGEVENT_READ, CinnabarLabB2FTankSmall
	bg_event  8,  7, BGEVENT_READ, CinnabarLabB2FTankSmall
	bg_event  9,  7, BGEVENT_READ, CinnabarLabB2FTankSmall
	bg_event 12,  7, BGEVENT_READ, CinnabarLabB2FTankEmpty
	bg_event 13,  7, BGEVENT_READ, CinnabarLabB2FTankEmpty
	bg_event 14,  7, BGEVENT_READ, CinnabarLabB2FTankEmpty
	bg_event 15,  7, BGEVENT_READ, CinnabarLabB2FTankEmpty
	bg_event 18,  7, BGEVENT_READ, CinnabarLabB2FTankLabel
	bg_event 19,  7, BGEVENT_READ, CinnabarLabB2FTankLabel
	bg_event 20,  7, BGEVENT_READ, CinnabarLabB2FTankLabel
	bg_event 21,  7, BGEVENT_READ, CinnabarLabB2FTankLabel
	bg_event  2, 13, BGEVENT_READ, CinnabarLabB2FArchive
	bg_event  3, 13, BGEVENT_READ, CinnabarLabB2FArchive
	bg_event  4, 13, BGEVENT_READ, CinnabarLabB2FArchive
	bg_event  5, 13, BGEVENT_READ, CinnabarLabB2FArchive
	bg_event  8, 12, BGEVENT_READ, CinnabarLabB2FArchive
	bg_event  9, 12, BGEVENT_READ, CinnabarLabB2FArchive

	def_object_events
	object_event 11,  5, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerGruntM34, EVENT_CINNABAR_LAB_ROCKETS
	object_event 16,  9, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, CinnabarLabB2FVossScript, EVENT_CINNABAR_LAB_ROCKETS
	object_event 17, 13, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, LabHaleScript, EVENT_CINNABAR_LAB_PRISONERS
	object_event 21, 12, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CinnabarLabB2FColleague1Script, EVENT_CINNABAR_LAB_PRISONERS
	object_event 16, 15, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CinnabarLabB2FColleague2Script, EVENT_CINNABAR_LAB_PRISONERS
	object_event  1, 15, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CinnabarLabB2FPPUp, EVENT_CINNABAR_LAB_PP_UP
