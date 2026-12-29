# Phase 2.9: Giovanni. Argument:
# STORY    from Green's news to her last words: Tohjo Falls, the office, the battle and what it leaves
# LOSE     lost, tried again and won; the words of each time
# VERSIONS1, 2  the rival's scene with every history: Mt. Moon, the Teddiursa, the job
# COLORS   his picture's third color at the start and at both ends, and his walking sprite
# GATES    when each person is there, Mt. Moon and Celadon's Pokemon Center after the scene, a full pack
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
GC,TF,B3='CELADON_GAME_CORNER','TOHJO_FALLS','CELADON_HIDEOUT_B3F'
GIO,RIVAL,GREEN,BALL=SPRITE['GIOVANNI'],SPRITE['RIVAL'],SPRITE['GREEN'],SPRITE['POKE_BALL']
SILVER=[0x92,0x88,0x8b,0x95,0x84,0x91,0x50]
CLEARED=('EVENT_CLEARED_CELADON_HIDEOUT','EVENT_OPENED_CELADON_HIDEOUT','EVENT_BEAT_HIDEOUT_EXECUTIVEF','EVENT_RESCUED_DR_HALE','EVENT_SOLVED_ROCKET_INVESTIGATION')
MOON='EVENT_BEAT_RIVAL_IN_MT_MOON'
SCENE=('GYM LEADER','not business','through a wall','Of course','whole list','were at home','my father','about you again','Hold still','most expensive','What did I miss','never looked back','I stole my first','mine to choose','nothing like me','clearing my desk','say sorry','No fathers')
ORDER=['PERSIAN','DUGTRIO','NIDOQUEEN','MAROWAK','NIDOKING','RHYDON']
def begin(*events):
  p=start(255,events)
  for i,c in enumerate(SILVER): p.memory[SYM['wRivalName']+i]=c
  return p
