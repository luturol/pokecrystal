# Battery saves: a save made with the baseline ROM loads in the current ROM,
# survives saving again, and the current ROM recovers from corrupted or
# interrupted saves. Needs QA_BASE_ROM and QA_BASE_STATE (set by run.py).
import sys,os,shutil;sys.path.insert(0,sys.argv[1])
from saves import *
BASE=os.environ.get('QA_BASE_ROM'); BSTATE=os.environ.get('QA_BASE_STATE')
if not BASE: print('SKIP no baseline ROM'); sys.exit(0)
rom_old=emu(BASE,'old'); pb=open_rom(rom_old); pb.load_state(open(BSTATE,'rb'))
give_test_mon(pb); own_mon(pb,1,'MEW',50); own_mon(pb,2,'LUGIA',40); setevent(pb,'EVENT_GOT_SILVER_WING_IN_CIANWOOD')
m=pb.memory; b=SYM['wMoney']; m[b]=0; m[b+1]=0x30; m[b+2]=0x39
expected=summary(pb); do_save(pb); pb.stop(save=True)
saved_ram=open(rom_old+'.ram','rb').read()
def load_with_new(ram_bytes,label):
  rom=emu(ROMPATH,'new_'+label); open(rom+'.ram','wb').write(ram_bytes)
  if os.path.exists(rom_old+'.rtc'): shutil.copy(rom_old+'.rtc',rom+'.rtc')
  pb=open_rom(rom); txt=boot_continue(pb); return pb,txt,rom
pb,txt,rom=load_with_new(saved_ram,'compat')
check('baseline save loads in the current ROM',summary(pb)==expected,summary(pb))
if 'wPartyExpShareOption' in SYM:   # Phase 1.9.2: saves made before the option use the default (x0.5 since Phase 1.11.13)
  check('baseline save has the default Party EXP setting',r(pb,'wPartyExpShareOption')==0,r(pb,'wPartyExpShareOption'))
warp(pb,'NEW_BARK_TOWN',10,8); do_save(pb); pb.stop(save=True)
pb=open_rom(rom); boot_continue(pb)
check('saved again with the current ROM and reloaded',summary(pb)==expected,summary(pb))
# corrupted saves (bank 1 = primary, bank 0 = backup)
def corrupt(data,bank,addr):
  d=bytearray(data); o=bank*0x2000+(addr-0xA000); d[o]^=0xFF; return bytes(d)
prim=(1,0xA009+300); back=(0,0xB209+300)
for label,ram,want in (('primary corrupted',corrupt(saved_ram,*prim),'backup'),('backup corrupted',corrupt(saved_ram,*back),'primary'),
                       ('both corrupted',corrupt(corrupt(saved_ram,*prim),*back),'message')):
  pb,txt,rom=load_with_new(ram,label.replace(' ','_')); msg='orrupt' in txt
  if want=='message': check(f'{label}: the game reports a corrupted save',msg and summary(pb)[0]==[],f'party={summary(pb)[0]} message={msg}')
  else: check(f'{label}: the {want} copy is loaded',summary(pb)[0]==expected[0] and not msg,f'party={summary(pb)[0]} message={msg}')
  pb.stop(save=False)
# power cut while saving with the current ROM
for n in (5,40,90,200):
  rom=emu(ROMPATH,f'cut{n}'); open(rom+'.ram','wb').write(saved_ram)
  pb=open_rom(rom); boot_continue(pb); own_mon(pb,3,'MEWTWO',70)
  do_save(pb,ticks_after=n); pb.stop(save=True)
  pb=open_rom(rom); txt=boot_continue(pb); p=summary(pb)[0]
  check(f'power cut {n} frames into a save: a complete save loads',p in (expected[0],expected[0]+['MEWTWO']) and 'orrupt' not in txt,f'party={p}')
  pb.stop(save=False)
