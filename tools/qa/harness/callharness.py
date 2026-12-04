from jlib import *
BANKSYM={}
for l in open(SYMPATH):
  p=l.split()
  if len(p)==2 and ':' in p[0]:
    b,a=p[0].split(':'); BANKSYM[p[1]]=(int(b,16),int(a,16))
class Result(dict): pass
def call(pb,label,regs={},max_frames=120,snap=(),press_a=False,ei=False):
  """Run `label` as a subroutine. Registers and the RAM ranges in `snap`
  ((symbol, length) pairs) are captured at the instant it returns, before
  anything else runs. Returns a Result (empty if it never returned)."""
  bank,addr=label if isinstance(label,tuple) else BANKSYM[label]; ret_bank,ret=BANKSYM['Reset']
  res=Result()
  def hook(c):
    if res: return
    rf=pb.register_file
    for k in ('A','B','C','D','E','F','HL','SP'): res[k]=getattr(rf,k)
    for sym,n in snap: res[sym]=[pb.memory[SYM[sym]+i] for i in range(n)]
  pb.hook_register(ret_bank,ret,hook,None)
  rf=pb.register_file
  if bank: pb.memory[0x2000]=bank; pb.memory[SYM['hROMBank']]=bank
  rf.SP=rf.SP-2; pb.memory[rf.SP]=ret&0xff; pb.memory[rf.SP+1]=ret>>8
  for k,v in regs.items(): setattr(rf,k,v)
  if ei:
    st=SYM['wStringBuffer4']; pb.memory[st]=0xFB; pb.memory[st+1]=0xC3; pb.memory[st+2]=addr&255; pb.memory[st+3]=addr>>8; rf.PC=st
  else: rf.PC=addr
  for f in range(max_frames):
    if press_a and f%20==10: pb.button('a',3)
    pb.tick(1)
    if res: break
  pb.hook_deregister(ret_bank,ret)
  if not res:
    res['returned']=False
    for sym,n in snap: res[sym]=[pb.memory[SYM[sym]+i] for i in range(n)]
  return res
