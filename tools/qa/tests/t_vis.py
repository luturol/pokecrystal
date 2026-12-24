# Visual and audio fixes of Phase 1.5.6, plus overworld screenshots in OUT.
import sys,io,re;sys.path.insert(0,sys.argv[1])
from callharness import *
from capture_lib import wild_battle
TC={};k=0
for l in open(f'{ROOT}/constants/trainer_constants.asm'):
  m=re.match(r'\s*trainerclass (\w+)\s*;\s*([0-9a-f]+)',l)
  if m: TC[m.group(1)]=int(m.group(2),16)
SD=OUT; out=[]
# overworld screenshots
pb=base(hour=12); w(pb,'wRepelEffect',250); warp(pb,'AZALEA_TOWN',31,9); pb.tick(60); shot(pb,f'well{SUFFIX}')
pb.screen.image.save(f'{SD}/well{SUFFIX}.png')
pb=base(hour=22); w(pb,'wRepelEffect',250); warp(pb,'RUINS_OF_ALPH_OUTSIDE',17,13); pb.tick(60); pb.screen.image.save(f'{SD}/ruins_nite{SUFFIX}.png')
pb=base(hour=12); w(pb,'wRepelEffect',250); warp(pb,'RUINS_OF_ALPH_OUTSIDE',17,13); pb.tick(60); pb.screen.image.save(f'{SD}/ruins_day{SUFFIX}.png')
pb=base(); wild_battle(pb); buf=io.BytesIO(); pb.save_state(buf); P=new()
def fresh():
  buf.seek(0); P.load_state(buf); return P
# Rocket music
pm=BANKSYM['PlayMusic']
for cls in ('GRUNTM','EXECUTIVEM','EXECUTIVEF','SCIENTIST','YOUNGSTER'):
  p=fresh(); w(p,'wOtherTrainerClass',TC[cls]); w(p,'wBattleType',0); got=[]
  p.hook_register(pm[0],pm[1],lambda c: got.append(p.register_file.D<<8|p.register_file.E),None)
  rr=call(p,'PlayBattleMusic',max_frames=2000,ei=True); got.append(rr.get('returned',True)); p.hook_deregister(*pm)
  out.append(f'AUD002/{cls}: music={got}')
# Battle transition: lead level 5 against a wild level 50 / trainer
for lv,l in ((50,'wild L50'),(2,'wild L2')):
  p=fresh(); w(p,'wOtherTrainerClass',0); w(p,'wCurPartyLevel',lv); w(p,'wEnemyMonLevel',0); w(p,'wBattleMonLevel',5)
  m=p.memory; m[SYM['wPartyMon1']+31]=5
  r_=call(p,'StartTrainerBattle_DetermineWhichAnimation',snap=(('wJumptableIndex',1),))
  out.append(f"VIS004/transition {l} lead L5: index={r_['wJumptableIndex'][0]}")
p=fresh(); w(p,'wOtherTrainerClass',TC['FALKNER']); w(p,'wOtherTrainerID',1); w(p,'wLinkMode',0); w(p,'wInBattleTowerBattle',0); m=p.memory; m[SYM['wPartyMon1']+31]=5; w(p,'wEnemyMonLevel',0)
r_=call(p,'StartTrainerBattle_DetermineWhichAnimation',max_frames=200,snap=(('wJumptableIndex',1),('wCurPartyLevel',1)))
out.append(f"VIS004/transition Falkner lead L5: index={r_['wJumptableIndex'][0]} level read={r_['wCurPartyLevel'][0]}")
# Enemy sends out behind a Substitute
af=BANKSYM['AnimateFrontpic']; cr=BANKSYM['_PlayMonCry']
for sub,l in ((0,'no_sub'),(1<<4,'substitute')):
  p=fresh(); m=p.memory; o=SYM['wOTPartyMon1']; m[o]=MONID['PIDGEY']; m[o+32]=0; m[o+34]=0; m[o+35]=30; w(p,'wCurPartyMon',0); w(p,'wTempEnemyMonSpecies',MONID['PIDGEY']); w(p,'wEnemySubStatus4',sub); w(p,'wEnemyMinimized',0); ev=[]
  p.hook_register(af[0],af[1],lambda c: ev.append('anim'),None); p.hook_register(cr[0],cr[1],lambda c: ev.append('cry'),None)
  rr=call(p,'ShowSetEnemyMonAndSendOutAnimation',max_frames=3000,ei=True); ev.append(rr.get('returned',True))
  p.hook_deregister(*af); p.hook_deregister(*cr)
  out.append(f'VIS001/sendout {l}: {ev}')
L={x.split(':')[0]:x for x in out}
_FALK=int(re.search(r'FALKNER \(1\)\n\tdb [^\n]*\n\tdb\s+(\d+)',open(f'{ROOT}/data/trainers/parties.asm').read()).group(1))
for cls,want in (('GRUNTM',49),('EXECUTIVEM',49),('EXECUTIVEF',49),('SCIENTIST',49),('YOUNGSTER',42)):
  check(f'P2-AUD-002 battle music for {cls}',f'[0, {want}, True]' in L.get(f'AUD002/{cls}',''),L.get(f'AUD002/{cls}'))
check('P2-VIS-004 transition: lead L5 against wild L50 is "stronger"','index=24' in L.get('VIS004/transition wild L50 lead L5',''))
check('P2-VIS-004 transition: lead L5 against wild L2 is normal','index=16' in L.get('VIS004/transition wild L2 lead L5',''))
check("P2-VIS-004 transition reads the trainer's first Pokemon level",f'level read={_FALK}' in L.get('VIS004/transition Falkner lead L5',''),L.get('VIS004/transition Falkner lead L5'))
check('P2-VIS-001 enemy sent out normally is animated',"['anim', True]" in L.get('VIS001/sendout no_sub',''))
check('P2-VIS-001 enemy sent out behind a Substitute: cry only',"['cry', True]" in L.get('VIS001/sendout substitute',''))
