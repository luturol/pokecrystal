	object_const_def
	const FIGHTINGDOJO_BLACK_BELT
	const FIGHTINGDOJO_POKE_BALL
	const FIGHTINGDOJO_RIVAL

FightingDojo_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, FightingDojoRivalCallback

FightingDojoRivalCallback:
; Phase 2.3: after his battle in Mt. Moon, with four badges of Kanto
	checkevent EVENT_BEAT_RIVAL_IN_DOJO
	iftrue .Hide
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iffalse .Hide
	readvar VAR_BADGES
	ifless 12, .Hide
	clearevent EVENT_RIVAL_FIGHTING_DOJO
	endcallback

.Hide:
	setevent EVENT_RIVAL_FIGHTING_DOJO
	endcallback

FightingDojoRivalScript:
	faceplayer
	opentext
	checkevent EVENT_MET_RIVAL_IN_DOJO
	iftrue .LostHere
	writetext FightingDojoRivalText
	yesorno
	iftrue .Fight
.Refused:
	writetext FightingDojoRivalRefusedText
	waitbutton
	closetext
	end

.LostHere:
	setevent EVENT_LOST_TO_RIVAL_IN_DOJO
	writetext FightingDojoRivalAgainText
	yesorno
	iffalse .Refused
.Fight:
	writetext FightingDojoRivalFightText
	waitbutton
	closetext
	farscall RivalSeesTeddiursaScript
	setevent EVENT_MET_RIVAL_IN_DOJO
	winlosstext FightingDojoRivalWinText, FightingDojoRivalLossText
	setlasttalked FIGHTINGDOJO_RIVAL
	checkevent EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU
	iftrue .Crobat
	checkevent EVENT_MET_RIVAL_AT_INDIGO_PLATEAU
	iftrue .Crobat
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .Totodile
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .Chikorita
	loadtrainer RIVAL2, RIVAL2_4_TOTODILE
	sjump .StartBattle

.Totodile:
	loadtrainer RIVAL2, RIVAL2_4_CHIKORITA
	sjump .StartBattle

.Chikorita:
	loadtrainer RIVAL2, RIVAL2_4_CYNDAQUIL
	sjump .StartBattle

; his Golbat evolves before the battles of the Indigo Plateau
.Crobat:
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .CrobatTotodile
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .CrobatChikorita
	loadtrainer RIVAL2, RIVAL2_5_TOTODILE
	sjump .StartBattle

.CrobatTotodile:
	loadtrainer RIVAL2, RIVAL2_5_CHIKORITA
	sjump .StartBattle

.CrobatChikorita:
	loadtrainer RIVAL2, RIVAL2_5_CYNDAQUIL
.StartBattle:
	startbattle
	dontrestartmapmusic
	reloadmapafterbattle
	setevent EVENT_BEAT_RIVAL_IN_DOJO
	playmusic MUSIC_RIVAL_AFTER
	opentext
	checkevent EVENT_LOST_TO_RIVAL_IN_DOJO
	iffalse .NeverLostHere
	writetext FightingDojoRivalLostHereText
	promptbutton
.NeverLostHere:
	writetext FightingDojoRivalAfterText
	waitbutton
	closetext
	farscall RivalTalksAboutTeddiursaScript
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear FIGHTINGDOJO_RIVAL
	waitsfx
	special FadeInFromBlack
	playmapmusic
	end

FightingDojoBlackBelt:
	jumptextfaceplayer FightingDojoBlackBeltText

FightingDojoSign1:
	jumptext FightingDojoSign1Text

FightingDojoSign2:
	jumptext FightingDojoSign2Text

FightingDojoFocusBand:
	itemball FOCUS_BAND

FightingDojoBlackBeltText:
	text "Hello!"

	para "KARATE KING, the"
	line "FIGHTING DOJO's"

	para "master, is in a"
	line "cave in JOHTO for"
	cont "training."
	done

FightingDojoSign1Text:
	text "What goes around"
	line "comes around!"
	done

FightingDojoSign2Text:
	text "Enemies on every"
	line "side!"
	done

FightingDojoRivalText:
	text "So you found this"
	line "place too."

	para "Nobody cheers, and"
	line "nobody sees who"
	cont "loses. I like it."

	para "My team wants an-"
	line "other go at you."

	para "I asked them."

	para "So? Are you in?"
	done

FightingDojoRivalRefusedText:
	text "Suit yourself."
	line "We'll be here."
	done

FightingDojoRivalAgainText:
	text "Up already? Good."
	line "I was getting"
	cont "bored."

	para "Another round?"
	done

FightingDojoRivalFightText:
	text "Shoes off,"
	line "CHAMPION!"
	done

FightingDojoRivalWinText:
	text "Tch! Almost. We"
	line "almost had you!"
	done

FightingDojoRivalLossText:
	text "Is the floor nice"
	line "and comfortable?"

	para "You'll be there a"
	line "while."
	done

FightingDojoRivalLostHereText:
	text "…Now we're both"
	line "sore."
	done

FightingDojoRivalAfterText:
	text "You know what's"
	line "strange?"

	para "We lost, and they"
	line "still look at me"

	para "like next time"
	line "it'll be us."

	para "…It will."
	done

FightingDojo_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  4, 11, SAFFRON_CITY, 1
	warp_event  5, 11, SAFFRON_CITY, 1

	def_coord_events

	def_bg_events
	bg_event  4,  0, BGEVENT_READ, FightingDojoSign1
	bg_event  5,  0, BGEVENT_READ, FightingDojoSign2

	def_object_events
	object_event  4,  4, SPRITE_BLACK_BELT, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, FightingDojoBlackBelt, -1
	object_event  3,  1, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, FightingDojoFocusBand, EVENT_PICKED_UP_FOCUS_BAND
	object_event  6,  6, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, FightingDojoRivalScript, EVENT_RIVAL_FIGHTING_DOJO
