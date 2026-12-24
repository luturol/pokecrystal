import sys;sys.path.insert(0,sys.argv[1])
from capture_lib import *
TAG=SUFFIX
out=[]
def show(k,v): out.append(f'{k}={v}')
def battle(lead_dvs=None,party_extra=0):
  pb=base()
  if lead_dvs is not None:
    b=SYM['wPartyMon1']; pb.memory[b+21]=lead_dvs; pb.memory[b+22]=lead_dvs
  for i in range(party_extra): own_mon(pb,1+i,'PIDGEY',5)
  wild_battle(pb); return pb
for mx in (682,683,800,999):
  pb=battle(); set_enemy(pb,'PIDGEY',maxhp=mx); show(f'HP{mx}/full',throw(pb,'POKE_BALL'))
  pb=battle(); set_enemy(pb,'PIDGEY',maxhp=mx,hp=1); show(f'HP{mx}/1hp',throw(pb,'POKE_BALL'))
# Love Ball: lead Feraligatr male (DVs ff), enemy Feraligatr female (00) / male (ff) / other species
pb=battle(0xff); set_enemy(pb,'FERALIGATR',dvs=(0,0)); show('LOVE/opposite',throw(pb,'LOVE_BALL'))
pb=battle(0xff); set_enemy(pb,'FERALIGATR',dvs=(0xff,0xff)); show('LOVE/same',throw(pb,'LOVE_BALL'))
pb=battle(0xff); set_enemy(pb,'PIDGEY',dvs=(0,0)); show('LOVE/other_species',throw(pb,'LOVE_BALL'))
pb=battle(0xff); set_enemy(pb,'MAGNEMITE',dvs=(0,0)); show('LOVE/genderless',throw(pb,'LOVE_BALL'))
v=dict(x.split('=') for x in out)
for mx in (682,683,800,999):
  check(f'P1-CAP-006 catch rate with max HP {mx} is consistent',v[f'HP{mx}/full']=='15' and v[f'HP{mx}/1hp']=='44',f"full={v[f'HP{mx}/full']} 1hp={v[f'HP{mx}/1hp']}")
check('P1-CAP-002 Love Ball: x8 only for the same species and opposite gender',int(v['LOVE/opposite'])>int(v['LOVE/same'])==int(v['LOVE/other_species'])==int(v['LOVE/genderless']),' '.join(out))
# Transform: a "transformed" Mew caught with a Master Ball
pb=battle(); set_enemy(pb,'MEW',sub5=1<<3); throw(pb,'MASTER_BALL')
for _ in range(60): press(pb,'b',wait=40)
pb.tick(300); bb=SYM['wPartyMon1']+48
check('P1-CAP-007 a transformed Mew is caught as Mew',party(pb)[-1:]==['MEW'],f'party={party(pb)} moves={[pb.memory[bb+2+i] for i in range(4)]}')
# Friend Ball sets friendship to 200
# (the ball can miss even at 1 HP: about 1 throw in 25 here, so a miss is thrown again)
for wait in (0,1,2,3):
  pb=battle(); pb.tick(1+wait); set_enemy(pb,'PIDGEY',catch=255,hp=1); throw(pb,'FRIEND_BALL')
  for _ in range(60): press(pb,'b',wait=40)
  pb.tick(300); bb=SYM['wPartyMon1']+48
  if len(party(pb))==2: break
check('Friend Ball sets friendship to 200',pb.memory[bb+27]==200,f'party={party(pb)} friendship={pb.memory[bb+27]}')
# full party: the catch goes to the PC box
for wait in (0,1,2,3):
  pb=battle(party_extra=5); pb.tick(1+wait); box0=pb.memory[1,SYM['sBoxCount']]; set_enemy(pb,'PIDGEY',catch=255,hp=1); throw(pb,'POKE_BALL')
  for _ in range(60): press(pb,'b',wait=40)
  pb.tick(300)
  if pb.memory[1,SYM['sBoxCount']]!=box0: break
check('catch with a full party goes to the PC box',len(party(pb))==6 and pb.memory[1,SYM["sBoxCount"]]==box0+1,f'party={len(party(pb))} box {box0}->{pb.memory[1,SYM["sBoxCount"]]}')
