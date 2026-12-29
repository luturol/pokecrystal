	object_const_def

NewIsland2F_MapScripts:
	def_scene_scripts

	def_callbacks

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
	jumptext NewIsland2FDarkText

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
