import os,sys,pathlib,json,time
os.environ['OPENBLAS_NUM_THREADS']='1'
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
import av,numpy as np
from audio_blocks import blocks
def log_envelope(a,sr):
 size=sr//50;n=len(a)//size
 a=a[:n*size].reshape(n,size)
 return np.log(.0001+np.sqrt(np.mean(a*a,axis=1))).astype(np.float64)
cache=root/'wav_log_envelope.npy'
if cache.exists():ref=np.load(cache)
else:
 parts=[]
 for offset,audio in blocks(r'C:\Users\Izabella Villar\Downloads\5Dki2CljVot2.wav',60):
  parts.append(log_envelope(audio,16000))
 ref=np.concatenate(parts);np.save(cache,ref)
 print('Reference envelope ready',len(ref),flush=True)
def video_audio_range(start,seconds):
 first=int(start*48000);last=first+int(seconds*48000)
 a=np.zeros(last-first,dtype=np.float32)
 with av.open(r'C:\Users\Izabella Villar\Downloads\1.mp4') as c:
  stream=c.streams.audio[0];c.seek(first,stream=stream,backward=True)
  for frame in c.decode(audio=0):
   pos=round(float(frame.pts*frame.time_base)*48000)
   if pos>=last:break
   values=frame.to_ndarray()
   values=values if frame.format.is_planar else values.reshape(-1,2).T
   values=values.astype(np.float32).mean(axis=0)
   if frame.format.name.startswith('s16'):values/=32768
   lo=max(first,pos);hi=min(last,pos+len(values))
   if hi>lo:a[lo-first:hi-first]=values[lo-pos:hi-pos]
 return a
length=len(ref);ps=np.concatenate(([0],np.cumsum(ref)));ps2=np.concatenate(([0],np.cumsum(ref*ref)))
anchors=[]
for start in [120,600,1600,2500]:
 target=log_envelope(video_audio_range(start,30),48000);target-=target.mean()
 m=len(target);n=1<<(length+m-1).bit_length()
 cross=np.fft.irfft(np.fft.rfft(ref,n)*np.conj(np.fft.rfft(target,n)),n)[:length-m+1]
 sums=ps[m:]-ps[:-m];sum2=ps2[m:]-ps2[:-m]
 std=np.sqrt(np.maximum(sum2-sums*sums/m,1e-12))
 scores=cross/(std*np.linalg.norm(target))
 best=int(np.argmax(scores));reference=best/50
 anchor={'video_start_seconds':start,'recording_start_seconds':reference,'offset_seconds':reference-start,'envelope_correlation':float(scores[best])}
 anchors.append(anchor);print('ANCHOR',json.dumps(anchor),flush=True)
result={'video':'1.mp4','video_duration_seconds':2741.140189,'anchors':anchors,'median_offset_seconds':float(np.median([a['offset_seconds'] for a in anchors])),'offset_spread_seconds':float(np.ptp([a['offset_seconds'] for a in anchors])),'method':'Matching log-RMS audio envelopes at 50 Hz against the mixed WAV, in four 30-second anchors distributed through video.'}
(root/'video1_sync.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('SYNC',result['median_offset_seconds'],result['offset_spread_seconds'],flush=True)
