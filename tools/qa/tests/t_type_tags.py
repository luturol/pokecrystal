# Phase 1.10.1: type tags in the battle HUD.
# Every frame of every battle below is checked in VRAM: a cell may have the
# attribute of a tag (VRAM bank 1) only while it holds a tag tile. Whenever the
# battle menu is up, both tags are compared pixel by pixel and color by color
# with the artwork in gfx/battle, for the types in wBattleMon and wEnemyMon.
# Argument: 1 = types, levels, status, attacks; 2 = menus, switching, capture;
# 3 = trainer battles, 4 = the TYPE TAGS option. Parts 1-3 use BOTH.
import sys,io,re;sys.path.insert(0,sys.argv[1])
PART=int(sys.argv[2])
from callharness import BANKSYM
from capture_lib import *
from PIL import Image
G=f'{ROOT}/gfx/battle/'
BIG=Image.open(G+'type_tags.png').convert('L'); SMALL=Image.open(G+'type_tags_small.png').convert('L')
COL=[tuple(int(x) for x in re.findall(r'\d+',l.split(';')[0])) for l in open(G+'type_tags.pal') if 'RGB' in l]
TYPE={};k=0
for l in open(f'{ROOT}/constants/type_constants.asm'):
  m=re.match(r'\s*const_next (\d+)',l)
  if m: k=int(m.group(1))
  m=re.match(r'\s*const (\w+)',l)
  if m: TYPE[m.group(1)]=k; k+=1
TNAME={v:n for n,v in TYPE.items()}
REAL=[t for t in TYPE if t not in ('BIRD','CURSE_TYPE')]
MOVE={};k=0
for l in open(f'{ROOT}/constants/move_constants.asm'):
  m=re.match(r'\s*const (\w+)',l)
  if m: MOVE[m.group(1)]=k; k+=1
  if 'NUM_ATTACKS' in l: break
SIDE={'enemy':(2,1,0x0d,0xc6,'wEnemyMonType1'),'player':(10,8,0x0e,0xca,'wBattleMonType1')}
WHITE=(31,31,31)

def expected(t1,t2):
  i=lambda t: t if t<10 else t-10
  g=[[WHITE]*32 for _ in range(8)]; w_=24 if t1==t2 else 32
  for y in range(7):
    for x in range(w_):
      if y in (0,6) and x in (0,w_-1): continue
      if t1==t2: ink=BIG.getpixel((x,8*i(t1)+y))<128; t=t1
      else: t=t1 if x<16 else t2; ink=SMALL.getpixel((x%16,8*i(t)+y))<128
      g[y][x]=(0,0,0) if ink else COL[i(t)]
  return g
def types(p,side):   # WRAM bank 1 by number: battle animations map another bank
  a=SYM[SIDE[side][4]]; return tuple((p.memory[1,a+i] if a>=0xd000 else p.memory[a+i]) for i in (0,1))
def tag_ok(p,side,t=None):
  x,y,_,_,_=SIDE[side]; im=p.screen.image.convert('RGB'); e=expected(*(t or types(p,side)))
  return all(tuple(v>>3 for v in im.getpixel((x*8+i,y*8+j)))==e[j][i] for j in range(8) for i in range(32))
def tag_gone(p,side):
  x,y,_,_,_=SIDE[side]; m=p.memory
  return all(not 0xc6<=m[0,0x9800+y*32+x+i]<0xce and m[1,0x9800+y*32+x+i]!=SIDE[side][2] for i in range(4))
def tag_gone_gray(p): return len(p.screen.image.convert('RGB').crop((16,8,48,16)).getcolors())==1
def name(t): return TNAME.get(t[0],t[0]) if t[0]==t[1] else f'{TNAME.get(t[0])}/{TNAME.get(t[1])}'

