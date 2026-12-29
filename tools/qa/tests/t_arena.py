# Phase 2.11: the arena of New Island, Armored Mewtwo and the copies. Argument:
# FORM     Armored Mewtwo in a real battle: base stats, type, moves, picture, no ball, no running
# NORMAL   the normal Mewtwo is as always: in Cerulean Cave, after the armor, caught, and in the player's party
# PICS     the copies: own pictures, same tilemap and colors as the species, and only in that battle
# STORY    from the open door to the end
# LOSE     lost to the copies and to the armor, and tried again; refused; let go
# GATES    when each person is there, the maps, the save
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
from capture_lib import throw
from bag import *
NI,H1,G2,AR='NEW_ISLAND','NEW_ISLAND_1F','NEW_ISLAND_2F','NEW_ISLAND_ARENA'
FUJI,COPIES,ARMOR,CAUGHT='EVENT_REMEMBERED_FUJI_ISLAND','EVENT_BEAT_THE_COPIES','EVENT_BROKE_THE_ARMOR','EVENT_CAUGHT_THE_SECOND_MEWTWO'; FREED='EVENT_FREED_THE_COPIES'
OPEN=('EVENT_BEAT_GIOVANNI','EVENT_BEAT_DR_MERCER','EVENT_OPENED_NEW_ISLAND_LOCK','EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND',FUJI)
AM,MT,RIVAL,GREEN=SPRITE['ARMORED_MEWTWO'],SPRITE['MEWTWO'],SPRITE['RIVAL'],SPRITE['GREEN']
SILVER=[0x92,0x88,0x8b,0x95,0x84,0x91,0x50]
ARMORED=(106,75,150,99,100,150); NORMAL=(106,110,90,130,154,90)   # hp atk def spd sat sdf
Grid.name=staticmethod(lambda m,old=Grid.name:{NI:'NewIsland',H1:'NewIsland1F',G2:'NewIsland2F',AR:'NewIslandArena'}.get(m) or old(m))
def begin(*ev):
  p=start(255,OPEN+ev)
  for i,c in enumerate(SILVER): p.memory[SYM['wRivalName']+i]=c
  return p
word=lambda p,s,i=0: rd(p,s,2*i)<<8|rd(p,s,2*i+1)
def calc(base,dv,L):
  a,b=dv; at,de,sp,sc=a>>4,a&15,b>>4,b&15; hp=(at&1)<<3|(de&1)<<2|(sp&1)<<1|sc&1
  f=lambda x,d:(x+d)*2*L//100
  return [f(base[0],hp)+L+10]+[f(x,d)+5 for x,d in zip(base[1:],(at,de,sp,sc,sc))]
def enemy_now(p):
  dv=(rd(p,'wEnemyMonDVs'),rd(p,'wEnemyMonDVs',1)); L=rd(p,'wEnemyMonLevel')
  return dv,L,[word(p,'wEnemyMonMaxHP')]+[word(p,'wEnemyStats',i) for i in range(5)],[word(p,'wEnemyMonAttack',i) for i in range(5)]
def to_menu(p,n=900):
  for _ in range(n):
    if 'FIGHT' in screen_text(p) and 'RUN' in screen_text(p): p.tick(60); return True
    press(p,'b',wait=10)
  return False
def armor(p):   # into the battle against the armor
  warp(p,AR,8,8); press(p,'up'); press(p,'a',wait=4)
  for _ in range(400):
    t=screen_text(p)
    if rd(p,'wBattleMode'): break
    p.button('a' if 'YES' in t else 'b',3); p.tick(8)
  assert to_menu(p)
def copies(p):   # the battle against the six, then no
  t='';team_=None
  for _ in range(5000):
    s=screen_text(p)
    if 'FIGHT' in s and 'RUN' in s:
      if not team_: team_=[(MON.get(rd(p,'wOTPartySpecies',k)),rd(p,'wOTPartyMon1',48*k+31)) for k in range(rd(p,'wOTPartyCount'))]
      p.memory[1,SYM['wBattleMonPP']]=30; hp=SYM['wBattleMonHP']; p.memory[hp]=3; p.memory[hp+1]=132; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
    else: p.button('b',3); p.tick(8)
    if flag(p,COPIES): break
  return read(p),[team_]
