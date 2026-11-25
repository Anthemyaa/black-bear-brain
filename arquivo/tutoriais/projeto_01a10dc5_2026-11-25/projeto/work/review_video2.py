import os,sys,pathlib,json
os.environ['OPENBLAS_NUM_THREADS']='1'
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
import av,numpy as np
from PIL import Image,ImageDraw
path=r'C:\Users\Izabella Villar\Downloads\2.mp4'
with av.open(path) as c:
 duration=float(c.duration/av.time_base)
 metadata={'file':'2.mp4','size_bytes':pathlib.Path(path).stat().st_size,'duration_seconds':duration,'streams':[{'type':s.type,'codec':s.codec_context.name,'duration_seconds':float(s.duration*s.time_base) if s.duration is not None else None,'start_seconds':float(s.start_time*s.time_base) if s.start_time is not None else None,'sample_rate':s.codec_context.sample_rate if s.type=='audio' else None,'width':s.codec_context.width if s.type=='video' else None,'height':s.codec_context.height if s.type=='video' else None} for s in c.streams]}
if sys.argv[1]=='frames':
 (root/'video2_metadata.json').write_text(json.dumps(metadata,indent=2),encoding='utf-8');print('METADATA',json.dumps(metadata),flush=True)
 folder=root/'video2_frames';folder.mkdir(exist_ok=True);tiles=[]
 times=list(range(0,int(duration),30))
 with av.open(path) as c:
  s=c.streams.video[0]
  for t in times:
   c.seek(int(t/s.time_base),stream=s,backward=True)
   for f in c.decode(video=0):
    if float(f.pts*f.time_base)+.001>=t:
     im=f.to_image();im.save(folder/f'{t:05d}.png');im.thumbnail((480,270));tile=Image.new('RGB',(480,294),'#101010');tile.paste(im,(0,24));ImageDraw.Draw(tile).text((8,5),f'{t//60:02d}:{t%60:02d}',fill='white');tiles.append(tile);break
 for start in range(0,len(tiles),24):
  sh=Image.new('RGB',(1920,1764),'#202020')
  for i,tile in enumerate(tiles[start:start+24]):sh.paste(tile,((i%4)*480,(i//4)*294))
  sh.save(folder/f'sequence{start//24+1}.jpg',quality=93)
 print('FRAMES',len(tiles),'LAST',times[-1],flush=True)
else:
 ref=np.load(root/'wav_log_envelope.npy');length=len(ref);ps=np.concatenate(([0],np.cumsum(ref)));ps2=np.concatenate(([0],np.cumsum(ref*ref)))
 def logenv(a,sr):
  size=sr//50;n=len(a)//size;a=a[:n*size].reshape(n,size);return np.log(.0001+np.sqrt(np.mean(a*a,axis=1))).astype(np.float64)
 def audio_range(start,seconds):
  sr=48000;first=int(start*sr);last=first+int(seconds*sr);a=np.zeros(last-first,dtype=np.float32)
  with av.open(path) as c:
   s=c.streams.audio[0];assert s.codec_context.sample_rate==sr;c.seek(int(start/s.time_base),stream=s,backward=True)
   for f in c.decode(audio=0):
    pos=round(float(f.pts*f.time_base)*sr)
    if pos>=last:break
    values=f.to_ndarray();values=values if f.format.is_planar else values.reshape(-1,2).T;values=values.astype(np.float32).mean(axis=0)
    if f.format.name.startswith('s16'):values/=32768
    lo=max(first,pos);hi=min(last,pos+len(values))
    if hi>lo:a[lo-first:hi-first]=values[lo-pos:hi-pos]
  return a
 anchors=[]
 for start in sorted(set([10,int(duration*.15),int(duration*.35),int(duration*.6),int(duration*.8),int(duration)-40])):
  target=logenv(audio_range(start,30),48000);target-=target.mean();m=len(target);n=1<<(length+m-1).bit_length();cross=np.fft.irfft(np.fft.rfft(ref,n)*np.conj(np.fft.rfft(target,n)),n)[:length-m+1];sums=ps[m:]-ps[:-m];sum2=ps2[m:]-ps2[:-m];std=np.sqrt(np.maximum(sum2-sums*sums/m,1e-12));scores=cross/(std*np.linalg.norm(target));best=int(np.argmax(scores));reference=best/50
  a={'video_start_seconds':start,'recording_start_seconds':reference,'offset_seconds':reference-start,'envelope_correlation':float(scores[best])};anchors.append(a);print('ANCHOR',json.dumps(a),flush=True)
 result={'video':'2.mp4','video_duration_seconds':duration,'anchors':anchors,'median_offset_seconds':float(np.median([a['offset_seconds'] for a in anchors])),'offset_spread_seconds':float(np.ptp([a['offset_seconds'] for a in anchors])),'method':'Matching log-RMS audio envelopes at 50 Hz against the mixed WAV, in six 30-second anchors distributed through video.'}
 (root/'video2_sync.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('SYNC',result['median_offset_seconds'],result['offset_spread_seconds'],flush=True)
