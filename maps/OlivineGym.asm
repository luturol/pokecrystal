	object_const_def
	const OLIVINEGYM_JASMINE
	const OLIVINEGYM_GYM_GUIDE
	const OLIVINEGYM_SAILOR
	const OLIVINEGYM_LASS
	const OLIVINEGYM_SUPER_NERD

OlivineGym_MapScripts:
	def_scene_scripts

	def_callbacks

OlivineGymJasmineScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_JASMINE
	iftrue .FightDone
	writetext Jasmine_SteelTypeIntro
	waitbutton
	closetext
	winlosstext Jasmine_BetterTrainer, 0
	loadtrainer JASMINE, JASMINE1
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_JASMINE
	opentext
	writetext Text_ReceivedMineralBadge
	playsound SFX_GET_BADGE
	waitsfx
	setflag ENGINE_MINERALBADGE
	readvar VAR_BADGES
	scall OlivineGymActivateRockets
.FightDone:
	checkevent EVENT_GOT_TM23_IRON_TAIL
	iftrue .GotIronTail
	setevent EVENT_BEAT_SAILOR_FERRIS
	setevent EVENT_BEAT_LASS_MARTA
	setevent EVENT_BEAT_SUPER_NERD_ROSWELL
	writetext Jasmine_BadgeSpeech
	promptbutton
	verbosegiveitem TM_IRON_TAIL
	iffalse .NoRoomForIronTail
	setevent EVENT_GOT_TM23_IRON_TAIL
	writetext Jasmine_IronTailSpeech
	waitbutton
	closetext
	end

.GotIronTail:
; Phase 1.12.1: the player became the Champion
	checkevent EVENT_BEAT_ELITE_FOUR
	iftrue .Champion
	writetext Jasmine_GoodLuck
	waitbutton
	closetext
	end

.Champion:
	writetext Jasmine_Champion
	waitbutton
.NoRoomForIronTail:
	closetext
	end

OlivineGymActivateRockets:
	ifequal 7, .RadioTowerRockets
	ifequal 6, .GoldenrodRockets
	end

.GoldenrodRockets:
	jumpstd GoldenrodRocketsScript

.RadioTowerRockets:
	jumpstd RadioTowerRocketsScript

; Phase 1.11.11: three trainers. The gym had none.
TrainerSailorFerris:
	trainer SAILOR, FERRIS, EVENT_BEAT_SAILOR_FERRIS, SailorFerrisSeenText, SailorFerrisBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext SailorFerrisAfterText
	waitbutton
	closetext
	end

TrainerLassMarta:
	trainer LASS, MARTA, EVENT_BEAT_LASS_MARTA, LassMartaSeenText, LassMartaBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext LassMartaAfterText
	waitbutton
	closetext
	end

TrainerSuperNerdRoswell:
	trainer SUPER_NERD, ROSWELL, EVENT_BEAT_SUPER_NERD_ROSWELL, SuperNerdRoswellSeenText, SuperNerdRoswellBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext SuperNerdRoswellAfterText
	waitbutton
	closetext
	end

OlivineGymGuideScript:
	faceplayer
	checkevent EVENT_BEAT_JASMINE
	iftrue .OlivineGymGuideWinScript
	checkevent EVENT_JASMINE_RETURNED_TO_GYM
	iffalse .OlivineGymGuidePreScript
	opentext
	writetext OlivineGymGuideText
	waitbutton
	closetext
	end

.OlivineGymGuideWinScript:
	opentext
	writetext OlivineGymGuideWinText
	waitbutton
	closetext
	end

.OlivineGymGuidePreScript:
	opentext
	writetext OlivineGymGuidePreText
	waitbutton
	closetext
	end

OlivineGymStatue:
	checkflag ENGINE_MINERALBADGE
	iftrue .Beaten
	jumpstd GymStatue1Script
.Beaten:
	gettrainername STRING_BUFFER_4, JASMINE, JASMINE1
	jumpstd GymStatue2Script

Jasmine_SteelTypeIntro:
	text "…Thank you for"
	line "your help at the"
	cont "LIGHTHOUSE…"

	para "But this is dif-"
	line "ferent. Please"

	para "allow me to intro-"
	line "duce myself."

	para "I am JASMINE, a"
	line "GYM LEADER. I use"
	cont "the steel-type."

	para "…Do you know about"
	line "the steel-type?"

	para "It's a type that"
	line "was only recently"
	cont "discovered."

	para "…Um… May I begin?"
	done

