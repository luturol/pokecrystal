	object_const_def
	const CERULEANCAVEB1F_ULTRA_BALL
	const CERULEANCAVEB1F_MAX_REVIVE
	const CERULEANCAVEB1F_MEWTWO

CeruleanCaveB1F_MapScripts:
	def_scene_scripts

	def_callbacks

CeruleanCaveB1FMewtwo:
	faceplayer
	opentext
	writetext CeruleanCaveB1FMewtwoText
	cry MEWTWO
	pause 15
	closetext
	loadwildmon MEWTWO, 70
	startbattle
	reloadmapafterbattle
	special CheckCaughtCelebi
	iffalse .NotCaught
	setevent EVENT_FOUGHT_MEWTWO
	disappear CERULEANCAVEB1F_MEWTWO
.NotCaught:
	end

CeruleanCaveB1FMewtwoText:
	text "Mew!"
	done

CeruleanCaveB1FUltraBall:
	itemball ULTRA_BALL

CeruleanCaveB1FMaxRevive:
	itemball MAX_REVIVE

CeruleanCaveB1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  6, CERULEAN_CAVE_1F, 9

	def_coord_events

	def_bg_events

	def_object_events
	object_event 16,  9, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeruleanCaveB1FUltraBall, EVENT_CERULEAN_CAVE_B1F_ULTRA_BALL
	object_event 18,  1, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeruleanCaveB1FMaxRevive, EVENT_CERULEAN_CAVE_B1F_MAX_REVIVE
	object_event 27, 13, SPRITE_MONSTER, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, CeruleanCaveB1FMewtwo, EVENT_FOUGHT_MEWTWO
