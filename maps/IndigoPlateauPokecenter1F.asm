	object_const_def
	const INDIGOPLATEAUPOKECENTER1F_NURSE
	const INDIGOPLATEAUPOKECENTER1F_CLERK
	const INDIGOPLATEAUPOKECENTER1F_COOLTRAINER_M
	const INDIGOPLATEAUPOKECENTER1F_RIVAL
	const INDIGOPLATEAUPOKECENTER1F_GRAMPS
	const INDIGOPLATEAUPOKECENTER1F_ABRA

IndigoPlateauPokecenter1F_MapScripts:
	def_scene_scripts
	scene_script IndigoPlateauPokecenter1FNoopScene, SCENE_INDIGOPLATEAUPOKECENTER1F_RIVAL_BATTLE

	def_callbacks
	callback MAPCALLBACK_NEWMAP, IndigoPlateauPokecenter1FPrepareElite4Callback
	callback MAPCALLBACK_OBJECTS, IndigoPlateauPokecenter1FRivalCallback

IndigoPlateauPokecenter1FNoopScene:
	end

IndigoPlateauPokecenter1FPrepareElite4Callback:
	setmapscene WILLS_ROOM, SCENE_WILLSROOM_LOCK_DOOR
	setmapscene KOGAS_ROOM, SCENE_KOGASROOM_LOCK_DOOR
	setmapscene BRUNOS_ROOM, SCENE_BRUNOSROOM_LOCK_DOOR
	setmapscene KARENS_ROOM, SCENE_KARENSROOM_LOCK_DOOR
	setmapscene LANCES_ROOM, SCENE_LANCESROOM_LOCK_DOOR
	setmapscene HALL_OF_FAME, SCENE_HALLOFFAME_ENTER
	clearevent EVENT_WILLS_ROOM_ENTRANCE_CLOSED
	clearevent EVENT_WILLS_ROOM_EXIT_OPEN
	clearevent EVENT_KOGAS_ROOM_ENTRANCE_CLOSED
	clearevent EVENT_KOGAS_ROOM_EXIT_OPEN
	clearevent EVENT_BRUNOS_ROOM_ENTRANCE_CLOSED
	clearevent EVENT_BRUNOS_ROOM_EXIT_OPEN
	clearevent EVENT_KARENS_ROOM_ENTRANCE_CLOSED
	clearevent EVENT_KARENS_ROOM_EXIT_OPEN
	clearevent EVENT_LANCES_ROOM_ENTRANCE_CLOSED
	clearevent EVENT_LANCES_ROOM_EXIT_OPEN
	clearevent EVENT_BEAT_ELITE_4_WILL
	clearevent EVENT_BEAT_ELITE_4_KOGA
	clearevent EVENT_BEAT_ELITE_4_BRUNO
	clearevent EVENT_BEAT_ELITE_4_KAREN
	clearevent EVENT_BEAT_CHAMPION_LANCE
	setevent EVENT_LANCES_ROOM_OAK_AND_MARY
	endcallback

IndigoPlateauPokecenter1FRivalCallback:
; Phase 2.12: with 16 badges the rival waits here, out of the way. Once beaten, he
; goes back to Dragon's Den on his days there.
	readvar VAR_BADGES
	ifnotequal NUM_BADGES, .Done
	checkevent EVENT_BEAT_RIVAL_IN_LAST_BATTLE
	iffalse .Appear
	readvar VAR_WEEKDAY
	ifequal TUESDAY, .Away
	ifequal THURSDAY, .Away
.Appear:
	moveobject INDIGOPLATEAUPOKECENTER1F_RIVAL, 15, 9
	appear INDIGOPLATEAUPOKECENTER1F_RIVAL
.Done:
	endcallback

.Away:
	disappear INDIGOPLATEAUPOKECENTER1F_RIVAL
	endcallback

