	object_const_def
	const MOUNTMORTAR1FOUTSIDE_POKE_BALL1
	const MOUNTMORTAR1FOUTSIDE_POKE_BALL2
	const MOUNTMORTAR1FOUTSIDE_RIVAL

MountMortar1FOutside_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, MountMortarRivalCallback

MountMortarRivalCallback:
; Phase 2.3: from Jasmine's badge until Team Rocket's hideout is cleared
	checkevent EVENT_BEAT_RIVAL_IN_MT_MORTAR
	iftrue .Hide
	checkevent EVENT_CLEARED_ROCKET_HIDEOUT
	iftrue .Hide
	checkflag ENGINE_MINERALBADGE
	iffalse .Hide
	clearevent EVENT_RIVAL_MT_MORTAR
	endcallback

.Hide:
	setevent EVENT_RIVAL_MT_MORTAR
	endcallback

MountMortarRivalScript:
	faceplayer
	opentext
	checkevent EVENT_MET_RIVAL_IN_MT_MORTAR
	iftrue .LostHere
	writetext MountMortarRivalText
	yesorno
	iftrue .Fight
.Refused:
	writetext MountMortarRivalRefusedText
	waitbutton
	closetext
	end

.LostHere:
	setevent EVENT_LOST_TO_RIVAL_IN_MT_MORTAR
	writetext MountMortarRivalAgainText
	yesorno
	iffalse .Refused
.Fight:
	writetext MountMortarRivalFightText
	waitbutton
	closetext
	farscall RivalSeesTeddiursaScript
	setevent EVENT_MET_RIVAL_IN_MT_MORTAR
	winlosstext MountMortarRivalWinText, MountMortarRivalLossText
	setlasttalked MOUNTMORTAR1FOUTSIDE_RIVAL
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .Totodile
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .Chikorita
	loadtrainer RIVAL1, RIVAL1_6_TOTODILE
	sjump .StartBattle

.Totodile:
	loadtrainer RIVAL1, RIVAL1_6_CHIKORITA
	sjump .StartBattle

.Chikorita:
	loadtrainer RIVAL1, RIVAL1_6_CYNDAQUIL
.StartBattle:
	startbattle
	dontrestartmapmusic
	reloadmapafterbattle
	setevent EVENT_BEAT_RIVAL_IN_MT_MORTAR
	playmusic MUSIC_RIVAL_AFTER
	opentext
	checkevent EVENT_LOST_TO_RIVAL_IN_MT_MORTAR
	iffalse .NeverLostHere
	writetext MountMortarRivalLostHereText
	promptbutton
.NeverLostHere:
	writetext MountMortarRivalAfterText
	waitbutton
	closetext
	farscall RivalTalksAboutTeddiursaScript
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear MOUNTMORTAR1FOUTSIDE_RIVAL
	waitsfx
	special FadeInFromBlack
	playmapmusic
	end

MountMortar1FOutsideEther:
	itemball ETHER

MountMortar1FOutsideRevive:
	itemball REVIVE

MountMortar1FOutsideHiddenHyperPotion:
	hiddenitem HYPER_POTION, EVENT_MOUNT_MORTAR_1F_OUTSIDE_HIDDEN_HYPER_POTION

MountMortarRivalText:
	text "Again! That was"
	line "too slow!"

	para "…Oh. It's you."

	para "We've been at it"
	line "since yesterday."

	para "They get to rest"
	line "when they win."

	para "You'll do."

	para "Battle me!"
	done

MountMortarRivalRefusedText:
	text "Ran out of nerve?"
	line "Figures."
	done

MountMortarRivalAgainText:
	text "Good, you came"
	line "back."

	para "They still haven't"
	line "rested. Ready?"
	done

MountMortarRivalFightText:
	text "Get up, all of"
	line "you! Now!"
	done

MountMortarRivalWinText:
	text "What? They can't"
	line "even stand?!"
	done

MountMortarRivalLossText:
	text "See that? They're"
	line "worn out, and you"
	cont "still lost."

	para "How sad is that?"
	done

MountMortarRivalLostHereText:
	text "You only won since"
	line "they're tired!"
	done

MountMortarRivalAfterText:
	text "Get up."

	para "…Get up!"

	para "<……> <……> <……>"

	para "…Fine. Ten"
	line "minutes."

	para "Not one more."
	done

MountMortar1FOutside_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3, 33, ROUTE_42, 3
	warp_event 17, 33, ROUTE_42, 4
	warp_event 37, 33, ROUTE_42, 5
	warp_event 17,  5, MOUNT_MORTAR_2F_INSIDE, 1
	warp_event 11, 21, MOUNT_MORTAR_1F_INSIDE, 1
	warp_event 29, 21, MOUNT_MORTAR_1F_INSIDE, 2
	warp_event 17, 29, MOUNT_MORTAR_B1F, 2
	warp_event  7, 13, MOUNT_MORTAR_1F_INSIDE, 3
	warp_event 33, 13, MOUNT_MORTAR_1F_INSIDE, 4

	def_coord_events

	def_bg_events
	bg_event 25, 22, BGEVENT_ITEM, MountMortar1FOutsideHiddenHyperPotion

	def_object_events
	object_event 13, 15, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, MountMortar1FOutsideEther, EVENT_MOUNT_MORTAR_1F_OUTSIDE_ETHER
	object_event 31, 18, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, MountMortar1FOutsideRevive, EVENT_MOUNT_MORTAR_1F_OUTSIDE_REVIVE
	object_event  6, 22, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, MountMortarRivalScript, EVENT_RIVAL_MT_MORTAR
