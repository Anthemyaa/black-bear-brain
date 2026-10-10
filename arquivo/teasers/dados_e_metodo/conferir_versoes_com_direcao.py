from pathlib import Path
import re,json
p=Path.cwd()/'outputs/black_bear_teasers'
source=(p/'10_versoes_com_contexto_e_direcao.md').read_text(encoding='utf-8')
parts=re.split(r'^## (\d+)\. ',source,flags=re.M);checks=[]
for i in range(1,len(parts),2):
 body=parts[i+1];planned=int(re.search(r'\*\*P(?:VE|VP)\. (\d+) segundos',body).group(1))
 times=[tuple(map(int,x)) for x in re.findall(r'\*\*(\d\d):(\d\d) a (\d\d):(\d\d):',body)]
 intervals=[(a*60+b,c*60+d) for a,b,c,d in times]
 valid=bool(intervals) and intervals[0][0]==0 and intervals[-1][1]==planned and planned<=30 and all(b>a for a,b in intervals) and all(intervals[j][1]==intervals[j+1][0] for j in range(len(intervals)-1))
 checks.append({'version':int(parts[i]),'name':body.splitlines()[0],'planned_seconds':planned,'context': '**Contexto:**' in body,'central_idea':'**Ideia central:**' in body,'creative_direction':'**Direção criativa:**' in body,'art_direction':'**Direção artística:**' in body,'production_condition':'**Para gravar:**' in body,'timing_valid':valid})
assert len(checks)==12 and all(all(c[k] for k in ['context','central_idea','creative_direction','art_direction','production_condition','timing_valid']) for c in checks)
assert '—' not in source and '–' not in source
(p/'11_conferencia_versoes_com_direcao.json').write_text(json.dumps({'date':'2026-10-09','versions':checks,'editorial_review':{'speech':'Sem dialogo ou locucao nos roteiros','factual_basis':'Mapa da reuniao consultado antes de criar variantes','pvp':'Versao 2 restrita a comparacao do galpao e condicionada a continuidade no novo PVP','film_production':'Nao executada','durations':'Planejadas, incluindo marca final'}},ensure_ascii=False,indent=2),encoding='utf-8')
index=p/'00_LEIA_PRIMEIRO.md';text=index.read_text(encoding='utf-8')
intro='**Rodada mais recente:** [Doze versões com contexto, ideia central, direção criativa, direção artística e roteiro](<'+(p/'10_versoes_com_contexto_e_direcao.md').as_posix()+'>). Entrega preparada após o pedido da usuária de entender a ideia da cinemática. Durações de 14 a 26 segundos.\n\n'
text=text.replace('## Entrega atual\n\n','## Entrega atual\n\n'+intro)
index.write_text(text,encoding='utf-8')
print(json.dumps({'versions':len(checks),'durations':[c['planned_seconds'] for c in checks],'status':'conferido'},ensure_ascii=False))
