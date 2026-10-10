import os,sys,pathlib,wave,json,time,dataclasses
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='4'
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root/'asr-packages'))
sys.stdout.reconfigure(encoding='utf-8')
import av,numpy as np
from faster_whisper import WhisperModel,BatchedInferencePipeline
clips=[('registro_da_tela',3570,3645),('debate_claim',5450,5650),('claim_recaptulado',8390,8475),('gravacao_edicao',9030,9190),('convite_adm',9770,10120),('coordenacao_materiais',10120,10550)]
path=root/'mix_audit.json'
result=json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'source':'5Dki2CljVot2.wav','method':'Targeted automatic ASR of mixed recording; original individual tracks remain authoritative for participant labels. This is not a complete human listening review or a full second transcription of the WAV.','clips':[]}
done={c['name'] for c in result['clips']}
print('Loading model for mixed-context audit',flush=True)
model=WhisperModel(str(root/'model-turbo'),device='cpu',compute_type='int8',cpu_threads=4)
with wave.open(r'C:\Users\Izabella Villar\Downloads\5Dki2CljVot2.wav','rb') as w:
 for name,start,end in clips:
  if name in done:continue
  t=time.monotonic();print('AUDIT',name,start,end,flush=True)
  w.setpos(start*48000);raw=w.readframes((end-start)*48000)
  frame=av.AudioFrame.from_ndarray(np.frombuffer(raw,dtype='<i2').reshape(1,-1),format='s16',layout='stereo')
  frame.sample_rate=48000
  resampler=av.AudioResampler(format='s16',layout='mono',rate=16000)
  arrays=[f.to_ndarray().reshape(-1) for f in resampler.resample(frame)+resampler.resample(None)]
  audio=np.concatenate(arrays).astype(np.float32)/32768
  pipeline=BatchedInferencePipeline(model)
  segments,info=pipeline.transcribe(audio,language='pt',beam_size=5,batch_size=4,word_timestamps=True,vad_filter=True,vad_parameters={'min_silence_duration_ms':550,'speech_pad_ms':350},initial_prompt='Reunião em português brasileiro da equipe Black Bear sobre a próxima temporada do servidor de DayZ.')
  out=[]
  for s in segments:
   d=dataclasses.asdict(s);d['start']+=start;d['end']+=start
   for word in d['words'] or []:word['start']+=start;word['end']+=start
   out.append(d)
  result['clips'].append({'name':name,'start':start,'end':end,'speech_detected_seconds':float(info.duration_after_vad),'segments':out})
  path.write_text(json.dumps(result,ensure_ascii=False,indent=2,default=lambda x:x.item()),encoding='utf-8')
  print('COMPLETE',name,len(out),'segments','elapsed',round(time.monotonic()-t),flush=True)
print('AUDIT COMPLETE',flush=True)