PlateauRivalBattle1:
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iffalse PlateauRivalScriptDone
	readvar VAR_BADGES
	ifequal NUM_BADGES, PlateauRivalScriptDone ; he waits to be asked instead
	checkflag ENGINE_INDIGO_PLATEAU_RIVAL_FIGHT
	iftrue PlateauRivalScriptDone
	readvar VAR_WEEKDAY
	ifequal SUNDAY, PlateauRivalScriptDone
	ifequal TUESDAY, PlateauRivalScriptDone
	ifequal THURSDAY, PlateauRivalScriptDone
	ifequal FRIDAY, PlateauRivalScriptDone
	ifequal SATURDAY, PlateauRivalScriptDone
	moveobject INDIGOPLATEAUPOKECENTER1F_RIVAL, 17, 9
	appear INDIGOPLATEAUPOKECENTER1F_RIVAL
	turnobject PLAYER, DOWN
	showemote EMOTE_SHOCK, PLAYER, 15
	special FadeOutMusic
	pause 15
	applymovement INDIGOPLATEAUPOKECENTER1F_RIVAL, PlateauRivalMovement1
	playmusic MUSIC_RIVAL_ENCOUNTER
	turnobject PLAYER, RIGHT
	sjump PlateauRivalBattleCommon

PlateauRivalBattle2:
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iffalse PlateauRivalScriptDone
	readvar VAR_BADGES
	ifequal NUM_BADGES, PlateauRivalScriptDone ; he waits to be asked instead
	checkflag ENGINE_INDIGO_PLATEAU_RIVAL_FIGHT
	iftrue PlateauRivalScriptDone
	readvar VAR_WEEKDAY
	ifequal SUNDAY, PlateauRivalScriptDone
	ifequal TUESDAY, PlateauRivalScriptDone
	ifequal THURSDAY, PlateauRivalScriptDone
	ifequal FRIDAY, PlateauRivalScriptDone
	ifequal SATURDAY, PlateauRivalScriptDone
	appear INDIGOPLATEAUPOKECENTER1F_RIVAL
	turnobject PLAYER, DOWN
	showemote EMOTE_SHOCK, PLAYER, 15
	special FadeOutMusic
	pause 15
	applymovement INDIGOPLATEAUPOKECENTER1F_RIVAL, PlateauRivalMovement2
	playmusic MUSIC_RIVAL_ENCOUNTER
	turnobject PLAYER, LEFT
PlateauRivalBattleCommon:
	opentext
	checkevent EVENT_MET_RIVAL_AT_INDIGO_PLATEAU
	iftrue .LostHere
	checkevent EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU
	iftrue .EveryWeek
	writetext PlateauRivalText1
	promptbutton
	cry CROBAT
	writetext PlateauRivalCrobatText
	sjump .Greeted

.EveryWeek:
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iftrue .Umbreon
	writetext PlateauRivalWeeklyText
	sjump .Greeted

.Umbreon:
	writetext PlateauRivalUmbreonText
	sjump .Greeted

.LostHere:
	setevent EVENT_LOST_TO_RIVAL_AT_INDIGO_PLATEAU
	writetext PlateauRivalAgainText
.Greeted:
	waitbutton
	closetext
	farscall RivalSeesTeddiursaScript
	setevent EVENT_MET_RIVAL_AT_INDIGO_PLATEAU
	setevent EVENT_INDIGO_PLATEAU_POKECENTER_RIVAL
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .Totodile
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .Chikorita
	; Cyndaquil
	winlosstext PlateauRivalWinText, PlateauRivalLoseText
	setlasttalked INDIGOPLATEAUPOKECENTER1F_RIVAL
	loadtrainer RIVAL2, RIVAL2_2_TOTODILE
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse PlateauRivalStartBattle
	loadtrainer RIVAL2, RIVAL2_3_TOTODILE
	sjump PlateauRivalStartBattle

.Totodile:
	winlosstext PlateauRivalWinText, PlateauRivalLoseText
	setlasttalked INDIGOPLATEAUPOKECENTER1F_RIVAL
	loadtrainer RIVAL2, RIVAL2_2_CHIKORITA
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse PlateauRivalStartBattle
	loadtrainer RIVAL2, RIVAL2_3_CHIKORITA
	sjump PlateauRivalStartBattle

.Chikorita:
	winlosstext PlateauRivalWinText, PlateauRivalLoseText
	setlasttalked INDIGOPLATEAUPOKECENTER1F_RIVAL
	loadtrainer RIVAL2, RIVAL2_2_CYNDAQUIL
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iffalse PlateauRivalStartBattle
	loadtrainer RIVAL2, RIVAL2_3_CYNDAQUIL
	sjump PlateauRivalStartBattle

