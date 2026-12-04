import sys;sys.path.insert(0,sys.argv[1])
exec(open(sys.argv[1]+'/battlelvl_setup.py').read().split("for i in range(120):")[0])
home=MAPS['ROUTE_32']; stable=0
for i in range(200):
  press(pb,'a',wait=40)
  ok=r(pb,'wBattleMode')==0 and (r(pb,'wMapGroup'),r(pb,'wMapNumber'))==home and 'evolving' not in screen_text(pb)
  stable=stable+1 if ok else 0
  if stable>=5: break
pb.tick(200); check('Kadabra reaching level 36 in battle evolves into Alakazam',mon(pb,0)[:2]==('ALAKAZAM',36),f'{mon(pb,0)[:2]} party={party(pb)}')
