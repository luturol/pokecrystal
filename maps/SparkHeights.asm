	object_const_def
	const SPARKHEIGHTS_BIRD
	const SPARKHEIGHTS_AGENT
	const SPARKHEIGHTS_POKE_BALL

SparkHeights_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_TILES, SparkHeightsGatesCallback

SparkHeightsGatesCallback:
	scall SparkHeightsDrawGates
	endcallback

SparkHeightsBirdScript:
	opentext
	writetext SparkHeightsBirdText
	cry ZAPDOS
	waitbutton
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_GUARDIAN
	loadwildmon ZAPDOS, 48
	startbattle
	reloadmapafterbattle
	ifequal DRAW, .StillAwake
	opentext
	writetext SparkHeightsSiphonText
	waitbutton
	closetext
	playsound SFX_SHUT_DOWN_PC
	waitsfx
	pause 30
	opentext
	writetext SparkHeightsCalmText
	cry ZAPDOS
	waitbutton
	closetext
	playsound SFX_FLY
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear SPARKHEIGHTS_BIRD
	waitsfx
	special FadeInFromBlack
	opentext
	writetext SparkHeightsTongueText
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
	writetext SparkHeightsStillAwakeText
	waitbutton
	closetext
	end

TrainerAgentJorn:
	trainer AGENT, JORN, EVENT_BEAT_AGENT_JORN, AgentJornSeenText, AgentJornBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentJornAfterText
	waitbutton
	closetext
	end

SparkHeightsThunderstone:
	itemball THUNDERSTONE

SparkHeightsLeverA:
	opentext
	writetext SparkHeightsLeverAText
	yesorno
	iffalse SparkHeightsLeverLeave
	scall SparkHeightsToggleGate1
	scall SparkHeightsToggleGate2
	sjump SparkHeightsLeverPulled

SparkHeightsLeverB:
	opentext
	writetext SparkHeightsLeverBText
	yesorno
	iffalse SparkHeightsLeverLeave
	scall SparkHeightsToggleGate2
	scall SparkHeightsToggleGate3
	sjump SparkHeightsLeverPulled

SparkHeightsLeverC:
	opentext
	writetext SparkHeightsLeverCText
	yesorno
	iffalse SparkHeightsLeverLeave
	scall SparkHeightsToggleGate2
	sjump SparkHeightsLeverPulled

SparkHeightsLeverPulled:
	closetext
	playsound SFX_THUNDER
	earthquake 20
	scall SparkHeightsDrawGates
	refreshmap
	waitsfx
	end

SparkHeightsLeverLeave:
	closetext
	end

SparkHeightsToggleGate1:
	checkevent EVENT_SPARK_HEIGHTS_GATE_1
	iftrue .Clear
	setevent EVENT_SPARK_HEIGHTS_GATE_1
	end

.Clear:
	clearevent EVENT_SPARK_HEIGHTS_GATE_1
	end

SparkHeightsToggleGate2:
	checkevent EVENT_SPARK_HEIGHTS_GATE_2
	iftrue .Clear
	setevent EVENT_SPARK_HEIGHTS_GATE_2
	end

.Clear:
	clearevent EVENT_SPARK_HEIGHTS_GATE_2
	end

SparkHeightsToggleGate3:
	checkevent EVENT_SPARK_HEIGHTS_GATE_3
	iftrue .Clear
	setevent EVENT_SPARK_HEIGHTS_GATE_3
	end

.Clear:
	clearevent EVENT_SPARK_HEIGHTS_GATE_3
	end

SparkHeightsDrawGates:
; $38 is the ground and $94 the shutter
	checkevent EVENT_SPARK_HEIGHTS_GATE_1
	iftrue .Open1
	changeblock 18, 24, $94
	sjump .Gate2
.Open1:
	changeblock 18, 24, $38
.Gate2:
	checkevent EVENT_SPARK_HEIGHTS_GATE_2
	iffalse .Open2
	changeblock 32, 14, $94
	sjump .Gate3
.Open2:
	changeblock 32, 14, $38
.Gate3:
	checkevent EVENT_SPARK_HEIGHTS_GATE_3
	iftrue .Open3
	changeblock 42, 30, $94
	end
.Open3:
	changeblock 42, 30, $38
	end

SparkHeightsLeverAText:
	text "LEVER A"
	line "Shutters 1 and 2"

	para "Pull it?"
	done

SparkHeightsLeverBText:
	text "LEVER B"
	line "Shutters 2 and 3"

	para "Pull it?"
	done

SparkHeightsLeverCText:
	text "LEVER C"
	line "Shutter 2"

	para "Pull it?"
	done

SparkHeightsNote:
	jumptext SparkHeightsNoteText

SparkHeightsNoteText:
	text "A work order."

	para "'Output is down."
	line "Make it angrier.'"

	para "It's signed V."
	done

TrineLastSiphonText:
	text "That was the last"
	line "siphon. Far away,"
	cont "an alarm began to"
	cont "ring."
	done

SparkHeightsBirdText:
	text "Cables run from"
	line "the machine to"
	cont "the floor."

	para "With each spark,"
	line "the bird screams."
	done

SparkHeightsSiphonText:
	text "<PLAYER> pulled"
	line "the plug of"
	cont "MERIDIAN's siphon."
	done

SparkHeightsCalmText:
	text "The lights came"
	line "back, one by one."

	para "The bird shook its"
	line "feathers. They"
	cont "crackled, almost"
	cont "like a laugh."
	done

SparkHeightsTongueText:
	text "<PLAYER> took the"
	line "tongue of the BELL"
	cont "OF THUNDER out of"
	cont "the machine!"
	done

SparkHeightsStillAwakeText:
	text "The machine hums."
	line "It can't rest like"
	cont "this!"
	done

AgentJornSeenText:
	text "Who pulled that"
	line "lever?! I had it"
	cont "labeled!"

	para "Freeze!"
	done

AgentJornBeatenText:
	text "I'm melting!"
	done

AgentJornAfterText:
	text "Ice stops a storm"
	line "bird cold. That's"
	cont "why I'm on nights."

	para "…I miss my bed."
	done

SparkHeights_MapEvents:
	db 0, 0 ; filler

	def_warp_events

	def_coord_events

	def_bg_events
	bg_event  6, 17, BGEVENT_READ, SparkHeightsLeverA
	bg_event 10, 32, BGEVENT_READ, SparkHeightsLeverB
	bg_event 24, 10, BGEVENT_READ, SparkHeightsLeverC
	bg_event 38, 18, BGEVENT_READ, SparkHeightsNote

	def_object_events
	object_event 48, 18, SPRITE_THUNDER_BIRD, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, SparkHeightsBirdScript, EVENT_CALMED_SPARK_BIRD
	object_event 26, 22, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerAgentJorn, EVENT_STOPPED_TIDE_ENGINE
	object_event 37, 37, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, SparkHeightsThunderstone, EVENT_SPARK_HEIGHTS_THUNDERSTONE
