# Phase 2.11: the freed copies of New Island in the wild. Argument:
# WILD     only after they are free, only in their places, on the right ground, at their levels, about 8% (t_shiny counts the shiny ones)
# CATCH1, 2  each one caught: the mark, its pictures in battle, in the stats screen and from behind; a normal one is normal
# BOX      caught with a full party: the PC, then taken out; released from battle to battle nothing stays
# SAVE     saved and loaded; the Poké Seer; an older save has none
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
from callharness import visit,BANKSYM
from capture_lib import throw
FREED='EVENT_FREED_THE_COPIES'; COPY=0x7d; BT=14
SIX=['CHARIZARD','BLASTOISE','VENUSAUR','PIKACHU','WIGGLYTUFF','NINETALES']
HAB=[(m,g,s,int(l)) for m,g,s,l in re.findall(r'^\tcopy_habitat (\w+),\s+(\w+),\s+(\w+),\s+(\d+)',open(f'{ROOT}/engine/pokemon/forms.asm').read(),re.M)]
shiny=lambda a,b:b==0xaa and a&0x2f==0x2a
Q=SYM['wPartyMon1']
def pal(p,box): return {c for _,c in p.screen.image.convert('RGB').crop(box).getcolors(9999)}
crop=lambda p,box:p.screen.image.convert('RGB').crop(box).tobytes()
FRONT=(96,0,152,56); BACK=(8,48,72,96)
def menu(p):
  for _ in range(600):
    if 'FIGHT' in screen_text(p) and 'RUN' in screen_text(p): p.tick(60); return
    press(p,'b',wait=10)
  raise AssertionError(screen_text(p))
def meet(p,species,level=60,copy=True):
  """A wild battle on Route 32 against this species, a copy or not."""
  def load(_):
    w(p,'wTempEnemyMonSpecies',MONID[species]); w(p,'wCurPartyLevel',level); w(p,'wBattleType',BT if copy else 0)
  for _ in range(5):
    warp(p,'ROUTE_32',18,16); p.hook_register(*BANKSYM['LoadEnemyMon'],load,None); w(p,'wRepelEffect',0); d=['up','down']; k=0
    while not rd(p,'wBattleMode') and k<900: press(p,d[k%2],hold=16,wait=4); k+=1
    menu(p); p.hook_deregister(*BANKSYM['LoadEnemyMon']); w(p,'wRepelEffect',250)
    if MON[rd(p,'wEnemyMonSpecies')]==species: return
    run(p)   # a battle that had begun before the hook
  raise AssertionError(species)
def dvs(p,a,b): w(p,'wEnemyMonDVs',a); p.memory[SYM['wEnemyMonDVs']+1]=b
def leave(p):
  for _ in range(400):
    if not rd(p,'wBattleMode') and not rd(p,'wScriptMode'): break
    press(p,'b',wait=10)
  p.tick(120)
def catch(p): throw(p,'MASTER_BALL'); leave(p)
def run(p): press(p,'down',wait=6); press(p,'right',wait=10); press(p,'a',wait=30); leave(p)
def place(p,s): return p.memory[Q+48*s+30]&0x7f
def stats(p,s):
  """The picture of party Pokemon s in the stats screen."""
  from stats_screen import open_stats
  w(p,'wPartyMenuCursor',s+1)
  press(p,'start',wait=40)
  for _ in range(8):
    t=screen_text(p).split('\n'); y=next(i for i,l in enumerate(t) if 'POK' in l and 'MON' in l); x=t[y].index('POK')
    if p.memory[SYM['wTilemap']+y*20+x-1]==0xed: break
    press(p,'down',wait=10)
  press(p,'a',wait=60); press(p,'a',wait=40)
  for _ in range(6):   # below the field moves, such as Venusaur's Sweet Scent
    l=screen_text(p).split('\n'); y=next(i for i,v in enumerate(l) if 'STATS' in v)
    if p.memory[SYM['wTilemap']+y*20+l[y].index('STATS')-1]==0xed: break
    press(p,'down',wait=10)
  press(p,'a',wait=200); im=p.screen.image.convert('RGB').crop((0,0,56,56)); ok=screen_text(p); 
  for _ in range(4): press(p,'b',wait=50)
  return im
