	object_const_def
	const EMBERCRATER_BIRD
	const EMBERCRATER_AGENT
	const EMBERCRATER_POKE_BALL

EmberCrater_MapScripts:
	def_scene_scripts

	def_callbacks

EmberCraterBirdScript:
	opentext
	writetext EmberCraterBirdText
	cry MOLTRES
	waitbutton
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_GUARDIAN
	loadwildmon MOLTRES, 48
	startbattle
	reloadmapafterbattle
	ifequal DRAW, .StillAwake
	opentext
	writetext EmberCraterSiphonText
	waitbutton
	closetext
	playsound SFX_SHUT_DOWN_PC
	waitsfx
	pause 30
	opentext
	writetext EmberCraterCalmText
	cry MOLTRES
	waitbutton
	closetext
	playsound SFX_FLY
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear EMBERCRATER_BIRD
	waitsfx
	special FadeInFromBlack
	opentext
	writetext EmberCraterTongueText
	playsound SFX_KEY_ITEM
	waitsfx
	waitbutton
	checkevent EVENT_CALMED_EMBER_BIRD
	iffalse .Done
	checkevent EVENT_CALMED_RIME_BIRD
	iffalse .Done
	checkevent EVENT_CALMED_SPARK_BIRD
	iffalse .Done
	writetext TrineLastSiphonText
	waitbutton
.Done:
	closetext
	end

.StillAwake:
; a # DOLL ends the battle, but the machine is still on
	opentext
	writetext EmberCraterStillAwakeText
	waitbutton
	closetext
	end

TrainerAgentAmos:
	trainer AGENT, AMOS, EVENT_BEAT_AGENT_AMOS, AgentAmosSeenText, AgentAmosBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentAmosAfterText
	waitbutton
	closetext
	end

EmberCraterFireStone:
	itemball FIRE_STONE

EmberCraterBirdText:
	text "The air shakes"
	line "with heat."

	para "A machine hums by"
	line "its nest. The bird"
	cont "opens one red eye."
	done

EmberCraterSiphonText:
	text "<PLAYER> pulled"
	line "the plug of"
	cont "MERIDIAN's siphon."
	done

EmberCraterCalmText:
	text "The fire sank to a"
	line "soft glow."

	para "It looked at"
	line "<PLAYER>, and"
	cont "stretched its"
	cont "wings."
	done

EmberCraterTongueText:
	text "<PLAYER> took the"
	line "tongue of the BELL"
	cont "OF FIRE out of the"
	cont "machine!"
	done

EmberCraterStillAwakeText:
	text "The machine hums."
	line "It can't rest like"
	cont "this!"
	done

AgentAmosSeenText:
	text "Stay off the path!"
	line "The siphon's live,"
	cont "and so am I!"
	done

AgentAmosBeatenText:
	text "Blew a fuse!"
	done

AgentAmosAfterText:
	text "You can jump off a"
	line "ledge, but never"
	cont "back up."

	para "I fell twice. The"
	line "last stairs are in"
	cont "the east. I didn't"
	cont "say that."
	done

EmberCrater_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events

	def_object_events
	object_event 28, 10, SPRITE_MOLTRES, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, EmberCraterBirdScript, EVENT_CALMED_EMBER_BIRD
	object_event 31, 25, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerAgentAmos, EVENT_STOPPED_TIDE_ENGINE
	object_event 47, 35, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, EmberCraterFireStone, EVENT_EMBER_CRATER_FIRE_STONE