pic=lambda p:p.screen.image.convert('RGB').crop((96,0,152,56)).tobytes()
if PART=='FORM':
  p=begin(COPIES); team(p,True); seen0=[rd(p,'wPokedexSeen',i) for i in range(32)]; armor(p); dv,L,st,now=enemy_now(p)
  check('the armored form: the battle type and the species',rd(p,'wBattleType')==13 and MON[rd(p,'wEnemyMonSpecies')]=='MEWTWO' and L==100,(rd(p,'wBattleType'),L))
  check('its stats come from 106/75/150/99/100/150',st==calc(ARMORED,dv,L) and now==st[1:],(dv,st,calc(ARMORED,dv,L)))
  check('and not from those of the normal form',st[1:]!=calc(NORMAL,dv,L)[1:] and st[0]==calc(NORMAL,dv,L)[0])
  check('the base stats kept for the battle, too',[rd(p,'wEnemyMonBaseStats',i) for i in range(5)]==list(ARMORED[:5]),[rd(p,'wEnemyMonBaseStats',i) for i in range(5)])
  check('pure Psychic',rd(p,'wEnemyMonType1')==rd(p,'wEnemyMonType2')==24,(rd(p,'wEnemyMonType1'),rd(p,'wEnemyMonType2')))
  import world as W2
  mv={i+1:m for i,m in enumerate(re.findall(r'^\s*move (\w+),',open(f'{ROOT}/data/moves/moves.asm').read(),re.M))}
  names=[l.split()[1] for l in open(f'{ROOT}/constants/move_constants.asm') if re.match(r'\s*const [A-Z]',l)]; check('its moves',[names[rd(p,'wEnemyMonMoves',i)] for i in range(4)]==['PSYCHIC_M','THUNDERBOLT','ICE_BEAM','RECOVER'],[names[rd(p,'wEnemyMonMoves',i)] for i in range(4)])
  own=pic(p); shot(p,'armored')
  # the damage: the same hit against the two forms
  press(p,'down',wait=6); press(p,'right',wait=10); press(p,'a',wait=30); t=''
  for _ in range(20): t+=screen_text(p); press(p,'b',wait=10)
  check('nobody can run from it',rd(p,'wBattleMode')==1 and "run" in t.lower(),t[:200]); to_menu(p)
  set_items(p,[]); n=SYM['wNumBalls']; p.memory[n]=1; p.memory[n+1]=ITEM['MASTER_BALL']; p.memory[n+2]=2; p.memory[n+3]=0xff
  press(p,'up',wait=4); press(p,'left',wait=4); press(p,'down',wait=10); press(p,'a',wait=90); t=''
  for _ in range(5):
    if 'MASTER' in screen_text(p): break
    press(p,'right',wait=40)
  press(p,'a',wait=40); press(p,'a',wait=20)
  for _ in range(60):
    t+=' '+' '.join(screen_text(p).split()); press(p,'b',wait=12)
    if 'FIGHT' in screen_text(p): break
  check('a ball bounces off, even a Master Ball','off the armor' in t and rd(p,'wBattleMode')==1 and p.memory[n+2]==1 and r(p,'wPartyCount')==1,(t[-160:],p.memory[n+2]))
  to_menu(p); check('and its picture is still there',pic(p)==own); m=p.memory; m[SYM['wEnemyMonHP']]=0; m[SYM['wEnemyMonHP']+1]=1
  t,f,l=play(p); check('beaten: the armor breaks',flag(p,ARMOR) and 'cracked' in t and 'who stays' in t and MT in sprites(p) and AM not in sprites(p) and rd(p,'wBattleType')==0 and rd(p,'wMonFormPic')==0 and free(p),(t[-200:],sprites(p))); p.stop(save=False)
