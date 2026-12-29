; Blue, and what the people of Kanto remember of Red (ROM 2.0, Phase 2.5).
; Red never speaks, and nobody knows why he is on Mt. Silver.

BeatRedScript::
; Return TRUE if the player has beaten Red. A save from before Phase 2.5 has no
; flag for it, but Red leaves when he is beaten and the Hall of Fame brings him back.
	checkevent EVENT_BEAT_RED
	iftrue .Yes
	checkevent EVENT_BEAT_ELITE_FOUR
	iffalse .No
	checkevent EVENT_OPENED_MT_SILVER
	iffalse .No
	checkevent EVENT_RED_IN_MT_SILVER
	iffalse .No
.Yes:
	setval TRUE
	end

.No:
	setval FALSE
	end

; Each memory is told once, in a text box that is already open. They return TRUE,
; with the box closed, if they said something.
MACRO memory
; name, event flag
\1RemembersScript::
	checkevent \2
	iftrue NothingToRememberScript
	setevent \2
	writetext \1RemembersText
	sjump RememberedScript
ENDM

MACRO memory_of_red_on_mt_silver
\1RemembersScript::
	checkevent \2
	iftrue NothingToRememberScript
	scall BeatRedScript
	iffalse NothingToRememberScript
	setevent \2
	writetext \1RemembersText
	sjump RememberedScript
ENDM

	memory Brock, EVENT_REMEMBERED_BROCK
	memory Misty, EVENT_REMEMBERED_MISTY
	memory Surge, EVENT_REMEMBERED_SURGE
	memory Blaine, EVENT_REMEMBERED_BLAINE
	memory Fuji, EVENT_REMEMBERED_FUJI
	memory Silph, EVENT_REMEMBERED_SILPH_RECEPTIONIST
	memory Oak, EVENT_REMEMBERED_OAK
	memory RedsMomBlue, EVENT_REMEMBERED_REDS_MOM_BLUE
	memory DaisyCinnabar, EVENT_REMEMBERED_DAISY_CINNABAR
	memory DaisyBadge, EVENT_REMEMBERED_DAISY_BADGE
	memory_of_red_on_mt_silver OakRed, EVENT_REMEMBERED_OAK_RED
	memory_of_red_on_mt_silver RedsMomRed, EVENT_REMEMBERED_REDS_MOM_RED
	memory_of_red_on_mt_silver BlueRed, EVENT_REMEMBERED_BLUE_RED
	memory BlueGreen, EVENT_REMEMBERED_BLUE_GREEN
	memory BlueGiovanni, EVENT_REMEMBERED_BLUE_GIOVANNI
	memory AideRival, EVENT_REMEMBERED_ELMS_AIDE_RIVAL
	memory FujiIsland, EVENT_REMEMBERED_FUJI_ISLAND
	memory FujiCopies, EVENT_REMEMBERED_FUJI_COPIES

RememberedScript:
	waitbutton
	closetext
	setval TRUE
	end

NothingToRememberScript:
	setval FALSE
	end

BlueOnRoute22Script::
	opentext
	writetext BlueOnRoute22Text
	waitbutton
	closetext
	setevent EVENT_TALKED_TO_BLUE_ON_ROUTE_22
	end

BlueInRedsRoomScript::
	opentext
	scall BeatRedScript
	iftrue .BeatRed
	writetext BlueInRedsRoomText
	sjump .Done

.BeatRed:
	writetext BlueInRedsRoomBeatRedText
.Done:
	waitbutton
	closetext
	setevent EVENT_TALKED_TO_BLUE_IN_REDS_ROOM
	end

FormerRocketScript::
	opentext
	checkevent EVENT_FORMER_ROCKET_TOLD_HIS_STORY
	iffalse .Story
	checkevent EVENT_RETURNED_MACHINE_PART
	iffalse .Story
	writetext FormerRocketPhoneText
	waitbutton
	closetext
	end

.Story:
	setevent EVENT_FORMER_ROCKET_TOLD_HIS_STORY
	writetext FormerRocketStoryText
	waitbutton
	closetext
	end

