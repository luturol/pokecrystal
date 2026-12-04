# Helpers for scripted legendary encounters (setup, encounter, finish, again).
from catch import *
def setup(mapc,x,y,ev=None):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb)
  if ev: setevent(pb,ev)
  warp(pb,mapc,x,y); press(pb,'up'); return pb
def encounter(pb):
  ok=until_battle(pb); pb.tick(900); return ok,enemy(pb)
def finish(pb,action):
  for _ in range(80):
    if not r(pb,'wBattleMode'): break
    for _ in range(3): press(pb,'b',wait=30)
    if action=='run': press(pb,'down',wait=10); press(pb,'right',wait=10); press(pb,'a',wait=60)
    else: press(pb,'a',wait=30); press(pb,'a',wait=200)   # FIGHT > TACKLE
  pb.tick(400)
  for _ in range(10): press(pb,'b',wait=30)
def again(pb,mapc,x,y):
  warp(pb,mapc,x,y); press(pb,'up'); ok=until_battle(pb,30); pb.tick(600); return ok,enemy(pb) if ok else None