class Watch:
  """Runs the emulator one frame at a time and looks for wrong tag cells."""
  def __init__(s,p): s.p=p; s.bad=[]; s.missing=[]; s.run={}; s.frames=0; s.seen=0
  def __getattr__(s,k): return getattr(s.p,k)
  def tick(s,n=1,*a,**k):
    for _ in range(n):
      r_=s.p.tick(1); s.look()
    return r_
  def look(s):
    m=s.p.memory; s.frames+=1
    if not m[0xff40]&0x80: return
    for side,(x,y,attr,tile,_) in SIDE.items():
      c=[(m[0,0x9800+y*32+x+i],m[1,0x9800+y*32+x+i]) for i in range(4)]
      wrong=[(hex(t),hex(a)) for t,a in c if a==attr and not tile<=t<tile+4]
      if any(a==attr for t,a in c): s.seen+=1
      # the rest of the HUD is up (its HP bar is not blank) but the tag is not
      hp=s.p.screen.image.convert('RGB').crop((x*8,y*8+8,x*8+32,y*8+16)).getcolors()
      if any(tile<=t<tile+4 and a!=attr for t,a in c) and any(max(q)-min(q)>60 for _,q in hp):  # in color
        s.run[side]=s.run.get(side,0)+1
        if s.run[side]==9: s.p.screen.image.save(f'{OUT}/missing_{s.name}.png'); s.missing.append((s.frames,side))
      else: s.run[side]=0
      if wrong:
        im=s.p.screen.image.convert('RGB').crop((x*8,y*8,x*8+32,y*8+8))
        blank=len(im.getcolors())==1
        if not blank:
          if len(s.bad)<3: s.p.screen.image.save(f'{OUT}/bad_{s.name}_{len(s.bad)}.png')
          s.bad.append((s.frames,side,wrong))
  def start(s,n): s.name=re.sub(r'\W+','_',n); s.bad=[]; s.missing=[]; s.run={}; s.seen=0; s.title=n
  def done(s): check(f'{s.title}: no frame with a wrong or missing tag',not s.bad and not s.missing and s.seen,f'{len(s.bad)} bad {s.bad[:2]}, missing {s.missing[:2]}, tags up for {s.seen}')

def heal(p):
  m=p.memory
  for a in ('wBattleMon','wEnemyMon'):
    for i in range(2): m[SYM[a+'HP']+i]=m[SYM[a+'MaxHP']+i]
  for i in range(4): m[SYM['wBattleMonPP']+i]=20
def to_menu(p,n=150,keep=True):
  for _ in range(n):
    if keep and r(p,'wBattleMode'): heal(p)
    t=screen_text(p)
    if 'FIGHT' in t and 'RUN' in t: p.tick(12); return True
    press(p,'b',wait=20)
  return False
def both(p,title,shot_=True):
  if shot_: shot(p,re.sub(r'\W+','_',title))
  e,q=types(p,'enemy'),types(p,'player')
  check(title,tag_ok(p,'enemy') and tag_ok(p,'player'),f'enemy {name(e)} {tag_ok(p,"enemy")}, player {name(q)} {tag_ok(p,"player")}')
def moves(p,player=None,enemy=None):
  m=p.memory
  if player:
    for i in range(4):
      v=MOVE[player[i]] if i<len(player) else 0
      m[SYM['wBattleMonMoves']+i]=v; m[SYM['wPartyMon1Moves']+i]=v; m[SYM['wBattleMonPP']+i]=20; m[SYM['wPartyMon1PP']+i]=20
  if enemy:
    for i in range(4): m[SYM['wEnemyMonMoves']+i]=MOVE[enemy[i]] if i<len(enemy) else 0
def cursor(p,col,row):
  for b in ('up','left'): press(p,b,wait=6)
  if row: press(p,'down',wait=6)
  if col: press(p,'right',wait=6)
def attack(p,slot=0):
  cursor(p,0,0); w(p,'wCurMoveNum',0); press(p,'a',wait=20)
  for _ in range(slot): press(p,'down',wait=8)
  press(p,'a',wait=20)
def set_type(p,side,t1,t2=None): a=SYM[SIDE[side][4]]; p.memory[a]=TYPE[t1]; p.memory[a+1]=TYPE[t2 or t1]
def scene(p,on):
  o=r(p,'wOptions'); w(p,'wOptions',o&0x7f if on else o|0x80)

