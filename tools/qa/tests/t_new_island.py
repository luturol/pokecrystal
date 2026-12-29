# Phase 2.10: New Island. Argument:
# MAPS   every room can be reached, every stair leads back, the lock is needed and nobody can be locked in
# STORY  from the letter in Vermilion City to Mr. Fuji, on foot
# LOSE   lost to Dr. Mercer, tried again; the wrong answers of the lock
# EXITS  Escape Rope, a save made in each map, the ferry back
# MAP    the Pokegear's map on the island, the region, the name of the place
# GATES  before Giovanni is beaten, and after everything
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
from bag import open_pack
NI,H1,G2,L1,L2='NEW_ISLAND','NEW_ISLAND_1F','NEW_ISLAND_2F','NEW_ISLAND_B1F','NEW_ISLAND_B2F'; PORT='VERMILION_PORT'
LOCK='EVENT_OPENED_NEW_ISLAND_LOCK'; MERCER='EVENT_BEAT_DR_MERCER'; VOICE='EVENT_HEARD_THE_VOICE_OF_NEW_ISLAND'; BEAT='EVENT_BEAT_GIOVANNI'
Grid.name=staticmethod(lambda m,old=Grid.name:{NI:'NewIsland',H1:'NewIsland1F',G2:'NewIsland2F',L1:'NewIslandB1F',L2:'NewIslandB2F','NEW_ISLAND_ARENA':'NewIslandArena'}.get(m) or old(m))
SHUT={(6,4):0x22}; UP={(16,10):0x29,(8,2):0x16}; NOUP={(16,10):0x2d}   # (8, 2) is the great door, open in 2.11
def lock(p,k):
  warp(p,L1,9,5); press(p,'down'); press(p,'a',wait=4)
  for _ in range(200):
    if 'MOTHER' in screen_text(p): break
    p.button('b',3); p.tick(8)
  p.tick(30)
  for _ in range(k): press(p,'down',wait=12)
  press(p,'a',wait=20); return play(p)[0]
if PART=='MAPS':
  G={NI:{},H1:UP,G2:{},L1:{},L2:{}}; src={m:re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+), (\d+)',Grid(m).m.src) for m in (*G,'NEW_ISLAND_ARENA')}
  for m,ch in G.items():
    g=Grid(m,ch); g0=g.warps[0]; full=set(g.flood(g0)) | ({c for w_ in g.warps for c in g.flood(w_)})
    busy={(x,y) for x,y,_,_ in g.objects}; near=lambda x,y,r: any((x+a,y+b) in r for a,b in ((0,1),(0,-1),(1,0),(-1,0)))
    starts=[(9,17)] if m==NI else [g0]
    for st in starts:
      r=set(g.flood(st,busy)); check(f'{m}: everybody, everything and every exit can be reached, with everybody in place',all(near(x,y,r) for x,y,l,_ in g.objects if 'Lapras' not in l) and all(w_ in r for w_ in g.warps),[(x,y,l) for x,y,l,_ in g.objects if not near(x,y,r)])
    bg=[(int(a),int(b)) for a,b in re.findall(r'bg_event\s+(\d+),\s*(\d+)',g.m.src)]; r=set(g.flood(starts[0],busy)); lone=[c for c in bg if not near(*c,r)]; check(f'{m}: what can be read can be reached',all(any(near(*d,r) for d in bg if abs(d[0]-c[0])+abs(d[1]-c[1])<=1) for c in lone),lone)
    check(f'{m}: every exit is on a door, stairs or a mat',all(W.PERM[g.c[y][x]]=='LAND' and g.c[y][x]>=0x70 for x,y in g.warps),[hex(g.c[y][x]) for x,y in g.warps])
    check(f'{m}: nobody stands on an exit',not busy&set(g.warps) and len(busy)==len(g.objects))
  bad=[]
  for m in G:
    for i,w_ in enumerate(src[m],1):
      if w_[2]==NI: ok=src[NI][int(w_[3])-1][2]==m
      else: b=src[w_[2]][int(w_[3])-1]; ok=b[2]==m and src[m][int(b[3])-1][:2]==w_[:2] or m==NI and w_[2]==H1
      if not ok: bad.append((m,i,w_))
  check('every stair leads back to itself',not bad,bad)
  g=Grid(L1,SHUT); r=g.flood((21,14)); check('the lock is needed to go down, and can be reached',(3,2) not in r and (9,5) in r and (3,2) in Grid(L1).flood((21,14))); check('coming up with the lock closed never happens: the wall opens for good before',(3,2) in Grid(L1).flood((21,14)))
  check('the gallery is closed until Dr. Mercer is gone',Grid(H1,NOUP).c[11][17]!=0x72 and W.PERM[Grid(H1,NOUP).c[11][17]]=='LAND')
