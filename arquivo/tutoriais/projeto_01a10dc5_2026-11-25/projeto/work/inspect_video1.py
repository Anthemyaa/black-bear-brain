import sys,pathlib,json
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
import av
from PIL import Image,ImageDraw
folder=root/'video1_frames';folder.mkdir(exist_ok=True)
path=r'C:\Users\Izabella Villar\Downloads\1.mp4'
times=[0,120,300,600,900,1200,1500,1800,2100,2400,2700]
thumbs=[]
with av.open(path) as c:
 s=c.streams.video[0]
 for t in times:
  c.seek(int(t/s.time_base),stream=s,backward=True)
  for frame in c.decode(video=0):
   if float(frame.pts*frame.time_base)+.001>=t:
    im=frame.to_image();im.save(folder/f'{t:05d}.png')
    thumb=im.copy();thumb.thumbnail((480,270))
    tile=Image.new('RGB',(480,294),'#101010');tile.paste(thumb,(0,24))
    ImageDraw.Draw(tile).text((8,5),f'Video 1: {t//60:02d}:{t%60:02d}',fill='white')
    thumbs.append(tile);break
sheet=Image.new('RGB',(1440,1176),'#202020')
for i,tile in enumerate(thumbs):sheet.paste(tile,((i%3)*480,(i//3)*294))
sheet.save(folder/'overview.jpg',quality=92)
print('Saved',len(thumbs),'frames and overview',flush=True)
