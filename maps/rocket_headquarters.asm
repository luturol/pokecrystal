; Team Rocket, the laboratory and the headquarters (ROM 2.0, Phase 2.8): scenes and
; texts of the maps that have no room for them.

CinnabarGreenScript:
	faceplayer
	opentext
	checkevent EVENT_RESCUED_DR_HALE
	iftrue .Rescued
	checkevent EVENT_GREEN_SHOWED_THE_LABORATORY
	iftrue .Again
	setevent EVENT_GREEN_SHOWED_THE_LABORATORY
	writetext CinnabarGreenText
	waitbutton
	closetext
	end

.Again:
	writetext CinnabarGreenAgainText
	waitbutton
	closetext
	end

.Rescued:
	writetext CinnabarGreenRescuedText
	waitbutton
	closetext
	end

LabHaleScript:
	faceplayer
	opentext
	writetext LabHaleText
	promptbutton
	writetext LabHaleBossText
	waitbutton
	closetext
	setevent EVENT_RESCUED_DR_HALE
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CINNABARLABB2F_DR_HALE
	disappear CINNABARLABB2F_COLLEAGUE1
	disappear CINNABARLABB2F_COLLEAGUE2
	disappear CINNABARLABB2F_VOSS
	disappear CINNABARLABB2F_ROCKET
	waitsfx
	special FadeInFromBlack
	end

LavenderHaleHomeScript:
	checkevent EVENT_FREED_THE_COPIES
	iftrue .SixMore
	checkevent EVENT_BEAT_GIOVANNI
	iftrue .Rival
	writetext LavenderHaleText
	sjump .Close

.SixMore:
; where the copies have been seen (see CopyHabitats)
	writetext LavenderHaleSixMoreText
	promptbutton
	random 6
	ifequal 0, .Charizard
	ifequal 1, .Blastoise
	ifequal 2, .Venusaur
	ifequal 3, .Pikachu
	ifequal 4, .Wigglytuff
	writetext LavenderHaleNinetalesText
	sjump .Close

.Charizard:
	writetext LavenderHaleCharizardText
	sjump .Close

.Blastoise:
	writetext LavenderHaleBlastoiseText
	sjump .Close

.Venusaur:
	writetext LavenderHaleVenusaurText
	sjump .Close

.Pikachu:
	writetext LavenderHalePikachuText
	sjump .Close

.Wigglytuff:
	writetext LavenderHaleWigglytuffText
	sjump .Close

.Rival:
	writetext LavenderHaleRivalText
.Close:
	waitbutton
	closetext
	turnobject LAVENDERSPEECHHOUSE_DR_HALE, LEFT
	end

LavenderWifeHomeScript:
	checkevent EVENT_GOT_REWARD_FROM_DR_HALE
	iftrue .Happy
	writetext LavenderWifeHomeText
	promptbutton
	verbosegiveitem PP_UP
	iffalse .NoRoom
	setevent EVENT_GOT_REWARD_FROM_DR_HALE
.Happy:
	writetext LavenderWifeHappyText
	waitbutton
.NoRoom:
	closetext
	end

HideoutVoiceScript:
	playsound SFX_EXIT_BUILDING
	appear CELADONHIDEOUTB3F_GREEN
	waitsfx
	applymovement CELADONHIDEOUTB3F_GREEN, HideoutGreenArrivesMovement
	opentext
	writetext HideoutGreenArrivesText
	waitbutton
	closetext
	special FadeOutMusic
	pause 30
	showemote EMOTE_SHOCK, CELADONHIDEOUTB3F_EXECUTIVE, 15
	turnobject CELADONHIDEOUTB3F_EXECUTIVE, UP
	opentext
	writetext HideoutVoiceText
	promptbutton
	writetext HideoutExecutiveSirText
	promptbutton
	writetext HideoutVoiceText2
	waitbutton
	closetext
	pause 30
	setevent EVENT_CLEARED_CELADON_HIDEOUT
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONHIDEOUTB3F_EXECUTIVE
	waitsfx
	special FadeInFromBlack
	turnobject PLAYER, DOWN
	opentext
	writetext HideoutGreenLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONHIDEOUTB3F_GREEN
	waitsfx
	special FadeInFromBlack
	special RestartMapMusic
	end

HideoutGreenArrivesMovement:
	step UP
	step UP
	step_end

CinnabarGreenText:
	text "GREEN: Under the"
	line "cliff! I walked"
	cont "past it all week."

	para "It smells of smoke"
	line "in there, and of"
	cont "something alive."

	para "I'll keep the way"
	line "out clear."

	para "You're better than"
	line "me in a crowd."
	done

CinnabarGreenAgainText:
	text "GREEN: Go on. I've"
	line "got the door."
	done

CinnabarGreenRescuedText:
	text "GREEN: They came"
	line "out coughing, but"
	cont "they came out!"

	para "…The GAME CORNER?"
	line "Behind the poster?"

	para "I sat on that roof"
	line "for weeks. I was"
	cont "looking at it!"

	para "You go first. I'll"
	line "take these people"
	cont "to a boat."
	done

LabHaleText:
	text "You're not one of"
	line "them. Then who…?"

	para "My wife sent you?!"
	line "She knew the let-"
	cont "ters weren't mine?"

	para "<……> <……> <……>"

	para "She always knows."

	para "They said it was"
	line "medicine. Then I"
	cont "saw the tanks."

	para "They grow copies."
	line "From old MEWTWO"
	cont "research."
	done

LabHaleBossText:
	text "All the data went"
	line "to CELADON. Under"
	cont "the GAME CORNER."

	para "There's a switch"
	line "behind a poster."

	para "I never saw the"
	line "man who pays. We"
	cont "only heard him."

	para "When he spoke,"
	line "everybody stood"
	cont "up."

	para "And the #MON in"
	line "the tanks…"

	para "They're alive. You"
	line "can't just switch"
	cont "them off."

	para "We'll stay in"
	line "touch, and look"
	cont "after them."
	done

LavenderHaleText:
	text "DR.HALE: I'm home."
	line "Really home."

	para "She made me sign"
	line "my own name before"
	cont "she let me in!"
	done

LavenderWifeHomeText:
	text "He called me by my"
	line "name at the door."

	para "I'd know him any-"
	line "where."

	para "Here. He says you"
	line "should have this."
	done

LavenderWifeHappyText:
	text "The table is set"
	line "for two again."
	done

HideoutGreenArrivesText:
	text "GREEN: Quiet! That"
	line "speaker is on."
	done

HideoutVoiceText:
	text "<……> <……> <……>"

	para "'Stand up. You did"
	line "what I needed. You"
	cont "bought me time.'"
	done

HideoutExecutiveSirText:
	text "GIOVANNI! Sir! I…"
	line "It was a child!"
	done

HideoutVoiceText2:
	text "'It is always a"
	line "child.'"

	para "'Three years ago"
	line "one took all I had"
	cont "without a word.'"

	para "'You. You broke a"
	line "laboratory.'"

	para "'But I still have"
	line "the idea. Ideas"
	cont "don't burn.'"

	para "'Enjoy your victo-"
	line "ry. I did, too,"
	cont "while it lasted.'"
	done

HideoutGreenLeavesText:
	text "GREEN: …So it's"
	line "true. He's back."

	para "BLUE has to hear"
	line "this. And there's"
	cont "somebody else…"

	para "Never mind. I'm"
	line "only guessing."

	para "He knows your face"
	line "now, <PLAYER>."

	para "Rest. Train. He'll"
	line "make the next"
	cont "move."
	done
