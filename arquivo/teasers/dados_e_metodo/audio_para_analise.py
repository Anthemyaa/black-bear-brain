import sys,json,base64,io,wave,argparse
from pathlib import Path
sys.path.insert(0,r'C:\Users\Izabella Villar\Documents\Codex\2026-10-05\files-mentioned-by-the-user-1\work\asr-packages')
import av
p=argparse.ArgumentParser();p.add_argument('id');p.add_argument('--start',type=float,default=0);p.add_argument('--seconds',type=float,default=30);a=p.parse_args()
meta=json.loads((Path.cwd()/'work/video_refs'/(a.id+'.json')).read_text(encoding='utf-8'))
buffer=io.BytesIO()
with wave.open(buffer,'wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(16000)
 resampler=av.AudioResampler(format='s16',layout='mono',rate=16000)
 with av.open(meta['audio_file']) as media:
  for frame in media.decode(audio=0):
   t=float(frame.time or 0)
   if t<a.start:continue
   if t>=a.start+a.seconds:break
   for f in resampler.resample(frame):w.writeframes(f.to_ndarray().tobytes())
print(json.dumps({'url':'data:audio/wav;base64,'+base64.b64encode(buffer.getvalue()).decode()}))