elif PART=='STORY':
  p=start(255,(BEAT,)); team(p,True)
  a=go(p,PORT,14,10,'right')[0]; check('the ferryman: the letter, and no is an answer','has your name' in a and 'open sea' in a and 'whenever' in a and flag(p,'EVENT_GOT_NEW_ISLAND_LETTER') and here(p)==MAPS[PORT] and free(p),a[-120:])
  warp(p,PORT,14,10); press(p,'right'); press(p,'a',wait=4); a=read(p,yes=True); p.tick(200); check('then yes: the short question, and the island','has your name' not in a and 'in the storm' in a and here(p)==MAPS[NI] and free(p),(a[-80:],here(p)))
  t,f=walk(p,NI,(7,9)); check('into the fortress',here(p)==MAPS[H1],here(p)); shot(p,'ni_hall')
  t,f=walk(p,H1,(1,11),NOUP); check('two of them stop the player on the way',here(p)==MAPS[L1] and flag(p,'EVENT_BEAT_COOLTRAINERF_NAOMI') and flag(p,'EVENT_BEAT_PSYCHIC_ELIAS') and len(f)==2,(len(f),here(p)))
  t,f=walk(p,L1,(9,5),SHUT); check('a scientist, on the way to the lock',flag(p,'EVENT_BEAT_SCIENTIST_NOLAN') and len(f)==1,len(f))
  a=lock(p,1); check('the right answer opens the wall','CORRECT' in a and flag(p,LOCK) and free(p),a)
  walk(p,L1,(3,2)); check('down to the tanks',here(p)==MAPS[L2],here(p)); t,f=walk(p,L2,(9,6)); check('the other scientist',flag(p,'EVENT_BEAT_SCIENTIST_IVOR'),len(f))
  a=go(p,L2,9,4,'up')[0]; check('the armor is there','for something tall' in a,a)
  warp(p,L2,9,6); press(p,'up'); press(p,'a',wait=4); t,f,l=play(p); check('Dr. Mercer: six, and he is sent away',flag(p,MERCER) and len(f[0])==6 and max(v for _,v in f[0])==93 and 'You may go now' in t and 'wall slid open' in t and SPRITE['SCIENTIST'] not in sprites(p) and free(p),(f,t[-200:]))
  a=go(p,L2,9,4,'up')[0]; check('and the armor is gone','still swinging' in a,a)
  walk(p,L2,(17,16)); walk(p,L1,(21,14)); check('back in the hall',here(p)==MAPS[H1]); walk(p,H1,(17,11),UP); check('up the new stairs',here(p)==MAPS[G2],here(p))
  t,f=walk(p,G2,(4,3)); press(p,'up'); press(p,'a',wait=4); a=play(p)[0]; check('the voice','I am the second' in a and 'You I did not ask' in a and 'storm has stopped' in a and flag(p,VOICE) and free(p),a[-200:])
  walk(p,G2,(1,9)); a=go(p,H1,8,3,'up')[0]; check('the hall is empty, and the door is shut and warm',SPRITE['COOLTRAINER_M'] not in sprites(p) and 'warm' in a,(sprites(p),a))
  walk(p,H1,(8,17),UP); check('outside',here(p)==MAPS[NI]); walk(p,NI,(9,17)); press(p,'right'); press(p,'a',wait=4); a=read(p,yes=True); p.tick(200); check('and back to Vermilion City','see a star' in a and here(p)==MAPS[PORT] and free(p),(a[-80:],here(p)))
  setevent(p,'EVENT_MET_MR_FUJI'); a=say(p,'SOUL_HOUSE','MrFuji'); b=say(p,'SOUL_HOUSE','MrFuji'); c=say(p,'SOUL_HOUSE','MrFuji'); check('Mr. Fuji: first Red, then the island, then as always','blanket' not in a and 'blanket' in b and 'only ever sorry' in b and 'blanket' not in c and c,(a[:60],b[-60:],c[:60])); p.stop(save=False)
