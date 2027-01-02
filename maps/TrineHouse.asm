	object_const_def
	const TRINEHOUSE_KEEPER
	const TRINEHOUSE_TWIN

TrineHouse_MapScripts:
	def_scene_scripts

	def_callbacks

TrineHouseKeeperScript:
	faceplayer
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue .Calm
	checkevent EVENT_STOPPED_TIDE_ENGINE
	iftrue .Bells
	checkevent EVENT_MET_THE_KEEPER
	iftrue .Again
	writetext KeeperStoryText
	promptbutton
	setevent EVENT_MET_THE_KEEPER
.Again:
	checkevent EVENT_CALMED_EMBER_BIRD
	iffalse .Birds
	checkevent EVENT_CALMED_RIME_BIRD
	iffalse .Birds
	checkevent EVENT_CALMED_SPARK_BIRD
	iffalse .Birds
	writetext KeeperStationText
	sjump .Heal

.Birds:
	writetext KeeperBirdsText
	sjump .Heal

.Bells:
	writetext KeeperBellsText
.Heal:
	promptbutton
	writetext KeeperHealText
	waitbutton
	closetext
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	playmusic MUSIC_HEAL
	special HealParty
	pause 60
	special FadeInFromBlack
	special RestartMapMusic
	opentext
	writetext KeeperHealedText
	waitbutton
	closetext
	end

.Calm:
	checkevent EVENT_GOT_THE_KEEPERS_GIFT
	iftrue .GotGift
	writetext KeeperThanksText
	promptbutton
	verbosegiveitem MYSTIC_WATER
	iffalse .BagFull
	setevent EVENT_GOT_THE_KEEPERS_GIFT
.GotGift:
	checkevent EVENT_FOUGHT_LUGIA
	iftrue .KnowsLugia
	writetext KeeperWestText
	sjump .Heal

.KnowsLugia:
	writetext KeeperKnowsLugiaText
	sjump .Heal

.BagFull:
	closetext
	end

TrineHouseTwinScript:
	faceplayer
	opentext
	checkevent EVENT_RANG_THE_TIDE_BELLS
	iftrue .Calm
	writetext TrineHouseTwinText
	waitbutton
	closetext
	end

.Calm:
	writetext TrineHouseTwinCalmText
	waitbutton
	closetext
	end

TrineHouseBookshelf:
	jumptext TrineHouseBookshelfText

KeeperStoryText:
	text "KEEPER: JAMES sent"
	line "a child? …No, I"
	cont "see it. You'll do."

	para "Each isle has a"
	line "bird: fire, ice"
	cont "and thunder."

	para "Under this hill,"
	line "three bells. Every"
	cont "bell has a tongue,"
	cont "and each bird"
	cont "guards one."

	para "MERIDIAN took the"
	line "tongues. They put"
	cont "them in machines"
	cont "that hum, day and"
	cont "night."

	para "The birds can't"
	line "sleep. They hurt,"
	cont "so they fight, and"
	cont "the sea goes mad."
	done

KeeperBirdsText:
	text "KEEPER: Fire lives"
	line "to the west, ice"
	cont "to the north, and"
	cont "thunder east."

	para "Calm each bird,"
	line "and bring me back"
	cont "the tongue of its"
	cont "bell."

	para "Read the old stone"
	line "on each isle, too."
	done

KeeperStationText:
	text "KEEPER: Three"
	line "tongues! But I"
	cont "still feel a hum."

	para "It's the big one,"
	line "in the station on"
	cont "the south-east"
	cont "isle. Turn it off!"
	done

KeeperBellsText:
	text "KEEPER: The hum is"
	line "gone! But listen…"
	cont "they're still"
	cont "fighting."

	para "They only ever"
	line "listened to one."
	cont "Ring the bells in"
	cont "the shrine, and it"
	cont "will come."

	para "The order is on"
	line "the three stones."
	cont "Four rings, my"
	cont "mother said. Not"
	cont "three."
	done

KeeperHealText:
	text "Your #MON look"
	line "tired. Sit down."
	done

KeeperHealedText:
	text "There. Good soup"
	line "fixes most things."
	done

KeeperThanksText:
	text "KEEPER: I heard"
	line "them. Four rings!"

	para "I have waited for"
	line "that song for"
	cont "sixty years."

	para "Take this. It was"
	line "in the net the day"
	cont "I first saw it."
	done

KeeperWestText:
	text "KEEPER: It swam to"
	line "the south, where"
	cont "the whirlpools"
	cont "are."

	para "They say a family"
	line "in CIANWOOD owes"
	cont "it a life. Ask"
	cont "them one day."
	done

KeeperKnowsLugiaText:
	text "KEEPER: The way"
	line "you looked at it…"
	cont "You've met one"
	cont "before."

	para "So there are two."
	line "Good. The sea is"
	cont "big, and it was"
	cont "always alone."
	done

TrineHouseTwinText:
	text "Granny counts the"
	line "thunder so I can"
	cont "sleep."

	para "She got to nine"
	line "hundred."
	done

TrineHouseTwinCalmText:
	text "It's so quiet! I"
	line "can hear the fish!"
	done

TrineHouseBookshelfText:
	text "A diary. The last"
	line "page says:"

	para "'A lady came to"
	line "buy the isles. I"
	cont "told her that they"
	cont "belong to the"
	cont "birds.'"

	para "'She asked for"
	line "their address.'"
	done

TrineHouse_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, TRINE_ISLES, 2
	warp_event  3,  7, TRINE_ISLES, 2

	def_coord_events

	def_bg_events
	bg_event  0,  1, BGEVENT_READ, TrineHouseBookshelf
	bg_event  1,  1, BGEVENT_READ, TrineHouseBookshelf

	def_object_events
	object_event  2,  3, SPRITE_GRANNY, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, TrineHouseKeeperScript, -1
	object_event  5,  4, SPRITE_TWIN, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, TrineHouseTwinScript, -1
