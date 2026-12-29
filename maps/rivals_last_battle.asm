; The rival's last battle, with all 16 badges (ROM 2.0, Phase 2.12). He waits in the
; Pokémon Center of the Indigo Plateau; his words when a battle ends are in that map.

RivalLastBattleScript:
	faceplayer
	opentext
	checkevent EVENT_MET_RIVAL_IN_LAST_BATTLE
	iftrue .LostHere
	checkevent EVENT_BEAT_RIVAL_IN_LAST_BATTLE
	iftrue .BeatenBefore
	writetext RivalLastBattleText
	promptbutton
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iftrue .MetInKanto
	writetext RivalLastBattleMtMoonText
	promptbutton
	sjump .Crobat

.MetInKanto:
	checkevent EVENT_BEAT_GIOVANNI
	iffalse .Crobat
	writetext RivalLastBattleGiovanniText
	promptbutton
.Crobat:
	; he shows his Crobat in his weekly battle, which the player may have missed
	checkevent EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU
	iftrue .KnowsCrobat
	writetext RivalLastBattleCrobatText
	cry CROBAT
	promptbutton
.KnowsCrobat:
	writetext RivalLastBattleAskText
	sjump .Ask

.LostHere:
	setevent EVENT_LOST_TO_RIVAL_IN_LAST_BATTLE
	writetext RivalLastBattleRetryText
	sjump .Ask

.BeatenBefore:
	checkflag ENGINE_INDIGO_PLATEAU_RIVAL_FIGHT
	iftrue .Tomorrow
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iftrue .Umbreon
	writetext RivalLastBattleAnotherDayText
	sjump .Ask

.Umbreon:
	writetext RivalLastBattleUmbreonText
.Ask:
	yesorno
	iffalse .Refused
	writetext RivalLastBattleAcceptText
	waitbutton
	closetext
	farscall RivalSeesTeddiursaScript
	setevent EVENT_MET_RIVAL_IN_LAST_BATTLE
	playmusic MUSIC_RIVAL_ENCOUNTER
	pause 15
	; the starter that beats the player's, and Magneton or Umbreon, in turns
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .Totodile
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .Chikorita
	; Cyndaquil
	loadtrainer RIVAL2, RIVAL2_6_TOTODILE
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse .Battle
	loadtrainer RIVAL2, RIVAL2_7_TOTODILE
	sjump .Battle

.Totodile:
	loadtrainer RIVAL2, RIVAL2_6_CHIKORITA
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse .Battle
	loadtrainer RIVAL2, RIVAL2_7_CHIKORITA
	sjump .Battle

.Chikorita:
	loadtrainer RIVAL2, RIVAL2_6_CYNDAQUIL
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse .Battle
	loadtrainer RIVAL2, RIVAL2_7_CYNDAQUIL
.Battle:
	farsjump PlateauRivalLastBattleScript

.Refused:
	writetext RivalLastBattleRefusedText
	waitbutton
	closetext
	end

.Tomorrow:
	writetext RivalLastBattleTomorrowText
	waitbutton
	closetext
	end

RivalLastBattleWonScript:
	playmusic MUSIC_RIVAL_AFTER
	opentext
	checkevent EVENT_LOST_TO_RIVAL_IN_LAST_BATTLE
	iffalse .NeverLostHere
	writetext RivalLastBattleLostHereText
	promptbutton
.NeverLostHere:
	checkevent EVENT_BEAT_RIVAL_IN_LAST_BATTLE
	iftrue .Again
	writetext RivalLastBattleEndText
	promptbutton
	checkevent EVENT_BEAT_GIOVANNI
	iftrue .Giovanni
	writetext RivalLastBattleStarterText
	sjump .EndOfStory

.Giovanni:
	writetext RivalLastBattleNothingLostText
.EndOfStory:
	promptbutton
	writetext RivalLastBattleSamePlaceText
	sjump .Close

.Again:
	checkevent EVENT_FREED_THE_COPIES
	iffalse .Usual
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse .Usual
	writetext RivalLastBattleCopyText
	sjump .Close

.Usual:
	writetext RivalLastBattleAfterText