elif PART=='NORMAL':
  # in the player's party, in the armored battle: picture, stats, and a level gained there
  p=begin(COPIES); team(p,True); own_mon(p,1,'MEWTWO',80); w(p,'wPartyCount',2); p.memory[SYM['wPartySpecies']+2]=0xff
  def stats_pic(p):
    press(p,'up',wait=4); press(p,'left',wait=4); press(p,'right',wait=10); press(p,'a',wait=80); press(p,'down',wait=20); press(p,'a',wait=40); press(p,'down',wait=20); press(p,'a',wait=200); im=p.screen.image.convert('RGB'); ok='MEWTWO' in screen_text(p); q=im.crop((0,0,56,56)).tobytes(); 
    for _ in range(4): press(p,'b',wait=60)
    to_menu(p); return ok,q
  armor(p); a=pic(p); ok1,q1=stats_pic(p); check('and the armor is still drawn after that screen',pic(p)==a)
  p.stop(save=False); p=begin(COPIES,ARMOR); team(p,True); own_mon(p,1,'MEWTWO',80); w(p,'wPartyCount',2); p.memory[SYM['wPartySpecies']+2]=0xff; armor(p); b=pic(p); dv,L,st,now=enemy_now(p); ok2,q2=stats_pic(p)
  check("the player's own Mewtwo looks normal in the armored battle",ok1 and ok2 and q1==q2,(ok1,ok2)); check('without the armor: level 85, the normal picture and the normal stats',b!=a and L==85 and st==calc(NORMAL,dv,L) and rd(p,'wBattleType')==0,(L,st,calc(NORMAL,dv,L)))
  p.stop(save=False)
  p=start(255); team(p,True); warp(p,'CERULEAN_CAVE_B1F',27,14); press(p,'up'); press(p,'a',wait=4); assert to_menu(p); dv,L,st,now=enemy_now(p); check('Cerulean Cave: level 70, the normal stats and picture',L==70 and st==calc(NORMAL,dv,L) and pic(p)==b,(L,st,calc(NORMAL,dv,L))); p.stop(save=False)
  p=begin(COPIES); team(p,True); own_mon(p,0,'MEWTWO',80); m=p.memory; q=SYM['wPartyMon1']; m[q+2]=0x3a; m[q+23]=30
  for i in (8,9,10): m[q+i]=0
  ex=5*81**3//4-1; m[q+8],m[q+9],m[q+10]=ex>>16,ex>>8&255,ex&255; se=[0]*10
  armor(p); m[SYM['wEnemyMonHP']]=0; m[SYM['wEnemyMonHP']+1]=1; m[SYM['wBattleMonHP']]=1; t,f,l=play(p); L=m[q+31]; dv=(m[q+21],m[q+22]); hp=m[q+36]<<8|m[q+37]; got=[m[q+38+2*i]<<8|m[q+39+2*i] for i in range(5)]
  ref=calc(NORMAL,dv,L); check('a Mewtwo that grows in that battle keeps the normal stats',L>80 and hp-ref[0] in range(0,12) and all(0<=x-y<=12 for x,y in zip(got,ref[1:])),(L,hp,got,ref)); p.stop(save=False)
  p=begin(COPIES,ARMOR); team(p,True); armor(p); dv,L,st,_=enemy_now(p); throw(p,'MASTER_BALL')
  t,f,l=play(p); q=SYM['wPartyMon1']+48; m=p.memory; got=[m[q+36+2*i]<<8|m[q+37+2*i] for i in range(6)]; check('caught: a normal Mewtwo, with its own DVs and stats',party(p)==['LUGIA','MEWTWO'] and (m[q+21],m[q+22])==dv and got==st==calc(NORMAL,dv,L),(party(p),got,st)); check('and the end of the island',flag(p,CAUGHT) and flag(p,FREED) and 'nodding' in t and 'run over me' in t and 'just a room' in t and not sprites(p) and free(p),t[-200:])
  for x,y,d in ((8,6,'down'),(7,7,'right'),(9,7,'left')):
    p2=begin(COPIES,ARMOR); team(p2,True); warp(p2,AR,x,y); press(p2,d); press(p2,'a',wait=4)
    for _ in range(400):
      if rd(p2,'wBattleMode'): break
      p2.button('a' if 'YES' in screen_text(p2) else 'b',3); p2.tick(8)
    to_menu(p2); throw(p2,'MASTER_BALL'); t2=play(p2)[0]; check(f'the end, talked to from {x},{y}',flag(p2,CAUGHT) and 'run over me' in t2 and 'just a room' in t2 and free(p2),t2[-120:]); p2.stop(save=False)
  check("Mew's quest and the Mewtwo of the cave do not notice",not flag(p,'EVENT_FOUGHT_MEWTWO')); p.stop(save=False)
