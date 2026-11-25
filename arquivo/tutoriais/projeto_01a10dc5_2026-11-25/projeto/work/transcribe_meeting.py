import os,sys,pathlib,json,time,dataclasses,traceback
ROOT=pathlib.Path(__file__).resolve().parent
os.environ['OMP_NUM_THREADS']='4'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['HF_HOME']=str(ROOT/'hf-cache')
sys.path.insert(0,str(ROOT/'asr-packages'))
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel,BatchedInferencePipeline
from audio_blocks import blocks
TRACKS=[('1-inocuo__.flac','inocuo__'),('2-anthemya.flac','anthemya'),('3-qmxhy2tczwfy.flac','qmxhy2tczwfy'),('4-blacksvks.flac','blacksvks'),('5-_lyingfromyou.flac','.lyingfromyou'),('6-censoreed_.flac','censoreed_')]
state_path=ROOT/'progress.json'
state=json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else {'model':'large-v3-turbo','tracks':{},'started_at':time.time(),'status':'running'}
def save_state():
 state['updated_at']=time.time();state_path.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print('Loading transcription model',flush=True)
model=WhisperModel(str(ROOT/'model-turbo'),device='cpu',compute_type='int8',cpu_threads=4)
pipeline=BatchedInferencePipeline(model)
for filename,speaker in TRACKS:
 output=ROOT/(filename+'.jsonl')
 track=state['tracks'].setdefault(speaker,{'completed_blocks':0,'segments':0,'speech_seconds':0,'status':'running','source':filename})
 if track['status']=='complete':continue
 print('TRACK',speaker,flush=True)
 started=time.monotonic()
 for index,(offset,audio) in enumerate(blocks(pathlib.Path(r'C:\Users\Izabella Villar\Downloads')/filename,600)):
  if index<track['completed_blocks']:continue
  duration=len(audio)/16000
  t=time.monotonic()
  segments,info=pipeline.transcribe(audio,language='pt',beam_size=3,batch_size=4,word_timestamps=True,vad_filter=True,vad_parameters={'min_silence_duration_ms':600,'speech_pad_ms':350,'threshold':0.5},initial_prompt='Conversa informal em português brasileiro sobre eventos e a próxima temporada do servidor Black Bear.')
  n=0
  with output.open('a',encoding='utf-8') as f:
   for seg in segments:
    d=dataclasses.asdict(seg)
    d.update({'speaker':speaker,'source':filename,'block':index,'offset':offset})
    d['start']+=offset;d['end']+=offset
    for w in d['words'] or []:w['start']+=offset;w['end']+=offset
    probs=[w['probability'] for w in d['words'] or []]
    d['mean_word_probability']=sum(probs)/len(probs) if probs else None
    d['review_required']=d['avg_logprob']<-.75 or d['compression_ratio']>2.4 or (probs and d['mean_word_probability']<.65)
    d['unintelligible']=d['avg_logprob']<-1.3 or (probs and d['mean_word_probability']<.35) or (d['no_speech_prob']>.6 and d['avg_logprob']<-1)
    f.write(json.dumps(d,ensure_ascii=False,default=lambda x:x.item())+'\n');f.flush();n+=1
  track['completed_blocks']=index+1;track['segments']+=n
  track['speech_seconds']+=float(info.duration_after_vad);track['audio_processed_until']=offset+duration
  save_state()
  print('BLOCK',speaker,index+1,'audio_until',round(offset+duration),'speech',round(info.duration_after_vad),'segments',n,'elapsed',round(time.monotonic()-t),flush=True)
 track['status']='complete';track['processing_seconds']=round(time.monotonic()-started,1);save_state()
 print('COMPLETE',speaker,track['segments'],'segments',flush=True)
state['status']='complete';save_state();print('ALL TRACKS COMPLETE',flush=True)