if PART=='WILD':
  def sample(p,m,water,n):
    warp(p,m,*next((x,y) for y in range(W.Map(m).h) for x in range(W.Map(m).w) if W.PERM[W.Map(m).c[y][x]]==('WATER' if water else 'LAND')))
    out=[]
    for _ in range(n):
      w(p,'wBattleType',0); w(p,'wPlayerTileCollision',0x29 if water else 0x18); visit(p,'ChooseWildEncounter'); out.append((rd(p,'wBattleType'),MON.get(rd(p,'wTempWildMonSpecies')),rd(p,'wCurPartyLevel')))
    w(p,'wBattleType',0); return out
  p=start(255); a=sample(p,'ROUTE_45',False,150); check('before they are free: none',all(b!=BT for b,_,_ in a) and len({s for _,s,_ in a})>1,{x for x in a if x[0]}); setevent(p,FREED)
  check('twelve places, two for each',sorted({s for _,_,s,_ in HAB})==sorted(SIX) and all(sum(h[2]==s for h in HAB)==2 for s in SIX),HAB)
  tot=n=0
  for m,g,s,l in HAB:
    a=sample(p,m,g=='WATER_TILE',150); c=[x for x in a if x[0]==BT]; tot+=len(c); n+=len(a); check(f'{m}: {s.title()} and the usual ones',c and all(x[1]==s and l<=x[2]<=l+3 for x in c) and len(c)<40 and any(x[1]!=s for x in a if x[0]==0),(len(c),c[:3]))
  check('about 8% of the encounters',.05<tot/n<.11,(tot,n))
  a=sample(p,'ROUTE_20',False,60)+sample(p,'ROUTE_29',False,60)+sample(p,'LAKE_OF_RAGE',False,60); check('not on the wrong ground, nor anywhere else',all(b!=BT for b,_,_ in a),[x for x in a if x[0]])
  p.stop(save=False)
elif PART in ('CATCH1','CATCH2'):
  for sp in SIX[:3] if PART=='CATCH1' else SIX[3:]:
    p=start(255); team(p,True); meet(p,sp,copy=False); dvs(p,0x9a,0x9a); nf=crop(p,FRONT); catch(p); check(f'{sp}: a normal one has no mark',party(p)[1]==sp and place(p,1)!=COPY and rd(p,'wBattleType')==0,place(p,1)); ns=stats(p,1)
    meet(p,sp); cf=crop(p,FRONT); shot(p,'wild_'+sp); dvs(p,0x9a,0x9a); catch(p); check('a copy: another picture, and caught with the mark',cf!=nf and party(p)[2]==sp and place(p,2)==COPY,place(p,2)); cs=stats(p,2); shot_=cs.save(f'{OUT}/stats_{sp}.png')
    check('in the stats screen: the marks, in the same colors',cs.tobytes()!=ns.tobytes() and {c for _,c in cs.getcolors()}=={c for _,c in ns.getcolors()},({c for _,c in cs.getcolors()},{c for _,c in ns.getcolors()}))
    meet(p,sp); dvs(p,0x2a,0xaa); catch(p); ss=stats(p,3); ss.save(f'{OUT}/shiny_{sp}.png'); check('a shiny one: the same marks, other colors',shiny(p.memory[Q+48*3+21],p.memory[Q+48*3+22]) and place(p,3)==COPY and {c for _,c in ss.getcolors()}!={c for _,c in cs.getcolors()},(p.memory[Q+48*3+21],p.memory[Q+48*3+22]))
    # from behind: each of the two leads a battle
    def lead(s):
      m=p.memory
      for a,b,l in ((Q,Q+48*s,48),(SYM['wPartyMonNicknames'],SYM['wPartyMonNicknames']+11*s,11)):
        for i in range(l): m[a+i],m[b+i]=m[b+i],m[a+i]
      x=SYM['wPartySpecies']; m[x],m[x+s]=m[x+s],m[x]
    backs=[]
    for s in (1,2): lead(s); meet(p,'PIDGEY',5,False); backs.append((crop(p,BACK),pal(p,BACK),crop(p,FRONT))); shot(p,f'back{s}_{sp}'); run(p); lead(s)
    check('seen from behind, only the copy has the marks',backs[0][0]!=backs[1][0] and backs[0][1]==backs[1][1],[b[1] for b in backs]); p.stop(save=False)
