# P0-005: a battery save made by an older ROM keeps, for the map it was made in,
# the address of each person's script. The current ROM must not trust them.
# 1. In several maps, saved with the baseline ROM and loaded with the current one,
#    every person has the script, type, sight range and event flag of this ROM, and
#    keeps its saved position.
# 2. Talking to someone right after loading, without leaving the map, says the
#    words of this ROM and gives the control back.
import sys;sys.path.insert(0,sys.argv[1])
from saves import *
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
import world as W
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
BASE=os.environ.get('QA_BASE_ROM'); BSTATE=os.environ.get('QA_BASE_STATE')
if not BASE: print('SKIP no baseline ROM'); sys.exit(0)
# map: a person to talk to, by the label of its script
SPOTS=[('OLIVINE_GYM','OlivineGymGuideScript'),('GOLDENROD_GYM','GoldenrodGymGuideScript'),('VIOLET_GYM','VioletGymGuideScript'),('AZALEA_GYM','AzaleaGymGuideScript'),
       ('PEWTER_GYM','PewterGymGuideScript'),('VERMILION_GYM','VermilionGymGuideScript'),('ROUTE_30','Route30YoungsterScript'),('ROUTE_26',None),('ROUTE_32',None),('VERMILION_CITY','VermilionCityTeacherScript'),
       # maps that got another person in phases 2.3 to 2.10
       ('FIGHTING_DOJO','FightingDojoBlackBelt'),('MAHOGANY_POKECENTER_1F','MahoganyPokecenter1FYoungsterScript'),('CELADON_POKECENTER_1F','CeladonPokecenter1FPharmacistScript'),('PEWTER_POKECENTER_1F','PewterPokecenter1FTeacherScript'),('CELADON_GAME_CORNER','CeladonGameCornerGrampsScript'),('SILPH_CO_1F','SilphCoReceptionistScript'),('POWER_PLANT','PowerPlantOfficerScript'),('LAVENDER_SPEECH_HOUSE','LavenderSpeechHousePokefanFScript'),('CINNABAR_ISLAND','CinnabarIslandFossilScientist'),('TOHJO_FALLS',None),('VERMILION_PORT','VermilionPortSailorScript'),('SOUL_HOUSE','SoulHouseLassScript')]
ADDR={}
for l in open(SYMPATH):
  q=l.split()
  if len(q)==2 and ':' in q[0]: ADDR[q[1]]=int(q[0].split(':')[1],16)
OBJ,LEN=SYM['wMap1Object'],16
def objects(p): return [[p.memory[1,OBJ+LEN*k+i] if OBJ>=0xd000 else p.memory[OBJ+LEN*k+i] for i in range(14)] for k in range(r(p,'wCurMapObjectEventCount'))]
def rom_objects(mapc):
  src=W.Map(mapc).src; return [(l,int(s)) for s,l in re.findall(r'object_event .*?OBJECTTYPE_\w+, (\d+), (\w+), \S+',src)]
moved=0
for mapc,who in SPOTS:
  m=W.Map(mapc); src=m.src; at={l:(int(x),int(y)) for x,y,l in re.findall(r'object_event\s+(\d+),\s*(\d+),.*?OBJECTTYPE_\w+, \d+, (\w+),',src)}
  busy=set(at.values()); x=y=None; face='up'
  if who:
    a,b=at[who]
    for dx,dy,f in ((0,1,'up'),(0,-1,'down'),(-1,0,'right'),(1,0,'left')):
      if 0<=b+dy<m.h and 0<=a+dx<m.w and (a+dx,b+dy) not in busy and W.PERM[m.c[b+dy][a+dx]]=='LAND': x,y,face=a+dx,b+dy,f; break
  else:
    x,y=next((i,j) for j in range(m.h) for i in range(m.w) if (i,j) not in busy and W.PERM[m.c[j][i]]=='LAND' and m.c[j][i]==0 and all(abs(i-a)+abs(j-b)>8 for a,b in busy))
  old=emu(BASE,'old_'+mapc); p=open_rom(old); p.load_state(open(BSTATE,'rb')); give_test_mon(p); w(p,'wRepelEffect',250)
  warp(p,mapc,x,y); press(p,face); do_save(p); before=objects(p); p.stop(save=True)
  new=emu(ROMPATH,'new_'+mapc); shutil.copy(old+'.ram',new+'.ram')
  if os.path.exists(old+'.rtc'): shutil.copy(old+'.rtc',new+'.rtc')
  p=open_rom(new); boot_continue(p); now=objects(p); want=rom_objects(mapc)
  bad=[(want[k][0],hex(o[10]|o[11]<<8),hex(ADDR.get(want[k][0],0))) for k,o in enumerate(now) if want[k][0] in ADDR and (o[10]|o[11]<<8)!=ADDR[want[k][0]]]
  moved+=sum((a[10],a[11])!=(b[10],b[11]) for a,b in zip(before,now))
  check(f'{mapc}: everyone has the script of this ROM, in the saved place',now and not bad and [o[1:8] for o in now]==[o[1:8] for o in before],f'{len(now)} people; wrong: {bad[:3]}')
  if who:
    said=''; press(p,face); press(p,'a',wait=40)
    for _ in range(40):
      t=' '.join(screen_text(p).split())
      if t and t not in said: said+=t+' '
      if not r(p,'wScriptMode') and said: break
      press(p,'a',wait=20)
    for _ in range(20): press(p,'b',wait=20)
    here=(r(p,'wMapGroup'),r(p,'wMapNumber'))==MAPS[mapc]; check(f'{mapc}: talking right after loading works',bool(said) and here and not r(p,'wScriptMode'),said[:110])
  p.stop(save=False)
print('NOTE',moved,'script addresses changed since the baseline')
