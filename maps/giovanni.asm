; Giovanni (ROM 2.0, Phase 2.9): where Green finds him, Tohjo Falls, and his office,
; with the rival. This file must stay in the bank of CeladonHideoutB3F, which uses its
; scripts and the texts of the battle.

GameCornerGreenScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_GIOVANNI
	iftrue .Goodbye
	checkevent EVENT_MET_GIOVANNI
	iftrue .Invited
	checkevent EVENT_GREEN_FOUND_GIOVANNI
	iftrue .Again
	setevent EVENT_GREEN_FOUND_GIOVANNI
	writetext GreenFoundGiovanniText
	sjump .Close

.Again:
	writetext GreenFoundGiovanniAgainText
	sjump .Close

.Invited:
	writetext GreenInvitationText
.Close:
	waitbutton
	closetext
	end

.Goodbye:
	writetext GreenSaysGoodbyeText
	waitbutton
	closetext
	setevent EVENT_GREEN_SAID_GOODBYE
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONGAMECORNER_GREEN
	waitsfx
	special FadeInFromBlack
	end

TohjoGiovanniScript:
	opentext
	writetext TohjoGiovanniText
	waitbutton
	closetext
	faceplayer
	pause 15
	opentext
	writetext TohjoGiovanniLostText
	promptbutton
	writetext TohjoGiovanniJobText
	yesorno
	iffalse .No
	setevent EVENT_ACCEPTED_GIOVANNIS_JOB
	writetext TohjoGiovanniYesText
	sjump .Answered

.No:
	writetext TohjoGiovanniNoText
.Answered:
	promptbutton
	writetext TohjoGiovanniInvitesText
	waitbutton
	closetext
	setevent EVENT_MET_GIOVANNI
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear TOHJOFALLS_GIOVANNI
	pause 15
	special FadeInFromBlack
	opentext
	writetext TohjoGiovanniRadioText
	waitbutton
	closetext
	end

OfficeGiovanniScript:
	faceplayer
	checkevent EVENT_CONFRONTED_GIOVANNI
	iftrue .Again
	opentext
	writetext OfficeGiovanniText
	promptbutton
	checkevent EVENT_ACCEPTED_GIOVANNIS_JOB
	iftrue .Accepted
	writetext OfficeJobNoText
	sjump .Mewtwo

.Accepted:
	writetext OfficeJobYesText
.Mewtwo:
	promptbutton
	writetext OfficeMewtwoText
	waitbutton
	closetext
	special FadeOutMusic
	pause 30
; the rival comes in
	playsound SFX_EXIT_BUILDING
	moveobject CELADONHIDEOUTB3F_RIVAL, 7, 9
	appear CELADONHIDEOUTB3F_RIVAL
	waitsfx
	showemote EMOTE_SHOCK, CELADONHIDEOUTB3F_GIOVANNI, 15
	applymovement CELADONHIDEOUTB3F_RIVAL, OfficeRivalArrivesMovement
	turnobject CELADONHIDEOUTB3F_GIOVANNI, RIGHT
	opentext
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iftrue .Known
	writetext OfficeRivalUnknownText
	sjump .Asks

.Known:
	writetext OfficeRivalKnownText
.Asks:
	waitbutton
	closetext
	pause 15
	opentext
	writetext OfficeGrownText
	promptbutton
	writetext OfficeAsksText
	promptbutton
	writetext OfficeListText
	promptbutton
	writetext OfficeWholeListText
	promptbutton
	writetext OfficeAtHomeText
	waitbutton
	closetext
	pause 60
	turnobject CELADONHIDEOUTB3F_RIVAL, DOWN
	opentext
	writetext OfficeFatherText
	promptbutton
	writetext OfficeThenDoItText
	waitbutton
	closetext
	pause 30
	turnobject CELADONHIDEOUTB3F_RIVAL, LEFT
	opentext
	writetext OfficeNoText
	waitbutton
	closetext
	checkevent EVENT_GOT_RIVALS_TEDDIURSA
	iffalse .Heal
	special FindRivalsMon
	ifnotequal RIVALS_MON_IN_PARTY, .Heal
	opentext
	writetext OfficeTeddiursaText
	promptbutton
	checkevent EVENT_RIVAL_ADMITTED_HE_WAS_WRONG
	iftrue .Admitted
	writetext OfficeTeddiursaNotYetText
	sjump .TalkedAboutIt

