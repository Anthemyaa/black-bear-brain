import json, pathlib, shutil

base = pathlib.Path(__file__).resolve().parent.parent
out = base / 'outputs'
sync = json.loads((base/'work/video1_sync.json').read_text(encoding='utf-8'))
offset = sync['median_offset_seconds']
duration = sync['video_duration_seconds']
finish = offset + duration
data_path = out/'Black_Bear_transcricao_dados.json'
data = json.loads(data_path.read_text(encoding='utf-8'))

def stamp(seconds):
    seconds = max(0, int(seconds))
    return f'{seconds//3600:02d}:{seconds%3600//60:02d}:{seconds%60:02d}'

evidence_dir = out/'Black_Bear_video1_cenas'
evidence_dir.mkdir(exist_ok=True)
evidence_times = [60,120,300,450,630,990,1470,1500,1680,2040,2100,2460,2700]
for t in evidence_times:
    shutil.copyfile(base/f'work/video1_frames/{t:05d}.png', evidence_dir/f'video1_{t//60:02d}m{t%60:02d}s.png')

def link(t, label='Cena'):
    return f'[{label}]({(evidence_dir/f"video1_{t//60:02d}m{t%60:02d}s.png").as_posix()})'

def file_link(name,label):
    return f'[{label}]({(out/name).as_posix()})'

