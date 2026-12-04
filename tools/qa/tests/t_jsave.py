import sys,os,shutil;sys.path.insert(0,sys.argv[1])
from jlib import *
rom=f'{OUT}/jsave.gbc'; shutil.copy(ROMPATH,rom)
for f in (rom+'.ram',rom+'.rtc'):
  if os.path.exists(f): os.remove(f)
pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0); pb.load_state(open(f'{OUT}/start.state','rb'))
give_test_mon(pb); strong(pb)
for i,sp in enumerate(['RAIKOU','ENTEI','SUICUNE','HO_OH','LUGIA']): own_mon(pb,1+i,sp,40)
FLAGS=['EVENT_FOUGHT_SUICUNE','EVENT_GOT_RAINBOW_WING','EVENT_FOUGHT_HO_OH','EVENT_FOUGHT_LUGIA','EVENT_GOT_SILVER_WING','EVENT_GOT_SILVER_WING_IN_CIANWOOD','EVENT_READ_WHIRL_ISLAND_CARVING','EVENT_CLEARED_RADIO_TOWER']
for f in FLAGS: setevent(pb,f)
setevent(pb,'EVENT_SUICUNE_ESCAPED_TIN_TOWER')
give_key(pb,'RAINBOW_WING'); give_key(pb,'SILVER_WING')
press(pb,'start',wait=40)
for _ in range(8):
  t=screen_text(pb).split('\n'); y=next(i for i,l in enumerate(t) if 'SAVE' in l); x=t[y].index('SAVE')
  if pb.memory[SYM['wTilemap']+y*20+x-1]==0xed: break
  press(pb,'down',wait=10)
press(pb,'a',wait=120)
for _ in range(6): press(pb,'a',wait=120)
pb.tick(300); pb.stop(save=True)
pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0)
for i in range(300):
  pb.button('a',4); pb.tick(30)
  if r(pb,'wMapStatus')==2 and r(pb,'wMapGroup') and i>40: break
pb.tick(200)
ok=party(pb)==['FERALIGATR','RAIKOU','ENTEI','SUICUNE','HO_OH','LUGIA'] and all(getevent(pb,f) for f in FLAGS) and getevent(pb,'EVENT_SUICUNE_ESCAPED_TIN_TOWER') and key_count(pb,'RAINBOW_WING')==1 and key_count(pb,'SILVER_WING')==1 and not getevent(pb,'EVENT_BEAT_ELITE_FOUR')
print('PASS' if ok else 'FAIL','five Johto legendaries + quest flags survive save/reload, Elite Four not beaten |',party(pb),[getevent(pb,f) for f in FLAGS],keys(pb))