.Close:
	waitbutton
	closetext
	farscall RivalAdmitsHeWasWrongScript
	playmapmusic
	setflag ENGINE_INDIGO_PLATEAU_RIVAL_FIGHT
	setevent EVENT_BEAT_RIVAL_IN_LAST_BATTLE
	clearevent EVENT_MET_RIVAL_IN_LAST_BATTLE
	clearevent EVENT_LOST_TO_RIVAL_IN_LAST_BATTLE
	; His earlier battles in Kanto, if the player never went there, must not come
	; after this one. What they open stays open.
	setevent EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU
	setmapscene MOUNT_MOON, SCENE_MOUNTMOON_NOOP
	setevent EVENT_MT_MOON_RIVAL
	setevent EVENT_BEAT_RIVAL_IN_MT_MOON
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iftrue .Magneton
	setevent EVENT_RIVAL_BRINGS_UMBREON
	end

.Magneton:
	clearevent EVENT_RIVAL_BRINGS_UMBREON
	end

RivalLastBattleText:
	text "<PLAYER>. Over"
	line "here."

	para "Sixteen BADGES. I"
	line "counted them"
	cont "twice."

	para "I'm not jumping"
	line "out at you today."
	done

RivalLastBattleMtMoonText:
	text "I waited for you"
	line "in MT.MOON. For"
	cont "days."

	para "The CLEFAIRY know"
	line "my name now."
	done

RivalLastBattleGiovanniText:
	text "I told you. You"
	line "and me, next time."
	cont "Nobody else."
	done

RivalLastBattleCrobatText:
	text "That's CROBAT. It"
	line "was a GOLBAT."

	para "Don't ask me how"
	line "it happened."

	para "…It likes me. OK?"
	done

RivalLastBattleAskText:
	text "This is our best."
	line "I don't have a"
	cont "better team."

	para "So I'm asking."
	line "Battle us?"
	done

RivalLastBattleRetryText:
	text "You're up. Good."

	para "They wanted to"
	line "wait for you. I"
	cont "said ten minutes."

	para "Battle us?"
	done

RivalLastBattleAnotherDayText:
	text "You're late. We"
	line "finished warming"
	cont "up an hour ago."

	para "Battle us?"
	done

RivalLastBattleUmbreonText:
	text "UMBREON got up"
	line "early for this."

	para "It never gets up"
	line "early for me."

	para "Battle us?"
	done

RivalLastBattleAcceptText:
	text "Don't hold back."
	line "I'd know."
	done

RivalLastBattleRefusedText:
	text "Fine. We're not"
	line "going anywhere."

	para "…Don't take all"
	line "day."
	done

RivalLastBattleTomorrowText:
	text "Not today. They"
	line "just fell asleep."

	para "Keep your voice"
	line "down."
	done

RivalLastBattleLostHereText:
	text "I still won one."
	line "You can't have"
	cont "that back."
	done

RivalLastBattleEndText:
	text "<……> <……> <……>"

	para "This is where I"
	line "get angry."

	para "…I'm waiting."

	para "Nothing. Huh."
	done

RivalLastBattleStarterText:
	text "This one was never"
	line "mine to take."

	para "I left its BALL"
	line "open one night. By"
	cont "the window."

	para "In the morning it"
	line "was on my feet,"
	cont "snoring."
	done

RivalLastBattleNothingLostText:
	text "He'd make a list"
	line "now. Everything he"
	cont "lost."

	para "I tried it, just"
	line "now."

	para "They're all here."
	line "I've got nothing"
	cont "to write down."
	done

RivalLastBattleSamePlaceText:
	text "Tomorrow. Same"
	line "place."

	para "And bring lunch."
	line "They eat a lot."

	para "…You can sit with"
	line "us. I guess."
	done

RivalLastBattleAfterText:
	text "One more turn and"
	line "we had you."

	para "…Fine. Three more"
	line "turns."
	done

RivalLastBattleCopyText:
	text "A CHARIZARD flew"
	line "over us today. It"
	cont "had stripes."

	para "It's getting fat."
	line "Good."
	done