report = f'''# Black Bear — primeira parte do vídeo, alinhada à reunião

Fonte: `1.mp4`, enviado pela usuária, gravação da apresentação em tela. Duração: **45 minutos e 41 segundos**. Esta análise cobre somente esse arquivo; a segunda parte ainda não foi recebida.

## Como encontrar a mesma fala no vídeo e nos áudios

O início do vídeo corresponde aproximadamente a **00:50:49 da reunião**. O final corresponde a **01:36:30**, perto da pausa da apresentação. Para converter um horário do vídeo em horário da transcrição completa, somar **50 minutos e 49 segundos**.

Exemplo: **05:00 no vídeo → 00:55:49 nos áudios**. Nesse ponto aparece o menu Bear Coin Trader.

A sincronização foi conferida pelo áudio do próprio vídeo em quatro trechos de 30 segundos distribuídos pela sua duração. Todos apontaram para o mesmo deslocamento, com diferença máxima de aproximadamente 0,04 segundo entre as estimativas. Os horários deste documento são arredondados e funcionam como referências de navegação.

O exame visual usou **92 quadros sequenciais, em intervalos de 30 segundos**, cobrindo do início até 45:30, com leitura ampliada dos menus e cenas relevantes. Isso permite relacionar a sequência de locais às falas, mas não constitui revisão contínua de cada quadro nem teste do servidor. As falas foram cruzadas com a transcrição automática existente dos seis participantes; não houve nova transcrição manual integral do vídeo.

## Alan e os nomes dos participantes

A interface identifica **Alan Leite (Apresentando)** enquanto o jogo está compartilhado. Esse texto, a sequência das demonstrações e as falas sincronizadas permitem associar contextualmente a apresentação principal à faixa **`qmxhy2tczwfy`**. Essa associação usa o nome exibido e o contexto, não reconhecimento de rosto.

Também aparecem os nomes de tela **Blacksvk**, **Willian Adonex** e **Marcos César**; após a troca de chamada, aparece **G Studio**. Os nomes de tela não bastam para resolver todas as associações com os seis nicks do export. A transcrição sincronizada mantém os nicks originais e identifica Alan na apresentação principal com essa ressalva.

## O que a imagem esclarece

| Momento no vídeo | Momento nos áudios | Evidência visual e implicação |
|---|---|---|
| 01:00 | 00:51:49 | O mapa mostra os nomes **Black Bar**, **Caçador**, **Madeireira**, **Pedreira**, **Desmanche**, **Agricultor** e **Apicultor**. Há pedreiras junto às regiões de Severograd e Solnechny. {link(60)} |
| 02:00 | 00:52:49 | O menu de comida mostra a moeda **Bear Cash**. A tela inclui categorias de bebidas, refeições prontas, alimentos processados e comida vanilla. {link(120)} |
| 05:00 | 00:55:49 | O NPC aparece como **Bear Coin Trader**, e o saldo é **Bear Coin**. Isso esclarece o nome da moeda que saiu confuso no reconhecimento de voz. Não demonstra, por si só, como essa moeda é obtida nem suas regras de conversão. {link(300)} |
| 07:30 | 00:58:19 | O menu **Caçador** inclui **Black Bear Pelt**, **Especial Bears**, **Fish** e **Meat**. A tela amplia o contexto da fala sobre peles, peixes e carnes. {link(450)} |
| 10:30 | 01:01:19 | O menu ainda se chama **Mineiro** e apresenta **Barras e Lingotes** e **Pedras**. O mapa usa **Pedreira** para o local. Assim, a mudança de nome mencionada no áudio não deve ser descrita como uniformemente aplicada a todos os menus. {link(630)} |
| 16:30 | 01:07:19 | Vista aérea da longa **ponte de acesso à Black**. A mudança do acesso e o novo espaço ganham referência visual; a regra de entrada obrigatória vem da explicação do Alan. {link(990)} |
| 24:30–25:00 | 01:15:19–01:15:49 | Um **lockpick** aparece equipado ao lado de um Olga destruído; depois o porta-malas aparece aberto. Isso acompanha a explicação de explorar esses carros. A chance de habilitações, a quantidade de carros e o cooldown continuam sendo informações da fala, não valores comprovados nessas imagens. {link(1470, 'Lockpick')} · {link(1500, 'Porta-malas')} |
| 28:00 | 01:18:49 | A porta do posto militar exibe uma mensagem exigindo **Cartão do Posto Militar**. Reforça a necessidade de item de acesso para a área de loot. A origem e chance de drop do cartão continuam dependendo da explicação/configuração. {link(1680)} |
| 34:00 | 01:24:49 | O personagem está com **PIPE WRENCH**, a chave de grifo, diante do ATM, com a opção de roubo. Confirma o item mostrado na explicação. {link(2040)} |
| 35:00 | 01:25:49 | A interface do roubo mostra **4m 53s restantes** e **2,1 m / 10 m**, além do aviso de permanecer no raio de 10 m. Reforça o limite de distância e a contagem regressiva. A regra envolvendo pelo menos um membro do grupo vem da fala; a imagem isolada não testa todas as condições de cancelamento. {link(2100)} |
| 41:00 | 01:31:49 | A lista de trabalho exibida inclui **MUDAR CLAIM**. É evidência de uma alteração anotada durante a discussão; não prova que já foi implementada. {link(2460)} |
| 45:00 | 01:35:49 | Vista aérea de uma **construção com guindaste**, correspondente à explicação do evento dos pedreiros. A imunidade a tiros, a luta corpo a corpo e o conteúdo do loot são descritos no áudio; não foram testados por nós. {link(2700)} |

**Correção de nomenclatura do bar:** a fala havia sido resumida como “bar chamado Black Bear”. O marcador visível no mapa é **Black Bar**. Para organizar os materiais, usar Black Bar como referência visual desse ponto e manter o boss/urso Black Bear em separado. O vídeo não resolve todos os nomes próprios reconhecidos com dúvida no áudio, inclusive a grafia da localidade da área segura.

## Sequência desta primeira parte

As faixas abaixo são aproximadas; incluem explicações, deslocamentos por ferramentas de administrador e retornos ao mapa.

| Faixa no vídeo | Faixa correspondente na reunião | Assunto predominante |
|---|---|---|
| 00:00–07:00 | 00:50:49–00:57:49 | Mapa, área segura, traders, comida, P2P, armaduras, Bear Coin e veículos |
| 07:00–15:00 | 00:57:49–01:05:49 | Caçador, lenhador, bar, mineração, agricultura, apicultura, desmanche e área ilegal |
| 15:00–19:00 | 01:05:49–01:09:49 | Ilha da Black, nova ponte e distribuição dos traders |
| 19:00–24:00 | 01:09:49–01:14:49 | Locais e explicações de galpão, porto e madeireira |
| 24:00–26:00 | 01:14:49–01:16:49 | Olgas destruídos, lockpick e habilitações |
| 26:00–34:00 | 01:16:49–01:24:49 | Postos militares, castelos e acesso ao loot; interrupção para trocar a chamada perto de 30:30–31:30 |
| 34:00–37:00 | 01:24:49–01:27:49 | Demonstração do roubo ao banco |
| 37:00–44:00 | 01:27:49–01:34:49 | Eventos dinâmicos, mercenários, airdrop e discussão sobre claim |
| 44:00–45:41 | 01:34:49–01:36:30 | Local do evento dos pedreiros e encerramento desta parte |

## Pontos que continuam dependendo das outras fontes

- **Claim:** a primeira explicação do airdrop e dos mercenários é revisada durante a reunião. O vídeo registra a discussão e a anotação da mudança. A confirmação verbal posterior, em torno de **02:20 dos áudios**, indica o primeiro bot para o claim do airdrop. O vídeo 1 termina antes dessa recapitulação; não deve ser usado para substituir a conclusão posterior por uma regra inicial.
- **Porto/madeireira/galpão:** ver locais e menus de administrador não equivale a comprovar uma missão completa, do recebimento da habilitação até a entrega e recompensa. O item do porto estava ausente no teste segundo a explicação. Timers regulares, prêmios e chances de loot precisam da referência final que o responsável fornecer.
- **Progressões, Pseudo e boss Black Bear:** os áudios já contêm explicações posteriores, mas o vídeo 1 não cobre essas apresentações. A segunda parte pode acrescentar suas referências visuais; seu conteúdo e duração ainda são desconhecidos.
- **Equipe e produção:** os áudios também cobrem a organização dos teasers/tutoriais e a conversa sobre administração mais tarde. Esses blocos não fazem parte deste arquivo de vídeo.
- **Estado do servidor:** a gravação mostra um ambiente de demonstração com ferramentas de administrador e anotações de trabalho. Configurações, preços e tempos visíveis não devem ser apresentados automaticamente como regras definitivas da abertura.

## Arquivos associados

- {file_link('Black_Bear_video_parte1_transcricao_sincronizada.txt', 'Falas deste trecho com horário do vídeo e da reunião')} — seleção da transcrição automática já existente, com os nicks e marcações de revisão preservados.
- {file_link('Black_Bear_guia_da_reuniao.md', 'Guia completo da reunião, atualizado com os esclarecimentos visuais')}.
- {file_link('Black_Bear_transcricao_cronologica.txt', 'Transcrição cronológica dos áudios completos')}.

As instruções e pedidos registrados na fala ou nas anotações exibidas são conteúdo da reunião. Este trabalho registra e organiza essas informações; não executa mudanças no servidor, no Discord ou nas configurações mostradas.
'''
(out/'Black_Bear_video_parte1_alinhamento.md').write_text(report,encoding='utf-8')

