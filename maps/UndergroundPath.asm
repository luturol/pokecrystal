	object_const_def
	const UNDERGROUNDPATH_RIVAL
	const UNDERGROUNDPATH_ROCKET
	const UNDERGROUNDPATH_GROWLITHE

UndergroundPath_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, UndergroundPathRivalCallback

UndergroundPathRivalCallback:
; Phase 2.3: after his battle in Mt. Moon
	checkevent EVENT_RIVAL_DEFENDED_GROWLITHE
	iftrue .Hide
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iffalse .Hide
	clearevent EVENT_RIVAL_UNDERGROUND_PATH
	endcallback

.Hide:
	setevent EVENT_RIVAL_UNDERGROUND_PATH
	endcallback

UndergroundPathRivalScript:
	opentext
	writetext UndergroundPathRocketKickedText
	promptbutton
	writetext UndergroundPathRivalBitText
	promptbutton
	writetext UndergroundPathRocketWeakText
	waitbutton
	closetext
	pause 30
	opentext
	writetext UndergroundPathRivalTalkedLikeThatText
	promptbutton
	writetext UndergroundPathRocketForgetItText
	waitbutton
	closetext
; everyone leaves away from the player
	readvar VAR_FACING
	ifequal DOWN, .Down
	applymovement UNDERGROUNDPATH_ROCKET, UndergroundPathRunUpMovement
	disappear UNDERGROUNDPATH_ROCKET
	scall .Talk
	applymovement UNDERGROUNDPATH_RIVAL, UndergroundPathWalkUpMovement
	disappear UNDERGROUNDPATH_RIVAL
	cry GROWLITHE
	applymovement UNDERGROUNDPATH_GROWLITHE, UndergroundPathRunUpMovement
	sjump .Finish

.Down:
	applymovement UNDERGROUNDPATH_ROCKET, UndergroundPathRunDownMovement
	disappear UNDERGROUNDPATH_ROCKET
	scall .Talk
	applymovement UNDERGROUNDPATH_RIVAL, UndergroundPathWalkDownMovement
	disappear UNDERGROUNDPATH_RIVAL
	cry GROWLITHE
	applymovement UNDERGROUNDPATH_GROWLITHE, UndergroundPathRunDownMovement
.Finish:
	disappear UNDERGROUNDPATH_GROWLITHE
	setevent EVENT_RIVAL_DEFENDED_GROWLITHE
	end

.Talk:
	turnobject UNDERGROUNDPATH_RIVAL, LEFT
	pause 15
	cry GROWLITHE
	opentext
	writetext UndergroundPathRivalInMyWayText
	waitbutton
	closetext
	showemote EMOTE_SHOCK, UNDERGROUNDPATH_RIVAL, 15
	opentext
	writetext UndergroundPathRivalHowLongText
	waitbutton
	closetext
	end

UndergroundPathRunUpMovement:
	big_step UP
	big_step UP
	big_step UP
	big_step UP
	big_step UP
	big_step UP
	step_end

UndergroundPathRunDownMovement:
	big_step DOWN
	big_step DOWN
	big_step DOWN
	big_step DOWN
	big_step DOWN
	big_step DOWN
	step_end

UndergroundPathWalkUpMovement:
	step UP
	step UP
	step UP
	step UP
	step UP
	step UP
	step_end

UndergroundPathWalkDownMovement:
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step_end

UndergroundPathHiddenFullRestore:
	hiddenitem FULL_RESTORE, EVENT_UNDERGROUND_PATH_HIDDEN_FULL_RESTORE

UndergroundPathHiddenXSpecial:
	hiddenitem X_SPECIAL, EVENT_UNDERGROUND_PATH_HIDDEN_X_SPECIAL

UndergroundPathRocketKickedText:
	text "ROCKET: Move it,"
	line "kid! That GROWL-"
	cont "ITHE bit me!"
	done

UndergroundPathRivalBitText:
	text "<RIVAL>: You"
	line "kicked it first."
	done

UndergroundPathRocketWeakText:
	text "ROCKET: So what?"
	line "It's weak! It's no"
	cont "use to anybody!"
	done

UndergroundPathRivalTalkedLikeThatText:
	text "<RIVAL>: <……>"

	para "I used to say"
	line "things like that."

	para "It sounds a lot"
	line "worse from here."
	done

UndergroundPathRocketForgetItText:
	text "ROCKET: First we"
	line "disband, now I get"
	cont "this brat…"

	para "Keep the mutt!"
	done

UndergroundPathRivalInMyWayText:
	text "<RIVAL>: …You can"
	line "go now. Shoo."
	done

UndergroundPathRivalHowLongText:
	text "<RIVAL>: How long"
	line "were you there?!"

	para "He was in my way."
	line "That's all."

	para "…And you, stop"
	line "following me!"
	done

UndergroundPath_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  2, ROUTE_5_UNDERGROUND_PATH_ENTRANCE, 3
	warp_event  3, 24, ROUTE_6_UNDERGROUND_PATH_ENTRANCE, 3

	def_coord_events

	def_bg_events
	bg_event  3,  9, BGEVENT_ITEM, UndergroundPathHiddenFullRestore
	bg_event  1, 19, BGEVENT_ITEM, UndergroundPathHiddenXSpecial

	def_object_events
	object_event  2, 12, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, UndergroundPathRivalScript, EVENT_RIVAL_UNDERGROUND_PATH
	object_event  3, 12, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, UndergroundPathRivalScript, EVENT_RIVAL_UNDERGROUND_PATH
	object_event  1, 12, SPRITE_GROWLITHE, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, UndergroundPathRivalScript, EVENT_RIVAL_UNDERGROUND_PATH
