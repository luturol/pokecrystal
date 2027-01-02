	object_const_def
	const RIMEISLE_AGENT
	const RIMEISLE_POKE_BALL

RimeIsle_MapScripts:
	def_scene_scripts

	def_callbacks

TrainerAgentCole:
	trainer AGENT, COLE, EVENT_BEAT_AGENT_COLE, AgentColeSeenText, AgentColeBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentColeAfterText
	waitbutton
	closetext
	end

RimeIsleStone:
	jumptext RimeIsleStoneText

RimeIsleFullRestore:
	itemball FULL_RESTORE

AgentColeSeenText:
	text "C-c-cold! At last,"
	line "a battle! Come on,"
	cont "warm us up!"
	done

AgentColeBeatenText:
	text "Out like a match!"
	done

AgentColeAfterText:
	text "They asked who had"
	line "fire #MON. I"
	cont "raised my hand."

	para "Nobody told me it"
	line "was for this."
	done

RimeIsleStoneText:
	text "RIME ISLE"

	para "There are words"
	line "cut in the stone."

	para "'ICE answers FIRE,"
	line "and nobody else.'"
	done

RimeIsle_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events
	bg_event 12, 24, BGEVENT_READ, RimeIsleStone

	def_object_events
	object_event 28, 18, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerAgentCole, EVENT_STOPPED_TIDE_ENGINE
	object_event 41, 26, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, RimeIsleFullRestore, EVENT_RIME_ISLE_FULL_RESTORE