PlateauRivalStartBattle:
	startbattle
	dontrestartmapmusic
	reloadmapafterbattle
	playmusic MUSIC_RIVAL_AFTER
	opentext
	checkevent EVENT_LOST_TO_RIVAL_AT_INDIGO_PLATEAU
	iffalse .NeverLostHere
	writetext PlateauRivalLostHereText
	promptbutton
.NeverLostHere:
	writetext PlateauRivalText2
	waitbutton
	closetext
	farscall RivalAdmitsHeWasWrongScript
	turnobject PLAYER, DOWN
	applymovement INDIGOPLATEAUPOKECENTER1F_RIVAL, PlateauRivalLeavesMovement
	disappear INDIGOPLATEAUPOKECENTER1F_RIVAL
	setscene SCENE_INDIGOPLATEAUPOKECENTER1F_RIVAL_BATTLE
	playmapmusic
	setflag ENGINE_INDIGO_PLATEAU_RIVAL_FIGHT
	; next week starts clean, with the other team
	setevent EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU
	clearevent EVENT_MET_RIVAL_AT_INDIGO_PLATEAU
	clearevent EVENT_LOST_TO_RIVAL_AT_INDIGO_PLATEAU
	checkevent EVENT_RIVAL_BRINGS_UMBREON
	iftrue .Usual
	setevent EVENT_RIVAL_BRINGS_UMBREON
	end

.Usual:
	clearevent EVENT_RIVAL_BRINGS_UMBREON
PlateauRivalScriptDone:
	end

PlateauRivalWaitingScript:
	farsjump RivalLastBattleScript

PlateauRivalLastBattleScript:
; the words of both ends are read from the bank of the map
	winlosstext PlateauRivalLastBattleWinText, PlateauRivalLastBattleLossText
	setlasttalked INDIGOPLATEAUPOKECENTER1F_RIVAL
	startbattle
	dontrestartmapmusic
	reloadmapafterbattle
	farsjump RivalLastBattleWonScript

IndigoPlateauPokecenter1FNurseScript:
	jumpstd PokecenterNurseScript

IndigoPlateauPokecenter1FClerkScript:
	opentext
	pokemart MARTTYPE_STANDARD, MART_INDIGO_PLATEAU
	closetext
	end

IndigoPlateauPokecenter1FCooltrainerMScript:
; Phase 1.12.2: the player became the Champion
	faceplayer
	opentext
	checkevent EVENT_BEAT_ELITE_FOUR
	iftrue .Reacts
	writetext IndigoPlateauPokecenter1FCooltrainerMText
	waitbutton
	closetext
	end

.Reacts:
	writetext IndigoPlateauPokecenter1FCooltrainerMChampionText
	waitbutton
	closetext
	end

TeleportGuyScript:
	faceplayer
	opentext
	writetext TeleportGuyText1
	yesorno
	iffalse .No
	writetext TeleportGuyYesText
	waitbutton
	closetext
	playsound SFX_WARP_TO
	special FadeOutToWhite
	waitsfx
	warp NEW_BARK_TOWN, 13, 6
	end

.No:
	writetext TeleportGuyNoText
	waitbutton
	closetext
	end

AbraScript:
	opentext
	writetext AbraText
	cry ABRA
	waitbutton
	closetext
	end

PlateauRivalMovement1:
	step UP
	step UP
	step UP
	step UP
	step UP
	turn_head LEFT
	step_end

PlateauRivalMovement2:
	step UP
	step UP
	step UP
	step UP
	step UP
	turn_head RIGHT
	step_end

PlateauRivalLeavesMovement:
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step DOWN
	step_end

IndigoPlateauPokecenter1FCooltrainerMText:
	text "At the #MON"
	line "LEAGUE, you'll get"

	para "tested by the"
	line "ELITE FOUR."

	para "You have to beat"
	line "them all. If you"

	para "lose, you have to"
	line "start all over!"
	done

IndigoPlateauPokecenter1FCooltrainerMChampionText:
	text "I lost to KAREN"
	line "again…"

	para "But I saw you walk"
	line "out of there as"

	para "the CHAMPION."

	para "So it can be done!"
	line "I'm going back in!"
	done