BrockRemembersText:
	text "BROCK: Three years"
	line "ago, a boy came in"
	cont "with a PIKACHU."

	para "Against ROCK #-"
	line "MON! I nearly sent"
	cont "him home."

	para "He didn't argue."
	line "He just stood"

	para "there until I took"
	line "out a # BALL."

	para "My floor still has"
	line "the cracks."
	done

MistyRemembersText:
	text "MISTY: RED? He"
	line "walked in soaking"
	cont "wet."

	para "He fell in my pool"
	line "and battled me"
	cont "dripping."

	para "I laughed so hard"
	line "that I forgot to"

	para "heal my STARMIE!"
	done

SurgeRemembersText:
	text "SURGE: I had locks"
	line "here once, hidden"
	cont "in trash cans."

	para "Nobody got past"
	line "them! Then a kid"

	para "named RED searched"
	line "every can. Twice."

	para "No complaints. Not"
	line "one. That's how a"
	cont "soldier does it!"
	done

BlaineRemembersText:
	text "BLAINE: I gave RED"
	line "six quizzes once."

	para "He only nodded or"
	line "shook his head."

	para "All correct! Hah!"

	para "I made up another"
	line "just to hear his"
	cont "voice."

	para "…He shrugged."
	done

FujiRemembersText:
	text "MR.FUJI: You have"
	line "the eyes of a boy"
	cont "I once met."

	para "TEAM ROCKET locked"
	line "me in the tower."

	para "He climbed all the"
	line "way up to find me."

	para "I thanked him the"
	line "whole way down."

	para "At the door he"
	line "bowed, and went on"
	cont "his way."
	done

SilphRemembersText:
	text "Three years ago,"
	line "TEAM ROCKET took"
	cont "all our floors."

	para "We hid under the"
	line "desks."

	para "Then a boy took"
	line "the elevator. Up"
	cont "he went."

	para "An hour later they"
	line "were all running"
	cont "out the door."

	para "I never learned"
	line "his name."
	done

OakRemembersText:
	text "OAK: You remind me"
	line "of a boy I knew."

	para "I gave him a blank"
	line "#DEX."

	para "He brought it back"
	line "full."

	para "I asked what he'd"
	line "seen out there. He"
	cont "only smiled."
	done

RedsMomBlueRemembersText:
	text "BLUE comes by now"
	line "and then."

	para "He goes to RED's"
	line "room and sits"

	para "there. He thinks I"
	line "can't hear him"

	para "talking to the TV."
	done

DaisyCinnabarRemembersText:
	text "DAISY: My brother"
	line "came home from"

	para "CINNABAR in such a"
	line "strange mood."

	para "He was up polish-"
	line "ing his # BALLS"
	cont "all night."

	para "What did you say"
	line "to him?"
	done

DaisyBadgeRemembersText:
	text "DAISY: You beat my"
	line "brother?"

	para "He slammed the"
	line "door so hard…"

	para "And then I heard"
	line "him laughing."

	para "I'd missed that."
	done

OakRedRemembersText:
	text "OAK: So that is"
	line "where he went! The"
	cont "top of MT.SILVER…"

	para "I won't ask what"
	line "he's doing there."

	para "If he wanted me to"
	line "know, he would…"

	para "…No. He wouldn't"
	line "tell me."
	done

RedsMomRedRemembersText:
	text "You met RED? Up on"
	line "MT.SILVER?"

	para "…Is he eating? Is"
	line "he warm enough?"

	para "He just looked at"
	line "you, and didn't"
	cont "say a word?"

	para "That's him. That's"
	line "my boy!"

	para "Thank you, dear."
	done

BlueRedRemembersText:
	text "BLUE: …You met"
	line "RED."

	para "Don't bother. Your"
	line "face says it all."

	para "Did he say any-"
	line "thing?"

	para "Heh. Of course he"
	line "didn't."

	para "And you won. You"
	line "actually won."

	para "I wanted it to be"
	line "me, you know."

	para "…I'm glad it was"
	line "you."
	done