def cell(p,x,y,n): return [p.memory[SYM['wTilemap']+y*20+x+i] for i in range(n)]

pb=base(hour=12); set_mon(pb,0,'FERALIGATR',50); strong(pb)
m=pb.memory; b0=SYM['wPartyMon1']
e=int(1.2*50**3-15*50**2+100*50-140); m[b0+8]=e>>16; m[b0+9]=(e>>8)&255; m[b0+10]=e&255
set_mon(pb,1,'GYARADOS',50); set_mon(pb,2,'MAGNETON',50)
for s in (1,2): own_mon(pb,s,['','GYARADOS','MAGNETON'][s])
for s in range(3):
  b=b0+48*s
  for i in range(34,48,2): m[b+i]=1; m[b+i+1]=44
  m[b+2]=MOVE['SPLASH']; m[b+23]=35; m[b+32]=0
for i in range(32): m[SYM['wPokedexCaught']+i]=0xff
if 'wTypeTagsOption' in SYM: w(pb,'wTypeTagsOption',2)   # BOTH
overworld=io.BytesIO(); pb.save_state(overworld)
W=pb=Watch(pb); W.start('wild battle start')
wild_battle(pb); W.done(); to_menu(pb); both(pb,'wild battle, caught icon')
moves(pb,['SPLASH'],['SPLASH'])
buf=io.BytesIO(); pb.save_state(buf)
def fresh(title):
  buf.seek(0); pb.load_state(buf); W.start(title); return pb

