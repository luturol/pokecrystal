	object_const_def
	const REDSHOUSE2F_BLUE

RedsHouse2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, RedsHouse2FBlueCallback

RedsHouse2FBlueCallback:
; Phase 2.5: once, after his badge. His gym always has him.
	checkevent EVENT_TALKED_TO_BLUE_IN_REDS_ROOM
	iftrue .Hide
	checkflag ENGINE_EARTHBADGE
	iffalse .Hide
	clearevent EVENT_BLUE_REDS_ROOM
	endcallback

.Hide:
	setevent EVENT_BLUE_REDS_ROOM
	endcallback

RedsHouse2FBlueScript:
	faceplayer
	farscall BlueInRedsRoomScript
	playsound SFX_WARP_TO
	applymovement REDSHOUSE2F_BLUE, RedsHouse2FBlueTeleport
	disappear REDSHOUSE2F_BLUE
	end

RedsHouse2FBlueTeleport:
	teleport_from
	step_end

RedsHouse2FN64Script:
	jumptext RedsHouse2FN64Text

RedsHouse2FPCScript:
	jumptext RedsHouse2FPCText

RedsHouse2FN64Text:
	text "<PLAYER> played the"
	line "N64."

	para "Better get going--"
	line "no time to lose!"
	done

RedsHouse2FPCText:
	text "It looks like it"
	line "hasn't been used"
	cont "in a long time…"
	done

RedsHouse2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  7,  0, REDS_HOUSE_1F, 3

	def_coord_events

	def_bg_events
	bg_event  3,  5, BGEVENT_READ, RedsHouse2FN64Script
	bg_event  0,  1, BGEVENT_READ, RedsHouse2FPCScript

	def_object_events
	object_event  4,  6, SPRITE_BLUE, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, RedsHouse2FBlueScript, EVENT_BLUE_REDS_ROOM
