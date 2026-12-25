# Phase 1.11.14: every trainer placed in a map is fought once to the end, by a
# team five levels above its strongest Pokemon. Finds parties that crash the game
# or battles that never end; how hard they are is measured by the benchmarks.
# Usage: t_all_trainers.py <harness> PART/PARTS   (slow)
import sys;sys.path.insert(0,sys.argv[1])
from bench import *
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
part,parts=map(int,sys.argv[2].split('/')); used=set()
for f in os.listdir(f'{ROOT}/maps'):
  if f.endswith('.asm'):
    for c,t in re.findall(r'^\s*(?:trainer|loadtrainer) (\w+), (\w+)',open(f'{ROOT}/maps/{f}').read(),re.M):
      if t in J.IDS.get(c,[]) and t!='CAL2': used.add((c,t))   # CAL2 is read from the Mystery Gift data
TEAMS_=[['FERALIGATR','AMPHAROS','ESPEON','MACHAMP','PIDGEOT','VILEPLUME'],['TYPHLOSION','LAPRAS','ALAKAZAM','HERACROSS','DONPHAN','GENGAR']]
open_=[]; lost=[]; mine=sorted(used)[part-1::parts]
for k,t in enumerate(mine):
  L=min(100,J.ace(t)+5); x=bench(t,[(s,L) for s in TEAMS_[k%2]],k%7,'matchup',8,kanto=8)
  if x['win'] is None: open_.append(t)
  elif not x['win']: lost.append(t)
check(f'trainers {part}/{parts}: every battle ran to an end',mine and not open_,f'{len(mine)} of {len(used)} trainers; not finished: {open_}; lost: {lost}')
