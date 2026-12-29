	object_const_def
	const LAVENDERSPEECHHOUSE_POKEFAN_F
	const LAVENDERSPEECHHOUSE_MAIL_CARRIER
	const LAVENDERSPEECHHOUSE_DR_HALE

LavenderSpeechHouse_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, LavenderSpeechHouseCarrierCallback

LavenderSpeechHouseCarrierCallback:
; Phase 2.7: she only comes while the wife talks
	setevent EVENT_LAVENDER_MAIL_CARRIER
; Phase 2.8: her husband is home
	checkevent EVENT_RESCUED_DR_HALE
	iffalse .NotHome
	clearevent EVENT_LAVENDER_DR_HALE
	endcallback

.NotHome:
	setevent EVENT_LAVENDER_DR_HALE
	endcallback

LavenderSpeechHouseDrHaleScript:
	faceplayer
	opentext
	farsjump LavenderHaleHomeScript

LavenderSpeechHousePokefanFScript:
	faceplayer
	opentext
	checkevent EVENT_RESCUED_DR_HALE
	iftrue .Home
	checkevent EVENT_FOUND_CLUE_LETTERS
	iftrue .Waiting
	checkevent EVENT_STARTED_ROCKET_INVESTIGATION
	iftrue .Letters
	writetext LavenderSpeechHousePokefanFText
	waitbutton
	closetext
	end

.Home:
	farsjump LavenderWifeHomeScript

.Waiting:
	farsjump LavenderWifeWaitingScript

.Letters:
	farscall LavenderWifeBeforeScript
	winlosstext LavenderCarrierWinText, 0
	loadtrainer GRUNTF, GRUNTF_6
	startbattle
	reloadmapafterbattle
	farsjump LavenderCarrierAfterScript

LavenderCarrierWinText:
	text "Return to sender!"
	done

LavenderSpeechHouseBookshelf:
	jumpstd PictureBookshelfScript

LavenderSpeechHousePokefanFText:
	text "LAVENDER is a"
	line "tiny, quiet town"

	para "at the foot of the"
	line "mountains."

	para "It's gotten a bit"
	line "busier since the"

	para "RADIO TOWER was"
	line "built."
	done

LavenderSpeechHouse_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, LAVENDER_TOWN, 3
	warp_event  3,  7, LAVENDER_TOWN, 3

	def_coord_events

	def_bg_events
	bg_event  0,  1, BGEVENT_READ, LavenderSpeechHouseBookshelf
	bg_event  1,  1, BGEVENT_READ, LavenderSpeechHouseBookshelf

	def_object_events
	object_event  2,  3, SPRITE_POKEFAN_F, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, LavenderSpeechHousePokefanFScript, -1
	object_event  2,  6, SPRITE_LASS, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, ObjectEvent, EVENT_LAVENDER_MAIL_CARRIER
	object_event  5,  3, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, LavenderSpeechHouseDrHaleScript, EVENT_LAVENDER_DR_HALE