elif PART=='BOX':
  p=start(255); team(p,True)
  for i in range(1,6): own_mon(p,i,'PIDGEY',20)
  w(p,'wPartyCount',6); p.memory[SYM['wPartySpecies']+6]=0xff; meet(p,'NINETALES'); dvs(p,0x2a,0xaa); catch(p)
  bank=next(int(l.split(':')[0],16) for l in open(SYMPATH) if l.split()[-1]=='sBoxMon1'); box=lambda o,k=0:p.memory[bank,SYM['sBoxMon1']+32*k+o]
  check('with a full party it goes to the box, marked and shiny',MON.get(box(0))=='NINETALES' and box(30)&0x7f==COPY and shiny(box(21),box(22)),(MON.get(box(0)),box(30)))
  meet(p,'NINETALES',copy=False); dvs(p,0x2a,0xaa); catch(p); check('the next one, a normal one, is not',box(30)&0x7f!=COPY and box(30,1)&0x7f==COPY)
  # the list of the PC draws the one under the cursor
  from bag import *
  pics=[]
  warp(p,'VIOLET_POKECENTER_1F',9,2); press(p,'up'); press(p,'a',wait=60)
  for _ in range(12):
    if 'BILL' in screen_text(p) or 'SOMEONE' in screen_text(p): break
    press(p,'a',wait=40)
  press(p,'a',wait=60)
  for _ in range(12):
    if 'WITHDRAW' in screen_text(p): break
    press(p,'a',wait=40)
  press(p,'a',wait=200)
  for k in range(2): pics.append(p.screen.image.convert('RGB').crop((8,32,64,88))); shot(p,f'pc{k}'); press(p,'down',wait=120)
  check('in the PC only the copy has the marks',pics[0].tobytes()!=pics[1].tobytes() and {c for _,c in pics[0].getcolors(999)}=={c for _,c in pics[1].getcolors(999)} and 'NINETALES' in screen_text(p),screen_text(p)); p.stop(save=False)
else:
  from saves import emu,open_rom,do_save,boot_continue
  rom=emu(ROMPATH,'copies'); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); setevent(p,FREED)
  meet(p,'CHARIZARD'); catch(p); meet(p,'PIKACHU'); a=crop(p,FRONT); catch(p); before=[bytes(p.memory[Q+48*k+i] for i in range(48)) for k in (1,2)]; warp(p,'VIOLET_CITY',20,20); do_save(p); p.stop(save=True)
  p=open_rom(rom); boot_continue(p); now=[bytes(p.memory[Q+48*k+i] for i in range(48)) for k in (1,2)]; check('saved and loaded: the same Pokemon, still copies',party(p)[1:]==['CHARIZARD','PIKACHU'] and [x[:32] for x in now]==[x[:32] for x in before] and place(p,1)==place(p,2)==COPY,(party(p),place(p,1))); check('and still free in the world',flag(p,FREED))
  st=stats(p,1); st.save(f'{OUT}/loaded.png')
  warp(p,'POKE_SEERS_HOUSE',2,4); press(p,'up'); press(p,'a',wait=20); t=''
  for _ in range(400):
    s=' '.join(screen_text(p).split()); t+=' '+s
    if 'CHARIZARD' in s and 'CANCEL' in s: press(p,'up',wait=8); [press(p,'up',wait=8) for _ in range(5)]; press(p,'down',wait=10); press(p,'a',wait=30)
    else: p.button('a' if 'YES' in s else 'b' if 'CHARIZARD' not in s else 'a',3); p.tick(8)
    if 'NEW ISLAND' in t: break
  check('the Poke Seer says where it comes from','NEW ISLAND' in t,t[-300:]); p.stop(save=False)
