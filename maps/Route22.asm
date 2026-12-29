	object_const_def
	const ROUTE22_BLUE

Route22_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, Route22BlueCallback

Route22BlueCallback:
; Phase 2.5: once, after his badge. His gym always has him.
	checkevent EVENT_TALKED_TO_BLUE_ON_ROUTE_22
	iftrue .Hide
	checkflag ENGINE_EARTHBADGE
	iffalse .Hide
	clearevent EVENT_BLUE_ROUTE_22
	endcallback

.Hide:
	setevent EVENT_BLUE_ROUTE_22
	endcallback

Route22BlueScript:
	faceplayer
	farscall BlueOnRoute22Script
	playsound SFX_WARP_TO
	applymovement ROUTE22_BLUE, Route22BlueTeleport
	disappear ROUTE22_BLUE
	end

Route22BlueTeleport:
	teleport_from
	step_end

VictoryRoadEntranceSign:
	jumptext VictoryRoadEntranceSignText

VictoryRoadEntranceSignText:
	text "#MON LEAGUE"

	para "VICTORY ROAD"
	line "ENTRANCE"
	done

Route22_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 13,  5, VICTORY_ROAD_GATE, 1

	def_coord_events

	def_bg_events
	bg_event 15,  7, BGEVENT_READ, VictoryRoadEntranceSign

	def_object_events
	object_event 12, 10, SPRITE_BLUE, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, Route22BlueScript, EVENT_BLUE_ROUTE_22
