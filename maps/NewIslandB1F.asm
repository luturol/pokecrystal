	object_const_def
	const NEWISLANDB1F_NOLAN
	const NEWISLANDB1F_POKE_BALL

NewIslandB1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIslandB1FScientistsCallback
	callback MAPCALLBACK_TILES, NewIslandB1FLockCallback

NewIslandB1FScientistsCallback:
	checkevent EVENT_BEAT_DR_MERCER
	iftrue .Hide
	clearevent EVENT_NEW_ISLAND_SCIENTISTS
	endcallback

.Hide:
	setevent EVENT_NEW_ISLAND_SCIENTISTS
	endcallback

NewIslandB1FLockCallback:
	checkevent EVENT_OPENED_NEW_ISLAND_LOCK
	iftrue .Open
	changeblock 6, 4, $22 ; wall
.Open:
	endcallback

NewIslandB1FLock:
	opentext
	checkevent EVENT_OPENED_NEW_ISLAND_LOCK
	iftrue .Done
	writetext NewIslandB1FLockText
	loadmenu .MenuHeader
	verticalmenu
	closewindow
	ifequal 0, .Leave
	ifequal 2, .Right
	playsound SFX_WRONG
	writetext NewIslandB1FLockWrongText
	waitbutton
	closetext
	end

.Right:
	setevent EVENT_OPENED_NEW_ISLAND_LOCK
	changeblock 6, 4, $07 ; floor
	refreshmap
	playsound SFX_WALL_OPEN
	writetext NewIslandB1FLockRightText
	waitbutton
.Leave:
	closetext
	end

.Done:
	writetext NewIslandB1FLockDoneText
	waitbutton
	closetext
	end

.MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 11, 4, SCREEN_WIDTH - 1, TEXTBOX_Y - 1
	dw .MenuData
	db 1 ; default option

.MenuData:
	db STATICMENU_CURSOR ; flags
	db 3 ; items
	db "MOTHER@"
	db "WHY@"
	db "FREE@"

NewIslandB1FFirstDay:
	jumptext NewIslandB1FFirstDayText

NewIslandB1FFirstWord:
	jumptext NewIslandB1FFirstWordText

NewIslandB1FAnswer:
	jumptext NewIslandB1FAnswerText

NewIslandB1FLastPage:
	jumptext NewIslandB1FLastPageText

NewIslandB1FBlanket:
	jumptext NewIslandB1FBlanketText

NewIslandB1FRareCandy:
	itemball RARE_CANDY

TrainerScientistNolan:
	trainer SCIENTIST, NOLAN, EVENT_BEAT_SCIENTIST_NOLAN, ScientistNolanSeenText, ScientistNolanBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext ScientistNolanAfterText
	waitbutton
	closetext
	end

ScientistNolanSeenText:
	text "GIOVANNI doesn't"
	line "answer the radio!"
	cont "Who are YOU?"
	done

ScientistNolanBeatenText:
	text "You're not the"
	line "rescue boat…"
	done

ScientistNolanAfterText:
	text "One morning, all"
	line "the tanks were"
	cont "open. Not broken."
	cont "Open."

	para "The copies had"
	line "walked upstairs."
	cont "They made room for"
	cont "each other on the"
	cont "steps."
	done

NewIslandB1FFirstDayText:
	text "'Day 1. It opened"
	line "its eyes. We all"
	cont "clapped.'"

	para "'It looked at our"
	line "hands, one after"
	cont "the other.'"
	done

NewIslandB1FFirstWordText:
	text "'Day 40. It spoke."
	line "Not with its"
	cont "mouth.'"

	para "'One word, in"
	line "every head at"
	cont "once: WHY.'"
	done

NewIslandB1FAnswerText:
	text "'Day 41. I sent"
	line "its question to"
	cont "the man who pays.'"

	para "'He wrote back: TO"
	line "WIN.'"

	para "'I didn't read it"
	line "out loud.'"
	done

NewIslandB1FLastPageText:
	text "'I turned off the"
	line "lock tonight. I"
	cont "told nobody.'"

	para "'I'm going home."
	line "There's a tower"
	cont "there, for the"
	cont "ones who are"
	cont "gone.'"

	para "'I'll start with"
	line "one small lonely"
	cont "#MON. -F.'"
	done

NewIslandB1FBlanketText:
	text "A child's blanket,"
	line "on a couch in a"
	cont "laboratory."

	para "The name on it is"
	line "a number: 150."
	done

NewIslandB1FLockText:
	text "'LOCK 3. What was"
	line "its first word?'"
	done

NewIslandB1FLockWrongText:
	text "'WRONG. That is"
	line "what we hoped"
	cont "for.'"
	done

NewIslandB1FLockRightText:
	text "'CORRECT.'"

	para "A wall slid open!"
	done

NewIslandB1FLockDoneText:
	text "'CORRECT.' It's"
	line "still on the"
	cont "screen."
	done

NewIslandB1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 21, 14, NEW_ISLAND_1F, 3
	warp_event  3,  2, NEW_ISLAND_B2F, 1

	def_coord_events

	def_bg_events
	bg_event 18,  2, BGEVENT_READ, NewIslandB1FAnswer
	bg_event 19,  2, BGEVENT_READ, NewIslandB1FAnswer
	bg_event 18,  3, BGEVENT_READ, NewIslandB1FAnswer
	bg_event 19,  3, BGEVENT_READ, NewIslandB1FAnswer
	bg_event 20,  2, BGEVENT_READ, NewIslandB1FLastPage
	bg_event 21,  2, BGEVENT_READ, NewIslandB1FLastPage
	bg_event  4, 10, BGEVENT_READ, NewIslandB1FFirstWord
	bg_event  5, 10, BGEVENT_READ, NewIslandB1FFirstWord
	bg_event 18, 10, BGEVENT_READ, NewIslandB1FBlanket
	bg_event 19, 10, BGEVENT_READ, NewIslandB1FBlanket
	bg_event  2, 14, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  2, 15, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  3, 14, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  3, 15, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  4, 14, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  4, 15, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  5, 14, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  5, 15, BGEVENT_READ, NewIslandB1FFirstDay
	bg_event  8,  6, BGEVENT_READ, NewIslandB1FLock
	bg_event  9,  6, BGEVENT_READ, NewIslandB1FLock
	bg_event 10,  6, BGEVENT_READ, NewIslandB1FLock
	bg_event 11,  6, BGEVENT_READ, NewIslandB1FLock

	def_object_events
	object_event  9,  9, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerScientistNolan, EVENT_NEW_ISLAND_SCIENTISTS
	object_event 21,  7, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, NewIslandB1FRareCandy, EVENT_NEW_ISLAND_B1F_RARE_CANDY
