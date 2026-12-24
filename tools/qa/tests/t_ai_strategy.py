# Phase 1.11.2: what the trainer AI does with the strategies planned for the
# Gym Leaders. AIChooseMove is called many times on prepared battle states.
import sys;sys.path.insert(0,sys.argv[1])
from aichoice import *
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
def f(d): return ', '.join(f'{k} {v:.0%}' for k,v in sorted(d.items(),key=lambda t:-t[1]))
SLP,PAR=3,1<<6
CLASSES=['YOUNGSTER','LASS','BUG_CATCHER','CAMPER','PICNICKER','HIKER','SAILOR','FISHER','BIRD_KEEPER','TWINS','SAGE','MEDIUM','BLACKBELT_T','POKEMANIAC','POKEFANM',
 'POKEFANF','SUPER_NERD','SCHOOLBOY','PSYCHIC_T','GRUNTM','GRUNTF','EXECUTIVEM','EXECUTIVEF','SCIENTIST','COOLTRAINERM','COOLTRAINERF','SWIMMERM','SWIMMERF','JUGGLER','GENTLEMAN',
 'BURGLAR','FIREBREATHER','BEAUTY','KIMONO_GIRL','GUITARIST','BIKER','SKIER','BOARDER','OFFICER','TEACHER','RIVAL1','RIVAL2','FALKNER','BUGSY','WHITNEY','MORTY','CHUCK','JASMINE','PRYCE','CLAIR']
