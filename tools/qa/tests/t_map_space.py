# Phase 2.1: the attributes of the maps are in a bank of their own. Every map
# header of the ROM must still lead to its attributes, blocks, scripts and events,
# and the bank of the headers must have room for the maps of ROM 2.0.
import sys;sys.path.insert(0,sys.argv[1])
from lib import *
FULL={}
for l in open(SYMPATH):
  q=l.split()
  if len(q)==2 and ':' in q[0]: b,a=q[0].split(':'); FULL[q[1]]=(int(b,16),int(a,16))
rom=open(ROMPATH,'rb').read()
at=lambda bank,a: a if a<0x4000 else bank*0x4000+a-0x4000
word=lambda o: rom[o]|rom[o+1]<<8
NEEDED=22   # the most new maps in the budget of docs/NARRATIVE_AUDIT.md
src=re.sub(r';.*','',open(f'{ROOT}/data/maps/maps.asm').read())
groups=re.findall(r'^\tdw (MapGroup_\w+)',src,re.M); size={}
consts=re.sub(r';.*','',open(f'{ROOT}/constants/map_constants.asm').read()); SIZE=[]; 
for g in re.split(r'^\s*newgroup \w+',consts,flags=re.M)[1:]: SIZE.append([(m[0],int(m[1]),int(m[2])) for m in re.findall(r'^\s*map_const (\w+),\s*(\d+),\s*(\d+)',g,re.M)])
bad=[]; n=0; hb=FULL['MapGroupPointers'][0]
for gi,g in enumerate(groups):
  body=re.search(rf'^{g}:\n(.*?)(?=^MapGroup_|\Z)',src,re.M|re.S).group(1); names=re.findall(r'^\tmap (\w+),',body,re.M)
  if word(at(*FULL['MapGroupPointers'])+2*gi)!=FULL[g][1] or len(names)!=len(SIZE[gi]): bad.append(g)
  for k,name in enumerate(names):
    n+=1; h=at(*FULL[g])+9*k; ab,aa=rom[h],word(h+3); o=at(ab,aa); const,wd,ht=SIZE[gi][k]
    ok=(ab,aa)==FULL[name+'_MapAttributes'] and (rom[o+2],rom[o+1])==(wd,ht) and (rom[o+3],word(o+4))==FULL[name+'_Blocks']
    ok=ok and (rom[o+6],word(o+7))==FULL[name+'_MapScripts'] and (rom[o+6],word(o+9))==FULL[name+'_MapEvents']
    if not ok: bad.append(name)
check('every map header leads to its own attributes, blocks, scripts and events',n>380 and not bad,f'{n} maps; wrong: {bad[:5]}')
t=open(f'{ROOT}/pokecrystal.map').read(); m=re.search(rf'^ROMX bank #{hb}:\n.*?TOTAL EMPTY: \$(\w+)',t,re.S|re.M); free=int(m.group(1),16)
check('there is room for the headers of the planned maps',free>=9*NEEDED,f'{free} bytes, {free//9} maps')