def office(p): return go(p,B3,7,6,'up')
def there(p,m,x,y,s): warp(p,m,x,y); return s in sprites(p)
if PART=='STORY':
  p=begin(*CLEARED,MOON); team(p,True)
  a=go(p,GC,15,12,'right')[0]; b=go(p,GC,15,12,'right')[0]
  check('Green says where he is, then reminds','one joke' in a and 'TOHJO' in a and 'one joke' not in b and 'TOHJO FALLS' in b and free(p),(a[-120:],b[-120:]))
  # the island: land with him on it, reached by water from the upper pool
  m=W.Map(TF); perm=lambda x,y:W.PERM[m.c[y][x]]
  isle=[(x,y) for y in range(6,9) for x in range(13,17)]; near=[(x,y) for x,y in isle if perm(x,5)=='WATER' and y==6]
  check('the island can be reached from the water, and he does not block it',all(perm(*c)=='LAND' for c in isle) and len(near)==4 and (14,7) in isle)
  a=go(p,TF,14,8,'up')[0]; check('Tohjo Falls: he heard them, what he lost, the job refused, the invitation',all(s in a for s in ('heard every word','That is all I','less of you','short meetings','lullaby')) and flag(p,'EVENT_MET_GIOVANNI') and not flag(p,'EVENT_ACCEPTED_GIOVANNIS_JOB') and GIO not in sprites(p) and free(p),a[-200:])
  check('he does not name a son','son' not in a.lower().replace('person','').replace('lesson',''),a)
  a=go(p,GC,15,12,'right')[0]; check('Green knows of the invitation','Then save again' in a,a[-80:])
  t,f,l=office(p); shot(p,'gio_end')
  check('the battle: his six, once',len(f)==1 and [s for s,_ in f[0]]==ORDER and max(v for _,v in f[0])==94 and not l,f)
  check('the scene, in order',not (gone:=[s for s in SCENE if s not in t]) and [t.index(s) for s in SCENE]==sorted(t.index(s) for s in SCENE),gone or t[:600])
  check('they are gone, the ball is there and the player can walk',flag(p,'EVENT_BEAT_GIOVANNI') and 'MASTER BALL' in t+go(p,B3,7,6,'up')[0] and GIO not in sprites(p) and RIVAL not in sprites(p) and free(p),sprites(p))
  a=go(p,B3,8,4,'up')[0]; check('the photograph is gone','gone' in a and 'red-haired' not in a,a)
  warp(p,B3,7,7); check('the Master Ball does not come back',flag(p,'EVENT_CELADON_HIDEOUT_MASTER_BALL') and BALL not in sprites(p) and GIO not in sprites(p),sprites(p))
  a=go(p,GC,15,12,'right')[0]; check('Green says goodbye','held it open' in a and GREEN not in sprites(p) and free(p),a[-100:]); check('and does not come back',not there(p,GC,15,12,GREEN))
  a=say(p,'LAVENDER_SPEECH_HOUSE','LavenderSpeechHouseDrHaleScript'); check('Dr. Hale: the rival looks after the copies','red hair' in a and 'Really home' not in a,a)
  clear_=lambda: (setevent(p,'EVENT_ELMS_AIDE_IN_LAB',False),setevent(p,'EVENT_GOT_TOGEPI_EGG_FROM_ELMS_AIDE'),w(p,'wElmsLabSceneID',2))
  clear_(); a=say(p,'ELMS_LAB','ElmsAideScript'); clear_(); b=say(p,'ELMS_LAB','ElmsAideScript'); check("Elm's aide: he came back, told once",'It was me' in a and 'made up its' in a and b and 'It was me' not in b and free(p),(a[-150:],b[-80:]))
  setevent(p,'EVENT_BEAT_BLUE'); setevent(p,'EVENT_VIRIDIAN_GYM_BLUE',False); a=say(p,'VIRIDIAN_GYM','ViridianGymBlueScript'); b=say(p,'VIRIDIAN_GYM','ViridianGymBlueScript'); check('Blue, once','his GYM' in a.replace('HIS','his') or 'old trophy' in a,a[-150:]); check('then as always','old trophy' not in b and b,b[-80:]); p.stop(save=False)
elif PART=='LOSE':
  p=begin(*CLEARED,MOON,'EVENT_MET_GIOVANNI','EVENT_ACCEPTED_GIOVANNIS_JOB'); team(p,False); t,f,l=office(p)
  check('lost: he has words, and nothing else is remembered','front door' in t and l and flag(p,'EVENT_CONFRONTED_GIOVANNI') and not flag(p,'EVENT_BEAT_GIOVANNI') and not flag(p,'EVENT_LOST_TO_RIVAL') and 'interview' in t,t[-200:])
  warp(p,B3,7,7); s=sprites(p); check('both wait, without the ball',GIO in s and RIVAL in s and BALL not in s and flag(p,'EVENT_CELADON_HIDEOUT_MASTER_BALL'),s)
  a=go(p,B3,9,6,'up')[0]; check('the rival, before the next try','Breathe' in a and free(p),a)
  team(p,False); w(p,'wPartyMon1HP',0); p.memory[1,SYM['wPartyMon1HP']+1]=1; t,f,l=office(p); check('again: the short greeting, and he heals the team','The same one' in t.replace('the same','The same') and 'Hold still' in t and 'whole list' not in t and l and 'front door' in t,t[:300])
  team(p,True); t,f,l=office(p); check('won at last: the whole end',flag(p,'EVENT_BEAT_GIOVANNI') and 'never looked back' in t and 'forgive' in t and not l and GIO not in sprites(p) and RIVAL not in sprites(p) and free(p),t[-200:])
  for x,y,d in ((6,5,'right'),(8,5,'left'),(7,4,'down')):
    q=begin(*CLEARED,MOON,'EVENT_MET_GIOVANNI'); team(q,True); t,f,l=go(q,B3,x,y,d); check(f'talked to from {x},{y}',flag(q,'EVENT_BEAT_GIOVANNI') and 'whole list' in t and 'forgive' in t and RIVAL not in sprites(q) and free(q),(sprites(q),t[-100:])); q.stop(save=False)
  p.stop(save=False)
