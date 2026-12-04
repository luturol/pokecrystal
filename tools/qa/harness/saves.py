# Helpers for battery save tests (save from the menu, boot and continue).
import os,shutil
from jlib import *
def emu(src,name):
  """Copy a ROM to OUT under a new name, so its battery save is separate."""
  rom=f'{OUT}/sv_{name}.gbc'; shutil.copy(src,rom)
  for f in (rom+'.ram',rom+'.rtc'):
    if os.path.exists(f): os.remove(f)
  return rom
def open_rom(rom): 
  pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0); return pb
def do_save(pb,ticks_after=None):
  press(pb,'start',wait=40)
  for _ in range(8):
    t=screen_text(pb).split('\n'); y=next(i for i,l in enumerate(t) if 'SAVE' in l); x=t[y].index('SAVE')
    if pb.memory[SYM['wTilemap']+y*20+x-1]==0xed: break
    press(pb,'down',wait=10)
  press(pb,'a',wait=120)
  if ticks_after is None:
    for _ in range(6): press(pb,'a',wait=120)
    pb.tick(300)
  else:
    press(pb,'a',wait=1)   # confirm YES, then cut power after N frames
    pb.tick(ticks_after)
def boot_continue(pb):
  txt=''
  for i in range(300):
    pb.button('a',4); pb.tick(30); txt+=screen_text(pb)
    if r(pb,'wMapStatus')==2 and r(pb,'wMapGroup') and i>40: break
  pb.tick(200); return txt
def summary(pb): return (party(pb), r(pb,'wMoney')<<16|pb.memory[SYM['wMoney']+1]<<8|pb.memory[SYM['wMoney']+2], getevent(pb,'EVENT_GOT_SILVER_WING_IN_CIANWOOD'))