Jasmine_BetterTrainer:
	text "…You are a better"
	line "trainer than me,"

	para "in both skill and"
	line "kindness."

	para "In accordance with"
	line "LEAGUE rules, I"

	para "confer upon you"
	line "this BADGE."
	done

Text_ReceivedMineralBadge:
	text "<PLAYER> received"
	line "MINERALBADGE."
	done

Jasmine_BadgeSpeech:
	text "MINERALBADGE"
	line "raises #MON's"
	cont "DEFENSE."

	para "…Um… Please take"
	line "this too…"
	done

Text_ReceivedTM09: ; unreferenced
	text "<PLAYER> received"
	line "TM09."
	done

Jasmine_IronTailSpeech:
	text "…You could use"
	line "that TM to teach"
	cont "IRON TAIL."
	done

Jasmine_GoodLuck:
	text "Um… I don't know"
	line "how to say this,"
	cont "but good luck…"
	done

Jasmine_Champion:
	text "…Congratulations,"
	line "CHAMPION."

	para "AMPHY was so happy"
	line "that the light-"

	para "house shone all"
	line "night long."

	para "…Um… Thank you for"
	line "being our friend."
	done

SailorFerrisSeenText:
	text "I weld ship hulls"
	line "down at the PORT."

	para "Steel has never"
	line "let me down!"
	done

SailorFerrisBeatenText:
	text "You bent my steel"
	line "like a noodle!"
	done

SailorFerrisAfterText:
	text "My ONIX dreams of"
	line "being a STEELIX."

	para "All it needs is a"
	line "METAL COAT."
	done

LassMartaSeenText:
	text "JASMINE is always"
	line "so gentle."

	para "But don't think"
	line "her GYM is soft!"
	done

LassMartaBeatenText:
	text "Ouch!"
	line "That left a dent!"
	done

LassMartaAfterText:
	text "JASMINE sat up at"
	line "night with AMPHY."

	para "I want to be that"
	line "kind to SCYTHER."
	done

SuperNerdRoswellSeenText:
	text "Steel stands up to"
	line "so many types!"

	para "It's a perfect"
	line "equation!"
	done

SuperNerdRoswellBeatenText:
	text "I forgot to carry"
	line "the one!"
	done

SuperNerdRoswellAfterText:
	text "Fire, fighting and"
	line "ground moves."

	para "That's what my"
	line "equation left out."
	done

OlivineGymGuideText:
	text "JASMINE uses the"
	line "newly discovered"
	cont "steel-type."

	para "I don't know very"
	line "much about it."
	done

OlivineGymGuideWinText:
	text "That was awesome."

	para "The steel-type,"
	line "huh?"

	para "That was a close"
	line "encounter of an"
	cont "unknown kind!"
	done

OlivineGymGuidePreText:
	text "JASMINE, the GYM"
	line "LEADER, is at the"
	cont "LIGHTHOUSE."

	para "She's been tending"
	line "to a sick #MON."

	para "A strong trainer"
	line "has to be compas-"
	cont "sionate."
	done

OlivineGym_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  4, 15, OLIVINE_CITY, 2
	warp_event  5, 15, OLIVINE_CITY, 2

	def_coord_events

	def_bg_events
	bg_event  3, 13, BGEVENT_READ, OlivineGymStatue
	bg_event  6, 13, BGEVENT_READ, OlivineGymStatue

	def_object_events
	object_event  5,  3, SPRITE_JASMINE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, OlivineGymJasmineScript, EVENT_OLIVINE_GYM_JASMINE
	object_event  7, 13, SPRITE_GYM_GUIDE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, OlivineGymGuideScript, -1
	object_event  3, 11, SPRITE_SAILOR, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_TRAINER, 3, TrainerSailorFerris, -1
	object_event  7,  8, SPRITE_LASS, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_TRAINER, 4, TrainerLassMarta, -1
	object_event  3,  7, SPRITE_SUPER_NERD, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_TRAINER, 3, TrainerSuperNerdRoswell, -1
