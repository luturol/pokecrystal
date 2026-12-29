	object_const_def
	const TOHJOFALLS_POKE_BALL
	const TOHJOFALLS_GIOVANNI

TohjoFalls_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, TohjoFallsGiovanniCallback

TohjoFallsGiovanniCallback:
; Phase 2.9: after his headquarters are empty, until they meet
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iffalse .Hide
	checkevent EVENT_MET_GIOVANNI
	iftrue .Hide
	clearevent EVENT_TOHJO_FALLS_GIOVANNI
	endcallback

.Hide:
	setevent EVENT_TOHJO_FALLS_GIOVANNI
	endcallback

TohjoFallsGiovanniScript:
	farsjump TohjoGiovanniScript

TohjoFallsMoonStone:
	itemball MOON_STONE

TohjoFalls_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 13, 15, ROUTE_27, 2
	warp_event 25, 15, ROUTE_27, 3

	def_coord_events

	def_bg_events

	def_object_events
	object_event  2,  6, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, TohjoFallsMoonStone, EVENT_TOHJO_FALLS_MOON_STONE
	object_event 14,  7, SPRITE_GIOVANNI, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, TohjoFallsGiovanniScript, EVENT_TOHJO_FALLS_GIOVANNI
