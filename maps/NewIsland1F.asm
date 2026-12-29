	object_const_def
	const NEWISLAND1F_GAVIN
	const NEWISLAND1F_NAOMI
	const NEWISLAND1F_ELIAS
	const NEWISLAND1F_POKE_BALL

NewIsland1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIsland1FTrainersCallback
	callback MAPCALLBACK_TILES, NewIsland1FStairsCallback

NewIsland1FTrainersCallback:
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Hide
	clearevent EVENT_NEW_ISLAND_TRAINERS
	endcallback

.Hide:
	setevent EVENT_NEW_ISLAND_TRAINERS
	endcallback

NewIsland1FStairsCallback:
; the way to the gallery, once Dr. Mercer is gone
	checkevent EVENT_BEAT_DR_MERCER
	iffalse .Closed
	changeblock 16, 10, $29 ; stairs
.Closed:
	endcallback

NewIsland1FDoor:
	opentext
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Warm
	writetext NewIsland1FDoorText
	waitbutton
	closetext
	end

.Warm:
	writetext NewIsland1FDoorWarmText
	waitbutton
	closetext
	end

NewIsland1FMaxRevive:
	itemball MAX_REVIVE

TrainerCooltrainermGavin:
	trainer COOLTRAINERM, GAVIN, EVENT_BEAT_COOLTRAINERM_GAVIN, CooltrainermGavinSeenText, CooltrainermGavinBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext CooltrainermGavinAfterText
	waitbutton
	closetext
	end

TrainerCooltrainerfNaomi:
	trainer COOLTRAINERF, NAOMI, EVENT_BEAT_COOLTRAINERF_NAOMI, CooltrainerfNaomiSeenText, CooltrainerfNaomiBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext CooltrainerfNaomiAfterText
	waitbutton
	closetext
	end

TrainerPsychicElias:
	trainer PSYCHIC_T, ELIAS, EVENT_BEAT_PSYCHIC_ELIAS, PsychicEliasSeenText, PsychicEliasBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext PsychicEliasAfterText
	waitbutton
	closetext
	end

CooltrainermGavinSeenText:
	text "You got a letter,"
	line "too? One of us got"
	cont "it by mistake!"
	done

CooltrainermGavinBeatenText:
	text "It was me…"
	done

CooltrainermGavinAfterText:
	text "It was under my"
	line "pillow. My door"
	cont "was locked all"
	cont "night."

	para "'Come if you are"
	line "strong.' So I"
	cont "came."
	done

CooltrainerfNaomiSeenText:
	text "Don't go down"
	line "there. Battle me"
	cont "instead. Please."
	done

CooltrainerfNaomiBeatenText:
	text "You're going down."
	done

CooltrainerfNaomiAfterText:
	text "Two nights we've"
	line "been here. Nobody"
	cont "brings any food."

	para "But nobody's"
	line "hungry. That's what"
	cont "scares me."
	done

PsychicEliasSeenText:
	text "Shh! It's talking…"
	line "No. It's listening."
	done

PsychicEliasBeatenText:
	text "It liked that."
	done

PsychicEliasAfterText:
	text "It asked me"
	line "something, inside"
	cont "my head."

	para "'Do they follow"
	line "you, or obey you?'"

	para "I said they"
	line "follow. My own"
	cont "#MON looked at"
	cont "the floor."
	done

NewIsland1FDoorText:
	text "A great door. It"
	line "has no lock and no"
	cont "handle."

	para "It isn't locked. It"
	line "just isn't opening."
	done

NewIsland1FDoorWarmText:
	text "The door is still"
	line "shut."

	para "…It's warm."
	done

NewIsland1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  8, 17, NEW_ISLAND, 1
	warp_event  9, 17, NEW_ISLAND, 1
	warp_event  1, 11, NEW_ISLAND_B1F, 1
	warp_event 17, 11, NEW_ISLAND_2F, 1

	def_coord_events

	def_bg_events
	bg_event  8,  2, BGEVENT_READ, NewIsland1FDoor
	bg_event  9,  2, BGEVENT_READ, NewIsland1FDoor

	def_object_events
	object_event  8,  4, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerCooltrainermGavin, EVENT_NEW_ISLAND_TRAINERS
	object_event  7, 12, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerCooltrainerfNaomi, EVENT_NEW_ISLAND_TRAINERS
	object_event  4, 10, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 2, TrainerPsychicElias, EVENT_NEW_ISLAND_TRAINERS
	object_event  1,  4, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, NewIsland1FMaxRevive, EVENT_NEW_ISLAND_1F_MAX_REVIVE