elif PART=='PICS':
  names=['charizard','blastoise','venusaur','pikachu','wigglytuff','ninetales']; import subprocess,shutil
  for n in names:
    a=open(f'{ROOT}/gfx/clones/{n}.animated.2bpp','rb').read() if os.path.exists(f'{ROOT}/gfx/clones/{n}.animated.2bpp') else b''; b=open(f'{ROOT}/gfx/pokemon/{n}/front.animated.2bpp','rb').read()
    out=f'{OUT}/{n}.tilemap'; subprocess.run([f'{ROOT}/tools/pokemon_animation_graphics','-t',out,f'{ROOT}/gfx/clones/{n}.2bpp',f'{ROOT}/gfx/pokemon/{n}/front.dimensions']); same=open(out,'rb').read()==open(f'{ROOT}/gfx/pokemon/{n}/front.animated.tilemap','rb').read()
    check(f'{n}: other tiles, the same tilemap',len(a)==len(b) and a!=b and same,(len(a),len(b),same))
  import json
  p=begin(); team(p,True); warp(p,AR,8,8); press(p,'up'); press(p,'a',wait=4); seen={}
  for _ in range(5000):
    t=screen_text(p); sp=MON.get(rd(p,'wEnemyMonSpecies'))
    if 'FIGHT' in t and 'RUN' in t:
      if sp not in seen: p.tick(60); dv,L,st,_n=enemy_now(p); seen[sp]=(pic(p),{c for _,c in p.screen.image.convert('RGB').crop((96,0,152,56)).getcolors()}); shot(p,'copy_'+sp)
      p.memory[1,SYM['wBattleMonPP']]=30; hp=SYM['wBattleMonHP']; p.memory[hp]=3; p.memory[hp+1]=132; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
    else: p.button('b',3); p.tick(8)
    if flag(p,COPIES): break
  check('the six of them, once each',sorted(seen)==sorted(x.upper() for x in names),sorted(seen)); p.stop(save=False)
  # the same species as a wild enemy
  from jlib import base
  p=start(255); team(p,True); same=[]; col=[]
  todo=list(seen)
  while todo:   # again if it is a shiny one (10% of the wild Pokemon)
    sp=todo[0]
    warp(p,'ROUTE_32',18,16); w(p,'wRepelEffect',0)
    from callharness import BANKSYM
    done=[]; p.hook_register(*BANKSYM['LoadEnemyMon'],lambda c:w(p,'wTempEnemyMonSpecies',MONID[c]),sp); d=['up','down']; k=0
    while not rd(p,'wBattleMode') and k<900: press(p,d[k%2],hold=16,wait=4); k+=1
    assert to_menu(p) and MON.get(rd(p,'wEnemyMonSpecies'))==sp; p.hook_deregister(*BANKSYM['LoadEnemyMon']); q=pic(p); dv=rd(p,'wEnemyMonDVs'),rd(p,'wEnemyMonDVs',1); now={c for _,c in p.screen.image.convert('RGB').crop((96,0,152,56)).getcolors()}
    if not (dv[1]==0xaa and dv[0]&0x2f==0x2a): todo.pop(0); same.append(q==seen[sp][0]); shot(p,'wild_'+sp); col.append(now==seen[sp][1])
    press(p,'down',wait=6); press(p,'right',wait=10); press(p,'a',wait=30)
    for _ in range(80):
      if not rd(p,'wBattleMode'): break
      press(p,'b',wait=12)
    p.tick(120)
  check('in any other battle they have the normal pictures, with the same colors',not any(same) and all(col) and len(same)==6,(same,col)); p.stop(save=False)
