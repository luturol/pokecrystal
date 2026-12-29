	object_const_def
	const CINNABARISLAND_BLUE
	const CINNABARISLAND_SCIENTIST
	const CINNABARISLAND_MEW
	const CINNABARISLAND_GREEN

CinnabarIsland_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CinnabarIslandFlypointCallback
	callback MAPCALLBACK_OBJECTS, CinnabarIslandMewCallback
	callback MAPCALLBACK_TILES, CinnabarIslandLaboratoryCallback

CinnabarIslandFlypointCallback:
	setflag ENGINE_FLYPOINT_CINNABAR
; Phase 2.8: Green found the way into the laboratory
	checkevent EVENT_SOLVED_ROCKET_INVESTIGATION
	iffalse .NoGreen
	checkevent EVENT_OPENED_CELADON_HIDEOUT
	iftrue .NoGreen
	clearevent EVENT_GREEN_CINNABAR
	endcallback

.NoGreen:
	setevent EVENT_GREEN_CINNABAR
	endcallback

CinnabarIslandLaboratoryCallback:
	checkevent EVENT_SOLVED_ROCKET_INVESTIGATION
	iffalse .Closed
	changeblock 8, 4, $06 ; cave
.Closed:
	endcallback

CinnabarIslandGreen:
	farsjump CinnabarGreenScript

CinnabarIslandMewCallback:
; Mew comes to the ruins at night, once the scientist has told you about it
	checkevent EVENT_FOUGHT_MEW
	iftrue .NoMew
	checkevent EVENT_HEARD_MEW_RUMOR
	iffalse .NoMew
	checktime NITE
	iffalse .NoMew
	appear CINNABARISLAND_MEW
	endcallback

.NoMew:
	disappear CINNABARISLAND_MEW
	endcallback

CinnabarIslandMew:
	faceplayer
	opentext
	writetext CinnabarIslandMewText
	cry MEW
	pause 15
	closetext
	loadwildmon MEW, 50
	startbattle
	reloadmapafterbattle
	special CheckCaughtCelebi
	iffalse .NotCaught
	setevent EVENT_FOUGHT_MEW
	disappear CINNABARISLAND_MEW
.NotCaught:
	end

CinnabarIslandMewText:
	text "Mew!"
	done

CinnabarIslandBlue:
	faceplayer
	opentext
	writetext CinnabarIslandBlueText
	waitbutton
	closetext
	playsound SFX_WARP_TO
	applymovement CINNABARISLAND_BLUE, CinnabarIslandBlueTeleport
	disappear CINNABARISLAND_BLUE
	clearevent EVENT_VIRIDIAN_GYM_BLUE
	end

CinnabarIslandFossilScientist:
	faceplayer
	opentext
	checkevent EVENT_HEARD_MEW_RUMOR
	iftrue .CheckFossils
	checkevent EVENT_FOUGHT_MEWTWO
	iftrue .MewRumor
.CheckFossils:
	checkevent EVENT_GOT_KABUTO_FROM_CINNABAR
	iftrue .Done
	writetext CinnabarIslandScientistIntroText
	waitbutton
	readvar VAR_PARTYCOUNT
	ifequal PARTY_LENGTH, .PartyFull
	checkevent EVENT_GOT_OMANYTE_FROM_CINNABAR
	iftrue .GiveKabuto
	writetext CinnabarIslandScientistOmanyteText
	promptbutton
	waitsfx
	getmonname STRING_BUFFER_3, OMANYTE
	writetext CinnabarIslandReceivedFossilMonText
	playsound SFX_CAUGHT_MON
	waitsfx
	givepoke OMANYTE, 20
	setevent EVENT_GOT_OMANYTE_FROM_CINNABAR
	writetext CinnabarIslandScientistComeBackText
	waitbutton
	closetext
	end

.GiveKabuto:
	writetext CinnabarIslandScientistKabutoText
	promptbutton
	waitsfx
	getmonname STRING_BUFFER_3, KABUTO
	writetext CinnabarIslandReceivedFossilMonText
	playsound SFX_CAUGHT_MON
	waitsfx
	givepoke KABUTO, 20
	setevent EVENT_GOT_KABUTO_FROM_CINNABAR
	closetext
	end

.PartyFull:
	writetext CinnabarIslandScientistPartyFullText
	waitbutton
	closetext
	end

.Done:
	checkevent EVENT_HEARD_MEW_RUMOR
	iffalse .DoneText
	checkevent EVENT_FOUGHT_MEW
	iffalse .MewReminder
.DoneText:
	writetext CinnabarIslandScientistDoneText
	waitbutton
	closetext
	end

.MewRumor:
	writetext CinnabarIslandScientistMewRumorText
	waitbutton
	closetext
	setevent EVENT_HEARD_MEW_RUMOR
	end

.MewReminder:
	writetext CinnabarIslandScientistMewReminderText
	waitbutton
	closetext
	end

