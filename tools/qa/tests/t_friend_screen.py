import sys;sys.path.insert(0,sys.argv[1])
from stats_screen import *
CASES=[('EEVEE',70,False),('EEVEE',220,True),('GOLBAT',255,True),('PIKACHU',255,False),('TOGEPI',219,False),('CHANSEY',230,True)]
for i,(sp,h,can) in enumerate(CASES):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,sp,30)
  pb.memory[SYM['wPartyMon1']+27]=h
  open_stats(pb); pb.tick(120)
  for _ in range(2): pb.button('right',10); pb.tick(150)
  t=screen_text(pb).split('\n')
  shot(pb,f'fr{i}'); scr=' '.join(t)
  row=next((y for y,l in enumerate(t) if 'FRIEND' in l),None)
  # the value is printed with number tiles on the next line: "70/255"
  tiles=[pb.memory[SYM['wTilemap']+(row+1)*20+x] for x in range(10)] if row is not None else []
  value=''.join(str(c-0xF6) if 0xF6<=c<=0xFF else '/' if c==0xF3 else '' for c in tiles)
  check(f'stats page 3 of {sp} at friendship {h}: value shown'+(', CAN EVOLVE' if can else ', no CAN EVOLVE'),row is not None and value==f'{h}/255' and (('CAN EVOLVE' in scr)==can),f'value={value} rows={t[15].strip()!r} {t[17].strip()!r}')