.Admitted:
	writetext OfficeTeddiursaAdmittedText
.TalkedAboutIt:
	waitbutton
	closetext
.Heal:
	opentext
	writetext OfficeHealText
	waitbutton
	closetext
	scall OfficeRivalHealsScript
	opentext
	writetext OfficeHealedText
	waitbutton
	closetext
	faceplayer
	opentext
	writetext OfficeKindnessText
	waitbutton
	closetext
	setevent EVENT_CONFRONTED_GIOVANNI
	sjump .Fight

.Again:
	opentext
	writetext OfficeAgainText
	promptbutton
	writetext OfficeAgainHealText
	waitbutton
	closetext
	scall OfficeRivalHealsScript
	opentext
	writetext OfficeAgainHealedText
	waitbutton
	closetext
.Fight:
	winlosstext OfficeWinText, OfficeLossText
	setlasttalked CELADONHIDEOUTB3F_GIOVANNI
	loadtrainer GIOVANNI, GIOVANNI1
	startbattle
	dontrestartmapmusic
	reloadmapafterbattle
	setevent EVENT_BEAT_GIOVANNI
	pause 30
	opentext
	writetext OfficeMissedText
	waitbutton
	closetext
	turnobject CELADONHIDEOUTB3F_GIOVANNI, RIGHT
	pause 15
	opentext
	writetext OfficeLookedText
	promptbutton
	writetext OfficeWhatNowText
	promptbutton
	writetext OfficeResponsibilityText
	promptbutton
	writetext OfficeOweText
	promptbutton
	writetext OfficeChoiceText
	waitbutton
	closetext
	pause 30
	opentext
	writetext OfficeNothingLikeText
	promptbutton
	writetext OfficeNoImNotText
	waitbutton
	closetext
	pause 30
	faceplayer
	opentext
	writetext OfficeMasterBallText
	waitbutton
	closetext
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear CELADONHIDEOUTB3F_GIOVANNI
	appear CELADONHIDEOUTB3F_MASTER_BALL
	playsound SFX_EXIT_BUILDING
	waitsfx
	pause 15
	special FadeInFromBlack
	pause 30
	opentext
	writetext OfficeGoneText
	promptbutton
	checkevent EVENT_BEAT_RIVAL_IN_MT_MOON
	iftrue .KnownEnd
	writetext OfficeUnknownEndText
	sjump .Leaves

.KnownEnd:
	writetext OfficeKnownEndText
.Leaves:
	waitbutton
	closetext
	applymovement CELADONHIDEOUTB3F_RIVAL, OfficeRivalLeavesMovement
	playsound SFX_EXIT_BUILDING
	disappear CELADONHIDEOUTB3F_RIVAL
	waitsfx
	special RestartMapMusic
	end

OfficeRivalHealsScript:
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	playmusic MUSIC_HEAL
	special HealParty
	pause 60
	special FadeInFromBlack
	end

OfficePhotoScript:
	checkevent EVENT_BEAT_GIOVANNI
	iftrue .Gone
	jumptext HideoutDesk2Text

.Gone:
	jumptext OfficePhotoGoneText

MountMoonAfterGiovanniScript:
; in a text box that is already open
	writetext MountMoonAfterGiovanniText
	end

OfficeRivalArrivesMovement:
	step UP
	step UP
	step RIGHT
	step RIGHT
	step UP
	step UP
	turn_head LEFT
	step_end

OfficeRivalLeavesMovement:
	step DOWN
	step DOWN
	step LEFT
	step LEFT
	step DOWN
	step DOWN
	step_end

