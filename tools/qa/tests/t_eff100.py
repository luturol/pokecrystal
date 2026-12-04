import sys,io;sys.path.insert(0,sys.argv[1])
from callharness import *
from capture_lib import wild_battle
pb=base(); wild_battle(pb); buf=io.BytesIO(); pb.save_state(buf); P=new()
def fresh():
  buf.seek(0); P.load_state(buf); return P
res_out=[]
for rn in (255,254,100,0):
  for chance_pct,chance in (('100%',255),('30%',77)):
    p=fresh(); w(p,'hBattleTurn',0); w(p,'wLinkMode',3); m=p.memory
    for i in range(10): m[SYM['wLinkBattleRNs']+i]=rn
    w(p,'wLinkBattleRNCount',0); m[SYM['wPlayerMoveStruct']+6]=chance; m[SYM['wEnemySubStatus4']]=0
    r_=call(p,'BattleCommand_EffectChance',snap=(('wEffectFailed',1),),max_frames=5)
    ok=not r_['wEffectFailed'][0]; want=(chance==255) or rn<chance
    check(f'P1-BAT-007 effect chance {chance_pct} with random {rn}: '+('applies' if want else 'fails'),ok==want)
