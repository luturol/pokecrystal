from lib import *
def use_master_ball(pb,tag):
  # assumes battle intro text is on screen
  for _ in range(8): press(pb,'b',wait=40)
  press(pb,'down',wait=30); press(pb,'a',wait=90)   # PACK
  press(pb,'right',wait=40); press(pb,'a',wait=40); press(pb,'a',wait=40)  # Balls>Master>Use
  for _ in range(60): press(pb,'b',wait=40)       # text, decline nickname
  pb.tick(300); shot(pb,tag+'_caught')