elif PART=='STORY':
  p=start(255,OPEN[:-1]); team(p,True)
  for i,c in enumerate(SILVER): p.memory[SYM['wRivalName']+i]=c
  setevent(p,'EVENT_MET_MR_FUJI'); setevent(p,'EVENT_REMEMBERED_FUJI'); a=go(p,'VERMILION_PORT',14,10,'right')[0]; check('the ferryman remembers an old man from Lavender','LAVENDER' in a,a[-120:]); a=say(p,'SOUL_HOUSE','MrFuji'); check('Mr. Fuji tells his part',flag(p,FUJI),a[:80])
  a=go(p,'VERMILION_PORT',14,10,'right')[0]; check('and a second letter came','COME' in a and 'Another letter' in a,a[-120:])
  a=go(p,H1,10,4,'right')[0]; check('the rival at the door, who heals the team','made by him' in a and 'Hold still' in a and free(p),a[-120:]); a=go(p,G2,9,5,'right')[0]; check('Green in the gallery','remember how' in a,a[-100:])
  warp(p,H1,8,5); walk(p,H1,(8,2),{(8,2):0x31} and {}) if 0 else None; press(p,'up',hold=20,wait=20); press(p,'up',hold=20,wait=20); press(p,'up',hold=20,wait=200); check('through the great door',here(p)==MAPS[AR],here(p)); shot(p,'arena')
  walk(p,AR,(8,8)); press(p,'up'); press(p,'a',wait=4); t,f=copies(p); check('the copies: six, then the question, and no is an answer',len(f)==1 and len(f[0])==6 and max(v for _,v in f[0])==93 and 'standing in front' in t and 'waited longer' in t and flag(p,COPIES) and not flag(p,ARMOR) and free(p),(f,t[-200:]))
  a=go(p,H1,10,4,'right')[0]; check('the rival heard them','All six' in a,a[:120]); p.stop(save=False)
  p=begin(COPIES,ARMOR,CAUGHT,FREED); setevent(p,'EVENT_MET_MR_FUJI'); setevent(p,'EVENT_REMEMBERED_FUJI'); a=say(p,'SOUL_HOUSE','MrFuji'); b=say(p,'SOUL_HOUSE','MrFuji'); check('after the end, Mr. Fuji thanks the player, once','for staying' in a and 'for staying' not in b and b,(a[-80:],b[-60:])); setevent(p,'EVENT_RESCUED_DR_HALE'); a=say(p,'LAVENDER_SPEECH_HOUSE','LavenderSpeechHouseDrHaleScript'); check('Dr. Hale knows where they are','new here' in a and any(x in a for x in ('ROUTE','ILEX','PARK')),a[-100:]); a=go(p,'VERMILION_PORT',14,10,'right')[0]; check('and the ferryman took a man in a dark suit','without his change' in a,a[-120:]); p.stop(save=False)