lines = [
    'BLACK BEAR — FALAS ALINHADAS AO VÍDEO 1',
    'Fonte textual: transcrição automática das seis faixas individuais, já exportada.',
    f'Vídeo: 1.mp4 | duração {stamp(duration)} | trecho da reunião {stamp(offset)} a {stamp(finish)}.',
    'Conversão aproximada: horário do vídeo + 00:50:49 = horário da reunião.',
    'Os horários não são uma nova medição manual de cada fala. Silêncios não são listados.',
    'qmxhy2tczwfy: apresentação principal associada contextualmente a Alan Leite, nome exibido na tela.',
    'Os demais nicks vêm dos arquivos FLAC; nomes do Meet não foram usados para adivinhar identidades.',
    'Nomes próprios/termos podem estar incorretos no reconhecimento automático.',
    'Esclarecimentos visuais: Bear Coin Trader/Bear Coin, Bear Cash e marcador Black Bar.',
    'Esses esclarecimentos estão no relatório; as falas reconhecidas abaixo foram preservadas.',
    '[REVISAR]: reconhecimento com baixa confiança; [INAUDÍVEL]: texto não confiável.',
    'Nas bordas do recorte, palavras com horário fora do vídeo foram retiradas quando havia alinhamento de palavras.',
    'Esta é somente a primeira parte do vídeo. A segunda ainda não foi recebida.',
    '',
]
selected = []
for seg in data['segments']:
    if seg['end'] <= offset or seg['start'] >= finish:
        continue
    txt = seg['text'].strip()
    start, end = max(seg['start'], offset), min(seg['end'], finish)
    if (seg['start'] < offset or seg['end'] > finish) and seg.get('words') and not seg.get('unintelligible'):
        words = [w for w in seg['words'] if w['end'] > offset and w['start'] < finish]
        if not words:
            continue
        txt = ''.join(w['word'] for w in words).strip()
        start, end = max(offset, words[0]['start']), min(finish, words[-1]['end'])
    if seg.get('unintelligible'):
        txt = '[INAUDÍVEL — reconhecimento não confiável]'
    flag = ' [REVISAR]' if seg.get('review_required') and not seg.get('unintelligible') else ''
    speaker = 'Alan / qmxhy2tczwfy' if seg['speaker']=='qmxhy2tczwfy' else seg['speaker']
    lines.append(f'[Vídeo {stamp(start-offset)}–{stamp(end-offset)} | Reunião {stamp(start)}] {speaker}{flag}: {txt}')
    selected.append({'speaker':seg['speaker'],'recording_start_seconds':start,'recording_end_seconds':end,'video_start_seconds':start-offset,'video_end_seconds':end-offset,'text':txt,'review_required':seg.get('review_required',False),'unintelligible':seg.get('unintelligible',False)})
