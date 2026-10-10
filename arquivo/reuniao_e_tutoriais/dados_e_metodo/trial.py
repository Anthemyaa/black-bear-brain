import sys,pathlib,time,json
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'asr-packages'))
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel, BatchedInferencePipeline
from audio_blocks import blocks
t=time.monotonic()
print('Loading model',flush=True)
folder=sys.argv[2] if len(sys.argv)>2 else 'model-small'
model=WhisperModel(str(ROOT/folder),device='cpu',compute_type='int8',cpu_threads=4)
pipeline=BatchedInferencePipeline(model)
print('Decoding audio',flush=True)
path=sys.argv[1] if len(sys.argv)>1 else r'C:\Users\Izabella Villar\Downloads\1-inocuo__.flac'
offset,audio=next(blocks(path,600))
print('Decoded',len(audio)/16000,'seconds, elapsed',time.monotonic()-t,flush=True)
t=time.monotonic()
segments,info=model.transcribe(audio,language='pt',beam_size=5,condition_on_previous_text=False,word_timestamps=True,vad_filter=True,vad_parameters={'min_silence_duration_ms':650,'speech_pad_ms':300},initial_prompt='Conversa em português brasileiro sobre eventos e a próxima temporada do servidor Black Bear.')
out=[]
for s in segments:
 d=s._asdict();out.append(d)
 print(f'{s.start:.1f}-{s.end:.1f} {s.text}',flush=True)
(ROOT/'trial.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('Done. Seconds:',round(time.monotonic()-t,2),'speech seconds',info.duration_after_vad,flush=True)
