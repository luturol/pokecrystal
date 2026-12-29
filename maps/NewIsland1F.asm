	object_const_def
	const NEWISLAND1F_GAVIN
	const NEWISLAND1F_NAOMI
	const NEWISLAND1F_ELIAS
	const NEWISLAND1F_POKE_BALL
	const NEWISLAND1F_RIVAL

NewIsland1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIsland1FTrainersCallback
	callback MAPCALLBACK_TILES, NewIsland1FStairsCallback

NewIsland1FTrainersCallback:
; Phase 2.11: the rival waits at the open door until the copies are free
	setevent EVENT_NEW_ISLAND_RIVAL
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iffalse .Trainers
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Trainers
	clearevent EVENT_NEW_ISLAND_RIVAL
.Trainers:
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
; Phase 2.11: the great door opens once Mr. Fuji has told his part
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iffalse .Closed
	changeblock 8, 2, $16 ; open door
.Closed:
	endcallback

NewIsland1FRivalScript:
	faceplayer
	opentext
	checkevent EVENT_BROKE_THE_ARMOR
	iftrue .Free
	checkevent EVENT_BEAT_THE_COPIES
	iftrue .Again
	writetext NewIslandRivalText
	sjump .Heal

.Again:
	writetext NewIslandRivalAgainText
	sjump .Heal

.Free:
	writetext NewIslandRivalFreeText
.Heal:
	promptbutton
	writetext NewIslandRivalHealText
	waitbutton
	closetext
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	playmusic MUSIC_HEAL
	special HealParty
	pause 60
	special FadeInFromBlack
	special RestartMapMusic
	opentext
	writetext NewIslandRivalGoText
	waitbutton
	closetext
	end

NewIsland1FDoor:
	opentext
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iftrue .Open
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Warm
	writetext NewIsland1FDoorText
	waitbutton
	closetext
	end

.Open:
	writetext NewIsland1FDoorOpenText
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

NewIsland1FDoorOpenText:
	text "The great door is"
	line "open."
	done

NewIslandRivalText:
	text "<RIVAL>: I got a"
	line "letter. It was on"
	cont "my pillow."

	para "'You know what it"
	line "is to be made by"
	cont "him.'"

	para "I had my hand on"
	line "that door. Then I"
	cont "heard it."

	para "It isn't asking for"
	line "me. It's asking for"
	cont "you."
	done

NewIslandRivalAgainText:
	text "<RIVAL>: I heard"
	line "them. All six."

	para "They got up again,"
	line "didn't they? …Yeah."
	cont "They do that."
	done

NewIslandRivalFreeText:
	text "<RIVAL>: It took"
	line "it off by itself?"

	para "…I know that"
	line "feeling. It's cold"
	cont "at first."
	done

NewIslandRivalHealText:
	text "Hold still."
	done

NewIslandRivalGoText:
	text "There. I'm right"
	line "here."
	done

NewIsland1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  8, 17, NEW_ISLAND, 1
	warp_event  9, 17, NEW_ISLAND, 1
	warp_event  1, 11, NEW_ISLAND_B1F, 1
	warp_event 17, 11, NEW_ISLAND_2F, 1
	warp_event  8,  2, NEW_ISLAND_ARENA, 1
	warp_event  9,  2, NEW_ISLAND_ARENA, 2

	def_coord_events

	def_bg_events
	bg_event  8,  2, BGEVENT_READ, NewIsland1FDoor
	bg_event  9,  2, BGEVENT_READ, NewIsland1FDoor

	def_object_events
	object_event  8,  4, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerCooltrainermGavin, EVENT_NEW_ISLAND_TRAINERS
	object_event  7, 12, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerCooltrainerfNaomi, EVENT_NEW_ISLAND_TRAINERS
	object_event  4, 10, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 2, TrainerPsychicElias, EVENT_NEW_ISLAND_TRAINERS
	object_event  1,  4, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, NewIsland1FMaxRevive, EVENT_NEW_ISLAND_1F_MAX_REVIVE
	object_event 11,  4, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, NewIsland1FRivalScript, EVENT_NEW_ISLAND_RIVAL
