; The Trine Isles (Phase 2.14), optional and in the middle of the Johto journey. Sailor
; James, in Olivine City after Jasmine's badge, battles the player and then takes them there.

OlivineJamesScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_SAILOR_JAMES
	iftrue .Beaten
	writetext JamesChallengeText
	yesorno
	iffalse .NoBattle
	writetext JamesAcceptedText
	waitbutton
	closetext
; these two are read from the bank of the map: see maps/OlivineCity.asm
	winlosstext OlivineCityJamesWinText, OlivineCityJamesLossText
	loadtrainer SAILOR, JAMES2
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_SAILOR_JAMES
	opentext
	writetext JamesStoryText
	sjump .Ask

.NoBattle:
	writetext JamesNoBattleText
	waitbutton
	closetext
	end

.Beaten:
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue .Calm
	writetext JamesAgainText
	sjump .Ask

.Calm:
	writetext JamesCalmText
.Ask:
	yesorno
	iffalse .No
	writetext JamesLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	waitsfx
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue .Quiet
	playsound SFX_THUNDER
	waitsfx
.Quiet:
	warp TRINE_ISLES, 24, 42
	end

.No:
	writetext JamesWaitsText
	waitbutton
	closetext
	end

TrineIslesJamesScript:
	faceplayer
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue .Calm
	checkevent EVENT_MET_THE_KEEPER
	iftrue .Busy
	writetext JamesArrivedText
	sjump .Ask

.Busy:
	writetext JamesBoatText
	sjump .Ask

.Calm:
	writetext JamesBoatCalmText
.Ask:
	yesorno
	iffalse .No
	writetext JamesLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	waitsfx
	warp OLIVINE_CITY, 20, 23
	end

.No:
	writetext JamesWaitsText
	waitbutton
	closetext
	end

JamesChallengeText:
	text "You there! You've"
	line "got JASMINE's"
	cont "badge."

	para "I'm JAMES. My boat"
	line "goes where the"
	cont "FAST SHIP won't."

	para "I need somebody"
	line "strong. Show me,"
	cont "and I'll tell you"
	cont "why. A battle?"
	done

JamesAcceptedText:
	text "Ha! DONPHAN's been"
	line "asleep on the deck"
	cont "all week. Watch"
	cont "your toes!"
	done

JamesNoBattleText:
	text "Another day, then."
	line "We'll be here,"
	cont "DONPHAN and me."
	done

JamesStoryText:
	text "You're the one."
	line "Here's the trouble."

	para "West of here are"
	line "the TRINE ISLES."
	cont "Three birds live"
	cont "there, and they"
	cont "keep the sea calm."

	para "A company came:"
	line "MERIDIAN. It sells"
	cont "good weather to"
	cont "ships."

	para "Funny thing. The"
	line "storms came on the"
	cont "same day."

	para "They offered me a"
	line "job. I threw them"
	cont "off my boat."

	para "You'll need some-"
	line "one that can SURF."
	cont "Want to go?"
	done

JamesAgainText:
	text "The storm over the"
	line "TRINE ISLES is"
	cont "getting worse."

	para "Shall we cross?"
	done

JamesCalmText:
	text "Flat sea, free of"
	line "charge. MERIDIAN's"
	cont "phone just rings"
	cont "and rings."

	para "Shall we visit the"
	line "TRINE ISLES?"
	done

JamesLeavesText:
	text "All aboard! Sit on"
	line "the other side"
	cont "from DONPHAN, or"
	cont "we'll tip over!"
	done

JamesWaitsText:
	text "Say when. I'm not"
	line "going anywhere."
	done

JamesArrivedText:
	text "Here we are. Talk"
	line "to the KEEPER, in"
	cont "the house up"
	cont "there."

	para "Or do you want to"
	line "go back already?"
	done

JamesBoatText:
	text "I saw men in"
	line "uniform on every"
	cont "isle, and a"
	cont "station south-"
	cont "east."

	para "Need a ride back"
	line "to OLIVINE?"
	done

JamesBoatCalmText:
	text "I saw it. I was"
	line "right here, and it"
	cont "went under my"
	cont "boat."

	para "DONPHAN waved his"
	line "trunk. It waved a"
	cont "wing. I swear!"

	para "Back to OLIVINE?"
	done
