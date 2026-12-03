import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build2 import *
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'flip.py')).read()); FLIP.update(FLIP_SAVED)
import os
OUTMAP={'SeafoamIslands1F':('ROUTE_20',2),'CeruleanCave1F':('CERULEAN_CITY',7)}
ITEMS={'CeruleanCave1F':[(7,13,'FULL_RESTORE'),(19,3,'MAX_ELIXER'),(5,0,'NUGGET')],
       'CeruleanCave2F':[(29,9,'PP_UP'),(4,15,'ULTRA_BALL'),(13,6,'FULL_RESTORE')],
       'CeruleanCaveB1F':[(16,9,'ULTRA_BALL'),(18,1,'MAX_REVIVE')]}
LEGEND={'SeafoamIslandsB4F':(6,1,'ARTICUNO',50,'SPRITE_BIRD','PAL_NPC_BLUE','Gyaoo!'),
        'CeruleanCaveB1F':(27,13,'MEWTWO',70,'SPRITE_MONSTER','PAL_NPC_PINK','Mew!')}
# ---- metatiles
meta=bytearray(open(f'{CR}/data/tilesets/cave_metatiles.bin','rb').read())
collines=open(f'{CR}/data/tilesets/cave_collision.asm').read().rstrip('\n').split('\n')
COLLNAME=lambda c:', '.join(c)
existing={}
for i in range(len(meta)//16):
  existing[(bytes(meta[i*16:i*16+16]),tuple(x.strip() for x in re.match(r'\s*tilecoll\s+(.*?)\s*;',collines[i]).group(1).split(',')))]=i
blkdata={}
for n in G1MAPS:
  blocks,w,h,cls=blocks2(n); out=bytearray()
  for t,c in blocks:
    key=(bytes(t),c)
    if key not in existing:
      idx=len(meta)//16; assert idx<128,'too many metatiles'
      meta+=bytes(t); collines.append(f'\ttilecoll {COLLNAME(c)} ; {idx:02x}'); existing[key]=idx
    out.append(existing[key])
  blkdata[n]=out
open(f'{CR}/data/tilesets/cave_metatiles.bin','wb').write(meta)
open(f'{CR}/data/tilesets/cave_collision.asm','w').write('\n'.join(collines)+'\n')
print('cave metatiles now',len(meta)//16)
for n,b in blkdata.items(): open(f'{CR}/maps/{n}.blk','wb').write(b)
# ---- map scripts
for n in G1MAPS:
  C=G1MAPS[n]; it=ITEMS.get(n,[]); lg=LEGEND.get(n)
  L=[]
  L.append('\tobject_const_def')
  for x,y,item in it: L.append(f'\tconst {n.upper()}_{item}')
  if lg: L.append(f'\tconst {n.upper()}_{lg[2]}')
  L+=['',f'{n}_MapScripts:','\tdef_scene_scripts','','\tdef_callbacks']
  L+=['']
  if lg:
    x,y,mon,lvl,spr,pal,cry=lg
    L+=[f'{n}{mon.title()}:','\tfaceplayer','\topentext',f'\twritetext {n}{mon.title()}Text',f'\tcry {mon}','\tpause 15','\tclosetext',
        f'\tloadwildmon {mon}, {lvl}','\tstartbattle','\treloadmapafterbattle','\tspecial CheckCaughtCelebi','\tiffalse .NotCaught',
        f'\tsetevent EVENT_FOUGHT_{mon}',f'\tdisappear {n.upper()}_{mon}','.NotCaught:','\tend','',
        f'{n}{mon.title()}Text:',f'\ttext "{cry}"','\tdone','']
  if n=='SeafoamIslandsB3F': L+=['SeafoamIslandsB3FCurrentScript:','\t; the strong current drags you down to B4F, as in Red','\twarp SEAFOAM_ISLANDS_B4F, 20, 17','\tend','']
  for x,y,item in it: L+=[f'{n}{item.title().replace("_","")}:',f'\titemball {item}','']
  L+=[f'{n}_MapEvents:','\tdb 0, 0 ; filler','','\tdef_warp_events']
  for x,y,dst,idx in warps(n):
    if (n,(x,y)) in WATER_WARPS: continue
    if dst=='LAST_MAP': dst,idx=OUTMAP[n]
    if dst=='SEAFOAM_ISLANDS_B4F': idx-=2
    L.append(f'\twarp_event {x:2}, {y:2}, {dst}, {idx}')
  L+=['','\tdef_coord_events']
  if n=='SeafoamIslandsB3F': L+=['\tcoord_event 20, 17, SCENE_ALWAYS, SeafoamIslandsB3FCurrentScript','\tcoord_event 21, 17, SCENE_ALWAYS, SeafoamIslandsB3FCurrentScript']
  L+=['','\tdef_bg_events','','\tdef_object_events']
  for x,y,item in it:
    L.append(f'\tobject_event {x:2}, {y:2}, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, {n}{item.title().replace("_","")}, EVENT_{C}_{item}')
  if lg:
    x,y,mon,lvl,spr,pal,cry=lg
    L.append(f'\tobject_event {x:2}, {y:2}, {spr}, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, {pal}, OBJECTTYPE_SCRIPT, 0, {n}{mon.title()}, EVENT_FOUGHT_{mon}')
  open(f'{CR}/maps/{n}.asm','w').write('\n'.join(L)+'\n')
print('events needed:')
for n,it in ITEMS.items():
  for x,y,item in it: print(f'EVENT_{G1MAPS[n]}_{item}')