if PART==1:
  # all types, one and two, on both sides
  p=fresh('all types'); bad=[]; n=len(REAL)
  pairs=[(t,t) for t in REAL]+[(REAL[i],REAL[(i+1)%n]) for i in range(n)]
  scene(p,False)
  for i,(a,b) in enumerate(pairs):
    c,d=pairs[(i+5)%len(pairs)]
    set_type(p,'enemy',a,b); set_type(p,'player',c,d); attack(p); to_menu(p)
    if not(tag_ok(p,'enemy') and tag_ok(p,'player')): bad.append((a,b,c,d)); shot(p,f'type_{a}_{b}')
  check('17 types, alone and in pairs, are drawn right on both sides',not bad,f'{len(pairs)-len(bad)}/{len(pairs)} bad={bad[:3]}'); W.done()

  # level 100, genderless, status
  p=fresh('levels and gender')
  for sp,lv,dual in (('MAGNETON',42,1),('MAGNETON',100,1),('FERALIGATR',100,0)):
    for a in ('wBattleMonSpecies','wEnemyMonSpecies','wTempEnemyMonSpecies'): w(p,a,MONID[sp])
    w(p,'wPartyMon1Species',MONID[sp]); w(p,'wBattleMonLevel',lv); w(p,'wEnemyMonLevel',lv)
    t=('ELECTRIC','STEEL') if dual else ('WATER',)
    set_type(p,'enemy',*t); set_type(p,'player',*t); attack(p); to_menu(p)
    want=[0x6e,0xf6+lv//10,0xf6+lv%10] if lv<100 else [0xf7,0xf6,0xf6]
    both(p,f'{sp} L{lv}')
    check(f'{sp} L{lv}: level is right of the tag',cell(p,6,1,3)==want and cell(p,14,8,3)==want,f'{cell(p,6,1,3)} {cell(p,14,8,3)}')
  W.done()
  for nm,v in (('SLP',3),('PSN',8),('BRN',16),('FRZ',32),('PAR',64)):
    p=fresh(f'status {nm}'); 
    for a in ('wBattleMonStatus','wEnemyMonStatus','wPartyMon1Status'): w(p,a,v)
    ok=False
    attack(p)
    for _ in range(400):
      heal(p); w(p,'wBattleMonStatus',v); w(p,'wEnemyMonStatus',v)
      t=[0x80+ord(c)-65 for c in nm]
      if cell(p,6,1,3)==t and cell(p,14,8,3)==t and 'FIGHT' in screen_text(p): ok=True; break
      press(p,'b',wait=10)
    p.tick(12); check(f'{nm} replaces the level on both sides',ok); both(p,f'status {nm}'); W.done()

  # attacks, with and without animations
  for on in (True,False):
    l='animations '+('on' if on else 'off')
    p=fresh(f'attacks, {l}'); scene(p,on)
    for mv in ('SURF','EARTHQUAKE','THUNDER','FLY','SUBSTITUTE'):
      moves(p,[mv],['TACKLE']); attack(p); to_menu(p)
    both(p,f'after attacks, {l}'); W.done()
    # type changes: the tag must be right as soon as the text is up
    for mv,tx in (('TRANSFORM','TRANSFORMED'),('CONVERSION','transformed'),('CONVERSION2','transformed')):
      for who in ('player','enemy'):
        p=fresh(f'{who} {mv}, {l}'); scene(p,on)
        other='enemy' if who=='player' else 'player'
        set_type(p,other,'ROCK','GROUND'); set_type(p,who,'NORMAL')
        mvs=[mv,'SURF'] if mv=='CONVERSION' else [mv]
        moves(p,mvs if who=='player' else ['TACKLE'],mvs[:1]+mvs[1:] if who=='enemy' else ['TACKLE'])
        changed=False
        for _ in range(12):
          if not to_menu(p): break
          before=types(p,who); attack(p)
          for _ in range(900):
            p.tick(1)
            if types(p,who)!=before and tx in screen_text(p): changed=True; break
            if p.frame_count%30==0: heal(p)
            if 'FIGHT' in screen_text(p): break
            if p.frame_count%25==0: p.button('b',4)
          if changed: break
        p.tick(3); t=types(p,who); shot(p,f'{who}_{mv}_{"on" if on else "off"}')
        check(f'{who} {mv} changes the tag at once, {l}',changed and tag_ok(p,who),f'NORMAL -> {name(t)} changed={changed}')
        to_menu(p); both(p,f'after {who} {mv}, {l}',False); W.done()

if PART==2:
  # other screens
  p=fresh('Pack'); set_items(p,[('POTION',5),('ETHER',5)]); cursor(p,0,1); press(p,'a',wait=90); shot(p,'pack')
  press(p,'b',wait=60); to_menu(p); both(p,'after the Pack'); W.done()
  p=fresh('party and stats screens'); cursor(p,1,0); press(p,'a',wait=90); press(p,'a',wait=40); press(p,'down',wait=20); press(p,'a',wait=120); shot(p,'stats')
  for _ in range(3): press(p,'right',wait=60)
  for _ in range(4): press(p,'b',wait=60)
  to_menu(p); both(p,'after the party and stats screens'); W.done()
  p=fresh('using an item'); w(p,'wPartyMon1HP',0); w(p,'wPartyMon1HP',20,1); w(p,'wBattleMonHP',0); w(p,'wBattleMonHP',20,1)
  set_items(p,[('POTION',5)]); cursor(p,0,1); press(p,'a',wait=90)
  for _ in range(3): press(p,'a',wait=60)
  to_menu(p,keep=False); both(p,'after using a Potion'); check('the Potion was used',count_item(p,'POTION')==4,count_item(p,'POTION')); W.done()

  # move menu
  p=fresh('move menu'); moves(p,['DOUBLE_EDGE','DYNAMICPUNCH','SELFDESTRUCT','SPLASH']); cursor(p,0,0); press(p,'a',wait=40)
  shot(p,'move_menu');check('the move menu leaves both tags visible',tag_ok(p,'player') and tag_ok(p,'enemy'))
  check('TYPE box shows the type and PP',all(x in screen_text(p) for x in ('TYPE','NORMAL')) and cell(p,4,11,5)[2]==0xf3,cell(p,4,11,5))
  press(p,'down',wait=30); check('TYPE box shows an 8-letter type','FIGHTING' in screen_text(p)); shot(p,'move_menu_fighting')
  press(p,'up',wait=20); press(p,'select',wait=30)
  for _ in range(2): press(p,'down',wait=20)
  shot(p,'move_menu_swapping'); press(p,'select',wait=30)
  check('SELECT swaps two moves',[p.memory[SYM['wBattleMonMoves']+i] for i in range(4)]==[MOVE[x] for x in ('SELFDESTRUCT','DYNAMICPUNCH','DOUBLE_EDGE','SPLASH')],[p.memory[SYM['wBattleMonMoves']+i] for i in range(4)]); shot(p,'move_menu_swapped')
  press(p,'b',wait=40); to_menu(p); both(p,'after the move menu',False); W.done()
  p=fresh('disabled move'); moves(p,['SPLASH','SURF']); w(p,'wPlayerDisableCount',0x14); w(p,'wDisabledMove',MOVE['SPLASH']); cursor(p,0,0); press(p,'a',wait=40)
  shot(p,'disabled'); check('a disabled move says so in the box','DISABLED' in screen_text(p) and tag_ok(p,'player')); press(p,'b',wait=40); W.done()
  # Mimic copies the last move in this generation; it opens no menu
  p=fresh('Mimic'); moves(p,['MIMIC','SPLASH'],['TACKLE']); ok=False
  for _ in range(8):
    attack(p); to_menu(p)
    if p.memory[SYM['wBattleMonMoves']]==MOVE['TACKLE']: ok=True; break
  check('Mimic copies the move',ok); cursor(p,0,0); press(p,'a',wait=40); shot(p,'mimic')
  check('the move menu lists the copied move','TACKLE' in screen_text(p) and tag_ok(p,'player')); press(p,'b',wait=40); to_menu(p); both(p,'after Mimic',False); W.done()
  p=fresh('Ether'); moves(p,['DYNAMICPUNCH','SPLASH']); w(p,'wBattleMonPP',1); w(p,'wPartyMon1PP',1); set_items(p,[('ETHER',5)]); cursor(p,0,1); press(p,'a',wait=90)
  for _ in range(3): press(p,'a',wait=70)
  for _ in range(4):
    if 'DYNAMICPUNCH' in screen_text(p): break
    press(p,'a',wait=40)
  shot(p,'ether'); check('the Ether menu lists the moves','DYNAMICPUNCH' in screen_text(p)); press(p,'a',wait=60); to_menu(p,keep=False)
  check('the Ether was used',count_item(p,'ETHER')==4,count_item(p,'ETHER')); both(p,'after an Ether',False); W.done()

  p=fresh('Baton Pass'); moves(p,['BATON_PASS']); attack(p)
  for _ in range(60):
    t=screen_text(p)
    if 'CANCEL' in t: press(p,'down',wait=15); press(p,'a',wait=30); press(p,'a',wait=30); break
    press(p,'b',wait=10)
  to_menu(p); check('Baton Pass switches',r(p,'wCurBattleMon')==1,r(p,'wCurBattleMon')); both(p,'after Baton Pass'); W.done()
  p=fresh('losing'); moves(p,None,['SURF'])
  for s_ in (1,2): w(p,'wPartyMon1HP',0,48*s_); w(p,'wPartyMon1HP',0,48*s_+1)
  w(p,'wBattleMonHP',0); w(p,'wBattleMonHP',1,1); attack(p); lost=gray=hidden=False
  for _ in range(80):
    lost=lost or 'whited' in screen_text(p)
    if lost and not gray: gray=True; p.tick(20); shot(p,'losing'); hidden=tag_gone_gray(p)
    press(p,'b',wait=30)
  check('a lost battle ends in the overworld',lost and r(p,'wBattleMode')==0); check('the gray screen of a lost battle hides the tag',hidden); W.done()

  # switching and fainting
  p=fresh('switching'); 
  for n_ in (1,2):
    cursor(p,1,0); press(p,'a',wait=90); w(p,'wPartyMenuCursor',1)
    for _ in range(6):
      if p.memory[SYM['wMenuCursorY']]==n_+1: break
      press(p,'down',wait=10)
    press(p,'a',wait=40); press(p,'a',wait=60); to_menu(p); both(p,f'switched to {MON[r(p,"wBattleMonSpecies")]}')
    check(f'the switch happened ({n_})',r(p,'wCurBattleMon')==n_,r(p,'wCurBattleMon'))
  W.done()
  p=fresh('player faints'); moves(p,None,['SURF']); w(p,'wBattleMonHP',0); w(p,'wBattleMonHP',1,1); attack(p); gone=False
  for _ in range(120):
    t=screen_text(p)
    if 'fainted' in t: gone=gone or tag_gone(p,'player')
    if r(p,'wCurBattleMon')==1 and 'FIGHT' in t: break
    if 'CANCEL' in t: press(p,'down',wait=20); press(p,'a',wait=40); press(p,'a',wait=60)
    elif 'Use' in t or 'YES' in t: press(p,'a' if 'YES' in t else 'up',wait=20)   # B would run away
    else: press(p,'b',wait=20)
  p.tick(12); check('the tag goes away when the player faints',gone); both(p,'after the next Pokemon'); W.done()

  # capture: a failed and a successful throw, up to the overworld
  p=fresh('failed capture'); w(p,'wEnemyMonCatchRate',1); w(p,'wEnemyMonHP',1); w(p,'wEnemyMonMaxHP',1)
  throw(p,'POKE_BALL'); p.tick(60); shot(p,'ball_thrown')
  check('both tags are up while the ball is thrown',tag_ok(p,'enemy') and tag_ok(p,'player')); to_menu(p); both(p,'after a failed capture'); W.done()
  p=fresh('capture'); throw(p,'MASTER_BALL')
  for _ in range(70): press(p,'b',wait=40)
  p.tick(200); check('capture ends in the overworld',r(p,'wBattleMode')==0 and r(p,'wPartyCount')==4,party(p)); shot(p,'after_capture'); W.done()
  p=fresh('running away'); cursor(p,1,1); press(p,'a',wait=60)
  for _ in range(30):
    if not r(p,'wBattleMode'): break
    press(p,'b',wait=30)
  p.tick(200); shot(p,'after_run'); W.done()

if PART==3:
  # trainer battle: every enemy sent out, level-up box, learning a move
  overworld.seek(0); pb.load_state(overworld); p=pb; m=p.memory
  LV=57; set_mon(p,0,'FERALIGATR',LV); m[b0+32]=0  # one point below the level of its last move
  src=open(f'{ROOT}/data/pokemon/evos_attacks.asm').read().split('FeraligatrEvosAttacks:')[1].split('EvosAttacks:')[0]
  LEARN=[(int(a),b) for a,b in re.findall(r'db (\d+), (\w+)',src)]; lv,mv=LEARN[-1]; LV=lv-1
  g=lambda n_: int(1.2*n_**3-15*n_**2+100*n_-140)
  x=g(lv)-1; m[b0+31]=LV; m[b0+8]=x>>16; m[b0+9]=(x>>8)&255; m[b0+10]=x&255
  for i,v in enumerate(('SURF','TACKLE','CUT','LEER')): m[b0+2+i]=MOVE[v]; m[b0+23+i]=30
  for i in range(34,48,2): m[b0+i]=3; m[b0+i+1]=0xe7
  W.start('trainer battle'); w(p,'wRepelEffect',250); warp(p,'PEWTER_GYM',3,5); press(p,'left'); press(p,'a',wait=60)
  sent=[]; box=forget=False; calm=0; errs=[]
  for _ in range(500):
    t=screen_text(p)
    if 'FIGHT' in t and 'RUN' in t:
      heal(p); p.tick(12); sp=MON.get(r(p,'wEnemyMonSpecies'))
      if sp not in sent: sent.append(sp); shot(p,f'trainer_{sp}')
      if not(tag_ok(p,'enemy') and tag_ok(p,'player')): errs.append((sp,name(types(p,'enemy')),name(types(p,'player'))))
      attack(p); press(p,'b',wait=60)
    elif 'SPCL' in t and not box:
      box=True; p.tick(5); shot(p,'level_up_box'); check('no tag attribute under the level-up box',tag_gone(p,'player')); p.tick(60); press(p,'b',wait=8)
      check('the tag is back after the level-up box',tag_ok(p,'player')); shot(p,'level_up_after')
    elif 'TACKLE' in t and 'LEER' in t and 'SURF' in t:
      if not forget: forget=True; p.tick(5); shot(p,'forget_move'); check('no tag attribute under the move list',tag_gone(p,'player'))
      press(p,'down',wait=10); press(p,'a',wait=20)
      check('the tag is back after the move list',tag_ok(p,'player')); shot(p,'forget_after')
    elif 'make room' in t or 'forgotten' in t or 'Should' in t or 'switch' in t.lower() and False: press(p,'a',wait=20)
    else: press(p,'a' if 'delete' in t.lower() or 'room' in t else 'b',wait=20)
    if getevent(p,'EVENT_BEAT_CAMPER_JERRY') and not r(p,'wBattleMode') and 'FIGHT' not in t:
      calm+=1
      if calm>5: break
  check('trainer battle: tags right for every Pokemon sent out',len(sent)>=2 and not errs,f'{sent} errors={errs}')
  check('level-up box and move list were reached',box and forget,f'box={box} list={forget} level={m[b0+31]}')
  W.done()

  # the same trainer, switching when the game offers it
  overworld.seek(0); pb.load_state(overworld); m[b0+48+31]=m[b0+96+31]=100   # shared experience must not level them up
  m[b0+31]=80; x=int(1.2*80**3-15*80**2+100*80-140); m[b0+8]=x>>16; m[b0+9]=(x>>8)&255; m[b0+10]=x&255
  for i in range(34,48,2): m[b0+i]=3; m[b0+i+1]=0xe7
  m[b0+2]=MOVE['SURF']; W.start('switch offered by the game'); w(p,'wRepelEffect',250); w(p,'wOptions',r(p,'wOptions')&~0x40); warp(p,'PEWTER_GYM',3,5); press(p,'left'); press(p,'a',wait=60)
  sw=False; res=None
  for _ in range(200):
    t=screen_text(p)
    if 'FIGHT' in t and 'RUN' in t:
      p.tick(12)
      if sw: res=(r(p,'wCurBattleMon'),tag_ok(p,'enemy'),tag_ok(p,'player')); both(p,'after an offered switch'); break
      attack(p); press(p,'b',wait=60)
    elif 'change' in t or 'Will' in t: p.tick(30); press(p,'a',wait=30); sw=sw or 'CANCEL' in screen_text(p)
    elif 'CANCEL' in t: sw=True; shot(p,'offer_party'); press(p,'down',wait=15); press(p,'a',wait=30); press(p,'a',wait=40)
    else: press(p,'b',wait=20)
  check('the offered switch happened',res and res[0]==1,res); W.done()
if PART==4:
  import os
  from saves import emu,open_rom,do_save,boot_continue
  def no_tag(p,side):   # blank on screen, and no tag tile or attribute
    x,y,_,_,_=SIDE[side]; return tag_gone(p,side) and len(p.screen.image.convert('RGB').crop((x*8,y*8,x*8+32,y*8+8)).getcolors())==1
  for v,l,e_,q_ in ((0,'FOE',True,False),(1,'OFF',False,False),(2,'BOTH',True,True)):
    overworld.seek(0); pb.load_state(overworld); w(pb,'wTypeTagsOption',v); W.start(f'option {l}'); wild_battle(pb); to_menu(pb); p=pb
    def look(when): check(f'option {l}: {when}',(tag_ok if e_ else no_tag)(p,'enemy') and (tag_ok if q_ else no_tag)(p,'player'),f'enemy {name(types(p,"enemy"))} player {name(types(p,"player"))}')
    look('battle start'); shot(p,f'option_{l}'); scene(p,True); moves(p,['SURF','SPLASH'],['TACKLE']); attack(p); to_menu(p); look('after an attack')
    cursor(p,0,1); press(p,'a',wait=90); press(p,'b',wait=60); to_menu(p); look('after the Pack')
    cursor(p,1,0); press(p,'a',wait=90); press(p,'down',wait=20); press(p,'a',wait=40); press(p,'a',wait=60); to_menu(p); look(f'after switching ({r(p,"wCurBattleMon")})')
    check(f'option {l}: no frame with a wrong or missing tag',not W.bad and not W.missing and bool(W.seen)==e_,f'bad {W.bad[:2]} missing {W.missing[:2]} tags up for {W.seen}')
  # the menu
  def open_options(p):
    press(p,'start',wait=40)
    for _ in range(10):
      t=screen_text(p).split('\n'); y=next((i for i,l in enumerate(t) if 'OPTION' in l),None)
      if y is not None and p.memory[SYM['wTilemap']+y*20+t[y].index('OPTION')-1]==0xed: break
      press(p,'down',wait=10)
    press(p,'a',wait=90)
  val=lambda p: screen_text(p).split('\n')[15][13:18].strip()
  row=lambda p: next((y for y in range(18) if p.memory[SYM['wTilemap']+20*y+1]==0xed),None)
  p=base(hour=12); check('the option is FOE by default',r(p,'wTypeTagsOption')==0); open_options(p); shot(p,'options'); t=screen_text(p).split('\n')
  check('options menu layout',all(x in t[y] for y,x in ((1,'TEXT SPEED'),(11,'MENU ACCOUNT'),(13,'FRAME'),(14,'PARTY EXP'),(15,'TYPE TAGS'),(16,'CANCEL'))) and val(p)=='FOE',[l.strip() for l in t[1:17]])
  rows=[]
  for _ in range(10): rows.append(row(p)); press(p,'down',wait=10)
  check('the cursor visits every option and wraps',rows==[1,3,5,7,9,11,13,14,15,16] and row(p)==1,rows)
  for _ in range(2): press(p,'up',wait=10)
  got=[val(p)]
  for b in ('right',)*3+('left',)*3: press(p,b,wait=15); got.append(val(p))
  check('left and right cycle OFF, FOE, BOTH',got==['FOE','BOTH','OFF','FOE','OFF','BOTH','FOE'],got)
  w(p,'wTypeTagsOption',0xff); press(p,'up',wait=10); press(p,'down',wait=10); check('an invalid value counts as FOE',val(p)=='FOE' and r(p,'wTypeTagsOption')==0)
  for _ in range(2): press(p,'up',wait=10)
  f0=r(p,'wTextboxFrame'); press(p,'right',wait=15); n_=p.memory[SYM['wTilemap']+13*20+17]; check('FRAME still changes the frame',r(p,'wTextboxFrame')==f0+1 and n_==0xf6+f0+2,(f0,r(p,'wTextboxFrame'),hex(n_))); shot(p,'options_frame')
  # a battery save from the previous release
  old=os.environ.get('QA_BASE_ROM')
  if old:
    rom=emu(old,'tags'); q=open_rom(rom); q.load_state(open(os.environ['QA_BASE_STATE'],'rb')); give_test_mon(q); do_save(q); was=party(q); q.stop(save=True)
    import shutil; shutil.copy(ROMPATH,rom); q=open_rom(rom); boot_continue(q)
    check('a save from the previous release starts with FOE',r(q,'wTypeTagsOption')==0 and party(q)==was,(r(q,'wTypeTagsOption'),party(q)))
    w(q,'wTypeTagsOption',2); do_save(q); q.stop(save=True); q=open_rom(rom); boot_continue(q)
    check('the option survives saving and restarting',r(q,'wTypeTagsOption')==2 and party(q)==was,r(q,'wTypeTagsOption')); q.stop(save=False)
