import sys;sys.path.insert(0,sys.argv[1])
from bag import *
R=[]
def rep(n,ok,d): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def money(pb): b=SYM['wMoney']; m=pb.memory; return m[b]<<16|m[b+1]<<8|m[b+2]
def setmoney(pb,v): b=SYM['wMoney']; m=pb.memory; m[b]=v>>16; m[b+1]=(v>>8)&255; m[b+2]=v&255
SHOP=['FIRE_STONE','WATER_STONE','THUNDERSTONE','LEAF_STONE','MOON_STONE','SUN_STONE','KINGS_ROCK','METAL_COAT','DRAGON_SCALE','UP_GRADE']
PRICE=[2100]*4+[3000]*2+[5000]*4
def enter_shop(pb,x=7):
  warp(pb,'GOLDENROD_DEPT_STORE_3F',x,3); press(pb,'up')
  press(pb,'a',wait=90)
  for _ in range(3 if x==7 else 1): pb.tick(60); press(pb,'a',wait=90)   # clerk text (new clerk only)
  press(pb,'a',wait=90)  # BUY
def buy(pb,idx,qty=1):
  for _ in range(idx): press(pb,'down',wait=12)
  press(pb,'a',wait=60)
  for _ in range(qty-1): press(pb,'up',wait=12)
  press(pb,'a',wait=90); press(pb,'a',wait=90); press(pb,'a',wait=120)
  for _ in range(idx): press(pb,'up',wait=12)
def leave(pb):
  for _ in range(8): press(pb,'b',wait=40)
def fresh(m=100000,items=[]):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_items(pb,items); setmoney(pb,m); return pb
# 1 every item once
pb=fresh(); enter_shop(pb); ok=True; det=[]
for i,it in enumerate(SHOP):
  m0=money(pb); buy(pb,i); d=m0-money(pb); c=count_item(pb,it); det.append(f'{it}:{d}/{c}')
  ok&= d==PRICE[i] and c==1
rep('all 10 items buyable at spec price',ok,' '.join(det)); shot(pb,'shop_list')
# 2 multiple copies
m0=money(pb); buy(pb,6,5); rep('buy 5x KINGS_ROCK',count_item(pb,'KINGS_ROCK')==6 and m0-money(pb)==25000,(count_item(pb,'KINGS_ROCK'),m0-money(pb)))
# 3 leave and come back
leave(pb); warp(pb,'GOLDENROD_DEPT_STORE_2F',13,3); enter_shop(pb); m0=money(pb); buy(pb,9,2)
rep('stock still available after leaving (2x UP_GRADE)',count_item(pb,'UP_GRADE')==3 and m0-money(pb)==10000,(count_item(pb,'UP_GRADE'),m0-money(pb)))
leave(pb)
# 4 insufficient funds
pb=fresh(1000); enter_shop(pb); buy(pb,4); shot(pb,'shop_nomoney')
rep('insufficient funds: no purchase',money(pb)==1000 and count_item(pb,'MOON_STONE')==0,(money(pb),count_item(pb,'MOON_STONE')))
leave(pb)
# 5 full items pocket (20 distinct)
filler=['POTION','ANTIDOTE','BURN_HEAL','ICE_HEAL','AWAKENING','PARLYZ_HEAL','FULL_HEAL','REVIVE','REPEL','ESCAPE_ROPE','X_ATTACK','X_DEFEND','X_SPEED','X_SPECIAL','ETHER','ELIXER','SUPER_POTION','HYPER_POTION','MAX_POTION','FULL_RESTORE']
pb=fresh(100000,[(f,1) for f in filler]); enter_shop(pb); buy(pb,9); shot(pb,'shop_full')
rep('full bag: no purchase, no charge',money(pb)==100000 and count_item(pb,'UP_GRADE')==0,(money(pb),count_item(pb,'UP_GRADE')))
leave(pb)
# 6 selling price (half) - check no buy/sell loop
pb=fresh(0,[('KINGS_ROCK',1),('MOON_STONE',1)])
warp(pb,'GOLDENROD_DEPT_STORE_3F',7,3); press(pb,'up'); press(pb,'a',wait=90)
for _ in range(3): pb.tick(60); press(pb,'a',wait=90)
press(pb,'down',wait=20); press(pb,'a',wait=90)   # SELL -> bag
press(pb,'a',wait=60); press(pb,'a',wait=90); shot(pb,'sell_offer'); press(pb,'a',wait=90); press(pb,'a',wait=90)
rep('sell KINGS_ROCK for 2500 (< 5000 buy)',money(pb)==2500 and count_item(pb,'KINGS_ROCK')==0,(money(pb),count_item(pb,'KINGS_ROCK')))
leave(pb)
# 7 original 3F vendor unchanged
pb=fresh(); enter_shop(pb,x=6); shot(pb,'orig3f'); m0=money(pb); buy(pb,0)
rep('original 3F clerk still sells X SPEED first',count_item(pb,'X_SPEED')==1,(m0-money(pb)))
print('TOTAL',sum(R),'/',len(R))