elif PART in ('VERSIONS1','VERSIONS2'):
  moon=PART=='VERSIONS1'
  for ted in ('none','pc','party','ursaring','admitted'):
    p=begin(*CLEARED,'EVENT_MET_GIOVANNI',*((MOON,) if moon else ()),*(('EVENT_GOT_RIVALS_TEDDIURSA',) if ted!='none' else ()),*(('EVENT_RIVAL_ADMITTED_HE_WAS_WRONG',) if ted=='admitted' else ())); team(p,True)
    if ted in ('party','ursaring','admitted'):
      own_mon(p,1,'TEDDIURSA' if ted=='party' else 'URSARING',60); w(p,'wPartyCount',2); m=p.memory; b=SYM['wPartyMon1']+48; m[b+6],m[b+7]=2002>>8,2002&255
      m[SYM['wPartySpecies']+2]=0xff
      for i,c in enumerate(SILVER): m[SYM['wPartyMonOTs']+11+i]=c
    t,f,l=office(p); here_=ted in ('party','ursaring','admitted')
    ok=('little bear' in t)==here_ and ('how I knew' in t)==(ted=='admitted') and ("can't stop" in t.replace('’',"'") or 'thinking about' in t)==(ted in ('party','ursaring'))
    first=('since JOHTO' in t)==(not moon); end=('MT MOON' in t)==(not moon) and ('No fathers' in t)==moon
    check(f'{"after" if moon else "before"} Mt. Moon, Teddiursa: {ted}',ok and first and end and 'whole list' in t and flag(p,'EVENT_BEAT_GIOVANNI') and free(p),(ok,first,end,t[-200:])); p.stop(save=False)