elif PART=='LOSE':
  p=begin(); team(p,False); t,f,l=go(p,AR,8,8,'up'); check('lost to the copies: words, and it can be tried again',l and 'The door is open' in t and not flag(p,COPIES),t[-160:]); warp(p,AR,8,9); check('everybody is still there',AM in sprites(p) and len(sprites(p))>=6,sprites(p))
  setevent(p,COPIES); team(p,False); armor(p); t,f,l=play(p); check('lost to the armor: only that battle again',l and flag(p,COPIES) and not flag(p,ARMOR) and rd(p,'wBattleType')==0,t[-120:]); a=go(p,AR,8,8,'up')[0]; check('and it says so','You came back' in a and 'waited longer' in a and free(p),a)
  p.stop(save=False); p=begin(COPIES,ARMOR); team(p,True); armor(p); m=p.memory; m[SYM['wEnemyMonHP']]=0; m[SYM['wEnemyMonHP']+1]=1; t,f,l=play(p); check('knocked out without the armor: it frees the six, and waits','one day tell me' in t and 'run over me' in t and 'Again when' in t and flag(p,FREED) and sprites(p)==[MT] and not flag(p,CAUGHT) and free(p),(t[-160:],sprites(p))); armor(p); m[SYM['wEnemyMonHP']]=0; m[SYM['wEnemyMonHP']+1]=1; t,f,l=play(p); check('again: only the battle','Again when' in t and 'run over me' not in t and free(p),t[-120:])
  armor(p); press(p,'down',wait=6); press(p,'right',wait=10); press(p,'a',wait=30); [press(p,'b',wait=10) for _ in range(60) if rd(p,'wBattleMode')]; t=read(p); check('or the player ran: it waits, too',MT in sprites(p) and not flag(p,CAUGHT) and free(p),t[-120:]); p.stop(save=False)
else:
  from saves import emu,open_rom,do_save,boot_continue
  p=start(255,OPEN[:-1]); check('before Mr. Fuji: the door is shut, and neither the rival nor Green',(warp(p,H1,8,5),RIVAL not in sprites(p))[1] and (warp(p,G2,9,6),GREEN not in sprites(p))[1]); warp(p,H1,8,3); press(p,'up',hold=20,wait=60); check('nobody walks through it',here(p)==MAPS[H1] and rd(p,'wYCoord')==3); setevent(p,FUJI)
  check('after him: both',(warp(p,H1,8,5),RIVAL in sprites(p))[1] and (warp(p,G2,9,6),GREEN in sprites(p))[1]); setevent(p,COPIES); setevent(p,ARMOR); warp(p,AR,8,9); s=sprites(p); check('without the armor: it, and the six',MT in s and AM not in s and len(s)==7,s)
  setevent(p,FREED); warp(p,AR,8,9); check('the six gone, it still waits',sprites(p)==[MT],sprites(p)); setevent(p,CAUGHT); warp(p,AR,8,9); check('after the end: an empty room',not sprites(p),sprites(p)); check('and nobody waits',(warp(p,H1,8,5),RIVAL not in sprites(p))[1] and (warp(p,G2,9,6),GREEN not in sprites(p))[1]); p.stop(save=False)
  g=Grid(AR); busy={(x,y) for x,y,_,_ in g.objects}; r_=set(g.flood((8,17),busy)); near=lambda x,y:any((x+a,y+b) in r_ for a,b in ((0,1),(0,-1),(1,0),(-1,0))); check('everybody in the arena can be reached',all(near(x,y) for x,y in busy) and all(w_ in r_ for w_ in g.warps)); a=re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+), (\d+)',g.m.src); b=re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+), (\d+)',Grid(H1).m.src); check('the door leads back',[x[2:] for x in a]==[(H1,'5'),(H1,'6')] and [x[2:] for x in b[4:]]==[(AR,'1'),(AR,'2')] and [x[:2] for x in b[4:]]==[('8','2'),('9','2')],(a,b))
  rom=emu(ROMPATH,'arena'); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); w(p,'wRepelEffect',250)
  for e in OPEN+(COPIES,): setevent(p,e)
  warp(p,NI,7,10); press(p,'up',hold=20,wait=200); warp(p,AR,8,10); do_save(p); p.stop(save=True); p=open_rom(rom); boot_continue(p); ok=here(p)==MAPS[AR] and free(p) and AM in sprites(p); set_items(p,[('ESCAPE_ROPE',2)]); open_pack(p); press(p,'a',wait=30); press(p,'a',wait=60)
  for _ in range(60):
    press(p,'a',wait=20)
    if here(p)==MAPS[NI]: break
  p.tick(300); check('saved and loaded in the arena, and an Escape Rope leads out',ok and here(p)==MAPS[NI] and free(p),(ok,here(p))); p.stop(save=False)
