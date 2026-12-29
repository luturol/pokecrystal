	object_const_def
	const CELADONHIDEOUTB1F_ROCKET1
	const CELADONHIDEOUTB1F_ROCKET_GIRL
	const CELADONHIDEOUTB1F_ROCKET2
	const CELADONHIDEOUTB1F_POKE_BALL

CeladonHideoutB1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CeladonHideoutB1FRocketsCallback
	callback MAPCALLBACK_TILES, CeladonHideoutB1FDoorsCallback

CeladonHideoutB1FRocketsCallback:
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .Hide
	clearevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

.Hide:
	setevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

CeladonHideoutB1FDoorsCallback:
	scall CeladonHideoutB1FDoorsScript
	endcallback

CeladonHideoutB1FDoorsScript:
; Switch 1, by the stairs: off opens the east room, on opens the south room.
; Switch 2, in the east room: on opens the way down. Leaving to the Game Corner
; turns both off. Nobody can be locked in: switch 1 is on the way out of both.
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .AllOpen
	checkevent EVENT_CELADON_HIDEOUT_SWITCH_1
	iftrue .South
	changeblock 8, 4, $07 ; floor
	changeblock 4, 8, $36 ; wall
	sjump .Second

.South:
	changeblock 8, 4, $22 ; wall
	changeblock 4, 8, $07 ; floor
.Second:
	checkevent EVENT_CELADON_HIDEOUT_SWITCH_2
	iftrue .Down
	changeblock 12, 12, $22 ; wall
	end

.AllOpen:
	changeblock 8, 4, $07 ; floor
	changeblock 4, 8, $07 ; floor
.Down:
	changeblock 12, 12, $07 ; floor
	end

CeladonHideoutB1FSwitch1:
	opentext
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .Stuck
	writetext HideoutSwitchText
	yesorno
	iffalse .No
	checkevent EVENT_CELADON_HIDEOUT_SWITCH_1
	iftrue .Off
	setevent EVENT_CELADON_HIDEOUT_SWITCH_1
	sjump .Pressed

.Off:
	clearevent EVENT_CELADON_HIDEOUT_SWITCH_1
.Pressed:
	playsound SFX_ENTER_DOOR
	scall CeladonHideoutB1FDoorsScript
	refreshmap
	waitsfx
	writetext HideoutSwitchDoneText
	waitbutton
.No:
	closetext
	end

.Stuck:
	writetext HideoutSwitchOffText
	waitbutton
	closetext
	end

CeladonHideoutB1FSwitch2:
	opentext
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .Stuck
	writetext HideoutSwitchText
	yesorno
	iffalse .No
	checkevent EVENT_CELADON_HIDEOUT_SWITCH_2
	iftrue .Off
	setevent EVENT_CELADON_HIDEOUT_SWITCH_2
	sjump .Pressed

.Off:
	clearevent EVENT_CELADON_HIDEOUT_SWITCH_2
.Pressed:
	playsound SFX_ENTER_DOOR
	scall CeladonHideoutB1FDoorsScript
	refreshmap
	waitsfx
	writetext HideoutSwitchDoneText
	waitbutton
.No:
	closetext
	end

.Stuck:
	writetext HideoutSwitchOffText
	waitbutton
	closetext
	end

TrainerGruntM35:
	trainer GRUNTM, GRUNTM_35, EVENT_BEAT_ROCKET_GRUNTM_35, GruntM35SeenText, GruntM35BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntM35AfterText
	waitbutton
	closetext
	end

TrainerGruntF8:
	trainer GRUNTF, GRUNTF_8, EVENT_BEAT_ROCKET_GRUNTF_8, GruntF8SeenText, GruntF8BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntF8AfterText
	waitbutton
	closetext
	end

TrainerGruntM36:
	trainer GRUNTM, GRUNTM_36, EVENT_BEAT_ROCKET_GRUNTM_36, GruntM36SeenText, GruntM36BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntM36AfterText
	waitbutton
	closetext
	end

CeladonHideoutB1FMaxElixer:
	itemball MAX_ELIXER

GruntM35SeenText:
	text "Hey! The arcade is"
	line "upstairs!"
	done

GruntM35BeatenText:
	text "Insert coin to"
	line "continue…"
	done

GruntM35AfterText:
	text "The doors down"
	line "here? Two switch-"
	cont "es. One in here."

	para "Find the other."
	done

GruntF8SeenText:
	text "I just finished"
	line "cleaning in here!"
	done

GruntF8BeatenText:
	text "Mop it up your-"
	line "self!"
	done

GruntF8AfterText:
	text "Three years I had"
	line "a flower shop."

	para "I miss the smell."
	done

GruntM36SeenText:
	text "You got past the"
	line "doors? Then I'll"
	cont "have to do!"
	done

GruntM36BeatenText:
	text "I didn't do…"
	done

GruntM36AfterText:
	text "I was here the"
	line "first time, too."

	para "A boy with a cap."
	line "I still check the"
	cont "stairs."
	done

HideoutSwitchText:
	text "It's a switch."
	line "Press it?"
	done

HideoutSwitchDoneText:
	text "Somewhere, a door"
	line "moved!"
	done

HideoutSwitchOffText:
	text "The switch doesn't"
	line "move anymore."
	done

CeladonHideoutB1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  2, CELADON_GAME_CORNER, 3
	warp_event 17, 10, CELADON_HIDEOUT_B2F, 1

	def_coord_events

	def_bg_events
	bg_event  2,  6, BGEVENT_READ, CeladonHideoutB1FSwitch1
	bg_event  3,  6, BGEVENT_READ, CeladonHideoutB1FSwitch1
	bg_event 16,  2, BGEVENT_READ, CeladonHideoutB1FSwitch2
	bg_event 17,  2, BGEVENT_READ, CeladonHideoutB1FSwitch2

	def_object_events
	object_event  6,  5, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerGruntM35, EVENT_CELADON_HIDEOUT_ROCKETS
	object_event 12,  5, SPRITE_ROCKET_GIRL, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 2, TrainerGruntF8, EVENT_CELADON_HIDEOUT_ROCKETS
	object_event 11, 14, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 5, TrainerGruntM36, EVENT_CELADON_HIDEOUT_ROCKETS
	object_event 18,  6, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeladonHideoutB1FMaxElixer, EVENT_CELADON_HIDEOUT_MAX_ELIXER
