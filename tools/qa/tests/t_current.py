import sys;sys.path.insert(0,sys.argv[1])
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'t_surf.py')).read().split('# 1. Cerulean')[0])
pb=surfer(); w(pb,'wPlayerState',4); warp(pb,'SEAFOAM_ISLANDS_B3F',20,14); pb.tick(60); shot(pb,'cur0')
print('start',cur(pb),pos(pb),'state',r(pb,'wPlayerState'))
walk(pb,'down',3); pb.tick(400); shot(pb,'cur1')
ok=cur(pb)==MAPS['SEAFOAM_ISLANDS_B4F']
rep('B3F current drops a surfing player into B4F',ok and r(pb,'wPlayerState')==4,f'map={cur(pb)} pos={pos(pb)} state={r(pb,"wPlayerState")}')
walk(pb,'up',2); rep('can keep surfing in B4F',pos(pb)[1]<17,f'pos={pos(pb)}'); shot(pb,'cur2')
