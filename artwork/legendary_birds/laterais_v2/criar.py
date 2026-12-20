from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops
import runpy, subprocess, json
root=Path('/Users/rafael/Documents/Projects/pokecrystal'); out=root/'artwork/legendary_birds/laterais_v2'
helper=runpy.run_path(str(root/'artwork/articuno/build.py'),run_name='helpers')
values={'.':255,'o':170,'x':85,'#':0}
# Each literal represents one pixel. Body, face and tail are shared between
# frames; only wing pixels differ. Perspective follows the Moltres preview.
art=[
'......#.#.#.....','......#o#o#.....','......#oo##.....','###...#oox#..###','ooo#..#o#ox##ooo','xxoo#.#o.#xxx#ox','xoooo#.#oo###oox','xxoxoo##o##ooxxx','.xxxoxooo#oxoxx.','...xxxxooo#xxx..','....x#oooo#x....','.....#xooo#.....','.###..#xo#......','#ooo######......','#oxoo#x#x#......','.#oooo####......']
art2=art.copy();art2[3]='......#oox#.....';art2[4]='......#o#ox##...';art2[5]='......#o.#xxx#..';art2[6]='.......#oo###...';art2[7]='.....xx#o###....';art2[8]='...xxoooo#xo#...';art2[9]='..xooo#ooo#o#...';art2[10]='.xxoo#oooo#oo#..'
zap=[
'....#.#.#.......','.....#o#o#......','......#o##x.....','##.#...#oo#.#.##','ooo#..#o#ox##ooo','xxoo#.#o.#xxx#ox','xoooo#.#oo###oox','xxoxoo##o##ooxxx','.xxxoxooo#oxoxx.','...xxxxooo#xxx..','....x#oooo#x....','.#x#.#xooo#.....','#ox#..#xo#......','.#x######.......','#x#..#x#x#......','.#...####.......']
zap[4]='o#o#..#o#ox###oo';zap[8]='#x#xoxooo#oxo#x.';zap2=zap.copy();zap2[3]='.......#oo#.....';zap2[4]='......#o#ox###..';zap2[5]='......#o.#xxx#..';zap2[6]='.......#oo###...';zap2[7]='.....xx#o###....';zap2[8]='...xxoooo#xo#...';zap2[9]='..xooo#ooo#o#...';zap2[10]='.xxoo#oooo#oo#..'
images=[]
for name,frames in [('articuno',[art,art2]),('zapdos',[zap,zap2])]:
 im=Image.new('L',(16,32),255)
 for f,rows in enumerate(frames):
  assert len(rows)==16
  for y,row in enumerate(rows):
   assert len(row)==16,(name,y,row,len(row))
   for x,c in enumerate(row):im.putpixel((x,y+16*f),values[c])
 assert set(im.getdata())=={0,85,170,255}
 assert im.crop((6,0,11,3)).tobytes()==im.crop((6,16,11,19)).tobytes()
 assert im.crop((5,11,10,16)).tobytes()==im.crop((5,27,10,32)).tobytes()
 path=out/(name+'.png');helper['save_2bit_grayscale'](im,path)
 target=str(path.with_suffix('.2bpp').relative_to(root));subprocess.run(['make',target],cwd=root,check=True)
 data=path.with_suffix('.2bpp').read_bytes();assert len(data)==128
 assert ImageChops.difference(im,helper['decode_2bpp'](data,16,32)).getbbox() is None
 images.append((name.capitalize(),im))
images.append(('Moltres',Image.open(root/'artwork/moltres/v3/moltres.png').convert('L')))
canvas=Image.new('RGB',(900,640),'#e8e8e8');draw=ImageDraw.Draw(canvas);font=ImageFont.load_default(size=18);animation=[Image.new('RGB',(900,310),'#e8e8e8') for _ in range(2)]
for i,(name,im) in enumerate(images):
 x=20+i*295;draw.text((x,8),name,font=font,fill='black')
 for f in range(2):
  frame=im.crop((0,f*16,16,f*16+16)).resize((256,256),Image.Resampling.NEAREST);canvas.paste(frame,(x,40+280*f));animation[f].paste(frame,(x,40));ImageDraw.Draw(animation[f]).text((x,8),name,font=font,fill='black')
canvas.save(out/'comparacao.png');animation[0].save(out/'animacao.gif',save_all=True,append_images=animation[1:],duration=200,loop=0,optimize=False)
(out/'validacao.json').write_text(json.dumps({'dimensoes':[16,32],'quadros':[16,16],'tons':[0,85,170,255],'cabeca_e_base_alinhadas':True,'conversao_2bpp_bytes':128,'conversao_exata':True,'testado_no_jogo':False,'integrado':False},indent=2)+'\n')
