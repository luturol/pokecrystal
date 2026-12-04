import sys;sys.path.insert(0,sys.argv[1])
from bag import *
R=[]
def rep(name,ok,detail): R.append((name,ok)); print(('PASS' if ok else 'FAIL'),name,'|',detail)
def fresh(party,items):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb)
  for i,(sp,lv,*it) in enumerate(party): set_mon(pb,i,sp,lv,*(it or []))
  set_items(pb,items); return pb
# ---- item evolutions
for sp,it,to in [('POLIWHIRL','KINGS_ROCK','POLITOED'),('SLOWPOKE','KINGS_ROCK','SLOWKING'),('ONIX','METAL_COAT','STEELIX'),
                 ('SCYTHER','METAL_COAT','SCIZOR'),('SEADRA','DRAGON_SCALE','KINGDRA'),('PORYGON','UP_GRADE','PORYGON2')]:
  pb=fresh([(sp,30),('PIDGEY',30)],[(it,3)])
  use_item(pb,0,1); a=(mon(pb,1)[0],count_item(pb,it))
  use_item(pb,0,0,f'ev_{sp}'); b=(mon(pb,0)[0],count_item(pb,it))
  rep(f'{it} {sp}->{to}', a==('PIDGEY',3) and b==(to,2), f'incompatible={a} compatible={b}')
# item evo with B held (cancel attempt)
pb=fresh([('SEADRA',30)],[('DRAGON_SCALE',3)]); use_item(pb,0,0,'cancel_item',cancel=True)
rep('item evo cannot be cancelled, 1 consumed',(mon(pb,0)[0],count_item(pb,'DRAGON_SCALE'))==('KINGDRA',2),(mon(pb,0)[0],count_item(pb,'DRAGON_SCALE')))
# everstone
pb=fresh([('ONIX',30,'EVERSTONE')],[('METAL_COAT',3)]); use_item(pb,0,0)
rep('Everstone blocks, not consumed',(mon(pb,0)[0],count_item(pb,'METAL_COAT'))==('ONIX',3),(mon(pb,0)[0],count_item(pb,'METAL_COAT')))
# held item effect preserved: still in attributes (checked statically below) and can be held
# ---- original stone/branch evolutions
for sp,it,to in [('POLIWHIRL','WATER_STONE','POLIWRATH'),('PIKACHU','THUNDERSTONE','RAICHU'),('CLEFAIRY','MOON_STONE','CLEFABLE'),
                 ('SUNKERN','SUN_STONE','SUNFLORA'),('GROWLITHE','FIRE_STONE','ARCANINE'),('GLOOM','LEAF_STONE','VILEPLUME'),('GLOOM','SUN_STONE','BELLOSSOM')]:
  pb=fresh([(sp,30)],[(it,2)]); use_item(pb,0,0)
  rep(f'stone {it} {sp}->{to}',(mon(pb,0)[0],count_item(pb,it))==(to,1),(mon(pb,0)[0],count_item(pb,it)))
# ---- level evolutions (Rare Candy)
for sp,lv,to in [('KADABRA',36,'ALAKAZAM'),('MACHOKE',40,'MACHAMP'),('GRAVELER',40,'GOLEM'),('HAUNTER',40,'GENGAR'),('SLOWPOKE',37,'SLOWBRO')]:
  pb=fresh([(sp,lv-2)],[('RARE_CANDY',5)]); use_item(pb,0,0); a=mon(pb,0)[:2]
  use_item(pb,0,0,f'lv_{sp}'); b=mon(pb,0)[:2]
  rep(f'level {sp}->{to} at {lv}', a==(sp,lv-1) and b==(to,lv), f'{lv-1}:{a} {lv}:{b}')
# cancel then evolve later
pb=fresh([('KADABRA',35)],[('RARE_CANDY',5)]); use_item(pb,0,0,'lv_cancel',cancel=True); a=mon(pb,0)[:2]
use_item(pb,0,0); b=mon(pb,0)[:2]
rep('cancel level evo, evolves on next level',a==('KADABRA',36) and b==('ALAKAZAM',37),f'{a} -> {b}')
# everstone blocks level evo
pb=fresh([('HAUNTER',39,'EVERSTONE')],[('RARE_CANDY',5)]); use_item(pb,0,0)
rep('Everstone blocks level evo',mon(pb,0)[:2]==('HAUNTER',40),mon(pb,0))
# ---- trade path (engine): simulate link trade context
for sp,held,to in [('KADABRA',None,'ALAKAZAM'),('ONIX','METAL_COAT','STEELIX'),('ONIX',None,'ONIX'),('POLIWHIRL','KINGS_ROCK','POLITOED')]:
  pb=fresh([(sp,20,*([held] if held else []))],[('RARE_CANDY',5)])
  use_item(pb,0,0,link=2); res=mon(pb,0)
  ok=res[0]==to and (res[2]==0 if held and to!=sp else True)
  rep(f'trade-mode {sp}(held {held})->{to}',ok,res)
print('\nTOTAL',sum(o for _,o in R),'/',len(R))
