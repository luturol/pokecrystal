	object_const_def
	const SPARKISLE_AGENT
	const SPARKISLE_POKE_BALL

SparkIsle_MapScripts:
	def_scene_scripts

	def_callbacks

TrainerAgentOtto:
	trainer AGENT, OTTO, EVENT_BEAT_AGENT_OTTO, AgentOttoSeenText, AgentOttoBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentOttoAfterText
	waitbutton
	closetext
	end

SparkIsleStone:
	jumptext SparkIsleStoneText

SparkIsleElixer:
	itemball ELIXER

AgentOttoSeenText:
	text "Lightning hits the"
	line "tallest thing. I"
	cont "only use rocks."

	para "Your turn to duck!"
	done

AgentOttoBeatenText:
	text "Crumbled!"
	done

AgentOttoAfterText:
	text "I only came for"
	line "the salary. They"
	cont "told me it was a"
	cont "wind farm."
	done

SparkIsleStoneText:
	text "SPARK ISLE"

	para "There are words"
	line "cut in the stone."

	para "'THUNDER opens the"
	line "song, and THUNDER"
	cont "ends it.'"
	done

SparkIsle_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events
	bg_event 22, 34, BGEVENT_READ, SparkIsleStone

	def_object_events
	object_event 33, 23, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerAgentOtto, EVENT_STOPPED_TIDE_ENGINE
	object_event 38, 39, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, SparkIsleElixer, EVENT_SPARK_ISLE_ELIXER
