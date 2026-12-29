	object_const_def
	const NEWISLANDARENA_ARMORED
	const NEWISLANDARENA_MEWTWO
	const NEWISLANDARENA_COPY1
	const NEWISLANDARENA_COPY2
	const NEWISLANDARENA_COPY3
	const NEWISLANDARENA_COPY4
	const NEWISLANDARENA_COPY5
	const NEWISLANDARENA_COPY6
	const NEWISLANDARENA_RIVAL

NewIslandArena_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, NewIslandArenaCallback

NewIslandArenaCallback:
	setevent EVENT_NEW_ISLAND_ARENA_RIVAL
	setevent EVENT_NEW_ISLAND_ARMORED_MEWTWO
	setevent EVENT_NEW_ISLAND_MEWTWO
	setevent EVENT_NEW_ISLAND_COPIES
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Copies
	clearevent EVENT_NEW_ISLAND_COPIES
.Copies:
	checkevent EVENT_CAUGHT_THE_SECOND_MEWTWO
	iftrue .Done
	checkevent EVENT_BROKE_THE_ARMOR
	iftrue .Free
	clearevent EVENT_NEW_ISLAND_ARMORED_MEWTWO
.Done:
	endcallback

.Free:
	clearevent EVENT_NEW_ISLAND_MEWTWO
	endcallback

ArenaArmoredMewtwoScript:
	opentext
	checkevent EVENT_BEAT_THE_COPIES
	iftrue .Armor
	writetext ArenaCameText
	promptbutton
	writetext ArenaCopiesText
	waitbutton
	closetext
	cry PIKACHU
	waitsfx
	winlosstext ArenaCopiesWinText, ArenaCopiesLossText
	setlasttalked NEWISLANDARENA_ARMORED
	loadtrainer MEWTWO_COPIES, COPIES1
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_THE_COPIES
	opentext
	writetext ArenaStillHereText
	promptbutton
	writetext ArenaNowMeText
	sjump .Ask

.Armor:
	writetext ArenaAgainText
.Ask:
	yesorno
	iffalse .No
	writetext ArenaArmoredBeforeText
	waitbutton
	closetext
	cry MEWTWO
	waitsfx
	loadvar VAR_BATTLETYPE, BATTLETYPE_ARMORED
	loadwildmon MEWTWO, 100
	startbattle
	reloadmapafterbattle
	setevent EVENT_BROKE_THE_ARMOR
	special FadeOutMusic
	pause 30
	playsound SFX_THUNDER
	earthquake 40
	showemote EMOTE_SHOCK, NEWISLANDARENA_ARMORED, 15
	waitsfx
	opentext
	writetext ArenaCrackText
	waitbutton
	closetext
	playsound SFX_WALL_OPEN
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear NEWISLANDARENA_ARMORED
	appear NEWISLANDARENA_MEWTWO
	waitsfx
	pause 30
	special FadeInFromBlack
	pause 30
	opentext
	writetext ArenaColdText
	promptbutton
	writetext ArenaQuestionText
	waitbutton
	closetext
	pause 60
	applymovement NEWISLANDARENA_COPY1, ArenaCopyComesRightMovement
	applymovement NEWISLANDARENA_COPY4, ArenaCopyComesLeftMovement
	cry PIKACHU
	waitsfx
	pause 30
	opentext
	writetext ArenaOhText
	promptbutton
	writetext ArenaAsMyselfText
	waitbutton
	closetext
	special RestartMapMusic
	end

.No:
	writetext ArenaWaitsText
	waitbutton
	closetext
	end

ArenaMewtwoScript:
	opentext
	writetext ArenaReadyText
	yesorno
	closetext
	iffalse .No
	cry MEWTWO
	waitsfx
	loadwildmon MEWTWO, 85
	startbattle
	reloadmapafterbattle
	ifequal DRAW, .Ran
	special CheckCaughtCelebi
	iftrue .Caught
	checkevent EVENT_FREED_THE_COPIES
	iftrue .OnceMore
	pause 30
	opentext
	writetext ArenaFreesThemText
	waitbutton
	closetext
	scall ArenaCopiesLeaveScript
.OnceMore:
	opentext
	writetext ArenaOnceMoreText
	waitbutton
	closetext
	end

