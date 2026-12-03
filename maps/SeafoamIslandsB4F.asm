	object_const_def
	const SEAFOAMISLANDSB4F_ARTICUNO

SeafoamIslandsB4F_MapScripts:
	def_scene_scripts

	def_callbacks

SeafoamIslandsB4FArticuno:
	faceplayer
	opentext
	writetext SeafoamIslandsB4FArticunoText
	cry ARTICUNO
	pause 15
	closetext
	loadwildmon ARTICUNO, 50
	startbattle
	reloadmapafterbattle
	special CheckCaughtCelebi
	iffalse .NotCaught
	setevent EVENT_FOUGHT_ARTICUNO
	disappear SEAFOAMISLANDSB4F_ARTICUNO
.NotCaught:
	end

SeafoamIslandsB4FArticunoText:
	text "Gyaoo!"
	done

SeafoamIslandsB4F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 11,  7, SEAFOAM_ISLANDS_B3F, 2
	warp_event 25,  4, SEAFOAM_ISLANDS_B3F, 3

	def_coord_events

	def_bg_events

	def_object_events
	object_event  6,  1, SPRITE_BIRD, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, SeafoamIslandsB4FArticuno, EVENT_FOUGHT_ARTICUNO
