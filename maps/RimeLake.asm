	object_const_def
	const RIMELAKE_BIRD
	const RIMELAKE_AGENT
	const RIMELAKE_POKE_BALL

RimeLake_MapScripts:
	def_scene_scripts

	def_callbacks

RimeLakeBirdScript:
	opentext
	writetext RimeLakeBirdText
	cry ARTICUNO
	waitbutton
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_GUARDIAN
	loadwildmon ARTICUNO, 48
	startbattle
	reloadmapafterbattle
	ifequal DRAW, .StillAwake
	opentext
	writetext RimeLakeSiphonText
	waitbutton
	closetext
	playsound SFX_SHUT_DOWN_PC
	waitsfx
	pause 30
	opentext
	writetext RimeLakeCalmText
	cry ARTICUNO
	waitbutton
	closetext
	playsound SFX_FLY
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear RIMELAKE_BIRD
	waitsfx
	special FadeInFromBlack
	opentext
	writetext RimeLakeTongueText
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
	writetext RimeLakeStillAwakeText
	waitbutton
	closetext
	end

TrainerAgentBram:
	trainer AGENT, BRAM, EVENT_BEAT_AGENT_BRAM, AgentBramSeenText, AgentBramBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentBramAfterText
	waitbutton
	closetext
	end

RimeLakeNevermeltice:
	itemball NEVERMELTICE

RimeLakeBirdText:
	text "Frost covers the"
	line "machine, but it"
	cont "won't stop."

	para "The bird beats its"
	line "wings against the"
	cont "sound."
	done

RimeLakeSiphonText:
	text "<PLAYER> pulled"
	line "the plug of"
	cont "MERIDIAN's siphon."
	done

RimeLakeCalmText:
	text "The wind dropped."

	para "Snow fell once, as"
	line "slow as feathers."
	done

RimeLakeTongueText:
	text "<PLAYER> took the"
	line "tongue of the BELL"
	cont "OF ICE out of the"
	cont "machine!"
	done

RimeLakeStillAwakeText:
	text "The machine hums."
	line "It can't rest like"
	cont "this!"
	done

AgentBramSeenText:
	text "You crossed the"
	line "ice?! I need a"
	cont "wall! A steel one!"
	done

AgentBramBeatenText:
	text "Scrap metal…"
	done

AgentBramAfterText:
	text "It took me two"
	line "days to cross. I"
	cont "left my lunch on"
	cont "the other side."

	para "The bird is out in"
	line "the middle of the"
	cont "water. I can't"
	cont "swim."
	done

RimeLake_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events

	def_object_events
	object_event 27, 12, SPRITE_ICE_BIRD, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, RimeLakeBirdScript, EVENT_CALMED_RIME_BIRD
	object_event 28, 21, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerAgentBram, EVENT_STOPPED_TIDE_ENGINE
	object_event 16, 21, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, RimeLakeNevermeltice, EVENT_RIME_LAKE_NEVERMELTICE
