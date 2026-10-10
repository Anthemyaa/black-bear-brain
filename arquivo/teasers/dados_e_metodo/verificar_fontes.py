from pathlib import Path
import json, hashlib, collections, sys
from datetime import datetime, timezone

BASE = Path(r'C:\Users\Izabella Villar\Documents\Codex\2026-10-05\files-mentioned-by-the-user-1')
OUT = Path.cwd() / 'outputs' / 'black_bear_teasers'
OUT.mkdir(parents=True, exist_ok=True)
attachments = json.loads((Path.cwd()/'work'/'audio_anexos.json').read_text(encoding='utf-8'))
state = json.loads((BASE/'work/progress.json').read_text(encoding='utf-8'))
data = json.loads((BASE/'outputs/Black_Bear_transcricao_dados.json').read_text(encoding='utf-8-sig'))
prior_check = json.loads((BASE/'work/verification.json').read_text(encoding='utf-8'))

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1048576), b''):h.update(block)
    return h.hexdigest()

records=[]
for speaker, t in state['tracks'].items():
    path=Path(r'C:\Users\Izabella Villar\Downloads')/t['source']
    with path.open('rb') as f:
        assert f.read(4)==b'fLaC'
        head=f.read(4); b=f.read(int.from_bytes(head[1:],'big'))
    number=int.from_bytes(b[10:18],'big'); rate=number>>44
    duration=(number&((1<<36)-1))/rate
    check=next(x for x in prior_check['coverage'] if x['source']==t['source'])
    assert abs(duration-check['declared_duration_seconds'])<0.002
    assert t['status']=='complete'
    attachment=Path(next(x['path'] for x in attachments if x['name']==t['source']))
    a,bhash=sha(path),sha(attachment)
    assert a==bhash, t['source']
    records.append(dict(source=t['source'],speaker=speaker,original_path=str(path),
        attachment_path=str(attachment),sha256=a,identical_to_referenced_attachment=True,
        duration_seconds=duration,processed_until=t['audio_processed_until'],
        previous_decoded_duration=check['decoded_duration_seconds'],coverage='complete_in_recovered_asr'))

segments=data['segments']
assert len(records)==6 and state['status']=='complete'
assert all(a['start']<=b['start'] for a,b in zip(segments,segments[1:]))
assert set(s['speaker'] for s in segments)==set(state['tracks'])
for s in segments:
    assert 0<=s['start']<=s['end']<=state['tracks'][s['speaker']]['audio_processed_until']+.5
counts=dict(collections.Counter(s['speaker'] for s in segments))
text=(BASE/'outputs/Black_Bear_transcricao_cronologica.txt').read_text(encoding='utf-8-sig')
assert text.startswith('ESTADO: COMPLETA')
# Preserve attribution and timestamps while excluding a private credential from the working copy.
lines=text.splitlines()
removed=[]
for i,line in enumerate(lines):
    if line.startswith('[02:58:06'):
        removed.append(i+1)
        lines[i]='[02:58:06–02:58:11] qmxhy2tczwfy: [credencial do servidor de teste omitida nesta cópia de trabalho]'
(OUT/'01_transcricao_cronologica.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
for source,target in [('Black_Bear_transcricao_por_participante.txt','01_transcricao_por_participante.txt'),('Black_Bear_complemento_transcricao_progressao.txt','01_complemento_progressao.txt')]:
    content=(BASE/'outputs'/source).read_text(encoding='utf-8-sig')
    if source.endswith('por_participante.txt'):
        content='\n'.join('[02:58:06–02:58:11] [credencial omitida nesta cópia de trabalho]' if line.startswith('[02:58:06') else line for line in content.splitlines())+'\n'
    (OUT/target).write_text(content,encoding='utf-8')
mix=json.loads((BASE/'work/full_mix_check.json').read_text(encoding='utf-8'))
report=dict(verified_at=datetime.now(timezone.utc).isoformat(),recording='5Dki2CljVot2',
    operation='Current file identity and recovered ASR coverage verification; no new transcription run',
    tracks=records,transcript_fragments=len(segments),fragments_by_speaker=counts,
    review_marked=sum(bool(s['review_required']) for s in segments),
    no_reliable_text=sum(bool(s['unintelligible']) for s in segments),
    source_transcript_sha256=sha(BASE/'outputs/Black_Bear_transcricao_cronologica.txt'),
    redacted_source_lines=removed,
    recovered_sync_evidence={k:mix[k] for k in ['wav','wav_duration_seconds','method','active_windows','correlation_above_0_9','fraction_above_0_9']},
    limitations=['ASR is automatic, not a human verbatim review.','Existing waveform sync check was inspected, not rerun.','Source identity is verified now; server implementation is not tested.'])
(OUT/'01_verificacao_fontes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:report[k] for k in ['operation','transcript_fragments','fragments_by_speaker','review_marked','no_reliable_text']},ensure_ascii=False))
print('All six current referenced attachments are byte-identical to the recovered original tracks.')
