; The Teddiursa that the rival abandons (ROM 2.0, Phase 2.4): the scripts that the
; maps share. See engine/events/rivals_mon.asm for how it is recognized.

RivalOffersTeddiursaScript::
; in Ilex Forest
	faceplayer
	opentext
	checkevent EVENT_RIVAL_OFFERED_TEDDIURSA
	iftrue .Again
	writetext RivalOffersTeddiursaText
	setevent EVENT_RIVAL_OFFERED_TEDDIURSA
	sjump .Ask

.Again:
	writetext RivalOffersTeddiursaAgainText
.Ask:
	yesorno
	iffalse .No
	loadmem wCurPartyLevel, 14
	setval TEDDIURSA
	special GiveRivalsMon
	iffalse .Full
	setevent EVENT_GOT_RIVALS_TEDDIURSA
	writetext RivalsMonReceivedText
	playsound SFX_CAUGHT_MON
	waitsfx
	promptbutton
	writetext RivalsMonNicknameText
	yesorno
	iffalse .Named
	special NameRivalsMon
.Named:
	closetext
	opentext
	writetext RivalTeddiursaTakenText
	waitbutton
	closetext
	end

.No:
	writetext RivalTeddiursaRefusedText
	waitbutton
	closetext
	end

.Full:
	writetext RivalsMonNoRoomText
	waitbutton
	closetext
	end

RivalOffersTeddiursaInKantoScript::
; for a player who did not take it, or was already past Ilex Forest
	faceplayer
	opentext
	checkevent EVENT_RIVAL_OFFERED_TEDDIURSA_IN_KANTO
	iftrue .Again
	writetext RivalOffersTeddiursaInKantoText
	setevent EVENT_RIVAL_OFFERED_TEDDIURSA_IN_KANTO
	sjump .Ask

.Again:
	writetext RivalOffersTeddiursaInKantoAgainText
.Ask:
	yesorno
	iffalse .No
	loadmem wCurPartyLevel, 60
	setval TEDDIURSA
	special GiveRivalsMon
	iffalse .Full
	setevent EVENT_GOT_RIVALS_TEDDIURSA
	writetext RivalsMonReceivedText
	playsound SFX_CAUGHT_MON
	waitsfx
	promptbutton
	writetext RivalsMonNicknameText
	yesorno
	iffalse .Named
	special NameRivalsMon
.Named:
	closetext
	opentext
	writetext RivalTeddiursaTakenInKantoText
	waitbutton
	closetext
	end

.No:
	writetext RivalTeddiursaRefusedInKantoText
	waitbutton
	closetext
	end

.Full:
	writetext RivalsMonNoRoomText
	waitbutton
	closetext
	end

RivalsTeddiursaScript::
	opentext
	writetext RivalsTeddiursaText
	cry TEDDIURSA
	waitbutton
	closetext
	end

RivalSeesTeddiursaScript::
; Before a battle with him. Each remark is made once.
	checkevent EVENT_GOT_RIVALS_TEDDIURSA
	iffalse .Done
	checkevent EVENT_RIVAL_ADMITTED_HE_WAS_WRONG
	iftrue .Friends
	special FindRivalsMon
	ifequal RIVALS_MON_IN_PARTY, .Here
	checkevent EVENT_RIVAL_ASKED_WHERE_TEDDIURSA_IS
	iftrue .Done
	setevent EVENT_RIVAL_ASKED_WHERE_TEDDIURSA_IS
	opentext
	writetext RivalWhereIsTeddiursaText
	sjump .Close

.Here:
	readmem wCurPartySpecies
	ifequal URSARING, .Evolved
	checkevent EVENT_RIVAL_SAW_TEDDIURSA_AGAIN
	iftrue .Done
	setevent EVENT_RIVAL_SAW_TEDDIURSA_AGAIN
	opentext
	writetext RivalSeesTeddiursaText
	sjump .Close

.Evolved:
	checkevent EVENT_RIVAL_SAW_IT_EVOLVED
	iftrue .Done
	setevent EVENT_RIVAL_SAW_IT_EVOLVED
	opentext
	writetext RivalSeesUrsaringText
	sjump .Close

.Friends:
	special FindRivalsMon
	ifnotequal RIVALS_MON_IN_PARTY, .Done
	opentext
	writetext RivalGreetsHisMonText
.Close:
	waitbutton
	closetext
.Done:
	end

RivalTalksAboutTeddiursaScript::
; After he is beaten. Each remark is made once, the best of the two that apply.
	scall RivalsMonIsHereScript
	iffalse .Done
	checkevent EVENT_RIVALS_MON_BEAT_HIS_ACE
	iffalse .NotHisAce
	checkevent EVENT_RIVAL_SAW_IT_BEAT_HIS_ACE
	iftrue .Done
	setevent EVENT_RIVAL_SAW_IT_BEAT_HIS_ACE
	setevent EVENT_RIVAL_SAW_IT_KNOCK_ONE_OUT
	opentext
	writetext RivalTeddiursaBeatAceText
	sjump .Close

.NotHisAce:
	checkevent EVENT_RIVALS_MON_KNOCKED_ONE_OUT
	iffalse .Done
	checkevent EVENT_RIVAL_SAW_IT_KNOCK_ONE_OUT
	iftrue .Done
	setevent EVENT_RIVAL_SAW_IT_KNOCK_ONE_OUT
	opentext
	writetext RivalTeddiursaKnockedOutText
