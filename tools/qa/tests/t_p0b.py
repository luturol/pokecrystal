import sys;sys.path.insert(0,sys.argv[1])
from callharness import *
TAG=SUFFIX
# P0-002: ScriptCall with a full stack
pb=new(f'{OUT}/start.state'); m=pb.memory; s=SYM['wScriptStack']; z=SYM['wScriptStackSize']
nxt=s+15; orig=[m[nxt+i] for i in range(3)]
for i in range(3): m[nxt+i]=0xA5
m[z]=5
ok=call(pb,'ScriptCall',{'B':0x12,'D':0x34,'E':0x56})
check('P0-002 ScriptCall with 5 entries on the stack: nothing written past it',all(m[nxt+i]==0xA5 for i in range(3)) and m[z]==5,f'size={m[z]} bytes after={[hex(m[nxt+i]) for i in range(3)]}')
# normal nesting still works
pb=new(f'{OUT}/start.state'); m=pb.memory; m[z]=2
ok=call(pb,'ScriptCall',{'B':0x12,'D':0x34,'E':0x56})
check('P0-002 ScriptCall with room on the stack still calls the script',m[z]==3 and (m[SYM["wScriptPos"]]|m[SYM["wScriptPos"]+1]<<8)==0x3456 and m[SYM["wScriptBank"]]==0x12,f'size={m[z]}')
# P0-003: LoadSpriteGFX with a full wUsedSprites list (32 entries, no terminator)
pb=new(f'{OUT}/start.state'); m=pb.memory; u=SYM['wUsedSprites']
for i in range(32): m[u+2*i]=1; m[u+2*i+1]=0
after=u+64; orig=[m[after+i] for i in range(4)]
for i in range(4): m[after+i]=0x5A if i%2==0 else 0
ok=call(pb,'LoadSpriteGFX',{},max_frames=600)
check('P0-003 LoadSpriteGFX with 32 sprites: nothing written past the list',[m[after+i] for i in range(4)]==[0x5A,0,0x5A,0],[hex(m[after+i]) for i in range(4)])
