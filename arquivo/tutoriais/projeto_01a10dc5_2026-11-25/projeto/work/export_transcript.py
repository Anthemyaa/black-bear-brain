import pathlib,json,datetime,collections,sys
ROOT=pathlib.Path(__file__).resolve().parent
OUT=ROOT.parent/'outputs';OUT.mkdir(exist_ok=True)
state=json.loads((ROOT/'progress.json').read_text(encoding='utf-8'))
assert state['status']=='complete' or '--partial' in sys.argv,'Transcription is not complete yet'
segments=[]
for path in ROOT.glob('*.flac.jsonl'):
 segments.extend(json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip())
# Block checkpoints make restarting possible. Preserve one copy of each recognized segment.
unique={}
for s in segments:
 key=(s['speaker'],s['block'],round(s['start'],3),round(s['end'],3),s['text'])
 unique[key]=s
raw_segments=sorted(unique.values(),key=lambda s:(s['start'],s['end'],s['speaker']))
def split_turns(s):
 words=s.get('words') or []
 if not words:return [s]
 groups=[];group=[]
 for w in words:
  if group and (w['start']-group[-1]['end']>1.4 or (group[-1]['word'].rstrip().endswith(('.', '?', '!')) and group[-1]['end']-group[0]['start']>8)):
   groups.append(group);group=[]
  group.append(w)
 if group:groups.append(group)
 out=[]
 for group in groups:
  d=dict(s);d['start']=group[0]['start'];d['end']=group[-1]['end']
  d['text']=''.join(w['word'] for w in group).strip();d['words']=group
  mean=sum(w['probability'] for w in group)/len(group);d['mean_word_probability']=mean
  d['review_required']=bool(s['review_required'] or mean<.65 or any(w['end']-w['start']>3 for w in group))
  d['unintelligible']=bool(s['unintelligible'] or mean<.35 or not any(c.isalnum() for c in d['text']))
  out.append(d)
 return out
segments=sorted([part for s in raw_segments for part in split_turns(s)],key=lambda s:(s['start'],s['end'],s['speaker']))
def timestamp(t):
 n=int(max(t,0));return f'{n//3600:02d}:{(n%3600)//60:02d}:{n%60:02d}'
def display(s):
 if s['unintelligible']:return '[trecho não reconhecido com segurança — conferir áudio]'
 return s['text'].strip()+(' [conferir áudio]' if s['review_required'] else '')
status_line='ESTADO: COMPLETA — seis faixas processadas.\n' if state['status']=='complete' else 'ESTADO: PARCIAL — processamento em andamento. Faixas concluídas: '+', '.join(n for n,t in state['tracks'].items() if t['status']=='complete')+'.\n'
alignment='A lista cronológica usa o início comum das faixas do export; a correspondência de horários foi conferida tecnicamente contra todo o WAV único na extensão compartilhada.' if (ROOT/'full_mix_check.json').exists() else 'A lista cronológica supõe que as faixas do mesmo export começam no mesmo ponto; não houve validação manual da sincronização.'
header=status_line+'''TRANSCRIÇÃO AUTOMÁTICA — BLACK BEAR
Gravação de 05/10/2026. Início informado no export: 13:30:25 (Brasília).
Participantes: inocuo__, anthemya, qmxhy2tczwfy, blacksvks, .lyingfromyou, censoreed_.

COMO LER
Horários relativos ao início de cada FLAC, no formato HH:MM:SS. ALIGNMENT_NOTE Os intervalos podem se sobrepor quando há falas simultâneas. A transcrição foi produzida por reconhecimento automático em português, com identificação de participante pelo arquivo individual. Não foi integralmente revisada por escuta humana. Gírias, nomes próprios, termos do jogo e falas baixas podem conter erros mesmo sem marca.
[conferir áudio]: o reconhecimento apresentou sinais automáticos de incerteza.
[trecho não reconhecido com segurança — conferir áudio]: há um trecho detectado, mas o texto reconhecido não é confiável o suficiente para atribuí-lo ao participante. O resultado bruto foi preservado no arquivo JSON.
Intervalos sem fala detectada não aparecem. O detector automático também pode omitir fala baixa ou pouco clara.

'''
header=header.replace('ALIGNMENT_NOTE',alignment)
lines=[header,'FALAS EM ORDEM CRONOLÓGICA\n']
for s in segments:lines.append(f"[{timestamp(s['start'])}–{timestamp(s['end'])}] {s['speaker']}: {display(s)}")
(OUT/'Black_Bear_transcricao_cronologica.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8-sig')
lines=[header,'FALAS SEPARADAS POR PARTICIPANTE\n']
for speaker in state['tracks']:
 lines.extend(['\n'+'='*60,speaker,'='*60])
 for s in segments:
  if s['speaker']==speaker:lines.append(f"[{timestamp(s['start'])}–{timestamp(s['end'])}] {display(s)}")
(OUT/'Black_Bear_transcricao_por_participante.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8-sig')
data={'recording_id':'5Dki2CljVot2','recording_start_utc':'2026-10-05T16:30:25.347Z','method':'Automatic ASR, faster-whisper / large-v3-turbo, Portuguese, local CPU; speakers from individual tracks; no complete human listening review','timestamps':'Seconds from start of each input FLAC; shared origin inferred from the same multi-track export, not manually verified','coverage':state['tracks'],'segments':segments,'raw_model_segments':raw_segments}
if (ROOT/'verification.json').exists():
 data['source_duration_validation']=json.loads((ROOT/'verification.json').read_text(encoding='utf-8'))['coverage']
 data['coverage_validation']='All six available decoded streams were processed to their end; two FLAC STREAMINFO durations exceed available decoded data by less than 0.12 seconds.'
if (ROOT/'full_mix_check.json').exists():
 data['mixed_audio_verification']=json.loads((ROOT/'full_mix_check.json').read_text(encoding='utf-8'))
 data['timestamps']='Seconds from common start of recording. Alignment technically verified against the complete shared WAV duration; no complete human listening review.'
if (ROOT/'mix_audit.json').exists():
 data['contextual_mix_audit']=json.loads((ROOT/'mix_audit.json').read_text(encoding='utf-8'))
(OUT/'Black_Bear_transcricao_dados.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
counts=collections.Counter(s['speaker'] for s in segments)
print(json.dumps({'segments':len(segments),'review_required':sum(bool(s['review_required']) for s in segments),'unintelligible':sum(bool(s['unintelligible']) for s in segments),'by_speaker':counts},ensure_ascii=False))