.Ran:
; a ball that worked is a draw, too
	special CheckCaughtCelebi
	iftrue .Caught
.No:
	opentext
	writetext ArenaWaitsText
	waitbutton
	closetext
	end

.Caught:
	setevent EVENT_CAUGHT_THE_SECOND_MEWTWO
	disappear NEWISLANDARENA_MEWTWO
	pause 30
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Empty
	opentext
	writetext ArenaBallShookText
	waitbutton
	closetext
	scall ArenaCopiesLeaveScript
.Empty:
	opentext
	writetext ArenaQuietText
	waitbutton
	closetext
	end

ArenaCopiesLeaveScript:
; They go out into the world: from now on they can be met in the wild (TryCopyEncounter)
	setevent EVENT_FREED_THE_COPIES
	cry PIKACHU
	waitsfx
	cry CHARIZARD
	waitsfx
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear NEWISLANDARENA_COPY1
	disappear NEWISLANDARENA_COPY2
	disappear NEWISLANDARENA_COPY3
	disappear NEWISLANDARENA_COPY4
	disappear NEWISLANDARENA_COPY5
	disappear NEWISLANDARENA_COPY6
; he must appear on the screen: a movement of somebody who is not there never ends
	appear NEWISLANDARENA_RIVAL
	waitsfx
	turnobject PLAYER, DOWN
	special FadeInFromBlack
	showemote EMOTE_SHOCK, NEWISLANDARENA_RIVAL, 15
	opentext
	writetext ArenaRivalText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear NEWISLANDARENA_RIVAL
	waitsfx
	special FadeInFromBlack
	end

ArenaCopyPikachuScript:
	opentext
	writetext ArenaCopyPikachuText
	cry PIKACHU
	waitbutton
	closetext
	end

ArenaCopyCharizardScript:
	opentext
	writetext ArenaCopyCharizardText
	cry CHARIZARD
	waitbutton
	closetext
	end

ArenaCopyVenusaurScript:
	opentext
	writetext ArenaCopyVenusaurText
	cry VENUSAUR
	waitbutton
	closetext
	end

ArenaCopyWigglytuffScript:
	opentext
	writetext ArenaCopyWigglytuffText
	cry WIGGLYTUFF
	waitbutton
	closetext
	end

ArenaCopyBlastoiseScript:
	opentext
	writetext ArenaCopyBlastoiseText
	cry BLASTOISE
	waitbutton
	closetext
	end

ArenaCopyNinetalesScript:
	opentext
	writetext ArenaCopyNinetalesText
	cry NINETALES
	waitbutton
	closetext
	end

ArenaRivalScript:
	end

ArenaCopyComesRightMovement:
	step RIGHT
	step RIGHT
	step_end

ArenaCopyComesLeftMovement:
	step LEFT
	step LEFT
	step_end

ArenaCopyPikachuText:
	text "The tips of its"
	line "ears are like"
	cont "little teeth."
	done

ArenaCopyCharizardText:
	text "It has dark"
	line "stripes, from the"
	cont "neck to the tail."
	done

ArenaCopyVenusaurText:
	text "It has pale marks,"
	line "like light under"
	cont "water."
	done

ArenaCopyWigglytuffText:
	text "It has stripes. It"
	line "hums the tune of"
	cont "the radio."
	done

ArenaCopyBlastoiseText:
	text "It has dark"
	line "stripes on its"
	cont "forehead."
	done

ArenaCopyNinetalesText:
	text "Nine tails, with a"
	line "ring on every one."
	done

ArenaCameText:
	text "'You came. I"
	line "opened the door"
	cont "myself. It was"
	cont "heavy.'"

	para "'I know what to"
	line "ask now. But they"
	cont "want to go first.'"
	done

ArenaCopiesText:
	text "'These six were"
	line "made to fight. I"
	cont "told them they"
	cont "could go.'"

	para "'They stayed. I do"
	line "not understand"
	cont "it.'"

	para "'Show me.'"
	done

ArenaCopiesWinText:
	text "'They lost.'"
	done

ArenaCopiesLossText:
	text "'Rest. The door is"
	line "open.'"
	done

ArenaStillHereText:
	text "'They're hurt. And"
	line "they are standing"
	cont "in front of me.'"

	para "'In FRONT of me.'"

	para "'Why?'"
	done

