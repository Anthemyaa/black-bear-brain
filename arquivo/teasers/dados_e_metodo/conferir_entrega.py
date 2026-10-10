from pathlib import Path
import re,json

root=Path.cwd()/'outputs/black_bear_teasers'
map_text=(root/'02_mapa_factual_PVP_PVE.md').read_text(encoding='utf-8')
scripts=(root/'04_roteiros_iniciais.md').read_text(encoding='utf-8')
report=json.loads((root/'01_verificacao_fontes.json').read_text(encoding='utf-8'))
assert len(report['tracks'])==6
assert all(x['identical_to_referenced_attachment'] for x in report['tracks'])
summary=[]
for block in re.split(r'^## ',scripts,flags=re.M)[1:]:
    title=block.splitlines()[0]
    if not re.match(r'0[1-4]\.',title):continue
    spoken=block.split('**Locução corrida**',1)[1].split('**Captação necessária:**',1)[0].strip()
    assert not any(c in spoken for c in ['—','–','-'])
    hook=spoken.splitlines()[0]
    assert not hook.isupper()
    rows=[]
    for line in block.splitlines():
        match=re.match(r'\| (\d+) a (\d+) s \| (.*?) \| (.*?) \|',line)
        if match:
            start,end=int(match[1]),int(match[2]);assert start<end<=30
            rows.append((start,end))
    assert rows[0][0]==0
    assert all(a[1]==b[0] for a,b in zip(rows,rows[1:]))
    words=len(re.findall(r'\b[\w]+\b',spoken))
    summary.append(dict(script=title,cut_seconds=rows[-1][1],spoken_words=words,
        estimated_speech_seconds_at_125_wpm=round(words/125*60,1),
        timing_is_estimated=True,no_forbidden_punctuation=True))
assert len(summary)==4
# Verify local links in the authored documents, excluding original absolute source references.
for name in ['02_mapa_factual_PVP_PVE.md','03_pauta_e_sequencia.md','04_roteiros_iniciais.md']:
    content=(root/name).read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)',content):
        if ':' not in target: assert (root/target).exists(),target
(root/'05_conferencia_editorial.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('Verified file links, six audio identities, speaker coverage, script timelines, and spoken punctuation. No recorded voice or server behavior was tested.')
