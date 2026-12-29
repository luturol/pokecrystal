	object_const_def
	const CELADONHIDEOUTB3F_EXECUTIVE
	const CELADONHIDEOUTB3F_GREEN
	const CELADONHIDEOUTB3F_POKE_BALL
	const CELADONHIDEOUTB3F_GIOVANNI
	const CELADONHIDEOUTB3F_RIVAL
	const CELADONHIDEOUTB3F_MASTER_BALL

CeladonHideoutB3F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CeladonHideoutB3FRocketsCallback

CeladonHideoutB3FRocketsCallback:
	setevent EVENT_CELADON_HIDEOUT_GREEN
; Phase 2.9: Giovanni waits here after Tohjo Falls, and the rival stays until he is beaten
	setevent EVENT_CELADON_HIDEOUT_GIOVANNI
	setevent EVENT_CELADON_HIDEOUT_RIVAL
	checkevent EVENT_BEAT_GIOVANNI
	iftrue .Rockets
	setevent EVENT_CELADON_HIDEOUT_MASTER_BALL
	checkevent EVENT_MET_GIOVANNI
	iffalse .Rockets
	clearevent EVENT_CELADON_HIDEOUT_GIOVANNI
	checkevent EVENT_CONFRONTED_GIOVANNI
	iffalse .Rockets
	clearevent EVENT_CELADON_HIDEOUT_RIVAL
.Rockets:
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .Hide
	clearevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

.Hide:
	setevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

CeladonHideoutB3FExecutiveScript:
	faceplayer
	opentext
	writetext HideoutBossText
	waitbutton
	closetext
	winlosstext HideoutBossWinText, 0
	loadtrainer EXECUTIVEM, EXECUTIVEM_5
	startbattle
	reloadmapafterbattle
	opentext
	writetext HideoutBossAfterText
	waitbutton
	closetext
	sjump HideoutVoiceScript

CeladonHideoutB3FRivalScript:
	jumptextfaceplayer OfficeAgainHealedText

CeladonHideoutB3FNugget:
	itemball NUGGET

CeladonHideoutB3FMasterBall:
	itemball MASTER_BALL

CeladonHideoutB3FDesk:
	jumptext HideoutDeskText

CeladonHideoutB3FDesk2:
	sjump OfficePhotoScript

CeladonHideoutB3FBooks:
	jumptext HideoutBooksText

HideoutBossText:
	text "You remember me."
	line "RADIO TOWER, fifth"
	cont "floor."

	para "I disbanded TEAM"
	line "ROCKET with my own"
	cont "mouth that day."

	para "A month later, the"
	line "phone rang."

	para "'You were tired.'"
	line "'I'm not.' That's"
	cont "all he said."

	para "I won't fail him"
	line "twice!"
	done

HideoutBossWinText:
	text "Twice…"
	done

HideoutBossAfterText:
	text "Sir… I failed."
	line "I failed again."
	done

HideoutDeskText:
	text "A map of KANTO. A"
	line "ring is drawn in"
	cont "the open sea."
	done

HideoutDesk2Text:
	text "An old photograph:"
	line "a red-haired boy,"
	cont "about seven."

	para "It lies face down."
	done

HideoutBooksText:
	text "'VIRIDIAN GYM: all"
	line "the challengers'"

	para "Every page is the"
	line "same, up to one"
	cont "name. Then blank."
	done

CeladonHideoutB3F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3, 10, CELADON_HIDEOUT_B2F, 2

	def_coord_events

	def_bg_events
	bg_event  6,  3, BGEVENT_READ, CeladonHideoutB3FDesk
	bg_event  7,  3, BGEVENT_READ, CeladonHideoutB3FDesk
	bg_event  8,  3, BGEVENT_READ, CeladonHideoutB3FDesk2
	bg_event  9,  3, BGEVENT_READ, CeladonHideoutB3FDesk2
	bg_event  4,  3, BGEVENT_READ, CeladonHideoutB3FBooks
	bg_event  5,  3, BGEVENT_READ, CeladonHideoutB3FBooks
	bg_event 10,  3, BGEVENT_READ, CeladonHideoutB3FBooks
	bg_event 11,  3, BGEVENT_READ, CeladonHideoutB3FBooks

	def_object_events
	object_event  7,  5, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonHideoutB3FExecutiveScript, EVENT_CELADON_HIDEOUT_ROCKETS
	object_event  7,  9, SPRITE_GREEN, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, ObjectEvent, EVENT_CELADON_HIDEOUT_GREEN
	object_event 14, 12, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeladonHideoutB3FNugget, EVENT_CELADON_HIDEOUT_NUGGET
	object_event  7,  5, SPRITE_GIOVANNI, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, OfficeGiovanniScript, EVENT_CELADON_HIDEOUT_GIOVANNI
	object_event  9,  5, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonHideoutB3FRivalScript, EVENT_CELADON_HIDEOUT_RIVAL
	object_event  7,  5, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeladonHideoutB3FMasterBall, EVENT_CELADON_HIDEOUT_MASTER_BALL
