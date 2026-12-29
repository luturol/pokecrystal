; Team Rocket, the investigation (ROM 2.0, Phase 2.7): the longer scripts and the
; texts of the maps of the quest, which have no room for them.
; Three clues, in any order. Green, on the roof of Celadon Mansion, repeats what is
; known and what is missing.

GreenInvestigationScript:
	faceplayer
	opentext
	checkevent EVENT_STARTED_ROCKET_INVESTIGATION
	iftrue .Review
	writetext GreenThreeThingsText
	promptbutton
	writetext GreenThreeThingsListText
	waitbutton
	closetext
	setevent EVENT_STARTED_ROCKET_INVESTIGATION
	end

.Review:
	writetext GreenLetsSeeText
	promptbutton
	checkevent EVENT_FOUND_CLUE_POWER
	iftrue .PowerYes
	writetext GreenPowerNoText
	sjump .Letters

.PowerYes:
	writetext GreenPowerYesText
.Letters:
	promptbutton
	checkevent EVENT_FOUND_CLUE_LETTERS
	iftrue .LettersYes
	writetext GreenLettersNoText
	sjump .Tanks

.LettersYes:
	writetext GreenLettersYesText
.Tanks:
	promptbutton
	checkevent EVENT_FOUND_CLUE_TANKS
	iftrue .TanksYes
	writetext GreenTanksNoText
	sjump .Missing

.TanksYes:
	writetext GreenTanksYesText
	checkevent EVENT_FOUND_CLUE_POWER
	iffalse .Missing
	checkevent EVENT_FOUND_CLUE_LETTERS
	iftrue .Solved
.Missing:
	promptbutton
	writetext GreenKeepLookingText
	waitbutton
	closetext
	end

.Solved:
	promptbutton
	writetext GreenSolvedText
	checkevent EVENT_BLUE_IN_CINNABAR
	iffalse .WithoutBlue
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	appear CELADONMANSIONROOF_BLUE
	waitsfx
	showemote EMOTE_SHOCK, CELADONMANSIONROOF_GREEN, 15
	applymovement CELADONMANSIONROOF_BLUE, GreenBlueArrivesMovement
	opentext
	writetext GreenBlueText1
	waitbutton
	closetext
	turnobject CELADONMANSIONROOF_GREEN, RIGHT
	opentext
	writetext GreenBlueText2
	promptbutton
	writetext GreenBlueText3
.WithoutBlue:
	promptbutton
	writetext GreenGoodbyeText
	waitbutton
	closetext
	setevent EVENT_SOLVED_ROCKET_INVESTIGATION
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONMANSIONROOF_GREEN
	disappear CELADONMANSIONROOF_BLUE
	waitsfx
	special FadeInFromBlack
	end

GreenBlueArrivesMovement:
	step DOWN
	step DOWN
	step LEFT
	step_end

PowerPlantManagerInvestigationScript:
; Return TRUE if he talked about the lost power
	checkevent EVENT_STARTED_ROCKET_INVESTIGATION
	iffalse InvestigationNothingScript
	checkevent EVENT_SOLVED_ROCKET_INVESTIGATION
	iftrue InvestigationNothingScript
	checkevent EVENT_FOUND_CLUE_POWER
	iftrue .Found
	writetext PowerPlantManagerPowerLeaksText
	sjump InvestigationSaidScript

.Found:
	writetext PowerPlantManagerFoundCableText
InvestigationSaidScript:
	waitbutton
	closetext
	setval TRUE
	end

InvestigationNothingScript:
	setval FALSE
	end

PowerPlantEngineerBeforeScript:
	faceplayer
	opentext
	writetext PowerPlantEngineerText
	waitbutton
	closetext
	end

PowerPlantEngineerAfterScript:
	opentext
	writetext PowerPlantEngineerAfterText
	waitbutton
	closetext
	setevent EVENT_FOUND_CLUE_POWER
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear POWERPLANT_ENGINEER
	waitsfx
	special FadeInFromBlack
	end

