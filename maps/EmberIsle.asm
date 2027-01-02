	object_const_def
	const EMBERISLE_AGENT
	const EMBERISLE_POKE_BALL

EmberIsle_MapScripts:
	def_scene_scripts

	def_callbacks

TrainerAgentMarlo:
	trainer AGENT, MARLO, EVENT_BEAT_AGENT_MARLO, AgentMarloSeenText, AgentMarloBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentMarloAfterText
	waitbutton
	closetext
	end

EmberIsleStone:
	jumptext EmberIsleStoneText

EmberIslePPUp:
	itemball PP_UP

AgentMarloSeenText:
	text "Halt! This isle is"
	line "shut for repairs."

	para "My team puts out"
	line "fires. Yours is"
	cont "next!"
	done

AgentMarloBeatenText:
	text "All washed up!"
	done

AgentMarloAfterText:
	text "If the bird wakes"
	line "up, I cool it off."

	para "That was the plan."
	line "Have you seen the"
	cont "size of it?"
	done

EmberIsleStoneText:
	text "EMBER ISLE"

	para "There are words"
	line "cut in the stone."

	para "'FIRE speaks when"
	line "the first THUNDER"
	cont "is over.'"
	done

EmberIsle_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events
	bg_event 10, 22, BGEVENT_READ, EmberIsleStone

	def_object_events
	object_event 32, 20, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerAgentMarlo, EVENT_STOPPED_TIDE_ENGINE
	object_event 33, 38, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, EmberIslePPUp, EVENT_EMBER_ISLE_PP_UP
