	object_const_def
	const NEWISLANDB2F_IVOR
	const NEWISLANDB2F_MERCER
	const NEWISLANDB2F_POKE_BALL

NewIslandB2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIslandB2FScientistsCallback

NewIslandB2FScientistsCallback:
	checkevent EVENT_BEAT_DR_MERCER
	iftrue .Hide
	clearevent EVENT_NEW_ISLAND_SCIENTISTS
	endcallback

.Hide:
	setevent EVENT_NEW_ISLAND_SCIENTISTS
	endcallback

NewIslandB2FMercerScript:
	faceplayer
	opentext
	writetext NewIslandMercerText
	waitbutton
	closetext
	winlosstext NewIslandMercerWinText, 0
	loadtrainer SCIENTIST, MERCER
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_DR_MERCER
	opentext
	writetext NewIslandMercerAfterText
	waitbutton
	closetext
	showemote EMOTE_SHOCK, NEWISLANDB2F_MERCER, 15
	opentext
	writetext NewIslandMercerRunsText
	waitbutton
	closetext
	playsound SFX_THUNDER
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear NEWISLANDB2F_MERCER
	disappear NEWISLANDB2F_IVOR
	waitsfx
	playsound SFX_WALL_OPEN
	waitsfx
	special FadeInFromBlack
	opentext
	writetext NewIslandStairsText
	waitbutton
	closetext
	end

NewIslandB2FArmor:
	checkevent EVENT_BEAT_DR_MERCER
	iftrue .Gone
	jumptext NewIslandArmorText

.Gone:
	jumptext NewIslandArmorGoneText

NewIslandB2FTank1:
	jumptext NewIslandTank1Text

NewIslandB2FTank2:
	jumptext NewIslandTank2Text

NewIslandB2FTank3:
	jumptext NewIslandTank3Text

NewIslandB2FTank4:
	jumptext NewIslandTank4Text

NewIslandB2FTwistedSpoon:
	itemball TWISTEDSPOON

TrainerScientistIvor:
	trainer SCIENTIST, IVOR, EVENT_BEAT_SCIENTIST_IVOR, ScientistIvorSeenText, ScientistIvorBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext ScientistIvorAfterText
	waitbutton
	closetext
	end

ScientistIvorSeenText:
	text "Stay back! It"
	line "hears what we"
	cont "think!"
	done

ScientistIvorBeatenText:
	text "It knew I'd lose!"
	done

ScientistIvorAfterText:
	text "It doesn't hurt us."
	line "It won't let us"
	cont "leave, either."

	para "It looks at us the"
	line "way we used to"
	cont "look at it."
	done

NewIslandMercerText:
	text "Careful! That suit"
	line "cost more than"
	cont "your town."

	para "GIOVANNI wanted it"
	line "to love him, or"
	cont "whatever he calls"
	cont "that."

	para "I only want it to"
	line "hold still."

	para "It opened my"
	line "tanks. It writes"
	cont "LETTERS! To"
	cont "strangers!"

	para "It's ours. We made"
	line "it. It has a"
	cont "number!"

	para "And it let you in."
	line "So you're the"
	cont "bait. Stand there."
	done

NewIslandMercerWinText:
	text "My numbers were"
	line "right… They were"
	cont "right!"
	done

NewIslandMercerAfterText:
	text "Again. I'll go"
	line "again. I have a"
	cont "whole night to…"

	para "<……> <……> <……>"

	para "What did you say?"
	done

NewIslandMercerRunsText:
	text "'You may go now.'"

	para "It's in my head! It"
	line "said it so"
	cont "politely…"

	para "Out! Everybody"
	line "out!"
	done

NewIslandStairsText:
	text "Somewhere above, a"
	line "wall slid open."
	done

NewIslandArmorText:
	text "A suit of armor,"
	line "open down the"
	cont "middle."

	para "It's made for"
	line "something tall."
	cont "The cables hum."
	done

NewIslandArmorGoneText:
	text "The suit is gone."

	para "The cables are"
	line "still swinging."
	done

NewIslandTank1Text:
	text "'Copy 4. Strong."
	line "Sleeps badly.'"

	para "The tank is empty."
	line "It's open."
	done

NewIslandTank2Text:
	text "'Copy 7. Won't"
	line "fight copy 9.'"

	para "The tank is empty."
	line "It's open."
	done

NewIslandTank3Text:
	text "'Copy 9. Hums when"
	line "copy 7 hums.'"

	para "The tank is empty."
	line "It's open."
	done

NewIslandTank4Text:
	text "'150-B. Hasn't"
	line "asked anything."
	cont "Good.'"

	para "The glass was"
	line "wiped clean, from"
	cont "the inside."
	done

NewIslandB2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 17, 16, NEW_ISLAND_B1F, 2

	def_coord_events

	def_bg_events
	bg_event  2,  3, BGEVENT_READ, NewIslandB2FTank1
	bg_event  3,  3, BGEVENT_READ, NewIslandB2FTank1
	bg_event  4,  3, BGEVENT_READ, NewIslandB2FTank1
	bg_event  5,  3, BGEVENT_READ, NewIslandB2FTank1
	bg_event 14,  3, BGEVENT_READ, NewIslandB2FTank2
	bg_event 15,  3, BGEVENT_READ, NewIslandB2FTank2
	bg_event 16,  3, BGEVENT_READ, NewIslandB2FTank2
	bg_event 17,  3, BGEVENT_READ, NewIslandB2FTank2
	bg_event  2,  7, BGEVENT_READ, NewIslandB2FTank2
	bg_event  3,  7, BGEVENT_READ, NewIslandB2FTank2
	bg_event  4,  7, BGEVENT_READ, NewIslandB2FTank2
	bg_event  5,  7, BGEVENT_READ, NewIslandB2FTank2
	bg_event 14,  7, BGEVENT_READ, NewIslandB2FTank3
	bg_event 15,  7, BGEVENT_READ, NewIslandB2FTank3
	bg_event 16,  7, BGEVENT_READ, NewIslandB2FTank3
	bg_event 17,  7, BGEVENT_READ, NewIslandB2FTank3
	bg_event  2, 11, BGEVENT_READ, NewIslandB2FTank3
	bg_event  3, 11, BGEVENT_READ, NewIslandB2FTank3
	bg_event  4, 11, BGEVENT_READ, NewIslandB2FTank3
	bg_event  5, 11, BGEVENT_READ, NewIslandB2FTank3
	bg_event 14, 11, BGEVENT_READ, NewIslandB2FTank4
	bg_event 15, 11, BGEVENT_READ, NewIslandB2FTank4
	bg_event 16, 11, BGEVENT_READ, NewIslandB2FTank4
	bg_event 17, 11, BGEVENT_READ, NewIslandB2FTank4
	bg_event  8,  3, BGEVENT_READ, NewIslandB2FArmor
	bg_event  9,  3, BGEVENT_READ, NewIslandB2FArmor
	bg_event 10,  3, BGEVENT_READ, NewIslandB2FArmor
	bg_event 11,  3, BGEVENT_READ, NewIslandB2FArmor

	def_object_events
	object_event  7, 13, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerScientistIvor, EVENT_NEW_ISLAND_SCIENTISTS
	object_event  9,  5, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, NewIslandB2FMercerScript, EVENT_NEW_ISLAND_SCIENTISTS
	object_event  1, 18, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, NewIslandB2FTwistedSpoon, EVENT_NEW_ISLAND_B2F_TWISTEDSPOON
