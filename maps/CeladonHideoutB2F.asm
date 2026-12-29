	object_const_def
	const CELADONHIDEOUTB2F_ROCKET_GIRL
	const CELADONHIDEOUTB2F_EXECUTIVE
	const CELADONHIDEOUTB2F_POKE_BALL

CeladonHideoutB2F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CeladonHideoutB2FRocketsCallback

CeladonHideoutB2FRocketsCallback:
	checkevent EVENT_BEAT_HIDEOUT_EXECUTIVEF
	iftrue .Beaten
	clearevent EVENT_CELADON_HIDEOUT_EXECUTIVEF
	sjump .Rockets

.Beaten:
	setevent EVENT_CELADON_HIDEOUT_EXECUTIVEF
.Rockets:
	checkevent EVENT_CLEARED_CELADON_HIDEOUT
	iftrue .Hide
	clearevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

.Hide:
	setevent EVENT_CELADON_HIDEOUT_ROCKETS
	endcallback

TrainerGruntF9:
	trainer GRUNTF, GRUNTF_9, EVENT_BEAT_ROCKET_GRUNTF_9, GruntF9SeenText, GruntF9BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntF9AfterText
	waitbutton
	closetext
	end

CeladonHideoutB2FExecutiveStopsScript:
; on both steps of the only way to the stairs
	checkevent EVENT_BEAT_HIDEOUT_EXECUTIVEF
	iftrue .Done
	playmusic MUSIC_ROCKET_ENCOUNTER
	showemote EMOTE_SHOCK, CELADONHIDEOUTB2F_EXECUTIVE, 15
	turnobject PLAYER, LEFT
	sjump CeladonHideoutB2FExecutiveScript

.Done:
	end

CeladonHideoutB2FExecutiveScript:
	opentext
	writetext HideoutExecutiveFText
	waitbutton
	closetext
	winlosstext HideoutExecutiveFWinText, 0
	loadtrainer EXECUTIVEF, EXECUTIVEF_4
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_HIDEOUT_EXECUTIVEF
	opentext
	writetext HideoutExecutiveFAfterText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONHIDEOUTB2F_EXECUTIVE
	waitsfx
	special FadeInFromBlack
	special RestartMapMusic
	end

CeladonHideoutB2FCarbos:
	itemball CARBOS

CeladonHideoutB2FBeds:
	jumptext HideoutBedsText

GruntF9SeenText:
	text "The kitchen's that"
	line "way. You're not"
	cont "the cook?!"
	done

GruntF9BeatenText:
	text "I'm so hungry…"
	done

GruntF9AfterText:
	text "There are beds for"
	line "forty. We're nine."

	para "He says that more"
	line "will come."
	done

HideoutExecutiveFText:
	text "You again. I had"
	line "the uniform washed"
	cont "for this."

	para "Do you know why we"
	line "came back?"

	para "Because he asked."
	line "Nobody else ever"
	cont "did."
	done

HideoutExecutiveFWinText:
	text "I just had it"
	line "washed!"
	done

HideoutExecutiveFAfterText:
	text "He's not here. He"
	line "never was."

	para "It's only a voice."
	line "We did all this"
	cont "for a voice…"
	done

HideoutBedsText:
	text "Rows of beds. Most"
	line "were never slept"
	cont "in."
	done

CeladonHideoutB2F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 17,  2, CELADON_HIDEOUT_B1F, 2
	warp_event  3, 10, CELADON_HIDEOUT_B3F, 1

	def_coord_events
	coord_event  7, 12, -1, CeladonHideoutB2FExecutiveStopsScript
	coord_event  7, 13, -1, CeladonHideoutB2FExecutiveStopsScript

	def_bg_events
	bg_event  2,  4, BGEVENT_READ, CeladonHideoutB2FBeds
	bg_event  3,  4, BGEVENT_READ, CeladonHideoutB2FBeds

	def_object_events
	object_event 12,  6, SPRITE_ROCKET_GIRL, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 2, TrainerGruntF9, EVENT_CELADON_HIDEOUT_ROCKETS
	object_event  4, 12, SPRITE_ROCKET_GIRL, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonHideoutB2FExecutiveScript, EVENT_CELADON_HIDEOUT_EXECUTIVEF
	object_event  1,  2, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CeladonHideoutB2FCarbos, EVENT_CELADON_HIDEOUT_CARBOS
