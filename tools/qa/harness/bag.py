from lib import *
def screen_text(pb):
  m=pb.memory;b=SYM['wTilemap'];s=''
  for y in range(18):
    for x in range(20):
      c=m[b+y*20+x]
      s+=chr(c-0x80+65) if 0x80<=c<=0x99 else chr(c-0xa0+97) if 0xa0<=c<=0xb9 else ' '
    s+='\n'
  return s
def open_pack(pb):
  w(pb,'wItemsPocketCursor',0); w(pb,'wItemsPocketScrollPosition',0); w(pb,'wPartyMenuCursor',1)
  press(pb,'start',wait=40)
  for _ in range(8):
    m=pb.memory;b=SYM['wTilemap'];t=screen_text(pb).split('\n')
    y=next(i for i,l in enumerate(t) if 'PACK' in l); x=t[y].index('PACK')
    if m[b+y*20+x-1]==0xed: break
    press(pb,'down',wait=10)
  press(pb,'a',wait=60)
def use_item(pb,idx,slot,tag=None,cancel=False,log=False,link=0):
  open_pack(pb)
  for _ in range(idx): press(pb,'down',wait=10)
  press(pb,'a',wait=30); press(pb,'a',wait=60)  # item > USE
  for _ in range(slot): press(pb,'down',wait=10)
  if tag: shot(pb,tag+'_party')
  if link: w(pb,'wLinkMode',link)
  press(pb,'a',wait=90)
  for i in range(80):
    t=screen_text(pb)
    if log: print(i,repr(t.replace('\n','|')[:400]))
    if 'POCKET' in t or 'Use on which' in t or 'Use on' in t: break
    if tag and i==6: shot(pb,tag+'_mid')
    if cancel and 'evolving' in t: pb.button('b',30); pb.tick(60); continue
    press(pb,'a',wait=40)
  if link: w(pb,'wLinkMode',0)
  for _ in range(6): press(pb,'b',wait=30)
  if tag: shot(pb,tag+'_end')
