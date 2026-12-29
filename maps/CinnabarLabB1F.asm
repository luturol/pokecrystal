	object_const_def
	const CINNABARLABB1F_ROCKET
	const CINNABARLABB1F_ROCKET_GIRL
	const CINNABARLABB1F_SCIENTIST
	const CINNABARLABB1F_POKE_BALL

CinnabarLabB1F_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, CinnabarLabB1FRocketsCallback

CinnabarLabB1FRocketsCallback:
	checkevent EVENT_RESCUED_DR_HALE
	iftrue .Hide
	clearevent EVENT_CINNABAR_LAB_ROCKETS
	endcallback

.Hide:
	setevent EVENT_CINNABAR_LAB_ROCKETS
	endcallback

TrainerGruntM33:
	trainer GRUNTM, GRUNTM_33, EVENT_BEAT_ROCKET_GRUNTM_33, GruntM33SeenText, GruntM33BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntM33AfterText
	waitbutton
	closetext
	end

TrainerGruntF7:
	trainer GRUNTF, GRUNTF_7, EVENT_BEAT_ROCKET_GRUNTF_7, GruntF7SeenText, GruntF7BeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext GruntF7AfterText
	waitbutton
	closetext
	end

TrainerScientistHugo:
	trainer SCIENTIST, HUGO, EVENT_BEAT_SCIENTIST_HUGO, ScientistHugoSeenText, ScientistHugoBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext ScientistHugoAfterText
	waitbutton
	closetext
	end

CinnabarLabB1FFullRestore:
	itemball FULL_RESTORE

CinnabarLabB1FJournal:
	jumptext CinnabarLabB1FJournalText

CinnabarLabB1FList:
	jumptext CinnabarLabB1FListText

GruntM33SeenText:
	text "Who left the door"
	line "open?!"
	done

GruntM33BeatenText:
	text "And who let you in"
	line "here?!"
	done

GruntM33AfterText:
	text "We were told it"
	line "was a pharmacy."

	para "Pharmacies don't"
	line "have guards. I"
	cont "should have known."
	done

GruntF7SeenText:
	text "Nobody goes down!"
	line "Doctor's orders!"
	done

GruntF7BeatenText:
	text "He's not even a"
	line "real doctor!"
	done

GruntF7AfterText:
	text "You hear that hum?"
	line "It never stops."

	para "I dream about it."
	done

ScientistHugoSeenText:
	text "Don't touch the"
	line "papers! They're in"
	cont "order!"
	done

ScientistHugoBeatenText:
	text "Out of order…"
	done

ScientistHugoAfterText:
	text "I came because the"
	line "pay was good."

	para "I stay because I"
	line "know too much."
	done

CinnabarLabB1FJournalText:
	text "An old journal,"
	line "burned at the"
	cont "edges."

	para "'July 5. We named"
	line "it MEW.'"

	para "'February 6. MEW"
	line "gave birth. We"
	cont "call it MEWTWO.'"

	para "The last page is"
	line "new: 'We can do it"
	cont "again.'"
	done

CinnabarLabB1FListText:
	text "It's a list of e-"
	line "leven names."

	para "Next to three of"
	line "them: 'refuses'."
	done

CinnabarLabB1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  2, CINNABAR_ISLAND, 2
	warp_event 17, 10, CINNABAR_LAB_B2F, 1

	def_coord_events

	def_bg_events
	bg_event  8,  2, BGEVENT_READ, CinnabarLabB1FJournal
	bg_event  9,  2, BGEVENT_READ, CinnabarLabB1FJournal
	bg_event  8,  9, BGEVENT_READ, CinnabarLabB1FList
	bg_event  9,  9, BGEVENT_READ, CinnabarLabB1FList
	bg_event 10,  9, BGEVENT_READ, CinnabarLabB1FList
	bg_event 11,  9, BGEVENT_READ, CinnabarLabB1FList
	bg_event 12,  9, BGEVENT_READ, CinnabarLabB1FList
	bg_event 13,  9, BGEVENT_READ, CinnabarLabB1FList

	def_object_events
	object_event  9,  5, SPRITE_ROCKET, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerGruntM33, EVENT_CINNABAR_LAB_ROCKETS
	object_event 17,  8, SPRITE_ROCKET_GIRL, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerGruntF7, EVENT_CINNABAR_LAB_ROCKETS
	object_event  9, 11, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 3, TrainerScientistHugo, EVENT_CINNABAR_LAB_ROCKETS
	object_event  1, 12, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, CinnabarLabB1FFullRestore, EVENT_CINNABAR_LAB_FULL_RESTORE
