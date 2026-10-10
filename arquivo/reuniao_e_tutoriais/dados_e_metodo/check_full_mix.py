import os,sys,pathlib,json,time
os.environ['OPENBLAS_NUM_THREADS']='1'
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
import numpy as np
from audio_blocks import blocks
downloads=pathlib.Path(r'C:\Users\Izabella Villar\Downloads')
tracks=[('1-inocuo__.flac','inocuo__'),('2-anthemya.flac','anthemya'),('3-qmxhy2tczwfy.flac','qmxhy2tczwfy'),('4-blacksvks.flac','blacksvks'),('5-_lyingfromyou.flac','.lyingfromyou'),('6-censoreed_.flac','censoreed_')]
sources=[iter(blocks(downloads/n,60)) for n,k in tracks]
windows=[];active_count=0;passed=0;errors=[];t=time.monotonic()
for offset,y in blocks(downloads/'5Dki2CljVot2.wav',60):
 cols=[]
 for gen in sources:
  item=next(gen,None)
  if item is None:a=np.zeros(len(y),dtype=np.float32)
  else:
   source_offset,a=item
   assert source_offset==offset
   a=a[:len(y)]
   if len(a)<len(y):a=np.pad(a,(0,len(y)-len(a)))
  cols.append(a)
 x=np.column_stack(cols)
 correlations=[];residuals=[]
 for start in range(0,len(y),32000):
  yy=y[start:start+32000:4];xx=x[start:start+32000:4]
  if len(yy)<32 or np.std(yy)<.0005:continue
  mask=np.abs(yy)<.96
  if mask.sum()<32:continue
  yy=yy[mask];xx=xx[mask]
  gain=np.linalg.lstsq(xx,yy,rcond=None)[0];pred=xx@gain
  denom=float(np.sqrt(np.mean(yy*yy)))
  error=float(np.sqrt(np.mean((yy-pred)**2))/denom) if denom else 0
  corr=float(np.corrcoef(yy,pred)[0,1]) if np.std(pred) else 0
  correlations.append(corr);residuals.append(error);active_count+=1;errors.append(error)
  passed+=corr>.9
 windows.append({'start_seconds':offset,'duration_seconds':len(y)/16000,'active_subwindows':len(correlations),'median_correlation':float(np.median(correlations)) if correlations else None,'median_relative_residual':float(np.median(residuals)) if residuals else None})
 if int(offset)%600==0:print('Compared through minute',round((offset+len(y)/16000)/60,1),'elapsed',round(time.monotonic()-t),flush=True)
result={'wav':'5Dki2CljVot2.wav','wav_duration_seconds':offset+len(y)/16000,'full_wav_read':True,'individual_sources':[n for n,k in tracks],'method':'Continuous full-recording comparison at shared timestamps: WAV waveform fitted to all six FLAC waveforms in two-second windows, excluding saturation. Silent windows have no identifiable voice. Gain can vary; this verifies timing/content correspondence, not a verbatim human transcription.','active_windows':active_count,'correlation_above_0_9':passed,'fraction_above_0_9':passed/active_count,'median_relative_residual':float(np.median(errors)),'windows':windows}
(root/'full_mix_check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('FINISHED',active_count,passed,round(passed/active_count,5),round(float(np.median(errors)),5),flush=True)