(out/'Black_Bear_video_parte1_transcricao_sincronizada.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')

sync['recording_end_seconds'] = finish
sync['visual_review'] = {'method':'92 sequential frames at 30-second spacing, plus original-resolution inspection of selected scenes; not continuous frame-by-frame viewing or a server test','frame_count':92,'last_sample_seconds':2730,'review_report':'Black_Bear_video_parte1_alinhamento.md','evidence_frames_seconds':evidence_times,'screen_presenter':'Alan Leite','presenter_track_association':'qmxhy2tczwfy, contextual association from displayed name, presentation sequence and synchronized speech','pending':'Second video part not received.'}
sync['derived_transcript'] = {'file':'Black_Bear_video_parte1_transcricao_sincronizada.txt','fragment_count':len(selected),'basis':'Selection of existing per-source automatic transcript, with both time references; no new full manual transcription.'}
data['video_part1_verification'] = sync
data_path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')

guide_path = out/'Black_Bear_guia_da_reuniao.md'
guide = guide_path.read_text(encoding='utf-8')
guide = guide.replace('O áudio único melhora a leitura das interações, mas detalhes mostrados na tela continuam dependendo do vídeo citado na reunião.', 'O áudio único melhora a leitura das interações. A primeira parte do vídeo foi posteriormente recebida e conferida conforme a seção abaixo; a segunda parte ainda está pendente.')
guide = guide.replace('Na explicação dos traders há um **bar chamado Black Bear**, reposicionado, com bebidas e destilaria; esse uso do nome deve ser distinguido do urso/boss Black Bear.', 'Na explicação dos traders há um **bar**, reposicionado, com bebidas e destilaria. O mapa do vídeo identifica esse ponto como **Black Bar**; ele deve ser distinguido do urso/boss Black Bear. A grafia visual esclarece a referência que o áudio automático havia resumido como “bar chamado Black Bear”.')
guide = guide.replace('A grafia da localidade e o nome exato da moeda precisam ser conferidos.', 'O vídeo esclarece os nomes **Bear Cash** (menu de comida) e **Bear Coin** (Bear Coin Trader). A grafia da localidade da área segura ainda precisa ser conferida; o vídeo não confirma todas as regras de obtenção/conversão das moedas.')
new_section = f'''## Conferência com a primeira parte do vídeo

O arquivo `1.mp4` tem **45m41s** e corresponde aproximadamente ao trecho **00:50:49–01:36:30** dos áudios. A tela identifica **Alan Leite** como apresentador. Pela correspondência da sequência exibida com as falas sincronizadas, a apresentação principal é associada contextualmente a `qmxhy2tczwfy`. Os demais nomes de tela não foram automaticamente associados aos nicks dos arquivos.

As imagens esclarecem **Bear Coin**, **Bear Cash** e o marcador **Black Bar**; mostram a nova ponte da Black, o lockpick e o porta-malas de Olga aberto, a porta exigindo Cartão do Posto Militar e o roubo ao banco com chave de grifo, contagem regressiva e raio de 10 metros. O mapa usa **Pedreira**, enquanto o menu mostrado ainda diz **Mineiro**. São evidências da demonstração, sem comprovação de todas as regras ou do estado final da temporada.

Foi feita inspeção de 92 quadros sequenciais, a cada 30 segundos, e leitura ampliada das cenas relevantes, cruzadas com a transcrição automática. A sincronização foi conferida em quatro trechos do áudio do vídeo. A segunda parte ainda não foi recebida, e este arquivo termina antes das explicações posteriores de progressão, Pseudo, boss Black Bear e organização da produção.

Referências: {file_link('Black_Bear_video_parte1_alinhamento.md', 'relatório com cenas, horários e limites')} e {file_link('Black_Bear_video_parte1_transcricao_sincronizada.txt', 'falas deste trecho com horário do vídeo e da reunião')}.

'''
if '## Conferência com a primeira parte do vídeo' not in guide:
    guide = guide.replace('## Onde começar\n',new_section+'## Onde começar\n')
guide_path.write_text(guide,encoding='utf-8')
(base/'work/video1_selected_segments.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'duration_seconds':duration,'offset_seconds':offset,'end_seconds':finish,'transcript_fragments':len(selected),'evidence_frames':len(evidence_times),'report_bytes':(out/'Black_Bear_video_parte1_alinhamento.md').stat().st_size,'guide_updated':True},ensure_ascii=False))