elif PART=='COLORS':
  W_,K,SK,CO,RD=(248,248,248),(0,0,0),(224,152,104),(72,72,88),(200,24,32); full=None
  for win in (False,True):
    p=begin(*CLEARED,MOON,'EVENT_MET_GIOVANNI','EVENT_CONFRONTED_GIOVANNI'); team(p,win); m=p.memory; seen={}
    warp(p,B3,7,6); press(p,'up'); press(p,'a',wait=4)
    attr=lambda:[[m[1,0x9800+32*y+x]&7 for x in range(12,20)] for y in range(7)]
    def want(k): a=[[1]*8 for _ in range(7)]; a[2][k]=a[3][k]=5; return a
    def ok(o):
      c={c:n for n,c in p.screen.image.convert('RGB').crop((96+o,0,min(160,152+o),56)).getcolors(9999)}; return attr()==want(4+o//8) and set(c)=={W_,K,SK,CO,RD} and c[RD]==20
    for n in range(3000):
      p.tick(4); t=screen_text(p)
      if 'wants' in t and 'start' not in seen: p.tick(40); seen['start']=ok(0); shot(p,f'gio_start_{win}')
      if 'FIGHT' in t and 'his' not in seen: p.tick(40); seen['his']=all(v==1 for r_ in attr()[1:] for v in r_)
      if ('sum is' if win else 'fair price') in t: p.tick(40); seen['end']=ok(16); shot(p,f'gio_end_{win}'); break
      if 'FIGHT' in t and 'RUN' in t: m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
      else: p.button('a' if n%2 else 'b',3)
    check(f'in a battle {"won" if win else "lost"}: skin, charcoal and a red R at the start and at the end, normal colors between',seen=={'start':True,'his':True,'end':True},seen); p.stop(save=False)
  p=begin(*CLEARED,'EVENT_MET_GIOVANNI'); warp(p,B3,9,6); p.tick(40); c=p.screen.image.convert('RGB').crop((32,52,48,68)).getcolors(); check('on the map: skin, black and a red R',len([1 for _,q in c if q[0]>200 and q[1]<100])==1 and any(q==K for _,q in c),c); p.stop(save=False)
else:
  p=begin(); check('before: nobody',not there(p,GC,15,12,GREEN) and not there(p,TF,14,8,GIO) and not there(p,B3,7,7,GIO) and RIVAL not in sprites(p) and flag(p,'EVENT_CELADON_HIDEOUT_MASTER_BALL'),sprites(p))
  for e in CLEARED: setevent(p,e)
  check('headquarters empty: Green, and he at the falls, but not in his office',there(p,GC,15,12,GREEN) and there(p,TF,14,8,GIO) and not there(p,B3,7,7,GIO))
  a=say(p,TF,'TohjoFallsGiovanniScript',yes=True); check('the job accepted: refused, and remembered','answered too fast' in a and flag(p,'EVENT_ACCEPTED_GIOVANNIS_JOB'),a[-200:])
  check('then he is in his office, alone',not there(p,TF,14,8,GIO) and there(p,B3,7,7,GIO) and RIVAL not in sprites(p))
  g=Grid(B3); r=set(g.flood((3,10),{(x,y) for x,y,_,_ in g.objects if (x,y)!=(7,9)})); check('he can be reached, and the rival blocks nothing',{(7,6),(6,5),(8,5)}<=r and (13,12) in r or (14,11) in r)
  cell=Grid(GC); r=cell.flood((14,12),{(x,y) for x,y,_,_ in cell.objects}); check('Green blocks nothing in the Game Corner',set(cell.flood((14,12),{(x,y) for x,y,l,_ in cell.objects if 'Green' not in l}))-{(16,12)}==set(r),len(r))
  # after the scene, elsewhere
  setevent(p,MOON); check('Celadon Pokemon Center: he is there before',there(p,'CELADON_POKECENTER_1F',5,5,RIVAL)); setevent(p,'EVENT_CONFRONTED_GIOVANNI'); check('and not after he sees his father',not there(p,'CELADON_POKECENTER_1F',5,5,RIVAL)); p.stop(save=False)
  p=begin(*CLEARED,'EVENT_CONFRONTED_GIOVANNI','EVENT_BEAT_GIOVANNI'); team(p,True); w(p,'wMountMoonSceneID',0); warp(p,'MOUNT_MOON',3,3); t,f,l=play(p); check('Mt. Moon after the office: he says that it is only them','No fathers' in t and 'been a while' not in t and f and flag(p,MOON) and free(p),t[:300]); p.stop(save=False)
  p=begin(*CLEARED,'EVENT_BEAT_GIOVANNI'); full=[i for i in ITEM if ITEM[i]<0xbf and i not in ('NO_ITEM','MASTER_BALL')][:20]; m=p.memory; n=SYM['wNumBalls']; others=[b for b in ('POKE_BALL','GREAT_BALL','ULTRA_BALL','HEAVY_BALL','LEVEL_BALL','LURE_BALL','FAST_BALL','FRIEND_BALL','MOON_BALL','LOVE_BALL','PARK_BALL') if b in ITEM]; m[n]=12
  for i in range(12): m[n+1+2*i]=ITEM[others[i%len(others)]]; m[n+2+2*i]=99
  m[n+25]=0xff; a=go(p,B3,7,6,'up')[0]; check('a full pocket: the Master Ball waits',not flag(p,'EVENT_CELADON_HIDEOUT_MASTER_BALL') and 'more items' in a and BALL in sprites(p) and free(p),a)
  m[n]=1; m[n+3]=0xff; a=go(p,B3,7,6,'up')[0]; check('and can be taken later',flag(p,'EVENT_CELADON_HIDEOUT_MASTER_BALL') and m[n]==2 and m[n+3]==ITEM['MASTER_BALL'],(a,m[n],m[n+3])); p.stop(save=False)