.Close:
	waitbutton
	closetext
.Done:
	end

RivalAdmitsHeWasWrongScript::
; After he is beaten at the Indigo Plateau, every week until he says it.
	scall RivalsMonIsHereScript
	iffalse .Done
	checkevent EVENT_RIVALS_MON_KNOCKED_ONE_OUT
	iffalse .LetItFight
	pause 30
	opentext
	writetext RivalAdmitsHeWasWrongText
	waitbutton
	closetext
	setevent EVENT_RIVAL_ADMITTED_HE_WAS_WRONG
	special FindRivalsMon
	readmem wCurPartySpecies
	ifequal URSARING, .Ursaring
	cry TEDDIURSA
	sjump .Cry

.Ursaring:
	cry URSARING
.Cry:
	waitsfx
	opentext
	writetext RivalItNoddedText
	waitbutton
	closetext
.Done:
	end

.LetItFight:
	opentext
	writetext RivalLetItFightText
	waitbutton
	closetext
	end

RivalsMonIsHereScript:
; Return TRUE if it is in the party and there is still something to say.
	checkevent EVENT_GOT_RIVALS_TEDDIURSA
	iffalse .No
	checkevent EVENT_RIVAL_ADMITTED_HE_WAS_WRONG
	iftrue .No
	special FindRivalsMon
	ifnotequal RIVALS_MON_IN_PARTY, .No
	setval TRUE
	end

.No:
	setval FALSE
	end

RivalOffersTeddiursaText:
	text "Get up. I said,"
	line "get up!"

	para "…What do you want?"

	para "This TEDDIURSA"
	line "froze in a battle."

	para "It stood there,"
	line "shaking. It's"
	cont "weak."

	para "You like the weak"
	line "ones, don't you?"

	para "Take it, or leave"
	line "it here."
	done

RivalOffersTeddiursaAgainText:
	text "Changed your mind"
	line "about TEDDIURSA?"
	done

RivalTeddiursaRefusedText:
	text "Hah! Even you"
	line "don't want it."
	done

RivalTeddiursaTakenText:
	text "It went to you,"
	line "just like that…"

	para "Don't come crying"
	line "when it freezes up"
	cont "on you."
	done

RivalOffersTeddiursaInKantoText:
	text "<……> <……> <……>"

	para "Don't say a word."

	para "I called this one"
	line "weak and left it"

	para "in ILEX FOREST. It"
	line "came after me."

	para "It won't battle"
	line "for me. It won't"

	para "leave, either. It"
	line "keeps looking at"
	cont "you."

	para "…Take it. Please."
	done

RivalOffersTeddiursaInKantoAgainText:
	text "So? Will you take"
	line "TEDDIURSA?"
	done

RivalTeddiursaRefusedInKantoText:
	text "…Right. Think it"
	line "over."
	done

RivalTeddiursaTakenInKantoText:
	text "Go on. …Go!"

	para "<……> <……> <……>"

	para "It looked back."
	line "Just once."
	done

RivalsMonReceivedText:
	text "<PLAYER> received"
	line "TEDDIURSA!"
	done

RivalsMonNicknameText:
	text "Give TEDDIURSA a"
	line "nickname?"
	done

RivalsMonNoRoomText:
	text "You don't even"
	line "have room for it."

	para "Make some, then"
	line "we'll talk."
	done

RivalsTeddiursaText:
	text "TEDDIURSA: …Grr?"

	para "It's trembling."
	done

RivalSeesTeddiursaText:
	text "<RIVAL>: You still"
	line "have TEDDIURSA?"

	para "It'll freeze up on"
	line "you. Just wait."
	done

RivalSeesUrsaringText:
	text "<RIVAL>: Hold on."
	line "That URSARING…"

	para "Is that the same"
	line "TEDDIURSA?!"

	para "…It won't even"
	line "look at me."
	done

RivalWhereIsTeddiursaText:
	text "<RIVAL>: Where's"
	line "that TEDDIURSA?"

	para "…Never mind. It's"
	line "none of my"
	cont "business."
	done

RivalTeddiursaKnockedOutText:
	text "<RIVAL>: That was"
	line "the one I left"
	cont "behind."

	para "It didn't freeze."
	line "Not even once…"
	done

RivalTeddiursaBeatAceText:
	text "<RIVAL>: My best,"
	line "beaten by the one"
	cont "I threw away…"

	para "What did you do"
	line "to it?"

	para "…Nothing? What do"
	line "you mean, nothing?"
	done

RivalLetItFightText:
	text "<RIVAL>: You kept"
	line "that one on the"
	cont "bench today."

	para "Let it fight me"
	line "next time."

	para "…I want to see it."
	done

RivalAdmitsHeWasWrongText:
	text "<RIVAL>: <……>"

	para "That day, when it"
	line "froze in battle…"

	para "It wasn't looking"
	line "at the enemy. It"
	cont "was looking at me."

	para "It was never weak."
	line "It was afraid."

	para "…I was wrong"
	line "about it."
	done

RivalItNoddedText:
	text "<RIVAL>: …Did it"
	line "just nod at me?"

	para "Tell anybody, and"
	line "you're finished."
	done

RivalGreetsHisMonText:
	text "<RIVAL>: Hey, you."
	line "Eating enough?"

	para "…What? I wasn't"
	line "talking to you."
	done
