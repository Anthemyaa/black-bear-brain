from pathlib import Path
import json,re,hashlib
root=Path.cwd();out=root/'outputs/black_bear_teasers'
refs=json.loads((root/'work/referencias_usuario.json').read_text(encoding='utf-8'))
records=[]
for ref in refs:
 meta=json.loads((root/'work/video_refs'/(ref['id']+'.json')).read_text(encoding='utf-8'))
 cov=json.loads((root/'work/ref_analysis'/(ref['id']+'.coverage.json')).read_text(encoding='utf-8'))
 records.append({'order':ref['index'],'url':ref['url'],'preferred_by_user':ref['preferred'],'title':meta['title'],'channel':meta['channel'],'duration_seconds':meta['duration'],'access_status':meta['status'],'decoded_video_frames':cov['video_frames_decoded'],'last_video_timestamp':cov['video_last_timestamp'],'sampled_frames_visually_examined':cov['sampled_frames'],'audio_end':cov['audio_end'],'audio_listened':False,'continuous_playback_review':False})
script=(out/'08_roteiros_sem_dialogo_sem_locucao.md').read_text(encoding='utf-8')
parts=re.split(r'^## (\d+)\. ',script,flags=re.M)
checks=[]
for n in range(1,len(parts),2):
 num=int(parts[n]);body=parts[n+1];title=body.splitlines()[0]
 times=[tuple(map(int,m)) for m in re.findall(r'\| (\d\d):(\d\d) a (\d\d):(\d\d) \|',body)]
 intervals=[(a*60+b,c*60+d) for a,b,c,d in times]
 ends=[x[1] for x in intervals]
 planned=int(re.search(r'\*\*P(?:VE|VP)\. (\d+) segundos',body).group(1))
 checks.append({'script':num,'title':title,'planned_seconds':planned,'final_card_included':ends[-1]==planned,'within_30_seconds':planned<=30,'continuous_timeline':intervals[0][0]==0 and all(intervals[i][1]==intervals[i+1][0] for i in range(len(intervals)-1)),'positive_intervals':all(b>a for a,b in intervals)})
audit={'date':'2026-10-09','scope':'Analise visual das referencias e roteiros sem dialogo nem locucao','reference_count':len(records),'nominal_total_seconds':sum(r['duration_seconds'] for r in records),'visually_examined_sampled_frames':sum(r['sampled_frames_visually_examined'] for r in records),'references':records,'script_timing_checks':checks,'editorial_review':{'speech':'Nenhuma fala, narracao, radio falado ou vocal cantado especificado nos dez roteiros. Sons sao direcao original, sem validacao auditiva das referencias.','storyboards':'Dez roteiros, com uma acao central e condicoes de captacao.','factual_basis':'Mapa da reuniao consolidado antes da redacao. PVP limitado a comparacao do galpao.','unknowns_preserved':'Versao gravavel, PVP novo, relacao cor/porto, detalhes de interacao e itens fisicos.','revision':'Cartela curta no galpao situa desaparecimento por prazo e reduz leitura como bug.','performance':'Nao medido. Julgamentos de adequacao editorial nao provam retencao ou conversao.','no_em_dash_in_scripts':'—' not in script and '–' not in script},'executed':{'reference_visual_analysis':True,'reference_auditory_analysis':False,'script_creation':True,'server_test':False,'animatic':False,'filming':False,'editing':False,'publishing':False}}
for name in ['07_analise_das_15_referencias.md','08_roteiros_sem_dialogo_sem_locucao.md','02_mapa_factual_PVP_PVE.md']:
 audit.setdefault('document_sha256',{})[name]=hashlib.sha256((out/name).read_bytes()).hexdigest()