LavenderWifeBeforeScript:
	writetext LavenderWifeText
	waitbutton
	closetext
	playsound SFX_ENTER_DOOR
	waitsfx
	opentext
	writetext LavenderKnockText
	waitbutton
	closetext
	appear LAVENDERSPEECHHOUSE_MAIL_CARRIER
	readvar VAR_FACING
	ifequal UP, .PlayerInTheWay
	applymovement LAVENDERSPEECHHOUSE_MAIL_CARRIER, LavenderCarrierArrivesMovement
	sjump .Arrived

.PlayerInTheWay:
	applymovement LAVENDERSPEECHHOUSE_MAIL_CARRIER, LavenderCarrierStopsMovement
.Arrived:
	turnobject PLAYER, DOWN
	opentext
	writetext LavenderCarrierText
	waitbutton
	closetext
	end

LavenderCarrierArrivesMovement:
	step UP
LavenderCarrierStopsMovement:
	step UP
	step_end

LavenderCarrierAfterScript:
	opentext
	writetext LavenderCarrierAfterText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear LAVENDERSPEECHHOUSE_MAIL_CARRIER
	waitsfx
	special FadeInFromBlack
	opentext
	writetext LavenderWifeAfterText
	waitbutton
	closetext
	setevent EVENT_FOUND_CLUE_LETTERS
	end

LavenderWifeWaitingScript:
	writetext LavenderWifeWaitingText
	waitbutton
	closetext
	end

SilphGuardInvestigationScript:
; Return TRUE if he talked about the crates
	checkevent EVENT_STARTED_ROCKET_INVESTIGATION
	iffalse InvestigationNothingScript
	checkevent EVENT_SILPH_CO_GUARD_THANKED_PLAYER
	iftrue InvestigationNothingScript
	checkevent EVENT_FOUND_CLUE_TANKS
	iftrue .Thanks
	checkevent EVENT_SILPH_CO_GUARD_LET_PLAYER_UP
	iftrue .GoUp
	writetext SilphGuardCratesText
	waitbutton
	closetext
	setevent EVENT_SILPH_CO_GUARD_LET_PLAYER_UP
	applymovement SILPHCO1F_OFFICER, SilphGuardStepsAsideMovement
	turnobject SILPHCO1F_OFFICER, DOWN
	setval TRUE
	end

.GoUp:
	writetext SilphGuardGoUpText
	sjump InvestigationSaidScript

.Thanks:
	setevent EVENT_SILPH_CO_GUARD_THANKED_PLAYER
	writetext SilphGuardThanksText
	sjump InvestigationSaidScript

SilphGuardStepsAsideMovement:
	step LEFT
	step_end

GreenThreeThingsText:
	text "GIRL: There you"
	line "are! I need a"
	cont "pair of legs."
	done

GreenThreeThingsListText:
	text "Three things are"
	line "wrong in KANTO."

	para "At night, power"
	line "disappears from"
	cont "the POWER PLANT."

	para "In LAVENDER TOWN,"
	line "a scientist never"
	cont "came home."

	para "And SILPH CO. is"
	line "missing crates."

	para "All of it is one"
	line "thing. I feel it."

	para "Pick any of them."
	line "I'll be up here."
	done

GreenLetsSeeText:
	text "GIRL: You're back!"
	line "What do we know?"
	done

GreenPowerYesText:
	text "The power goes"
	line "south, by a cable"
	cont "under the sea."
	done

GreenPowerNoText:
	text "At night, power"
	line "disappears from"
	cont "the POWER PLANT."
	done

GreenLettersYesText:
	text "The scientist's"
	line "letters are full"
	cont "of volcanic ash."
	done

GreenLettersNoText:
	text "Find the wife of"
	line "the scientist, in"
	cont "LAVENDER TOWN."
	done

GreenTanksYesText:
	text "Six glass tanks"
	line "left SILPH CO. on"
	cont "a boat."
	done

GreenTanksNoText:
	text "Crates are missing"
	line "from SILPH CO. Ask"
	cont "the guard."
	done

GreenKeepLookingText:
	text "We're close. Keep"
	line "looking!"
	done