PlateauRivalText1:
	text "Hold it."

	para "You're going to"
	line "take the #MON"

	para "LEAGUE challenge"
	line "now?"

	para "That's not going"
	line "to happen."

	para "…But first, look"
	line "at my GOLBAT."
	done

PlateauRivalCrobatText:
	text "It's a CROBAT now."

	para "They say GOLBAT"
	line "only evolves if it"
	cont "trusts somebody."

	para "I didn't order it"
	line "to. It just did."

	para "…Not one word."
	line "<PLAYER>!"
	cont "I challenge you!"
	done

PlateauRivalWeeklyText:
	text "Hold it."

	para "It's our day of"
	line "the week again."

	para "We've all trained"
	line "for this."

	para "<PLAYER>!"
	line "I challenge you!"
	done

PlateauRivalUmbreonText:
	text "Hold it."

	para "UMBREON is with us"
	line "today."

	para "It was a quiet"
	line "little EEVEE. I"

	para "almost left it"
	line "behind once."

	para "…Almost."

	para "<PLAYER>!"
	line "I challenge you!"
	done

PlateauRivalAgainText:
	text "Back already,"
	line "CHAMPION?"

	para "I kept your spot"
	line "on the floor."

	para "Come on. My team"
	line "isn't even tired!"
	done

PlateauRivalWinText:
	text "…"

	para "OK--I lost…"
	done

PlateauRivalText2:
	text "…Darn… I still"
	line "can't win…"

	para "I… I have to think"
	line "more about my"
	cont "#MON…"

	para "Humph! Try not to"
	line "lose!"
	done

PlateauRivalLoseText:
	text "…"

	para "Whew…"
	line "With my partners,"
	cont "I did it!"

	para "Some CHAMPION you"
	line "are. Go lie down."
	done

PlateauRivalLostHereText:
	text "You had to lose"
	line "first, though."

	para "I'm going to enjoy"
	line "that all week."
	done

PlateauRivalLastBattleWinText:
	text "…"

	para "That was all of"
	line "it. We had nothing"
	cont "left."
	done

PlateauRivalLastBattleLossText:
	text "Ha! Did you see"
	line "that?!"

	para "…Not you, <PLAYER>."
	line "I'm talking to"
	cont "them."
	done

TeleportGuyText1:
	text "Ah! You're chal-"
	line "lenging the ELITE"

	para "FOUR? Are you sure"
	line "you're ready?"

	para "If you need to"
	line "train some more,"

	para "my ABRA can help"
	line "you."

	para "It can TELEPORT"
	line "you home."

	para "Would you like to"
	line "go home now?"
	done

TeleportGuyYesText:
	text "OK, OK. Picture"
	line "your house in your"
	cont "mind…"
	done

TeleportGuyNoText:
	text "OK, OK. The best"
	line "of luck to you!"
	done

AbraText:
	text "ABRA: Aabra…"
	done

IndigoPlateauPokecenter1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  5, 13, ROUTE_23, 1
	warp_event  6, 13, ROUTE_23, 2
	warp_event  0, 13, POKECENTER_2F, 1
	warp_event 14,  3, WILLS_ROOM, 1

	def_coord_events
	coord_event 16,  4, SCENE_INDIGOPLATEAUPOKECENTER1F_RIVAL_BATTLE, PlateauRivalBattle1
	coord_event 17,  4, SCENE_INDIGOPLATEAUPOKECENTER1F_RIVAL_BATTLE, PlateauRivalBattle2

	def_bg_events

	def_object_events
	object_event  3,  7, SPRITE_NURSE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, IndigoPlateauPokecenter1FNurseScript, -1
	object_event 11,  7, SPRITE_CLERK, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, IndigoPlateauPokecenter1FClerkScript, -1
	object_event 11, 11, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_WANDER, 2, 2, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, IndigoPlateauPokecenter1FCooltrainerMScript, -1
	object_event 16,  9, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, PlateauRivalWaitingScript, EVENT_INDIGO_PLATEAU_POKECENTER_RIVAL
	object_event  1,  9, SPRITE_GRAMPS, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, TeleportGuyScript, EVENT_TELEPORT_GUY
	object_event  0,  9, SPRITE_JYNX, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, AbraScript, EVENT_TELEPORT_GUY
