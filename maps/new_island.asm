; New Island (ROM 2.0, Phase 2.10): the ferryman of Vermilion City, who takes the player
; there on a Lapras after Giovanni is beaten.

VermilionFerrymanScript:
	faceplayer
	opentext
	checkevent EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND
	iftrue .Calm
	checkevent EVENT_GOT_NEW_ISLAND_LETTER
	iftrue .Again
	setevent EVENT_GOT_NEW_ISLAND_LETTER
	writetext FerrymanLetterText
	promptbutton
	writetext NewIslandLetterText
	promptbutton
	writetext FerrymanStormText
	sjump .Ask

.Again:
	writetext FerrymanAgainText
	sjump .Ask

.Calm:
	checkevent EVENT_FREED_THE_COPIES
	iftrue .Ended
	checkevent EVENT_REMEMBERED_FUJI_ISLAND
	iftrue .SecondLetter
	writetext FerrymanCalmText
	sjump .Ask

.SecondLetter:
	writetext FerrymanSecondLetterText
	sjump .Ask

.Ended:
	writetext FerrymanEndedText
.Ask:
	yesorno
	iffalse .No
	writetext FerrymanLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	waitsfx
	playsound SFX_THUNDER
	waitsfx
	warp NEW_ISLAND, 9, 17
	end

.No:
	writetext FerrymanNoText
	waitbutton
	closetext
	end

VermilionFerryLaprasScript:
	opentext
	writetext FerryLaprasText
	cry LAPRAS
	waitbutton
	closetext
	end

FerrymanLetterText:
	text "You're <PLAYER>?"
	line "She said so. My"
	cont "LAPRAS."

	para "She came up this"
	line "morning with a"
	cont "letter in her"
	cont "mouth. It was dry."

	para "It has your name"
	line "on it."
	done

NewIslandLetterText:
	text "'You took his"
	line "office. Come and"
	cont "see what he wanted"
	cont "with it.'"

	para "There's no name."
	line "Only a map: a ring"
	cont "in the open sea."
	done

FerrymanStormText:
	text "I know that water."
	line "There's a storm on"
	cont "it that never"
	cont "moves."

	para "She isn't scared of"
	line "it. So I'm not,"
	cont "either. Much."

	para "Shall we go?"
	done

FerrymanAgainText:
	text "To the island in"
	line "the storm?"
	done

FerrymanCalmText:
	text "The sea's as flat"
	line "as a plate these"
	cont "days."

	para "You know, only one"
	line "other man ever"
	cont "asked me for that"
	cont "island."

	para "A kind old man,"
	line "from LAVENDER. He"
	cont "cried the whole"
	cont "way home."

	para "Shall we go?"
	done

FerrymanLeavesText:
	text "Hold on to her"
	line "neck. Not her"
	cont "ears!"
	done

FerrymanNoText:
	text "Good. I mean…"
	line "whenever you like."
	done

FerryLaprasText:
	text "LAPRAS: Kyuuu!"
	done

FerrymanSecondLetterText:
	text "Another letter!"
	line "She won't let go of"
	cont "it. It's one word."

	para "'COME.'"

	para "Shall we go?"
	done

FerrymanEndedText:
	text "A man in a dark"
	line "suit crossed"
	cont "yesterday. He"
	cont "stood at the door"
	cont "for an hour."

	para "On the way back he"
	line "asked if it had"
	cont "said anything"
	cont "about him."

	para "I said I didn't"
	line "know. He left"
	cont "without his"
	cont "change."

	para "Shall we go?"
	done