ArenaNowMeText:
	text "'Now me. With this"
	line "on. It doesn't"
	cont "break.'"

	para "'Are you ready?'"
	done

ArenaAgainText:
	text "'You came back."
	line "They said you"
	cont "would.'"

	para "'Are you ready?'"
	done

ArenaArmoredBeforeText:
	text "'Then don't hold"
	line "back. I can't.'"
	done

ArenaWaitsText:
	text "'I have waited"
	line "longer than this.'"
	done

ArenaCrackText:
	text "The armor cracked!"
	done

ArenaColdText:
	text "'It's off. It's"
	line "cold.'"

	para "'He wrote it down:"
	line "TO WIN. I have"
	cont "read it. It was"
	cont "all I was for.'"

	para "'I lost. And"
	line "nobody has turned"
	cont "me off.'"
	done

ArenaQuestionText:
	text "'So this is my"
	line "question.'"

	para "'If I'm not strong…"
	line "who stays?'"
	done

ArenaOhText:
	text "'…Oh.'"
	done

ArenaAsMyselfText:
	text "'You. Once more."
	line "Not as what he"
	cont "ordered.'"

	para "'If your BALL can"
	line "hold me, I'll see"
	cont "the world with"
	cont "you.'"

	para "'If it can't, come"
	line "again. I'd like"
	cont "that.'"
	done

ArenaReadyText:
	text "'I'm ready. Are"
	line "you?'"
	done

ArenaOnceMoreText:
	text "'That was good."
	line "Again, when you"
	cont "like. I'm not in a"
	cont "hurry.'"
	done

ArenaBallShookText:
	text "The BALL moved."
	line "Only once, as if"
	cont "it were nodding."

	para "The six copies"
	line "looked at it. Then"
	cont "they looked at the"
	cont "open door."
	done

ArenaRivalText:
	text "<RIVAL>: Hey! Did"
	line "six #MON just"
	cont "run over me?!"

	para "They went down the"
	line "stairs and"
	cont "straight over the"
	cont "sea."

	para "…I was going to"
	line "ask them home. I"
	cont "had it all"
	cont "planned."

	para "<……> <……> <……>"

	para "No. This is"
	line "better."

	para "If you meet one"
	line "out there, be kind"
	cont "to it. Or I'll"
	cont "hear about it."
	done

ArenaFreesThemText:
	text "'They stayed"
	line "because I stayed.'"

	para "'So now I'll say"
	line "it better.'"

	para "'Go and see it."
	line "All of it. And one"
	cont "day, tell me.'"
	done

ArenaQuietText:
	text "The arena is"
	line "empty."

	para "For the first"
	line "time, it's just a"
	cont "room."
	done

NewIslandArena_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  8, 17, NEW_ISLAND_1F, 5
	warp_event  9, 17, NEW_ISLAND_1F, 6

	def_coord_events

	def_bg_events

	def_object_events
	object_event  8,  7, SPRITE_ARMORED_MEWTWO, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, ArenaArmoredMewtwoScript, EVENT_NEW_ISLAND_ARMORED_MEWTWO
	object_event  8,  7, SPRITE_MEWTWO, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, ArenaMewtwoScript, EVENT_NEW_ISLAND_MEWTWO
	object_event  5,  7, SPRITE_PIKACHU, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, ArenaCopyPikachuScript, EVENT_NEW_ISLAND_COPIES
	object_event  4,  9, SPRITE_CHARMANDER, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, ArenaCopyCharizardScript, EVENT_NEW_ISLAND_COPIES
	object_event  5, 11, SPRITE_BULBASAUR, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, ArenaCopyVenusaurScript, EVENT_NEW_ISLAND_COPIES
	object_event 12,  7, SPRITE_JIGGLYPUFF, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, ArenaCopyWigglytuffScript, EVENT_NEW_ISLAND_COPIES
	object_event 13,  9, SPRITE_SQUIRTLE, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, ArenaCopyBlastoiseScript, EVENT_NEW_ISLAND_COPIES
	object_event 12, 11, SPRITE_GROWLITHE, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, ArenaCopyNinetalesScript, EVENT_NEW_ISLAND_COPIES
	object_event  8, 10, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, ArenaRivalScript, EVENT_NEW_ISLAND_ARENA_RIVAL
