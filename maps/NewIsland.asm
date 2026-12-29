	object_const_def
	const NEWISLAND_FERRYMAN
	const NEWISLAND_LAPRAS
	const NEWISLAND_POKE_BALL

NewIsland_MapScripts:
	def_scene_scripts

	def_callbacks

NewIslandFerrymanScript:
	faceplayer
	opentext
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Calm
	writetext NewIslandFerrymanText
	sjump .Ask

.Calm:
	writetext NewIslandFerrymanCalmText
.Ask:
	yesorno
	iffalse .No
	writetext FerrymanLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	waitsfx
	playsound SFX_THUNDER
	waitsfx
	warp VERMILION_PORT, 14, 10
	end

.No:
	writetext NewIslandFerrymanWaitsText
	waitbutton
	closetext
	end

NewIslandLaprasScript:
	opentext
	writetext FerryLaprasText
	cry LAPRAS
	waitbutton
	closetext
	end

NewIslandPPUp:
	itemball PP_UP

NewIslandFerrymanText:
	text "I'll wait here."
	line "She won't leave"
	cont "without you, and I"
	cont "can't row a LAPRAS."

	para "Back to VERMILION?"
	done

NewIslandFerrymanCalmText:
	text "Those three came"
	line "down white as"
	cont "sails. We took"
	cont "them home."

	para "And look up. I can"
	line "see a star!"

	para "Back to VERMILION?"
	done

NewIslandFerrymanWaitsText:
	text "Take your time."
	line "Mind the edge."
	done

NewIsland_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  7,  9, NEW_ISLAND_1F, 1

	def_coord_events

	def_bg_events

	def_object_events
	object_event 10, 17, SPRITE_FISHING_GURU, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, NewIslandFerrymanScript, -1
	object_event 12, 16, SPRITE_BIG_LAPRAS, SPRITEMOVEDATA_BIGDOLLSYM, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, NewIslandLaprasScript, -1
	object_event 17,  4, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, NewIslandPPUp, EVENT_NEW_ISLAND_PP_UP