GreenFoundGiovanniText:
	text "GREEN: Good,"
	line "you're here. Stand"
	cont "close. Look at a"
	cont "slot."

	para "I told BLUE. He"
	line "didn't make one"
	cont "joke. That scared"
	cont "me."

	para "I asked around."
	line "A man in a dark"
	cont "suit walked to"
	cont "TOHJO FALLS."

	para "Nobody saw him"
	line "walk back."

	para "Behind the water,"
	line "on the little"
	cont "island. They hear"
	cont "a radio."

	para "He could have gone"
	line "anywhere. He's"
	cont "sitting still."

	para "People do that"
	line "when they want to"
	cont "be found."
	done

GreenFoundGiovanniAgainText:
	text "GREEN: TOHJO"
	line "FALLS. The island"
	cont "above the"
	cont "waterfall."

	para "I'd go myself, but"
	line "he'd know what I'm"
	cont "worth. To the last"
	cont "coin."
	done

GreenInvitationText:
	text "GREEN: He invited"
	line "you? Down THERE?"

	para "…He's in. I felt"
	line "it. The whole room"
	cont "got quieter."

	para "Save. Then heal."
	line "Then save again."
	done

GreenSaysGoodbyeText:
	text "GREEN: He came up"
	line "those stairs and"
	cont "out the front"
	cont "door."

	para "He held it open"
	line "for me. He said"
	cont "'Miss'."

	para "I had ten good"
	line "lines ready. I"
	cont "said 'Thanks'."

	para "Then your friend"
	line "came up. His hands"
	cont "were shaking."

	para "I knew it since I"
	line "saw them stand the"
	cont "same way. It wasn't"
	cont "mine to tell."

	para "…Well! Nothing"
	line "left here worth"
	cont "taking."

	para "But that ring on"
	line "his map? An old"
	cont "man at VERMILION's"
	cont "port knows that"
	cont "water."

	para "See you, <PLAYER>."
	done

TohjoGiovanniText:
	text "You climbed a"
	line "waterfall to talk"
	cont "to me. Sit, if you"
	cont "like."

	para "This radio picks"
	line "up JOHTO. One"
	cont "night, they took"
	cont "the TOWER there."

	para "They called my"
	line "name for hours. I"
	cont "heard every word."

	para "They wanted to be"
	line "saved. I never"
	cont "saved anyone. I"
	cont "employed them."
	done

TohjoGiovanniLostText:
	text "Three years ago, a"
	line "child looked at"
	cont "all I owned and"
	cont "was not impressed."

	para "I told them I left"
	line "to train. I left"
	cont "to count."

	para "One company. One"
	line "GYM. One #MON."

	para "That is all I"
	line "lost. I have gone"
	cont "over the list many"
	cont "times."
	done

TohjoGiovanniJobText:
	text "You closed two of"
	line "my buildings. In a"
	cont "week."

	para "People who cost me"
	line "that much are"
	cont "worth hiring."

	para "Work for me?"
	done

TohjoGiovanniYesText:
	text "No. You answered"
	line "too fast."

	para "You would own my"
	line "chair in a year. I"
	cont "would, at your"
	cont "age."
	done

TohjoGiovanniNoText:
	text "Good. I would have"
	line "thought less of"
	cont "you."
	done

TohjoGiovanniInvitesText:
	text "My office, under"
	line "CELADON. You know"
	cont "the way. You"
	cont "emptied it."

	para "Bring all your"
	line "#MON. I don't"
	cont "enjoy short"
	cont "meetings."
	done

TohjoGiovanniRadioText:
	text "The radio is still"
	line "on. It plays a"
	cont "lullaby."
	done

OfficeGiovanniText:
	text "Close the door."
	line "No? Your"
	cont "generation."

	para "I was a GYM LEADER"
	line "once, in VIRIDIAN."
	cont "A good teacher,"
	cont "too."

	para "'The ground"
	line "decides who is"
	cont "left standing.'"
	cont "First lesson."
	done

OfficeJobYesText:
	text "You said yes, at"
	line "the falls. Call"
	cont "this the"
	cont "interview."
	done

OfficeJobNoText:
	text "You said no, at"
	line "the falls. So this"
	cont "is not business."
	done