(out/'09_verificacao_referencias_e_roteiros.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
assert len(records)==15 and len(checks)==10
assert all(all(c[k] for k in ['final_card_included','within_30_seconds','continuous_timeline','positive_intervals']) for c in checks)
assert audit['editorial_review']['no_em_dash_in_scripts']
def link(name,label):return f'[{label}](<{(out/name).as_posix()}>)'
index='''# Black Bear | Continuidade dos teasers PVP e PVE

Atualizado em 09/10/2026. A reunião de 05/10 é a fonte factual. A orientação criativa atual é teaser com até 30 segundos, podendo ser menos, sem diálogo e sem locução. Os 17 links recebidos foram deduplicados em 15 vídeos.

## Entrega atual

'''
index+='1. '+link('07_analise_das_15_referencias.md','Análise visual das 15 referências')+': observações por vídeo, horários, adequação ao brief e limites. Foram examinados 708 quadros pela extensão de todos os vídeos. Não houve escuta nem reprodução contínua; avaliação de áudio permanece não realizada.\n'
index+='2. '+link('08_roteiros_sem_dialogo_sem_locucao.md','Dez roteiros cinematográficos sem fala')+': nove PVE e um rascunho PVP restrito ao galpão. Durações de 12 a 26 segundos, com imagem, câmera, direção de som, base factual e condições de captação.\n'
index+='3. '+link('09_verificacao_referencias_e_roteiros.json','Registro de verificação da rodada')+': fontes, cobertura visual, limitações e conferência dos dez tempos.\n'
index+='4. '+link('02_mapa_factual_PVP_PVE.md','Mapa factual PVP e PVE')+': eventos, sistemas, decisões, propostas, conflitos, lacunas e horários da reunião.\n'
index+='5. '+link('03_pauta_e_sequencia.md','Pauta factual inicial')+': seleção de temas anterior ao pedido de eliminar toda fala. A sequência criativa atual está no arquivo de roteiros sem fala.\n'
index+='6. '+link('01_transcricao_cronologica.txt','Transcrição cronológica recuperada')+' e '+link('01_transcricao_por_participante.txt','transcrição por participante')+': fontes com atribuição e incerteza, com uma credencial omitida.\n'
index+='7. '+link('01_complemento_progressao.txt','Complemento da progressão')+' e '+link('01_verificacao_fontes.json','verificação das seis faixas')+'.\n'
index+='''
## Histórico preservado

'''
index+=link('04_roteiros_iniciais.md','Roteiros anteriores com locução')+' e '+link('05_conferencia_editorial.json','conferência anterior')+' ficam como versões históricas. Foram substituídos pela orientação atual sem diálogo e sem locução.\n\n'
index+=link('06_referencias_cinematograficas_preliminar.md','Pesquisa preliminar adicional')+' fica como histórico de primeiras referências, antes da leitura dos 15 vídeos enviados.\n'
index+='''
## Estado verificável

| Etapa | Resultado |
|---|---|
| Conversa de origem e Tutoriais Discord Black Bear | Recuperadas na primeira etapa deste trabalho. |
| Seis áudios e transcrição | Anexos idênticos aos originais; ASR integral recuperado. Não foi executada nova transcrição nem revisão humana integral. |
| Mapa factual | Consolidado antes dos roteiros. PVE detalhado; PVP limitado à comparação explícita do galpão. |
| Referências | Quinze vídeos acessados, imagens decodificadas até o final, 708 quadros examinados. |
| Áudio das referências | Acessível, mas sem escuta nesta análise. Não há conclusão sobre trilha, mixagem ou sincronização musical. |
| Criação atual | Dez roteiros sem fala; condição específica de PVP e versões graváveis preservada. |
| Conferência | Dez cronologias contínuas e dentro de 30 segundos, com cartela incluída. Revisão editorial e factual registrada. |
| Servidor, animatic, captação, edição e publicação | Não executados. |

## Pendências concretas

Confirmar continuidade/configuração do galpão no novo PVP; relação cor e porto comprador; interações e objetos fisicamente graváveis; configuração atual dos cenários. Pedreiros, Patrol, novas progressões, novo Pseudo e novo covil ficam condicionados à versão pronta e a detalhes faltantes. Não transferir as regras do PVE ao PVP.

Os fontes sincronizados foram apenas lidos. Os arquivos desta entrega são derivados de trabalho e não alteram os anexos do projeto.
'''
(out/'00_LEIA_PRIMEIRO.md').write_text(index,encoding='utf-8')
print(json.dumps({'references':len(records),'frames_examined':audit['visually_examined_sampled_frames'],'scripts':len(checks),'durations':[c['planned_seconds'] for c in checks],'timing_checks':'passed','audio_analysis':'not performed'},ensure_ascii=False))
