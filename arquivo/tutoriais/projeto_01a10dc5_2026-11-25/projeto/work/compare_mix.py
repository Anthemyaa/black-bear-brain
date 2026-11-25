import sys,pathlib,wave,json,time
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
import av,numpy as np
downloads=pathlib.Path(r'C:\Users\Izabella Villar\Downloads')
tracks=[('1-inocuo__.flac','inocuo__'),('2-anthemya.flac','anthemya'),('3-qmxhy2tczwfy.flac','qmxhy2tczwfy'),('4-blacksvks.flac','blacksvks'),('5-_lyingfromyou.flac','.lyingfromyou'),('6-censoreed_.flac','censoreed_')]
def flac_range(path,start,duration):
 first=int(start*48000);last=first+int(duration*48000);result=np.zeros(last-first,dtype=np.float32)
 with av.open(str(path)) as c:
  stream=c.streams.audio[0];c.seek(first,stream=stream,backward=True)
  for frame in c.decode(audio=0):
   pos=frame.pts
   if pos>=last:break
   a=frame.to_ndarray()
   a=a if frame.format.is_planar else a.reshape(-1,2).T
   a=a.astype(np.float32).mean(axis=0)/32768
   lo=max(first,pos);hi=min(last,pos+len(a))
   if hi>lo:result[lo-first:hi-first]=a[lo-pos:hi-pos]
 return result[::3]
starts=[5,150,340,800,1570,3070,3380,4000,5530,7270,7850,9810,10000,10300,11200]
duration=12
xs=[];ys=[];windows=[]
with wave.open(str(downloads/'5Dki2CljVot2.wav'),'rb') as w:
 for start in starts:
  w.setpos(int(start*48000));y=np.frombuffer(w.readframes(duration*48000),dtype='<i2').reshape(-1,2).astype(np.float32).mean(axis=1)[::3]/32768
  x=np.column_stack([flac_range(downloads/name,start,duration) for name,nick in tracks])
  coef=np.linalg.lstsq(x,y,rcond=None)[0];pred=x@coef
  rms=float(np.sqrt(np.mean(y*y)));error=float(np.sqrt(np.mean((pred-y)**2)))
  windows.append({'start':start,'coefficients':coef.tolist(),'rms':rms,'relative_residual':error/rms if rms else None})
  print('Window',start,'relative residual',round(error/rms,5) if rms else None,'gains',np.round(coef,3).tolist(),flush=True)
  xs.append(x);ys.append(y)
x=np.concatenate(xs);y=np.concatenate(ys)
coef=np.linalg.lstsq(x,y,rcond=None)[0];pred=x@coef
result={'source':'5Dki2CljVot2.wav','mix_duration_seconds':11385.6,'analysis':'Least-squares fit of the WAV mono waveform to original individual FLAC waveforms at identical timestamps, sampled in 15 windows of 12 seconds across the recording.','global_gain_by_speaker':dict(zip([n for p,n in tracks],coef.tolist())),'global_relative_residual':float(np.sqrt(np.mean((y-pred)**2))/np.sqrt(np.mean(y*y))),'global_correlation':float(np.corrcoef(y,pred)[0,1]),'windows':windows}
(root/'mix_comparison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('GLOBAL',result['global_relative_residual'],result['global_correlation'],result['global_gain_by_speaker'],flush=True)