low={c:v for c in CLASSES for v in [choices(c,['TACKLE','WATER_GUN','EMBER','GROWL'],'MEW','GRAVELER',turn=2,n=16).get('WATER_GUN',0)] if v<.75}
check('every trainer class uses a super effective move',not low,f'{len(CLASSES)-len(low)}/{len(CLASSES)}; {low}')
bad={c:v for c in CLASSES for v in [choices(c,['TACKLE','LICK','WATER_GUN'],'MEW','SNORLAX',turn=2,n=12).get('LICK',0)] if v}
check('no trainer class uses a move without effect',not bad,str(bad))
T=[ # what, class, enemy, moves, state, move, at least, at most
('Whitney: Miltank heals when it is weak','WHITNEY','MILTANK',['MILK_DRINK','BODY_SLAM','ATTRACT','ROLLOUT'],dict(turn=3,ehp=.2),'MILK_DRINK',.8,1),
('Whitney: Miltank does not heal at high HP','WHITNEY','MILTANK',['MILK_DRINK','BODY_SLAM','ATTRACT','ROLLOUT'],dict(turn=3,ehp=.9),'MILK_DRINK',0,.1),
('Whitney: Attract against a new Pokemon','WHITNEY','MILTANK',['MILK_DRINK','BODY_SLAM','ATTRACT','ROLLOUT'],dict(turn=0),'ATTRACT',.2,.9),
('Whitney: Attract is not repeated','WHITNEY','MILTANK',['MILK_DRINK','BODY_SLAM','ATTRACT','ROLLOUT'],dict(turn=1,set_=dict(wPlayerSubStatus1=1<<7)),'ATTRACT',0,0),
('Whitney: Snorlax sets up with Curse','WHITNEY','SNORLAX',['CURSE','BODY_SLAM','REST','FIRE_PUNCH'],dict(turn=1),'CURSE',.5,1),
('Whitney: Curse stops when it is high enough','WHITNEY','SNORLAX',['CURSE','BODY_SLAM','REST','FIRE_PUNCH'],dict(turn=4,set_=dict(wEnemyAtkLevel=11,wEnemyDefLevel=11)),'CURSE',0,.1),
('Morty: Hypnosis for Dream Eater','MORTY','GENGAR',['HYPNOSIS','DREAM_EATER','SHADOW_BALL','CONFUSE_RAY'],dict(turn=0),'HYPNOSIS',.4,1),
('Morty: Dream Eater on a sleeping Pokemon','MORTY','GENGAR',['HYPNOSIS','DREAM_EATER','SHADOW_BALL','CONFUSE_RAY'],dict(turn=1,pstatus=SLP),'DREAM_EATER',.7,1),
('Morty: no Dream Eater on an awake Pokemon','MORTY','GENGAR',['HYPNOSIS','DREAM_EATER','SHADOW_BALL','CONFUSE_RAY'],dict(turn=1),'DREAM_EATER',0,0),
('Morty: Curse is not repeated','MORTY','HAUNTER',['CURSE','NIGHT_SHADE','CONFUSE_RAY','LICK'],dict(turn=3,set_=dict(wPlayerSubStatus1=1<<1)),'CURSE',0,0),
('Bugsy: powders on a healthy Pokemon','BUGSY','PARASECT',['SLEEP_POWDER','STUN_SPORE','SLASH','GIGA_DRAIN'],dict(turn=0),'STUN_SPORE',.05,1),
('Bugsy: no powder on a paralyzed Pokemon','BUGSY','BUTTERFREE',['SLEEP_POWDER','STUN_SPORE','CONFUSION','GUST'],dict(turn=1,pstatus=PAR),'SLEEP_POWDER',0,0),
('Chuck: DynamicPunch after Mind Reader','CHUCK','POLIWRATH',['MIND_READER','DYNAMICPUNCH','BODY_SLAM','ICE_PUNCH'],dict(turn=3,set_=dict(wPlayerSubStatus5=1<<5)),'DYNAMICPUNCH',.7,1),
('Jasmine: a slow Pokemon paralyzes a fast one','JASMINE','FORRETRESS',['THUNDER_WAVE' ,'GIGA_DRAIN','TACKLE'],dict(turn=2),'THUNDER_WAVE',.3,1),
('Jasmine: Spikes are not repeated','JASMINE','FORRETRESS',['SPIKES','GIGA_DRAIN','TOXIC'],dict(turn=3,set_=dict(wPlayerScreens=1)),'SPIKES',0,0),
('Jasmine: screens are not repeated','JASMINE','MAGNETON',['LIGHT_SCREEN','THUNDERBOLT','THUNDER_WAVE'],dict(turn=3,set_=dict(wEnemyScreens=1<<3)),'LIGHT_SCREEN',0,0),
('Pryce: Rest when it is weak','PRYCE','LAPRAS',['REST','SLEEP_TALK','ICE_BEAM','SURF'],dict(turn=3,ehp=.2),'REST',.7,1),
('Pryce: Sleep Talk while asleep','PRYCE','LAPRAS',['REST','SLEEP_TALK','ICE_BEAM','SURF'],dict(turn=3,ehp=.6,estatus=SLP),'SLEEP_TALK',.8,1),
('Pryce: Rain Dance is not repeated','PRYCE','LAPRAS',['RAIN_DANCE','SURF','ICE_BEAM'],dict(turn=3,set_=dict(wBattleWeather=1,wWeatherCount=3)),'RAIN_DANCE',0,0),
('Clair: Smokescreen against a new Pokemon','CLAIR','KINGDRA',['SMOKESCREEN','SURF','HYPER_BEAM','DRAGONBREATH'],dict(turn=0),'SMOKESCREEN',.4,1),
# Phase 1.11.7.1: Fury Cutter and Rollout only when they are not resisted
('Bugsy: Scyther drops Fury Cutter against a fast one that resists it','BUGSY','SCYTHER',['FURY_CUTTER','HEADBUTT','PURSUIT','QUICK_ATTACK'],dict(turn=2),'FURY_CUTTER',0,.1),
('Bugsy: Scyther still builds up Fury Cutter otherwise','BUGSY','SCYTHER',['FURY_CUTTER','HEADBUTT','PURSUIT','QUICK_ATTACK'],dict(turn=2),'FURY_CUTTER',.5,1),
('Whitney: Miltank still builds up Rollout','WHITNEY','MILTANK',['ROLLOUT','STOMP','MILK_DRINK'],dict(turn=2),'ROLLOUT',.5,1),
]
for name,c,e,mv,st,want,lo,hi in T:
  pl='QUILAVA' if 'fast one' in name else 'SNORLAX'
  x=choices(c,mv,e,pl,n=30,**st); v=x.get(want,0); check(name,lo<=v<=hi and 'NO ANSWER' not in x,f(x))