CinnabarIslandScientistIntroText:
	text "My lab burned down"
	line "with the volcano,"

	para "but I saved some"
	line "FOSSILS and brought"
	cont "them back to life!"
	done

CinnabarIslandScientistOmanyteText:
	text "This OMANYTE needs"
	line "a trainer. Take it!"
	done

CinnabarIslandScientistKabutoText:
	text "You came back! I"
	line "revived a KABUTO."
	cont "It's yours!"
	done

CinnabarIslandReceivedFossilMonText:
	text "<PLAYER> received"
	line "@"
	text_ram wStringBuffer3
	text "!"
	done

CinnabarIslandScientistComeBackText:
	text "I'm reviving one"
	line "more FOSSIL. Come"
	cont "back later!"
	done

CinnabarIslandScientistPartyFullText:
	text "Your party is full."
	line "Make some room!"
	done

CinnabarIslandScientistMewRumorText:
	text "You caught MEWTWO?"

	para "Then you should"
	line "know its story."

	para "Long ago, a lab"
	line "in a mansion here"
	cont "studied MEW."

	para "Their journal says"
	line "MEW gave birth to"
	cont "MEWTWO."

	para "Since the volcano"
	line "erupted, people"
	cont "say a pink #MON"
	cont "visits the ruins"
	cont "at night…"

	para "Maybe it senses"
	line "MEWTWO is with"
	cont "you now."
	done

CinnabarIslandScientistMewReminderText:
	text "They say MEW"
	line "visits the ruins"
	cont "at night…"
	done

CinnabarIslandScientistDoneText:
	text "Take good care of"
	line "those ancient"
	cont "#MON!"
	done

CinnabarIslandGymSign:
	jumptext CinnabarIslandGymSignText

CinnabarIslandSign:
	jumptext CinnabarIslandSignText

CinnabarIslandPokecenterSign:
	jumpstd PokecenterSignScript

CinnabarIslandHiddenRareCandy:
	hiddenitem RARE_CANDY, EVENT_CINNABAR_ISLAND_HIDDEN_RARE_CANDY

CinnabarIslandBlueTeleport:
	teleport_from
	step_end

CinnabarIslandBlueText:
	text "Who are you?"

	para "Well, it's plain"
	line "to see that you're"
	cont "a trainer…"

	para "My name's BLUE."

	para "I was once the"
	line "CHAMPION, although"

	para "it was for only a"
	line "short time…"

	para "That meddling RED"
	line "did me in…"

	para "Anyway, what do"
	line "you want? You want"

	para "to challenge me or"
	line "something?"

	para "…I hate to say"
	line "it, but I'm not in"

	para "the mood for a"
	line "battle now."

	para "Take a good look"
	line "around you…"

	para "A volcano erupts,"
	line "and just like"

	para "that, a whole town"
	line "disappears."

	para "We can go on win-"
	line "ning and losing in"

	para "#MON. But if"
	line "nature so much as"

	para "twitches, we can"
	line "lose in a second."

	para "…"

	para "That's the way it"
	line "is…"

	para "But, anyway, I'm"
	line "still a trainer."

	para "If I see a strong"
	line "opponent, it makes"
	cont "me want to battle."

	para "If you want to"
	line "battle me, come to"
	cont "the VIRIDIAN GYM."

	para "I'll take you on"
	line "then."
	done

CinnabarIslandGymSignText:
	text "There's a notice"
	line "here…"

	para "CINNABAR GYM has"
	line "relocated to SEA-"
	cont "FOAM ISLANDS."

	para "BLAINE"
	done

CinnabarIslandSignText:
	text "CINNABAR ISLAND"

	para "The Fiery Town of"
	line "Burning Desire"
	done

CinnabarIsland_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 11, 11, CINNABAR_POKECENTER_1F, 1
	warp_event  8,  5, CINNABAR_LAB_B1F, 1

	def_coord_events

	def_bg_events
	bg_event 12, 11, BGEVENT_READ, CinnabarIslandPokecenterSign
	bg_event  9, 11, BGEVENT_READ, CinnabarIslandGymSign
	bg_event  7,  7, BGEVENT_READ, CinnabarIslandSign
	bg_event  9,  1, BGEVENT_ITEM, CinnabarIslandHiddenRareCandy

	def_object_events
	object_event  9,  6, SPRITE_BLUE, SPRITEMOVEDATA_SPINRANDOM_SLOW, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CinnabarIslandBlue, EVENT_BLUE_IN_CINNABAR
	object_event  7, 10, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, CinnabarIslandFossilScientist, -1
	object_event 13, 12, SPRITE_FAIRY, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, CinnabarIslandMew, EVENT_CINNABAR_ISLAND_MEW
	object_event  6,  6, SPRITE_GREEN, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CinnabarIslandGreen, EVENT_GREEN_CINNABAR