OfficeMewtwoText:
	text "You saw the tanks."
	line "Did they tell you"
	cont "who paid for the"
	cont "first one?"

	para "I did. I ordered a"
	line "#MON that would"
	cont "need nobody."

	para "They delivered."
	line "The first thing it"
	cont "didn't need was me."

	para "It left through a"
	line "wall."
	done

OfficeRivalKnownText:
	text "<……> <……> <……>"

	para "I know that voice."

	para "<PLAYER>. Of course"
	line "it's you."
	done

OfficeRivalUnknownText:
	text "<……> <……> <……>"

	para "I know that voice."

	para "…<PLAYER>? I haven't"
	line "seen you since"
	cont "JOHTO. And it's"
	cont "HERE?"
	done

OfficeGrownText:
	text "You have grown."
	done

OfficeAsksText:
	text "<RIVAL>: The day"
	line "you quit. What did"
	cont "you lose?"
	done

OfficeListText:
	text "One company. One"
	line "GYM. One #MON."
	done

OfficeWholeListText:
	text "<RIVAL>: …That's"
	line "the whole list?"
	done

OfficeAtHomeText:
	text "You were not lost."
	line "You were at home."
	done

OfficeFatherText:
	text "<……> <……> <……>"

	para "<RIVAL>: He's my"
	line "father, <PLAYER>."

	para "There. I said it."

	para "I trained three"
	line "years to beat him."
	cont "I had a speech."
	done

OfficeThenDoItText:
	text "Then do it. Show"
	line "me what I paid"
	cont "for."
	done

OfficeNoText:
	text "<RIVAL>: No."

	para "You'd like that."
	line "It'd be about you"
	cont "again."
	done

OfficeTeddiursaText:
	text "That little bear"
	line "was yours. You"
	cont "left it in a"
	cont "forest."

	para "I would have done"
	line "the same."
	done

OfficeTeddiursaAdmittedText:
	text "<RIVAL>: I know."
	line "That's how I knew I"
	cont "was wrong."
	done

OfficeTeddiursaNotYetText:
	text "<RIVAL>: …I know"
	line "you would. I can't"
	cont "stop thinking"
	cont "about it."
	done

OfficeHealText:
	text "<RIVAL>: <PLAYER>."
	line "Let me see your"
	cont "#MON. Hold"
	cont "still."
	done

OfficeHealedText:
	text "<RIVAL>: There. He"
	line "never did that."
	cont "Not once."

	para "Go. They're ready."
	done

OfficeKindnessText:
	text "Kindness. Always"
	line "the most expensive"
	cont "item."

	para "Very well. Let me"
	line "see what beat me"
	cont "this time."
	done

OfficeAgainText:
	text "It is always a"
	line "child. The same"
	cont "one, this time."
	done

OfficeAgainHealText:
	text "<RIVAL>: You came"
	line "back. Good. Hold"
	cont "still."
	done

OfficeAgainHealedText:
	text "<RIVAL>: He opens"
	line "with what scares"
	cont "you. Breathe."
	done

OfficeWinText:
	text "Three years… and"
	line "the sum is the"
	cont "same."
	done

OfficeLossText:
	text "A fair price for"
	line "what you broke."

	para "Use the front door"
	line "on your way out."
	done

OfficeMissedText:
	text "I made no"
	line "mistakes. Not one."
	cont "So tell me."

	para "What did I miss?"
	done

OfficeLookedText:
	text "<RIVAL>: They kept"
	line "looking at you."

	para "Every time you"
	line "gave an order."
	cont "Every time one"
	cont "fell."

	para "You never looked"
	line "back."
	done

OfficeWhatNowText:
	text "<……> <……> <……>"

	para "And what will you"
	line "do about it? Call"
	cont "the police?"
	done

OfficeResponsibilityText:
	text "<RIVAL>: No. I'll"
	line "start with me."

	para "I stole my first"
	line "#MON. From a"
	cont "lab in NEW BARK."

	para "You taught me it's"
	line "yours if you can"
	cont "take it."

	para "I'm going back"
	line "there. I'll tell"
	cont "PROF.ELM it was"
	cont "me."

	para "And the ones in"
	line "your tanks need"
	cont "someone."

	para "I can clean a"
	line "tank."
	done

