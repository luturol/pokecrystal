	object_const_def
	const TRINEISLES_JAMES
	const TRINEISLES_SHRINE_GUARD
	const TRINEISLES_STATION_GUARD
	const TRINEISLES_POKE_BALL

TrineIsles_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, TrineIslesGuardCallback

TrineIslesGuardCallback:
; the doors of the station lose their power with the third siphon
	checkevent EVENT_STOPPED_TIDE_ENGINE
	iftrue .Hide
	checkevent EVENT_CALMED_EMBER_BIRD
	iffalse .Show
	checkevent EVENT_CALMED_RIME_BIRD
	iffalse .Show
	checkevent EVENT_CALMED_SPARK_BIRD
	iffalse .Show
.Hide:
	setevent EVENT_MERIDIAN_STATION_GUARD
	endcallback

.Show:
	clearevent EVENT_MERIDIAN_STATION_GUARD
	endcallback

TrineIslesShrineGuardScript:
	jumptextfaceplayer TrineIslesShrineGuardText

TrineIslesStationGuardScript:
	jumptextfaceplayer TrineIslesStationGuardText

TrineIslesSign:
	jumptext TrineIslesSignText

TrineIslesRareCandy:
	itemball RARE_CANDY

TrineIslesShrineGuardText:
	text "MERIDIAN property."
	line "The old shrine is"
	cont "closed."

	para "While the ENGINE"
	line "runs at our"
	cont "station, nobody"
	cont "rings anything."
	done

TrineIslesStationGuardText:
	text "This is MERIDIAN's"
	line "weather station."

	para "Three siphons feed"
	line "these doors. They"
	cont "open for staff."

	para "…Why are you"
	line "smiling?"
	done

TrineIslesSignText:
	text "TRINE ISLES"

	para "Three birds, three"
	line "bells, one sea"
	done

TrineIsles_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 24, 19, TIDE_SHRINE, 1
	warp_event 17, 25, TRINE_HOUSE, 1
	warp_event 41, 37, MERIDIAN_STATION, 1

	def_coord_events

	def_bg_events
	bg_event 28, 35, BGEVENT_READ, TrineIslesSign

	def_object_events
	object_event 25, 42, SPRITE_SAILOR, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, TrineIslesJamesScript, -1
	object_event 24, 20, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, TrineIslesShrineGuardScript, EVENT_STOPPED_TIDE_ENGINE
	object_event 41, 38, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, TrineIslesStationGuardScript, EVENT_MERIDIAN_STATION_GUARD
	object_event 28, 12, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, TrineIslesRareCandy, EVENT_TRINE_ISLES_RARE_CANDY