elif PART=='LOSE':
  p=start(255,(BEAT,LOCK)); team(p,False); t,f,l=go(p,L2,9,6,'up'); check('lost to Dr. Mercer: he stays',l and not flag(p,MERCER)); warp(p,L2,9,8); check('still there',SPRITE['SCIENTIST'] in sprites(p)); warp(p,H1,15,11); check('and no stairs yet',p.memory[SYM['wCurLandmark']] is not None and not flag(p,VOICE))
  team(p,True); t,f,l=go(p,L2,9,6,'up'); check('won later',flag(p,MERCER) and free(p)); p.stop(save=False)
  p=start(255,(BEAT,)); a=lock(p,0); b=lock(p,2); check('wrong answers change nothing and can be tried again','WRONG' in a and 'WRONG' in b and not flag(p,LOCK) and free(p),(a,b)); warp(p,L1,9,5); press(p,'down'); press(p,'a',wait=4)
  for _ in range(200):
    if 'MOTHER' in screen_text(p): break
    p.button('b',3); p.tick(8)
  p.tick(30); press(p,'b',wait=30); check('and it can be left',free(p) and not flag(p,LOCK)); a=lock(p,1); warp(p,L1,8,4); check('open, also after coming back',flag(p,LOCK)); walk(p,L1,(3,2)); check('the way down is open',here(p)==MAPS[L2]); a=go(p,L1,9,5,'down')[0]; check('the lock remembers','still on the screen' in a,a); p.stop(save=False)
elif PART=='EXITS':
  from saves import emu,open_rom,do_save,boot_continue
  TR=tuple(e for e in EV if e.startswith('EVENT_BEAT_') and e.split('_')[-1] in ('GAVIN','NAOMI','ELIAS','NOLAN','IVOR'))
  for m,x,y in ((NI,8,15),(H1,8,12),(G2,4,5),(L1,18,12),(L2,9,8)):
    rom=emu(ROMPATH,m); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); w(p,'wRepelEffect',250)
    for e in TR+(BEAT,LOCK,MERCER): setevent(p,e)
    warp(p,NI,7,10); press(p,'up',hold=20,wait=200); first=here(p); warp(p,m,x,y); do_save(p); p.stop(save=True)
    p=open_rom(rom); boot_continue(p); ok=here(p)==MAPS[m] and free(p)
    if m!=NI:
      set_items(p,[('ESCAPE_ROPE',2)]); open_pack(p); press(p,'a',wait=30); press(p,'a',wait=60)
      for _ in range(60):
        press(p,'a',wait=20)
        if here(p)==MAPS[NI]: break
      p.tick(300)
    check(f'{m}: saved and loaded there'+('' if m==NI else ', and an Escape Rope leads out'),ok and first==MAPS[H1] and here(p)==MAPS[NI] and free(p),(ok,first,here(p)))
    warp(p,NI,9,17); press(p,'right'); press(p,'a',wait=4); read(p,yes=True); p.tick(200); check(f'{m}: and the ferry takes the player back',here(p)==MAPS[PORT] and free(p),here(p)); p.stop(save=False)
