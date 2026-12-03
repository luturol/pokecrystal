	object_const_def

SeafoamIslandsB3F_MapScripts:
	def_scene_scripts

	def_callbacks

SeafoamIslandsB3FCurrentScript:
	; the strong current drags you down to B4F, as in Red
	warp SEAFOAM_ISLANDS_B4F, 20, 17
	end

SeafoamIslandsB3F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  5, 12, SEAFOAM_ISLANDS_B2F, 2
	warp_event  8,  6, SEAFOAM_ISLANDS_B4F, 1
	warp_event 25,  4, SEAFOAM_ISLANDS_B4F, 2
	warp_event 25,  3, SEAFOAM_ISLANDS_B2F, 5
	warp_event 25, 14, SEAFOAM_ISLANDS_B2F, 7

	def_coord_events
	coord_event 20, 17, SCENE_ALWAYS, SeafoamIslandsB3FCurrentScript
	coord_event 21, 17, SCENE_ALWAYS, SeafoamIslandsB3FCurrentScript

	def_bg_events

	def_object_events