GreenSolvedText:
	text "South, over the"
	line "sea… Ash… A boat…"

	para "…I'm so slow! It's"
	line "CINNABAR!"

	para "The lab burned"
	line "down. Everybody"
	cont "saw it burn."

	para "Nobody ever asked"
	line "what was under it."

	para "You caught up with"
	line "me, so here it is."

	para "My name is GREEN."
	line "I'm from PALLET"

	para "TOWN. I grew up"
	line "next to two boys."

	para "One never talked,"
	line "and one never"
	cont "stopped."
	done

GreenBlueText1:
	text "BLUE: I knew it!"

	para "Who else spins"
	line "# BALLS like"
	cont "that?"
	done

GreenBlueText2:
	text "GREEN: Oh, BLUE!"
	line "You're taller. Any"
	cont "better at battles?"
	done

GreenBlueText3:
	text "BLUE: You still"
	line "owe me ¥500!"

	para "…CINNABAR, huh? I"
	line "was standing right"
	cont "on top of it."
	done

GreenGoodbyeText:
	text "GREEN: I'm off to"
	line "CINNABAR ISLAND."

	para "There must be a"
	line "door somewhere."

	para "Come when you're"
	line "ready, <PLAYER>."

	para "And thanks. I'm"
	line "not used to help."
	done

PowerPlantManagerPowerLeaksText:
	text "MANAGER: Every"
	line "night, my genera-"
	cont "tor loses power!"

	para "The meter says it"
	line "goes south. What's"
	cont "south? The sea!"

	para "Only the new man"
	line "works at night."

	para "You'll find him in"
	line "the east wing."
	done

PowerPlantManagerFoundCableText:
	text "MANAGER: A cable"
	line "that isn't on any"
	cont "of my plans?!"

	para "I'll cut it! …No?"
	line "You want to know"
	cont "where it goes?"

	para "…Fine. But I'm"
	line "watching it!"
	done

PowerPlantEngineerText:
	text "I'm the night en-"
	line "gineer. Nothing to"
	cont "see here."

	para "That cable? What"
	line "cable? You didn't"
	cont "see any cable!"
	done

PowerPlantEngineerAfterText:
	text "They told me not"
	line "to ask questions."

	para "It goes into the"
	line "sea. South. That's"
	cont "all I know!"

	para "I just wanted a"
	line "quiet job…"
	done

LavenderWifeText:
	text "My husband is a"
	line "scientist. He got"
	cont "a wonderful job."

	para "He writes me every"
	line "week: 'I am well."
	cont "Do not worry.'"

	para "<……> <……> <……>"

	para "'Dear wife', he"
	line "writes."

	para "He has never once"
	line "called me that."

	para "And the paper… It"
	line "blackens my hands."
	done

LavenderKnockText:
	text "…Oh! Somebody's at"
	line "the door."
	done

LavenderCarrierText:
	text "MAIL! Another let-"
	line "ter for the lady!"

	para "…Who's this? I was"
	line "told she's alone."

	para "You've been read-"
	line "ing her letters,"
	cont "haven't you?"
	done

LavenderCarrierAfterText:
	text "I only carry them!"
	line "Somebody else does"
	cont "the writing."

	para "There are eleven"
	line "families. Eleven!"

	para "I bring them all"
	line "from the boat. I"
	cont "sneeze for days."
	done

LavenderWifeAfterText:
	text "Eleven letters, in"
	line "the same writing…"

	para "This isn't dust,"
	line "dear. It's ash."

	para "My husband is"
	line "where there was a"
	cont "volcano."

	para "Please find him."
	done

LavenderWifeWaitingText:
	text "I still set the"
	line "table for two."
	done

SilphGuardCratesText:
	text "Not again! Three"
	line "more crates are"
	cont "gone!"

	para "They take them at"
	line "night, from the"
	cont "room upstairs."

	para "I can't leave the"
	line "door, and nobody"
	cont "believes me…"

	para "You look strong."
	line "Would you go up"
	cont "and take a look?"
	done

SilphGuardGoUpText:
	text "The stairs are"
	line "behind me. Please"
	cont "be careful!"
	done

SilphGuardThanksText:
	text "You caught them?"
	line "In MY building?!"

	para "I'm asking for a"
	line "raise. Thank you!"
	done