elif PART=='MAP':
  from callharness import visit,BANKSYM
  LM=0x60; p=start(255,(BEAT,)); w(p,'wPokegearFlags',0xff); warp(p,NI,8,15); p.tick(60); check('the place has its own name',rd(p,'wCurLandmark')==LM,rd(p,'wCurLandmark'))
  press(p,'start',wait=40)
  for _ in range(9):
    t=screen_text(p).split('\n'); y=next((i for i,l in enumerate(t) if 'GEAR' in l),None); x=t[y].index('GEAR') if y is not None else 0
    if y is not None and any(p.memory[SYM['wTilemap']+y*20+k]==0xed for k in range(x-4,x)): break
    press(p,'down',wait=10)
  press(p,'a',wait=150); press(p,'right',wait=90); shot(p,'ni_map'); cur=lambda:rd(p,'wPokegearMapCursorLandmark')
  a=cur(); t0=screen_text(p); press(p,'down',wait=20); b=cur(); press(p,'up',wait=20); c=cur(); names=[]
  for _ in range(60): press(p,'down',wait=6); names.append(cur())
  check('its map starts there',a==LM and 'NEW ISLAND' in ' '.join(t0.split()),(a,t0)); check('the cursor goes on to places of Kanto, never to the S.S. Aqua',b!=0x5f and 0x2f<=b<0x5f and c!=0x5f and all(0x2e<=n<0x5f for n in names),(hex(b),hex(c),sorted(set(names))[:3]))
  p.stop(save=False)
  p=start(255,(BEAT,'EVENT_BEAT_COOLTRAINERF_NAOMI','EVENT_BEAT_PSYCHIC_ELIAS')); team(p,True); warp(p,H1,8,6)
  e=[]; p.hook_register(*BANKSYM['PlayMusic'],lambda c:e.append(p.register_file.E),None); press(p,'up',hold=20,wait=10); play(p); src=[l.split()[1] for l in open(f'{ROOT}/constants/music_constants.asm') if re.match(r'\s*const MUSIC_',l)]; check('battles there have the music of Kanto',src.index('MUSIC_KANTO_TRAINER_BATTLE') in e and src.index('MUSIC_JOHTO_TRAINER_BATTLE') not in e,e[:8]); p.stop(save=False)
else:
  p=start(255); warp(p,PORT,13,10); s=sprites(p); check('before Giovanni: no ferryman and no Lapras',SPRITE['FISHING_GURU'] not in s and SPRITE['BIG_LAPRAS'] not in s,s)
  setevent(p,BEAT); warp(p,PORT,13,10); s=sprites(p); check('after: both',SPRITE['FISHING_GURU'] in s and SPRITE['BIG_LAPRAS'] in s,s)
  a=go(p,NI,10,16,'right')[0]; warp(p,PORT,14,11); walk(p,PORT,(13,11)); check('they block nothing in the port',free(p))
  for e in (VOICE,MERCER,LOCK): setevent(p,e)
  for m,x,y in ((H1,8,5),(H1,6,11),(G2,4,5),(L1,12,10),(L2,9,8)): warp(p,m,x,y); check(f'{m}: nobody at {x},{y}',not [s for s in sprites(p) if s!=SPRITE['POKE_BALL']],sprites(p))
  a=go(p,G2,4,3,'up')[0]; check('the window after the voice','see yourself' in a and 'I am the second' not in a,a); a=go(p,PORT,14,10,'right')[0]; check('the ferryman afterwards','flat as a plate' in a,a)
  for m,x,y,f,ev in ((NI,17,5,'up','EVENT_NEW_ISLAND_PP_UP'),(H1,1,5,'up','EVENT_NEW_ISLAND_1F_MAX_REVIVE'),(L1,20,7,'right','EVENT_NEW_ISLAND_B1F_RARE_CANDY'),(L2,2,18,'left','EVENT_NEW_ISLAND_B2F_TWISTEDSPOON')): go(p,m,x,y,f); check(f'{m}: its item',flag(p,ev))
  p.stop(save=False)
