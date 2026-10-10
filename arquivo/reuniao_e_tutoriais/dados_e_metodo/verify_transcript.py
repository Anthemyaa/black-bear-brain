import pathlib,json,collections,sys
root=pathlib.Path(__file__).resolve().parent
out=root.parent/'outputs'
sys.path.insert(0,str(root/'asr-packages'))
import av
state=json.loads((root/'progress.json').read_text(encoding='utf-8'))
assert state['status']=='complete'
assert len(state['tracks'])==6
coverage=[]
for nick,t in state['tracks'].items():
 assert t['status']=='complete'
 p=pathlib.Path(r'C:\Users\Izabella Villar\Downloads')/t['source']
 with p.open('rb') as f:
  assert f.read(4)==b'fLaC'
  h=f.read(4);b=f.read(int.from_bytes(h[1:],'big'))
 n=int.from_bytes(b[10:18],'big');sr=n>>44;samples=n&((1<<36)-1)
 duration=samples/sr
 decoded_duration=duration
 if abs(duration-t['audio_processed_until'])>=.002:
  decoded_samples=0;last=None
  with av.open(str(p)) as c:
   for frame in c.decode(audio=0):decoded_samples+=frame.samples;last=frame
  decoded_duration=decoded_samples/sr
  assert last.pts+last.samples==decoded_samples,'Unexpected timeline gap'
 assert abs(decoded_duration-t['audio_processed_until'])<.002,(nick,decoded_duration,t['audio_processed_until'])
 coverage.append({'speaker':nick,'source':t['source'],'declared_duration_seconds':round(duration,6),'decoded_duration_seconds':round(decoded_duration,6),'processed_seconds':round(t['audio_processed_until'],6),'declared_minus_decoded_seconds':round(duration-decoded_duration,6),'blocks':t['completed_blocks']})
data=json.loads((out/'Black_Bear_transcricao_dados.json').read_text(encoding='utf-8'))
segments=data['segments'];raw=data['raw_model_segments']
assert len({s['speaker'] for s in raw})==6
assert all(s['source']==state['tracks'][s['speaker']]['source'] for s in raw)
assert all(a['start']<=b['start'] for a,b in zip(segments,segments[1:]))
for s in segments:
 assert s['start']>=0 and s['end']>=s['start']
 assert s['end']<=state['tracks'][s['speaker']]['audio_processed_until']+.5,(s['speaker'],s['end'])
by_speaker=collections.Counter(s['speaker'] for s in segments)
for name in ['Black_Bear_transcricao_cronologica.txt','Black_Bear_transcricao_por_participante.txt']:
 text=(out/name).read_text(encoding='utf-8-sig')
 assert text.startswith('ESTADO: COMPLETA')
 assert 'ESTADO: PARCIAL' not in text
 for nick in state['tracks']:assert nick in text
summary={'status':'verified','coverage':coverage,'raw_segments':len(raw),'transcript_fragments':len(segments),'fragments_by_speaker':dict(by_speaker),'review_marked':sum(bool(s['review_required']) for s in segments),'no_reliable_text':sum(bool(s['unintelligible']) for s in segments)}
(root/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
