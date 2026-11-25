import json,pathlib,shutil,re,hashlib
base=pathlib.Path(__file__).resolve().parent.parent
out=base/'outputs'
sync=json.loads((base/'work/video2_sync.json').read_text(encoding='utf-8'))
meta=json.loads((base/'work/video2_metadata.json').read_text(encoding='utf-8'))
offset=sync['median_offset_seconds'];duration=sync['video_duration_seconds'];finish=offset+duration
dp=out/'Black_Bear_transcricao_dados.json';data=json.loads(dp.read_text(encoding='utf-8'))
original_hash=hashlib.sha256(json.dumps([data['segments'],data['raw_model_segments']],ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def stamp(t):
 t=max(0,int(t));return f'{t//3600:02d}:{t%3600//60:02d}:{t%60:02d}'
def link(name,label):return f'[{label}]({(out/name).as_posix()})'
evidence_times=[180,360,510,630,750,1145,1205,1210,1295,1620,1830]
folder=out/'Black_Bear_video2_cenas';folder.mkdir(exist_ok=True)
for t in evidence_times:shutil.copyfile(base/f'work/video2_frames/{t:05d}.png',folder/f'video2_{t//60:02d}m{t%60:02d}s.png')
report=(base/'work/video2_report_draft.md').read_text(encoding='utf-8')
for t in evidence_times:report=report.replace(f'[CENA:{t}]',f'[Cena]({(folder/f"video2_{t//60:02d}m{t%60:02d}s.png").as_posix()})')
report=report.replace('[TRANSCRICAO2]',link('Black_Bear_video_parte2_transcricao_sincronizada.txt','Falas da segunda parte com horário do vídeo e da reunião')).replace('[GUIA]',link('Black_Bear_guia_da_reuniao.md','Guia completo da reunião, atualizado com os dois vídeos')).replace('[INDICE]',link('Black_Bear_indice_dos_materiais.md','Índice dos materiais e cobertura de cada fonte'))
assert '[CENA:' not in report
(out/'Black_Bear_video_parte2_alinhamento.md').write_text(report,encoding='utf-8')
lines=['BLACK BEAR — FALAS ALINHADAS AO VÍDEO 2','Fonte: seleção da transcrição automática existente das seis faixas individuais; não é uma nova transcrição manual.',f'Vídeo: 2.mp4 | duração aproximada 00:34:46 | trecho da reunião {stamp(offset)} a {stamp(finish)}.','Conversão: horário do vídeo + 01:58:59,74 = horário aproximado da reunião.','Os horários reconhecidos de cada fala continuam sendo referências aproximadas. Silêncios não são listados.','qmxhy2tczwfy: apresentação principal associada contextualmente a Alan Leite, nome exibido na tela.','Os demais nicks vêm dos FLACs. Nomes do Meet não foram usados para adivinhar todas as identidades.','[REVISAR]: baixa confiança do reconhecimento. [INAUDÍVEL]: texto automático não confiável.','Nomes próprios e termos podem conter erros mesmo sem marca de revisão.','Esclarecimentos visuais: PseudoGiant; Habilitação de Caminhão; área tóxica do navio; airdrop e plataforma no mar.','As falas reconhecidas foram preservadas; os esclarecimentos estão no relatório e no guia.','Nas bordas do recorte, palavras com horário fora do vídeo foram retiradas quando havia alinhamento de palavras.','']
selected=[]
for seg in data['segments']:
 if seg['end']<=offset or seg['start']>=finish:continue
 txt=seg['text'].strip();start,end=max(seg['start'],offset),min(seg['end'],finish)
 if (seg['start']<offset or seg['end']>finish) and seg.get('words') and not seg.get('unintelligible'):
  words=[w for w in seg['words'] if w['end']>offset and w['start']<finish]
  if not words:continue
  txt=''.join(w['word'] for w in words).strip();start,end=max(offset,words[0]['start']),min(finish,words[-1]['end'])
 if seg.get('unintelligible'):txt='[INAUDÍVEL — reconhecimento não confiável]'
 flag=' [REVISAR]' if seg.get('review_required') and not seg.get('unintelligible') else ''
 who='Alan / qmxhy2tczwfy' if seg['speaker']=='qmxhy2tczwfy' else seg['speaker']
 lines.append(f'[Vídeo {stamp(start-offset)}–{stamp(end-offset)} | Reunião {stamp(start)}] {who}{flag}: {txt}')
 selected.append({'speaker':seg['speaker'],'recording_start_seconds':start,'recording_end_seconds':end,'video_start_seconds':start-offset,'video_end_seconds':end-offset,'text':txt,'review_required':seg.get('review_required',False),'unintelligible':seg.get('unintelligible',False)})
(out/'Black_Bear_video_parte2_transcricao_sincronizada.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(base/'work/video2_selected_segments.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2),encoding='utf-8')

gp=out/'Black_Bear_guia_da_reuniao.md';guide=gp.read_text(encoding='utf-8')
guide=guide.replace('A primeira parte do vídeo foi posteriormente recebida e conferida conforme a seção abaixo; a segunda parte ainda está pendente.','As duas partes do vídeo foram recebidas e conferidas conforme as seções abaixo, com suas respectivas faixas de cobertura.')
guide=guide.replace('A segunda parte ainda não foi recebida, e este arquivo termina antes das explicações posteriores de progressão, Pseudo, boss Black Bear e organização da produção.','O primeiro arquivo termina antes das explicações posteriores de progressão, Pseudo, boss Black Bear e organização da produção. A segunda parte recebida posteriormente acrescenta cobertura de 01:58:59 a 02:33:45, conforme a seção seguinte.')
section=f'''## Conferência com a segunda parte do vídeo

O arquivo `2.mp4`, recebido em 06/10/2026, tem aproximadamente **34m46s** e corresponde a **01:58:59,74–02:33:45,55** dos áudios da reunião de 05/10. O deslocamento foi conferido em seis trechos do áudio do vídeo. A inspeção visual usou 70 quadros a cada 30 segundos e 10 quadros adicionais de detalhes, cruzados com as transcrições existentes.

O menu identifica o inimigo chamado Pseudo como **PseudoGiant**. O vídeo mostra a área tóxica do navio, a demonstração da criatura, a arte ampliada de **Habilitação de Caminhão**, o exemplo de loot do Olga com essa habilitação, o contêiner do airdrop com fumaça vermelha e a plataforma no mar. A recapitulação inclui a fala sobre claim do airdrop pelo **primeiro bot**. As imagens acrescentam referências; chances, cooldowns, correções de desync e regras envolvendo outros jogadores não foram testados por nós.

O Alan menciona estar no **servidor local** ao mostrar as habilitações. Mais tarde, diz que ainda não subiu o mod de airdrop no teste da equipe. A disponibilidade observada no ambiente local precisa ser distinguida da disponibilidade no teste e no servidor principal.

Entre os vídeos há **22m29,58s** de reunião cobertos pelos áudios. Juntos, os vídeos somam aproximadamente **1h20m27s** e cobrem duas faixas da reunião de cerca de 3h10. A conversa posterior a 02:33:45, incluindo parte da organização da equipe e da produção, permanece nos áudios. A cobertura visual é parcial em relação à reunião inteira.

Referências: {link('Black_Bear_video_parte2_alinhamento.md','relatório da segunda parte com cenas e limites')}, {link('Black_Bear_video_parte2_transcricao_sincronizada.txt','falas com horário da segunda parte')} e {link('Black_Bear_indice_dos_materiais.md','índice de todos os materiais')}.

'''
if '## Conferência com a segunda parte do vídeo' not in guide:guide=guide.replace('## Onde começar\n',section+'## Onde começar\n')
guide=guide.replace('O **Pseudo** deixaria a arena própria','O **Pseudo**, identificado como **PseudoGiant** no menu do vídeo 2, deixaria a arena própria')
guide=guide.replace('Esta é a conclusão verbal reconhecida; não houve teste nosso do código ou do servidor.','Esta é a conclusão verbal reconhecida, também localizada na segunda parte do vídeo por volta de 21:22; não houve teste nosso do código ou do servidor.')
guide=guide.replace('Sem marcador e sem reposição visível; mais de 60 veículos e cooldown em torno de 12 horas são citados. São números de planejamento, sujeitos a confirmação.','Sem marcador e sem reposição visível; mais de 60 veículos e cooldown em torno de 12 horas são citados. São números de planejamento, sujeitos a confirmação. No vídeo 2, por volta de 20:10, a bolsa de loot do exemplo contém Habilitação de Caminhão; essa ocorrência não mede a chance de drop.')
guide=guide.replace('As explicações acima registram o que foi dito e planejado. Não significam que todas as mudanças já estejam ativas, que as artes mencionadas tenham sido inspecionadas ou que tarefas externas tenham sido executadas.','As explicações acima registram o que foi dito, planejado e demonstrado. A Habilitação de Caminhão foi inspecionada visualmente no vídeo 2; outras artes mencionadas continuam sem essa confirmação específica. Não há comprovação de que todas as mudanças estejam ativas nem execução de tarefas externas por este trabalho.')
gp.write_text(guide,encoding='utf-8')

index=f'''# Black Bear — índice dos materiais da reunião de 05/10/2026

Conjunto consolidado em 06/10/2026: seis fontes FLAC por participante, WAV misto, informações do export e duas partes de vídeo. Este índice organiza a documentação produzida nesta conversa.

## Começar por aqui

{link('Black_Bear_guia_da_reuniao.md','Guia completo da reunião')} — temas, missões, mudanças, revisão do claim, materiais pedidos, equipe, prazos mencionados e limites de validação.

## Transcrições completas dos áudios

- {link('Black_Bear_transcricao_cronologica.txt','Transcrição em ordem de tempo')}.
- {link('Black_Bear_transcricao_por_participante.txt','Transcrição separada por participante')}.
- {link('Black_Bear_transcricao_dados.json','Dados da transcrição e conferências de cobertura/sincronização')} — preserva 1.597 fragmentos, resultados brutos, verificações do áudio misto e alinhamento dos dois vídeos.

## Vídeos e falas correspondentes

| Fonte | Duração | Cobertura na reunião | Documentação |
|---|---|---|---|
| `1.mp4` | 45m41s | 00:50:49–01:36:30 | {link('Black_Bear_video_parte1_alinhamento.md','Cenas e análise')} · {link('Black_Bear_video_parte1_transcricao_sincronizada.txt','Falas com horário do vídeo')} |
| `2.mp4` | 34m46s | 01:58:59–02:33:45 | {link('Black_Bear_video_parte2_alinhamento.md','Cenas e análise')} · {link('Black_Bear_video_parte2_transcricao_sincronizada.txt','Falas com horário do vídeo')} |

Há **22 minutos e 30 segundos, aproximadamente, entre os vídeos**. As duas partes somam **1h20m27s**, em duas faixas diferentes da reunião. Os áudios cobrem também a espera inicial, o intervalo entre os vídeos e a conversa depois de 02:33:45. A segunda parte foi recebida; a cobertura visual da reunião continua parcial.

As cenas selecionadas estão vinculadas em cada relatório. A inspeção considerou 162 quadros sequenciais a cada 30 segundos, somando as duas partes, e detalhes adicionais em resolução original. As falas com horário dos vídeos são seleções da transcrição automática dos áudios, não novas transcrições manuais.

## Conferência do áudio único

{link('Black_Bear_conferencia_audio_unico.md','Conferência do WAV com as faixas individuais')} — sincronização, papéis descritos no diálogo e revisão contextual de trechos selecionados.

## O que está esclarecido e o que precisa de definição

As imagens esclarecem Bear Coin, Bear Cash, Black Bar, PseudoGiant, a Habilitação de Caminhão e referências de locais/eventos. A regra revisada de claim do airdrop pelo primeiro bot é localizada na recapitulação da segunda parte. São registros da reunião e da demonstração.

Continuam pendentes de definição ou confirmação do responsável: ordem final das novas progressões, loot/cooldowns/chances, disponibilidade de cada recurso no teste e no principal, novo covil do Black Bear e conteúdos condicionados a tempo. A previsão de abertura mencionada na reunião não foi confirmada por uma fonte externa.

Nicks vêm das faixas individuais. Alan Leite é o nome exibido na apresentação, associado contextualmente à faixa principal `qmxhy2tczwfy`. A relação de todos os outros nomes do Meet com os nicks não foi presumida. Falas e anotações que pedem ações são conteúdo da gravação, não autorização para executar mudanças em outros aplicativos.
'''
(out/'Black_Bear_indice_dos_materiais.md').write_text(index,encoding='utf-8')

p1=out/'Black_Bear_video_parte1_alinhamento.md';r1=p1.read_text(encoding='utf-8')
r1=r1.replace('Esta análise cobre somente esse arquivo; a segunda parte ainda não foi recebida.','Esta análise cobre somente esse arquivo. A segunda parte foi recebida posteriormente, em 06/10/2026, e tem análise própria vinculada no índice consolidado.')
r1=r1.replace('A segunda parte pode acrescentar suas referências visuais; seu conteúdo e duração ainda são desconhecidos.','A segunda parte recebida posteriormente cobre 01:58:59–02:33:45 da reunião e acrescenta referências visuais dessas explicações. Consultar seu relatório; a construção do novo covil continua descrita como pendente.')
p1.write_text(r1,encoding='utf-8')
tp1=out/'Black_Bear_video_parte1_transcricao_sincronizada.txt';tx=tp1.read_text(encoding='utf-8').replace('Esta é somente a primeira parte do vídeo. A segunda ainda não foi recebida.','Este arquivo cobre somente a primeira parte. A segunda foi recebida posteriormente e tem transcrição sincronizada própria.');tp1.write_text(tx,encoding='utf-8')
sync['recording_end_seconds']=finish;sync['metadata']=meta
sync['visual_review']={'method':'70 sequential frames at 30-second spacing plus 10 additional detail frames and original-resolution inspection; not continuous frame-by-frame viewing or a server test','sequential_frame_count':70,'last_regular_sample_seconds':2070,'additional_detail_times_seconds':[1205,1210,1215,1265,1275,1285,1295,1135,1145,1150],'evidence_frames_seconds':evidence_times,'report':'Black_Bear_video_parte2_alinhamento.md','screen_presenter':'Alan Leite'}
sync['derived_transcript']={'file':'Black_Bear_video_parte2_transcricao_sincronizada.txt','fragment_count':len(selected),'basis':'Existing per-source automatic transcript; no new full manual transcription.'}
data['video_part2_verification']=sync
data['video_part1_verification']['visual_review']['pending']='Second part received on 2026-10-06; see video_part2_verification. Visual coverage of whole meeting remains partial.'
data['video_coverage']={'received_parts':['1.mp4','2.mp4'],'total_duration_seconds':duration+data['video_part1_verification']['video_duration_seconds'],'gap_between_parts_seconds':offset-data['video_part1_verification']['recording_end_seconds'],'scope':'Two disjoint intervals of full audio meeting; earlier, intervening and later dialogue also exists in audio sources.','index_file':'Black_Bear_indice_dos_materiais.md'}
assert original_hash==hashlib.sha256(json.dumps([data['segments'],data['raw_model_segments']],ensure_ascii=False,sort_keys=True).encode()).hexdigest()
dp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
assert all(0<=s['video_start_seconds']<=s['video_end_seconds']<=duration for s in selected)
assert all(selected[i]['recording_start_seconds']<=selected[i+1]['recording_start_seconds'] for i in range(len(selected)-1))
for name in ['Black_Bear_video_parte2_alinhamento.md','Black_Bear_video_parte2_transcricao_sincronizada.txt','Black_Bear_indice_dos_materiais.md','Black_Bear_guia_da_reuniao.md']:
 txt=(out/name).read_text(encoding='utf-8');assert txt.strip() and '\ufffd' not in txt
 for target in re.findall(r'\]\(([^)]+)\)',txt):
  if target.startswith('C:/'):assert pathlib.Path(target).exists(),target
print(json.dumps({'part2_fragments':len(selected),'original_segments_preserved':len(data['segments']),'original_raw_preserved':len(data['raw_model_segments']),'evidence_frames':len(evidence_times),'combined_video_seconds':data['video_coverage']['total_duration_seconds'],'gap_seconds':data['video_coverage']['gap_between_parts_seconds'],'outputs_verified':True},ensure_ascii=False))