OfficeOweText:
	text "You owe them"
	line "nothing."
	done

OfficeChoiceText:
	text "<RIVAL>: I know."
	line "That's why it's mine"
	cont "to choose."
	done

OfficeNothingLikeText:
	text "You are nothing"
	line "like me."
	done

OfficeNoImNotText:
	text "<RIVAL>: No. I'm"
	line "not."
	done

OfficeMasterBallText:
	text "<……> <……> <……>"

	para "I bought this for"
	line "that #MON. The"
	cont "best money can"
	cont "buy."

	para "It would not have"
	line "worked. I think I"
	cont "knew that."

	para "Don't thank me. I'm"
	line "clearing my desk."
	done

OfficeGoneText:
	text "<RIVAL>: He didn't"
	line "say sorry."

	para "…I kept waiting"
	line "for it. Isn't that"
	cont "stupid?"
	done

OfficeKnownEndText:
	text "I don't forgive"
	line "him. Maybe I never"
	cont "will."

	para "But I came down"
	line "those stairs, and"
	cont "I didn't run."

	para "Next time it's you"
	line "and me. No"
	cont "ROCKETS. No"
	cont "fathers."

	para "Train hard,"
	line "<PLAYER>. I mean"
	cont "it."
	done

OfficeUnknownEndText:
	text "I don't forgive"
	line "him. Maybe I never"
	cont "will."

	para "And you. We still"
	line "have a score to"
	cont "settle."

	para "I'll be at"
	line "MT.MOON. You'd"
	cont "better show up,"
	cont "<PLAYER>."
	done

OfficePhotoGoneText:
	text "The photograph is"
	line "gone."

	para "There's a square in"
	line "the dust, where it"
	cont "was."
	done

MountMoonAfterGiovanniText:
	text "<……> <……> <……>"

	para "You showed up."

	para "No ROCKETS here."
	line "No fathers. Just"
	cont "us."

	para "I've thought about"
	line "what I was lacking"
	cont "with my #MON."

	para "And we came up"
	line "with an answer."

	para "I'll show you now!"
	done

LavenderHaleRivalText:
	text "DR.HALE: A boy"
	line "with red hair"
	cont "comes on Sundays."

	para "He cleans all six"
	line "tanks and says ten"
	cont "words."

	para "The little ones"
	line "hide behind his"
	cont "legs when I walk"
	cont "in!"
	done

LavenderHaleSixMoreText:
	text "DR.HALE: People"
	line "write to me from"
	cont "everywhere now."
	cont "'It has marks!'"

	para "I tell them all:"
	line "it's not ill. It's"
	cont "only new here."
	done

LavenderHaleCharizardText:
	text "This one is from"
	line "VICTORY ROAD. Or"
	cont "ROUTE 45. They fly"
	cont "far."

	para "'A striped shadow"
	line "with a flame.' I"
	cont "keep that one."
	done

LavenderHaleBlastoiseText:
	text "A swimmer saw one"
	line "off ROUTE 20. And"
	cont "a fisher, at the"
	cont "LAKE OF RAGE."

	para "It pushed his boat"
	line "home."
	done

LavenderHaleVenusaurText:
	text "ILEX FOREST. And"
	line "ROUTE 14, on sunny"
	cont "days."

	para "The flowers grow"
	line "faster where it"
	cont "sleeps."
	done

LavenderHalePikachuText:
	text "ROUTE 2, says a"
	line "BUG CATCHER. ROUTE"
	cont "38, says a farmer."

	para "'Its ears have"
	line "teeth!' They do, a"
	cont "little."
	done

LavenderHaleWigglytuffText:
	text "NATIONAL PARK, at"
	line "night. And ROUTE"
	cont "3."

	para "It hums an old"
	line "song from the"
	cont "radio."
	done

LavenderHaleNinetalesText:
	text "ROUTE 7. And ROUTE"
	line "37, near the old"
	cont "towers."

	para "A grandmother"
	line "bowed to it. It"
	cont "bowed, too."
	done
