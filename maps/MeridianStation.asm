	object_const_def
	const MERIDIANSTATION_VESPER
	const MERIDIANSTATION_REED
	const MERIDIANSTATION_PIKE
	const MERIDIANSTATION_POKE_BALL

MeridianStation_MapScripts:
	def_scene_scripts

	def_callbacks

MeridianStationVesperScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_DIRECTOR_VESPER
	iftrue .Beaten
	writetext VesperBeforeText
	waitbutton
	closetext
	winlosstext VesperWinText, VesperLossText
	loadtrainer MERIDIAN_BOSS, VESPER
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_DIRECTOR_VESPER
	opentext
.Beaten:
	writetext VesperAfterText
	waitbutton
	closetext
	end

MeridianStationEngine:
	opentext
	checkevent EVENT_STOPPED_TIDE_ENGINE
	iftrue .Off
	checkevent EVENT_BEAT_DIRECTOR_VESPER
	iffalse .Guarded
	writetext TideEngineAskText
	yesorno
	iffalse .No
	writetext TideEngineStopText
	waitbutton
	closetext
	special FadeOutMusic
	playsound SFX_SHUT_DOWN_PC
	waitsfx
	playsound SFX_THUNDER
	earthquake 40
	waitsfx
	opentext
	writetext VesperLeavesText
	waitbutton
	closetext
	playsound SFX_EXIT_BUILDING
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	disappear MERIDIANSTATION_VESPER
	disappear MERIDIANSTATION_REED
	disappear MERIDIANSTATION_PIKE
	waitsfx
	special FadeInFromBlack
	opentext
	writetext TideEngineStormText
	waitbutton
	closetext
	special RestartMapMusic
	end

.Off:
	writetext TideEngineOffText
	waitbutton
	closetext
	end

.Guarded:
	writetext TideEngineGuardedText
	waitbutton
	closetext
	end

.No:
	closetext
	end

TrainerAgentReed:
	trainer AGENT, REED, EVENT_BEAT_AGENT_REED, AgentReedSeenText, AgentReedBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentReedAfterText
	waitbutton
	closetext
	end

TrainerAgentPike:
	trainer AGENT, PIKE, EVENT_BEAT_AGENT_PIKE, AgentPikeSeenText, AgentPikeBeatenText, 0, .Script

.Script:
	endifjustbattled
	opentext
	writetext AgentPikeAfterText
	waitbutton
	closetext
	end

MeridianStationFiles:
	jumptext MeridianStationFilesText

MeridianStationPriceList:
	jumptext MeridianStationPriceListText

MeridianStationMaxRevive:
	itemball MAX_REVIVE

VesperBeforeText:
	text "VESPER: So you are"
	line "my power cut."

	para "I direct MERIDIAN."
	line "Do you know what"
	cont "people pay for a"
	cont "calm sea?"

	para "Nothing. Until"
	line "there is a storm."

	para "Three birds did it"
	line "for free, for a"
	cont "thousand years. It"
	cont "was terrible for"
	cont "business."

	para "You cost me three"
	line "siphons. I'll send"
	cont "you the bill now."
	done

VesperWinText:
	text "This wasn't in the"
	line "forecast…"
	done

VesperLossText:
	text "Clear skies, for"
	line "those who pay."
	done

VesperAfterText:
	text "VESPER: Go on. The"
	line "switch is behind"
	cont "me."

	para "But listen first."
	line "That engine is all"
	cont "that keeps those"
	cont "birds apart."
	done

TideEngineAskText:
	text "The TIDE ENGINE."
	line "The floor shakes"
	cont "with its hum."

	para "Turn it off?"
	done

TideEngineStopText:
	text "<PLAYER> turned"
	line "off the ENGINE!"
	done

VesperLeavesText:
	text "VESPER: Hear that?"
	line "They're at each"
	cont "other's throats."

	para "I sold storms. I"
	line "never learned how"
	cont "to stop one."

	para "You want it calm?"
	line "Ask the old woman"
	cont "about her bells."

	para "MERIDIAN is"
	line "closing its doors."
	done

TideEngineStormText:
	text "Three cries came"
	line "from the sky, all"
	cont "at once."
	done

TideEngineOffText:
	text "The ENGINE is"
	line "cold and silent."
	done

TideEngineGuardedText:
	text "VESPER: Hands off!"
	line "That is worth more"
	cont "than OLIVINE CITY."
	done

AgentReedSeenText:
	text "The doors opened"
	line "by themselves! How"
	cont "did you do that?"
	done

AgentReedBeatenText:
	text "Call the boss!"
	done

AgentReedAfterText:
	text "I make the phone"
	line "calls. 'A storm is"
	cont "coming, sir.'"

	para "Then JORN pulls a"
	line "lever, and it"
	cont "comes."
	done

AgentPikeSeenText:
	text "No visitors beyond"
	line "this desk!"
	done

AgentPikeBeatenText:
	text "No desk, either…"
	done

AgentPikeAfterText:
	text "My brother fishes"
	line "out of OLIVINE. He"
	cont "hasn't sailed in a"
	cont "month."

	para "He asked me what I"
	line "do. I said that I"
	cont "sell umbrellas."
	done

MeridianStationFilesText:
	text "Forecasts for the"
	line "next six months."

	para "Every storm has a"
	line "date, a place and"
	cont "a customer."
	done

MeridianStationPriceListText:
	text "MERIDIAN prices"

	para "A calm day: ¥8000"
	line "A week:    ¥50000"

	para "Storm for a rival:"
	line "ask for VESPER"
	done

MeridianStation_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  8, 19, TRINE_ISLES, 3
	warp_event  9, 19, TRINE_ISLES, 3

	def_coord_events

	def_bg_events
	bg_event  8,  2, BGEVENT_READ, MeridianStationEngine
	bg_event  9,  2, BGEVENT_READ, MeridianStationEngine
	bg_event 10,  2, BGEVENT_READ, MeridianStationEngine
	bg_event 11,  2, BGEVENT_READ, MeridianStationEngine
	bg_event  2, 11, BGEVENT_READ, MeridianStationFiles
	bg_event  3, 11, BGEVENT_READ, MeridianStationFiles
	bg_event  4, 11, BGEVENT_READ, MeridianStationFiles
	bg_event  5, 11, BGEVENT_READ, MeridianStationFiles
	bg_event 14, 11, BGEVENT_READ, MeridianStationPriceList
	bg_event 15, 11, BGEVENT_READ, MeridianStationPriceList
	bg_event 16, 11, BGEVENT_READ, MeridianStationPriceList
	bg_event 17, 11, BGEVENT_READ, MeridianStationPriceList

	def_object_events
	object_event  9,  5, SPRITE_VESPER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, MeridianStationVesperScript, EVENT_STOPPED_TIDE_ENGINE
	object_event  4, 17, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 5, TrainerAgentReed, EVENT_STOPPED_TIDE_ENGINE
	object_event 12, 11, SPRITE_AGENT, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerAgentPike, EVENT_STOPPED_TIDE_ENGINE
	object_event 17,  6, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, MeridianStationMaxRevive, EVENT_MERIDIAN_STATION_MAX_REVIVE