BlueOnRoute22Text:
	text "BLUE: You too?"

	para "I come here when I"
	line "need to think."

	para "RED and I battled"
	line "right here. Twice."

	para "The first time, I"
	line "laughed at him."

	para "The second time, I"
	line "didn't."

	para "He never said one"
	line "word, win or lose."

	para "I guess I talked"
	line "enough for two."

	para "…Anyway. Smell ya"
	line "later!"
	done

BlueInRedsRoomText:
	text "BLUE: …Oh. You."

	para "RED's mom lets me"
	line "come up here."

	para "See that game?"
	line "It's on pause."

	para "He was winning. He"
	line "put it down and"
	cont "went out."

	para "That was three"
	line "years ago."

	para "I keep saying I'll"
	line "turn it off."

	para "…Don't you tell"
	line "anybody. Got it?"
	done

BlueInRedsRoomBeatRedText:
	text "BLUE: I heard. You"
	line "found RED, and you"
	cont "won."

	para "Is he coming home?"

	para "…Nah. Don't answer"
	line "that."

	para "See this game?"

	para "It's been on pause"
	line "for three years."

	para "I guess it's my"
	line "turn now."

	para "…He left me one"
	line "life. Typical!"
	done

FormerRocketStoryText:
	text "I used to work"
	line "downstairs. In a"
	cont "black uniform."

	para "Then a kid came"
	line "down. One kid!"

	para "He beat every one"
	line "of us, and didn't"
	cont "say a thing."

	para "He didn't look mad"
	line "at all. That was"

	para "the scary part."

	para "I sell popcorn"
	line "now. I sleep well."
	done

FormerRocketPhoneText:
	text "Somebody called me"
	line "last week."

	para "'Do you want your"
	line "old job back?'"

	para "I hung up."

	para "…I wonder who else"
	line "got that call."
	done

BlueGreenRemembersText:
	text "BLUE: A girl who"
	line "spins a # BALL"
	cont "on one finger?"

	para "…No way. She's"
	line "back in KANTO?"

	para "If it's her, watch"
	line "your pockets."

	para "She beat me once."
	line "ONCE. Don't ask."
	done

BlueGiovanniRemembersText:
	text "BLUE: So he's"
	line "really back. This"
	cont "was HIS GYM, you"
	cont "know."

	para "I found his old"
	line "trophy in a"
	cont "drawer. I never"
	cont "threw it out."

	para "You beat him in"
	line "his own office?"

	para "…Put that on YOUR"
	line "trophy, <PLAYER>."
	done

AideRivalRemembersText:
	text "That red-haired"
	line "boy came back!"

	para "He walked in and"
	line "said 'It was me.'"
	cont "His voice cracked."

	para "He held out the"
	line "BALL to give it"
	cont "back."

	para "PROF.ELM opened"
	line "it. It ran and hid"
	cont "behind the boy!"

	para "PROF.ELM laughed."
	line "He said it had"
	cont "made up its mind."
	done

FujiIslandRemembersText:
	text "MR.FUJI: You smell"
	line "of the sea."

	para "<……> <……> <……>"

	para "There was a"
	line "blanket. Is it"
	cont "still on the"
	cont "couch?"

	para "I was young. I"
	line "thought making was"
	cont "the same as"
	cont "loving."

	para "I opened one door."
	line "I thought that one"
	cont "was enough."

	para "A second one…? So"
	line "they did it again."

	para "People here call"
	line "me kind. I was"
	cont "only ever sorry."

	para "If it asks you"
	line "something, don't be"
	cont "clever. Stay, and"
	cont "listen."
	done

FujiCopiesRemembersText:
	text "MR.FUJI: 'Who"
	line "stays?' It asked"
	cont "that?"

	para "<……> <……> <……>"

	para "We had forty"
	line "people in that"
	cont "building. None of"
	cont "us thought to say"
	cont "it."

	para "Thank you for"
	line "being there. And"
	cont "for staying."
	done
