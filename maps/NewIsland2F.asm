	object_const_def
	const NEWISLAND2F_GREEN

NewIsland2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIsland2FGreenCallback

NewIsland2FGreenCallback:
; Phase 2.11: she watches from here while the great door is open
	setevent EVENT_NEW_ISLAND_GREEN
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iffalse .Done
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Done
	clearevent EVENT_NEW_ISLAND_GREEN
.Done:
	endcallback

NewIsland2FGreenScript:
	faceplayer
	opentext
	checkevent EVENT_BROKE_THE_ARMOR
	iftrue .Free
	writetext NewIslandGreenText
	waitbutton
	closetext
	end

.Free:
	writetext NewIslandGreenFreeText
	waitbutton
	closetext
	end

NewIsland2FWindow:
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Dark
	opentext
	writetext NewIsland2FWindowText
	waitbutton
	closetext
	special FadeOutMusic
	pause 60
	playsound SFX_THUNDER
	earthquake 20
	waitsfx
	pause 30
	opentext
	writetext NewIslandVoiceText
	waitbutton
	closetext
	pause 30
	opentext
	writetext NewIslandVoiceSecondText
	waitbutton
	closetext
	pause 60
	opentext
	writetext NewIslandVoiceYouText
	waitbutton
	closetext
	setevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	special FadeOutToBlack
	pause 30
	special FadeInFromBlack
	opentext
	writetext NewIsland2FGoneText
	waitbutton
	closetext
	special RestartMapMusic
	end

.Dark:
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Empty
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iftrue .Lit
.Empty:
	jumptext NewIsland2FDarkText

.Lit:
	jumptext NewIsland2FLitText

NewIsland2FWindowText:
	text "Behind the glass,"
	line "far below, there's"
	cont "an arena."

	para "Something tall is"
	line "standing in the"
	cont "middle of it, in"
	cont "armor."

	para "It doesn't look up."
	line "It knows."
	done

NewIslandVoiceText:
	text "'You came by the"
	line "stairs. The others"
	cont "came by accident.'"

	para "'There was one"
	line "before me. It"
	cont "asked them why."
	cont "Nobody answered.'"

	para "'So it left.'"
	done

NewIslandVoiceSecondText:
	text "'I am the second."
	line "They were careful."
	cont "They taught me not"
	cont "to ask.'"

	para "'They built a suit"
	line "to hold me in. I"
	cont "closed it myself.'"

	para "'Now it holds them"
	line "out.'"
	done

NewIslandVoiceYouText:
	text "'I ask strong"
	line "people one thing."
	cont "They all answer"
	cont "too soon.'"

	para "'You, I did not"
	line "ask. Your #MON"
	cont "looked at you"
	cont "before you spoke.'"

	para "'Go home. The door"
	line "will open when I"
	cont "know what to say.'"
	done

NewIsland2FGoneText:
	text "The arena is"
	line "empty."

	para "The storm has"
	line "stopped."
	done

NewIsland2FDarkText:
	text "The arena is dark."
	line "You can see"
	cont "yourself in the"
	cont "glass."
	done

NewIslandGreenText:
	text "GREEN: Best seat"
	line "in the house. I'm"
	cont "not scared. I'm"
	cont "just sitting down."

	para "RED would walk in"
	line "there without a"
	cont "word. BLUE would"
	cont "talk the whole"
	cont "way."

	para "You? You always"
	line "look at your"
	cont "#MON first."

	para "Go on. Somebody"
	line "has to remember"
	cont "how this ends."
	done

NewIslandGreenFreeText:
	text "GREEN: Did you see"
	line "them? They didn't"
	cont "even wait to be"
	cont "asked."

	para "I've stolen a lot"
	line "of things. Nobody"
	cont "ever gave me that."
	done

NewIsland2FLitText:
	text "The lights of the"
	line "arena are on."

	para "Six small shapes"
	line "sit in a ring"
	cont "around a tall one."
	done

NewIsland2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  1,  9, NEW_ISLAND_1F, 4

	def_coord_events

	def_bg_events
	bg_event  2,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  3,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  4,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  5,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  6,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  7,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  8,  2, BGEVENT_READ, NewIsland2FWindow
	bg_event  9,  2, BGEVENT_READ, NewIsland2FWindow

	def_object_events
	object_event 10,  5, SPRITE_GREEN, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, NewIsland2FGreenScript, EVENT_NEW_ISLAND_GREEN
