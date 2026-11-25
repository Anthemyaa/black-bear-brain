from pathlib import Path
from xml.sax.saxutils import escape
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
import json, urllib.request, shutil
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'briefings_black'
EDIT = OUT / 'editaveis'
REF = OUT / 'referencias'
FONTS = OUT / 'fontes'
for d in (OUT, EDIT, REF, FONTS, ROOT/'tmp'/'pdfs'/'briefings_black'):
    d.mkdir(parents=True, exist_ok=True)

def card(title, text, scene, labels=''):
    return dict(title=title, text=text, scene=scene, labels=labels)

EVENTS = [
dict(name='Mercenários', slug='01_Mercenarios', scope='Funcionamento do combate, claim individual ou de grupo e liberação da caixa.', objective='Entender que acertar primeiro define o claim; matar todos libera a caixa. São condições diferentes.',
    source='Correção direta da usuária em 13/10/2026: primeiro a acertar qualquer bot; somente Mercenários; claim também vale para o grupo de quem acertou. A condição de eliminar todos vem da revisão da reunião.',
    cards=[
        card('Mercenários', 'Bots defendem uma caixa de loot militar.', 'Cena de chegada a uma área militar genérica. Separar visualmente bots, jogador e caixa fechada. Mostrar os inimigos em pé; ainda não há combate. Não reproduzir um mapa ou afirmar um número total de bots.', 'Bots | Caixa de loot militar'),
        card('Acertou primeiro, ganhou o claim', 'Quem acerta qualquer bot primeiro fica com o claim. Claim é o direito ao loot.', 'O jogador destacado em laranja acerta um bot que continua vivo. Uma marca discreta de impacto mostra o acerto; não usar X de morte. Relacionar o jogador à indicação de claim. A caixa permanece fechada. Um tiro que erra não recebe destaque de claim.', 'Primeiro acerto | Claim definido'),
        card('Está em grupo?', 'Se quem acerta primeiro está em um grupo, o claim fica para esse grupo.', 'Repetir o jogador que acertou e acrescentar companheiros unidos por um contorno gráfico discreto. Uma legenda identifica o grupo. É um diagrama de associação, não um raio de proximidade nem uma tela real do jogo.', 'Grupo de quem acertou primeiro'),
        card('Ainda há bots vivos?', 'Elimine todos os bots para liberar a caixa.', 'Contrapor inimigos já eliminados a um bot ainda vivo e à caixa fechada. Usar cadeado fechado como anotação de bloqueio; sem risco diagonal no cadeado e sem chave física. A indicação do claim permanece com o jogador ou grupo do exemplo.', 'Bot ainda vivo | Caixa bloqueada'),
        card('Todos eliminados. Caixa liberada.', 'O loot fica para quem ganhou o claim: o jogador ou seu grupo.', 'Não deixar bot vivo na torre, janela ou fundo. A caixa está aberta. Relacionar a recompensa ao mesmo jogador ou grupo que acertou primeiro. Não atribuir o claim a quem matou o último bot ou abriu a caixa.', 'Todos eliminados | Loot liberado'),
    ],
    avoid=['Não usar “quem mata o primeiro bot” nem “dar o primeiro tiro não basta” como explicação do claim. O critério agora é o primeiro acerto em qualquer bot.', 'Não copiar a regra individual do Airdrop para este evento.', 'Não anunciar distância, necessidade de presença de todos os membros ou direito de membros offline; esses detalhes não foram esclarecidos.'],
    pending=['Identificação exata do evento e da caixa; interação de abertura.', 'Alcance e condições de participação dos membros do grupo; efeito de morte, desconexão e mudanças de grupo.', 'Quantidade de bots, duração, intervalo e lista de loot.']),
dict(name='Airdrop', slug='02_Airdrop', scope='Regra individual de posse e relação entre a chave e a abertura do contêiner.', objective='Distinguir ganhar o claim de conseguir a chave e abrir o contêiner.',
    source='Revisão da reunião aprovada conforme retorno da usuária. Em 13/10/2026 ela esclareceu que a mudança para primeiro acerto vale somente para Mercenários.',
    cards=[
        card('Airdrop', 'Bots e zumbis defendem o contêiner.', 'Apresentar o contêiner e distinguir os dois tipos de inimigo. O contêiner deve permanecer fechado. Se usar fumaça vermelha, tratá-la como referência visual da demonstração, sem inventar local, frequência ou marcador.', 'Bots | Zumbis | Contêiner'),
        card('O primeiro bot eliminado define o dono', 'Quem elimina o primeiro bot tem direito ao loot.', 'O jogador elimina um bot; aqui o X de eliminação é correto. Um zumbi fica em outro ponto sem a marca de claim. Destacar que o critério é eliminar um bot, não um zumbi e não apenas acertar.', 'Primeiro bot eliminado | Claim individual'),
        card('Procure a chave', 'A chave para abrir o contêiner é procurada em um zumbi.', 'Relacionar zumbi, busca e chave por uma composição simples. Não apontar um tipo específico de zumbi nem apresentar vários zumbis como se todos garantissem a chave. A aparência da chave depende da referência real.', 'Chave do contêiner'),
        card('A chave abre. Não muda o dono.', 'Abrir o contêiner não transfere o direito ao loot.', 'Mostrar separadamente a chave abrindo o contêiner e a posse ligada ao jogador que eliminou o primeiro bot. Um segundo jogador pode representar a ação de abrir, sem receber a marca de claim.', 'Abertura | Direito ao loot'),
    ],
    avoid=['Não aplicar primeiro acerto ou claim de grupo: a mudança recebida é só de Mercenários.', 'Não afirmar que qualquer zumbi fornece a chave ou que a obtenção é garantida.', 'Não acrescentar “elimine todos para abrir” ao Airdrop; essa trava não foi confirmada para ele.'],
    pending=['Identificação do evento e do zumbi elegível; aparência da chave.', 'Interação exata de abertura; regras em morte, desconexão e expiração do claim.', 'Intervalo, duração e conteúdo detalhado da recompensa.']),
dict(name='Castelos', slug='03_Castelos', scope='Entrada no evento, identificação do chefe e função do item de acesso.', objective='Ensinar a reconhecer o chefe pela braçadeira vermelha e entender o acesso à recompensa.',
    source='Revisão da reunião: entrar na área gera inimigos; chefe de braçadeira vermelha fornece o acesso. O nome final do item alternava entre chave e cartão.',
    cards=[
        card('Castelos', 'Entrar na área faz os inimigos aparecerem.', 'Uma sequência curta dentro da mesma cena mostra aproximação, entrada e inimigos. Usar um castelo genérico. Não desenhar portal, comando ou botão para iniciar.', 'Entrada na área | Inimigos'),
        card('Procure a braçadeira vermelha', 'Ela identifica o chefe do evento.', 'Chefe em primeiro plano com braçadeira vermelha legível e uma chamada curta apontando para ela. Outros inimigos neutros ao fundo. A braçadeira é vermelha, não laranja; essa cor é informação do jogo.', 'Chefe | Braçadeira vermelha'),
        card('Derrote o chefe', 'Pegue o item de acesso à recompensa.', 'Relacionar o chefe derrotado ao rótulo “Item de acesso”. Não escolher um desenho de chave ou cartão enquanto o modelo final não for confirmado. O item pode ser indicado por uma anotação neutra, sem simular um inventário real.', 'Item de acesso'),
        card('Use o acesso na recompensa', 'Não precisa concluir os níveis anteriores para enfrentar um nível maior.', 'Mostrar o item de acesso ligado ao compartimento de recompensa. Em uma pequena observação gráfica, níveis não formam uma escada obrigatória. Não inventar quantidade de níveis disponíveis nem chamar o nível 5 de pronto.', 'Compartimento de recompensa'),
    ],
    avoid=['Não chamar o item de “chave” ou “cartão” por suposição.', 'Não anunciar cinco níveis ativos; havia níveis ainda em desenvolvimento.', 'Não desenhar a braçadeira na cor laranja da identidade. Vermelho é um dado do evento.'],
    pending=['Castelos disponíveis e respectivos níveis.', 'Nome e aparência final do item de acesso; compartimento e interação de abertura.', 'Lista de recompensas e intervalo por castelo.']),
dict(name='Postos Militares', slug='04_Postos_Militares', scope='Apresentação dos quatro postos de nível 1 e função do Cartão do Posto Militar.', objective='Mostrar que o cartão abre a sala e que os quatro postos têm loot descrito como equivalente.',
    source='Revisão da reunião: quatro postos de nível 1, bots e zumbis, sala exige Cartão do Posto Militar. A fonte do cartão era provisória.',
    cards=[
        card('Quatro postos militares', 'Todos são de nível 1 e têm loot equivalente.', 'Quatro miniaturas equivalentes do posto, identificadas apenas como diagramas. Não colocar pontos em um mapa fictício nem desenhar um posto maior com recompensa aparentemente superior.', '4 postos | Nível 1'),
        card('Bots e zumbis defendem a área', 'Prepare-se para enfrentar os defensores.', 'Cena simples de aproximação com os dois tipos de inimigo. O texto não define arma, quantidade de bots ou obrigação de eliminar todos para abrir a porta.', 'Bots | Zumbis'),
        card('Leve o Cartão do Posto Militar', 'Ele é necessário para abrir a sala de recompensa.', 'Relacionar cartão à porta da sala e à recompensa atrás dela. A arte do cartão e da porta deve vir de referência real, se houver. Um esquema neutro pode explicar a relação sem fingir uma captura do jogo.', 'Cartão do Posto Militar | Sala de recompensa'),
    ],
    avoid=['Não ensinar que o cartão cai de qualquer bot. A fonte final ainda não foi fechada.', 'Não inventar uma trava de matar todos os defensores.', 'Não criar nomes, coordenadas ou diferenças de loot entre os quatro postos.'],
    pending=['Fonte final do cartão e aparência real do item.', 'Locais dos quatro postos, porta correta e interação de abertura.', 'Loot detalhado e cooldown.']),
dict(name='Banco', slug='05_Banco', scope='Item inicial, duração e regra de permanência ou cancelamento.', objective='Explicar que precisa haver alguém na área durante o roubo, mesmo se o iniciador sair.',
    source='Revisão da reunião: chave de grifo consumida; cinco minutos; raio de dez metros; ondas de bots; cancela se todos saem. Não foi confirmado vínculo a um grupo formal.',
    cards=[
        card('Comece com a chave de grifo', 'O item é consumido ao iniciar o roubo.', 'Chave de grifo em destaque e relação com o início do evento. Não mostrar marreta. Não apontar um alvo específico no banco sem referência confirmada.', 'Chave de grifo'),
        card('Mantenha alguém na área', 'O roubo dura 5 minutos, com ondas de bots. O raio de permanência é de 10 metros.', 'Diagrama de uma área circular e uma pessoa dentro, com as medidas em chamadas. Usar ícone de relógio com “5 min”, sem inventar um cronômetro real. Bots aparecem em segundo plano para mostrar as ondas. Não escolher como centro uma mesa, cofre ou NPC desconhecido.', '5 min | Raio de 10 m'),
        card('Quem iniciou pode sair', 'O roubo continua se outra pessoa permanecer na área.', 'Dois momentos: iniciador sai, outra pessoa continua dentro. Identificar uma relação entre permanência e continuidade. Não usar cores iguais para exigir grupo formal nem sugerir que qualquer pessoa distante sustenta o evento.', 'Uma pessoa fica | Roubo continua'),
        card('Se todos saírem, cancela', 'Não deixe a área vazia durante o roubo.', 'Contrastar área com alguém dentro e área vazia. Cancelamento deve ser marcado por X ou texto, nunca por uma caixa de dinheiro entregue. Ondas de inimigos podem aparecer de modo secundário.', 'Área vazia | Roubo cancelado'),
    ],
    avoid=['Não chamar as pessoas de membros de um grupo obrigatório.', 'Não inventar o ponto central do raio nem o alvo de uso da chave.', 'Não ilustrar pagamento automático, valor ou canal de recebimento desconhecido.'],
    pending=['Alvo e interação para usar a chave; referência exata da área.', 'Como receber a recompensa; valores e cooldowns.', 'Eventuais condições de grupo formal.']),
dict(name='Galpão', slug='06_Galpao', scope='Retirada do veículo, destino de venda e consequência do prazo.', objective='Explicar que o veículo é aleatório, deve ser vendido e desaparece ao fim do prazo.',
    source='Revisão da reunião: pé de cabra abre galpão; veículo aleatório; venda no desmanche do airfield; valor varia; veículo desaparece ao vencer o prazo. Dez minutos e seguranças não foram tratados como configuração final.',
    cards=[
        card('Abra com o pé de cabra', 'Use o item na porta e aguarde a abertura.', 'Pé de cabra ligado à porta do galpão. Representar espera por um símbolo sem duração numérica. Não desenhar tecla ou abertura instantânea como regra.', 'Pé de cabra | Porta do galpão'),
        card('Retire o veículo', 'O veículo recebido é aleatório.', 'Mostrar a porta aberta e uma possibilidade de veículo. Outras silhuetas podem ser opções esquemáticas sem prometer modelos. Não desenhar escolhe-o-seu-veículo ou um catálogo.', 'Veículo aleatório'),
        card('Venda no desmanche do airfield', 'Conclua a venda antes do prazo. O valor depende do veículo.', 'Relacionar veículo, deslocamento e venda no desmanche. Escrever o destino confirmado; não desenhar coordenadas, estrada real, preço ou botão de venda.', 'Desmanche do airfield | Venda'),
        card('O prazo acabou?', 'O veículo desaparece, mesmo se você estiver dentro.', 'Antes e depois: carro presente com jogador, depois contorno vazio do carro com indicação de desaparecimento. Não mostrar explosão ou morte do jogador. Relógio sem número, pois o prazo final ainda falta.', 'Prazo encerrado | Veículo desaparece'),
    ],
    avoid=['Não imprimir “10 minutos” como prazo definitivo.', 'Não inserir seguranças como inimigos já confirmados.', 'Não prometer modelo de veículo, preço ou morte do jogador no desaparecimento.'],
    pending=['Local e porta do galpão; ponto do desmanche e interação de venda.', 'Prazo final e ação que inicia a contagem; duração da abertura.', 'Valores, cooldown e situação final dos seguranças.']),
dict(name='Madeireira', slug='07_Madeireira', scope='Habilitação, retirada do caminhão, opção de pedreira e venda.', objective='Explicar que estacionar o caminhão não conclui a venda.',
    source='Revisão da reunião: Habilitação de Caminhão apresentada no escritório da missão; caminhão caçamba para uma das duas pedreiras; estacionar e vender ao trader antes do prazo.',
    cards=[
        card('Leve a Habilitação de Caminhão', 'Apresente o item no escritório da missão na madeireira.', 'Relacionar habilitação e escritório. Pedir referência real do item; não desenhar uma CNH comum com dados pessoais nem ensinar uma tecla não confirmada.', 'Habilitação de Caminhão | Escritório da missão'),
        card('Retire o caminhão caçamba', 'Leve-o a uma das duas pedreiras.', 'Caminhão caçamba e bifurcação esquemática para dois destinos equivalentes. Não inventar nomes, posições ou cores de marcadores. Não desenhar carga de madeira ou minério como requisito da missão.', 'Pedreira 1 | Pedreira 2'),
        card('Estacione no ponto de entrega', 'Parar o caminhão ainda não conclui a venda.', 'Mostrar caminhão estacionado num ponto genérico de entrega e uma indicação “Ainda falta vender”. Não sugerir que qualquer lugar da pedreira é válido.', 'Ponto de entrega | Ainda falta vender'),
        card('Faça a venda na pedreira', 'Venda pelo vendedor antes do fim do prazo.', 'Veículo no ponto e relação clara com o vendedor que recebe a venda. Mostrar conclusão da venda, sem valor ou interface fictícia. O timer, se usado, não traz minutos.', 'Vendedor da pedreira | Venda'),
    ],
    avoid=['Não prometer habilitação em qualquer Olga destruído.', 'Não confundir estacionar com vender nem vender carga com vender o caminhão.', 'Não aplicar o desaparecimento do Galpão a este caminhão; isso não foi confirmado.'],
    pending=['Madeireira, escritório, duas pedreiras, pontos e vendedores identificáveis.', 'Interação de início e de venda; prazo final e início da contagem.', 'Consumo ou reutilização da habilitação, valores e cooldown.']),
]

COMMON = '''# Black Bear: identidade da série de explicações visuais

Atualizado em 14/10/2026: uma capa 1080 x 1080 px por tutorial, além das páginas 1080 x 1350 px. Briefings para o Black executar. A direção visual foi aprovada pela usuária nesta conversa. As artes anteriores servem apenas como referências de linguagem; não serão produzidas novas imagens aqui. Este sistema vale para a série de explicações e não substitui uma identidade oficial pré-existente do servidor.

## Capa de cada tutorial
Produzir uma capa quadrada de 1080 x 1080 px para cada um dos sete tutoriais, além das 28 páginas já planejadas. Total: 7 capas + 28 páginas = 35 arquivos finais. A capa identifica a postagem no fórum; não é uma etapa do tutorial e não entra no contador n/N. Nome do arquivo: EVENTO_CAPA.png. Anexar a capa como imagem de apresentação da postagem; as páginas do tutorial entram na sequência interna, numeradas.

Manter paleta, fonte Inter e acabamento plano. Texto da capa: nome do evento; apoio opcional “Como funciona”; identificador BLACK BEAR discreto. Não incluir regras de claim, listas, prazos ou instruções na capa. Uma única ilustração representa a atividade. Título grande, de 100 a 120 px, em até duas linhas; apoio de 40 a 48 px. Evitar título ou elemento importante encostado nas bordas.

Como proposta de composição, manter o título e o elemento reconhecível da ilustração dentro de uma área central de 840 x 600 px (x=120 a 960, y=240 a 840). Fundo e detalhes secundários podem ocupar o restante. Essa área é um cuidado de design para possíveis recortes, não uma medida oficial ou garantia do Discord. Conferir uma capa no fórum real, em lista e galeria, no computador e celular, antes de repetir o modelo em todas.

Não recortar simplesmente a primeira página vertical para fazê-la caber no quadrado: a capa tem composição própria. O título e a imagem precisam funcionar como identificação em miniatura. As direções de arte específicas estão no início de cada briefing.

## Ideia central
Um guia de campo editorial para jogadores iniciantes: desenhos planos que explicam ação e consequência, texto curto, fundo claro e uma leitura previsível. Cada imagem deve responder a uma pergunta. A sequência explica o funcionamento conhecido; não recebe o rótulo de tutorial integral enquanto faltar uma etapa necessária.

## Paleta proposta para replicação
- Fundo: marfim #F1EFE6.
- Texto e contornos: carvão #202522.
- Destaques, setas e jogador principal: laranja #D95527.
- Inimigos ou elementos secundários: cinza #74786F; texto principal continua carvão.
- Exceção semântica: vermelho #B93030 para a braçadeira do chefe dos castelos e outros elementos cuja cor real seja relevante. Não substituir uma cor de gameplay pela cor da marca.

Predomínio de marfim e carvão. Laranja em pequenas áreas úteis, nunca tingindo toda a cena. Na etiqueta laranja, preferir texto carvão; branco só se o contraste no tamanho final tiver sido conferido. Cores são uma proposta operacional para reproduzir a estética aprovada, não valores medidos de uma marca oficial.

## Tipografia
Família recomendada: Inter, obtida no site oficial https://rsms.me/inter/download/. Uma família, pesos diferentes. Título: ExtraBold 800; ação e chamada: SemiBold 600; complemento: Regular 400. Não condensar artificialmente, não esticar letras e não usar fontes militares com desgaste. BLACK BEAR pode ficar em caixa alta; o restante, em frases normais, com acentos.

Em arte 1080 x 1350 px: título de 72 a 92 px, em até duas linhas; texto principal de 40 a 48 px; complemento de 34 a 40 px; chamada essencial de pelo menos 32 px. Identificador e contador podem ser menores, pois não carregam a regra. Ajustar a frase ou dividir a peça antes de reduzir a letra abaixo da leitura confortável no celular.

## Grade da peça
Formato principal: 1080 x 1350 px, proporção 4:5. Margens mínimas: 64 px. Cabeçalho com BLACK BEAR à esquerda, linha horizontal e contador n/N à direita. Título abaixo, alinhado à esquerda. Uma cena principal ocupa o centro. Rodapé traz uma ação ou consequência em até duas frases. Divisória fina separa cena e rodapé. Não repetir a mesma regra no título, na chamada e no rodapé.

Faixas indicativas: cabeçalho y=64 a 110; título y=145 a 290; cena y=330 a 1030; texto inferior y=1080 a 1260. As faixas são referência de organização, não molde rígido: um título de uma linha deve liberar espaço para a cena. O título não ocupa metade da imagem. Contador discreto; não usar números enormes.

Meta editorial por peça: cerca de 20 a 35 palavras úteis, além do identificador e contador. Chamadas somente onde ajudam a reconhecer um item, ação ou estado. Se os desenhos já explicam, retirar a chamada redundante. Número de peças definido pelo roteiro de cada evento; não preencher todos com quatro imagens por obrigação.

## Ilustração e continuidade
Arte plana com contornos consistentes e poucos detalhes. Jogador principal destacado em laranja; inimigos neutros. Repetir personagem, cenário e recipiente entre etapas de uma mesma sequência. Um inimigo vivo fica de pé; inimigo eliminado recebe X como anotação; acerto sem morte recebe apenas marca de impacto. Cadeado fechado significa bloqueio; caixa aberta significa liberação. Setas ligam causa e resultado.

Símbolos são anotações explicativas, não inventário, marcador, item ou interface do jogo. A quantidade de figuras é esquemática, não quantidade prometida de inimigos. Não inventar roupa obrigatória para o jogador. Nos castelos, a braçadeira vermelha do chefe é real na explicação e deve ser preservada.

## Referências visuais existentes
Usar apenas 01_evento.png e 03_caixa_bloqueada.png do material anterior como referência de linguagem: cenário reconhecível, chamadas curtas e estado da caixa. Não copiar literalmente todos os volumes, nem fazer o título crescer até dominar a composição. As peças antigas sobre matar o primeiro bot em Mercenários estão SUPERADAS. Nenhuma dessas artes antigas deve ser tratada como roteiro atual de claim.

## O que evitar
Soldados com aparência artificial ou fotorealismo genérico; brilho, fumaça dramática e sujeira sobre o texto; contornos e cartões em excesso; títulos comprimidos ou enormes; múltiplas regras numa imagem; setas sem relação clara; teclas, tempos, coordenadas, preços e modelos de item não confirmados; um símbolo que contradiga o texto.

## Entrega do Black
Arquivo editável em camadas: identidade/cabeçalho, título, cena, anotações e texto inferior separados. Uma prancheta por peça e uma prancheta de capa por tutorial. Nomear EVENTO_CAPA, EVENTO_01, EVENTO_02 etc. Exportar as 7 capas em PNG 1080 x 1080 e as 28 páginas em PNG 1080 x 1350, todas em sRGB, e guardar a fonte editável. Conferir as páginas em largura equivalente a 360 px: entender a ação sem ampliar; ler todos os textos essenciais; distinguir vivo, eliminado, bloqueado e liberado. Conferir as capas também na miniatura do fórum. Capturas reais entram como referência de item e ponto, sem alterar gameplay por estética.

## Limite do pacote
Entram sete explicações de funcionamento confirmado. Porto, Olgas, Pedreiros e novas cadeias de progressão ficam fora desta rodada: compradores por cor, identificação dos veículos participantes, condições da variante de combate e ordem/acessos finais ainda impedem fechar os respectivos roteiros. Isso não apaga o que já sabemos sobre eles; apenas evita um briefing que obrigue o designer a decidir mecânica.

Referências de design: https://www.nngroup.com/articles/good-visual-design/ e https://www.ibm.com/design/language/iconography/pictograms/design/. Fonte tipográfica: https://rsms.me/inter/. Estas referências orientam princípios; não são um pedido para copiar marcas ou pictogramas.
'''

# Download the official font release without installing anything on the host.
font_names = {}
try:
    cache=ROOT/'tmp'/'pdfs'/'briefings_black'/'Inter-4.1.zip'
    if cache.exists():
        font_zip=cache.read_bytes()
    else:
        req=urllib.request.Request('https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip', headers={'User-Agent':'BlackBearBriefing/1.0'})
        with urllib.request.urlopen(req, timeout=30) as resp:
            font_zip = resp.read()
    with ZipFile(BytesIO(font_zip)) as z:
        names=z.namelist()
        for style,key in [('Regular','Body'),('SemiBold','Bold'),('ExtraBold','Heavy')]:
            member=next(n for n in names if n.endswith(f'extras/ttf/Inter-{style}.ttf'))
            path=FONTS/f'Inter-{style}.ttf'
            path.write_bytes(z.read(member))
            pdfmetrics.registerFont(TTFont(key,str(path)))
            font_names[key]=str(path)
        licenses=[n for n in names if n.lower().endswith(('license.txt','ofl.txt'))]
        if licenses:
            (FONTS/'LICENSE.txt').write_bytes(z.read(licenses[0]))
except Exception as e:
    print('Fonte Inter indisponivel para incorporar:',type(e).__name__)
for key,name in [('Body','arial.ttf'),('Bold','arialbd.ttf'),('Heavy','arialbd.ttf')]:
    if key not in font_names:
        pdfmetrics.registerFont(TTFont(key,str(Path('C:/Windows/Fonts')/name)))
        font_names[key]='Arial (substituição no PDF; especificação continua Inter)'

COVERS = {
    'Mercenários': 'Um bot e uma caixa militar fechada, em uma composição central simples. Silhueta discreta de área militar ao fundo. A capa apresenta o combate e a recompensa, sem ensinar claim por eliminação ou por acerto.',
    'Airdrop': 'Um contêiner de suprimentos como elemento central, com bot e zumbi secundários reconhecíveis. Se usar fumaça vermelha, representá-la de forma plana e discreta. Não desenhar claim ou promessa de chave garantida.',
    'Castelos': 'Silhueta de castelo e chefe em destaque com braçadeira vermelha visível. Simplificar o fundo. Não mostrar uma chave ou cartão de modelo ainda indefinido, nem anunciar níveis disponíveis.',
    'Postos Militares': 'Silhueta de posto e sala de recompensa fechada, com uma representação neutra do cartão. Não criar um modelo de cartão oficial nem um mapa de localização. A capa identifica a atividade sem explicar a obtenção do item.',
    'Banco': 'Fachada genérica de banco e uma chave de grifo reconhecível como elemento de apoio. Não usar marreta, valores de dinheiro, cronômetro ou raio: esses detalhes ficam nas páginas internas.',
    'Galpão': 'Porta de galpão, pé de cabra e silhueta simples de um veículo. Composição única, sem catálogo de carros. Não prometer um modelo de veículo nem desenhar seguranças ainda não confirmados.',
    'Madeireira': 'Caminhão caçamba como foco e uma silhueta discreta de ambiente industrial. Não desenhar carga de madeira ou minério como requisito nem reproduzir uma rota fictícia entre as pedreiras.',
}
for e in EVENTS:
    e['cover'] = dict(width=1080,height=1080,title=e['name'],subtitle='Como funciona',scene=COVERS[e['name']],counted_as_step=False)

(EDIT/'00_Identidade_visual.md').write_text(COMMON,encoding='utf-8')
mds=[]
for e in EVENTS:
    text=f"# Briefing: {e['name']}\n\nAtualizado em 14/10/2026. Produção: Black. Entrega: 1 capa 1080 x 1080 px + {len(e['cards'])} páginas 1080 x 1350 px.\n\n**Escopo:** {e['scope']}\n\n**Objetivo:** {e['objective']}\n\n**Base:** {e['source']}\n\nAplicar a identidade do arquivo 00_Identidade_visual.md. Uma ação e uma consequência por cena; nenhuma etapa desconhecida deve ser resolvida pelo desenho.\n\n## Capa do tutorial - 1080 x 1080 px\n\n**Título exato:** {e['cover']['title']}\n\n**Apoio opcional:** Como funciona\n\n**Identificador:** BLACK BEAR\n\n**Direção de arte:** {e['cover']['scene']}\n\n**Composição:** uma cena central, título em até duas linhas e a mesma paleta/Inter das páginas. Manter título e elemento principal na área central de 840 x 600 px indicada na identidade. Sem regras ou instruções na capa. A capa não entra no contador das etapas; exportar como {e['slug'][3:]}_CAPA.png.\n"
    for i, c in enumerate(e['cards'],1):
        text+=f"\n## Peça {i}/{len(e['cards'])}\n\n**Título exato:** {c['title']}\n\n**Texto exato:** {c['text']}\n\n**Chamadas opcionais:** {c['labels']}\n\n**Direção de arte:** {c['scene']}\n"
    text+='\n## Cuidados de produção\n\n'+ '\n'.join('- '+v for v in e['avoid'])
    text+='\n\n## Fora do texto público: dados ainda ausentes\n\n'+ '\n'.join('- '+v for v in e['pending'])
    text+='\n\nNão apresentar esta sequência como guia integral de localização e execução até preencher as etapas essenciais ao seu escopo. Não inserir esses avisos de produção automaticamente na arte para jogadores.\n'
    (EDIT/(e['slug']+'.md')).write_text(text,encoding='utf-8')
    mds.append(text)

rule='''# Atualização de Mercenários - 13/10/2026

Fonte: correção direta da usuária nesta conversa, seguida de esclarecimento solicitado pelo assistente.

- O primeiro a acertar QUALQUER bot do evento ganha o claim. Não precisa eliminar o bot.
- A mudança vale somente para Mercenários. Não altera o Airdrop.
- Se quem acerta primeiro faz parte de um grupo, o claim é do grupo dessa pessoa.
- A condição conhecida de liberar a caixa continua: eliminar todos os bots.
- A usuária não detalhou alcance, presença de cada membro, mudanças de grupo, morte ou desconexão. Não anunciar esses complementos por suposição.

SUPERADOS: textos e imagens anteriores de Mercenários que atribuem o claim à eliminação do primeiro ou do último bot, ou dizem que um acerto sem eliminação não basta. As peças antigas foram preservadas como histórico. Para produzir novas peças, usar os briefings de 13/10/2026 e este registro.
'''
(EDIT/'08_Atualizacao_Mercenarios.md').write_text(rule,encoding='utf-8')
(ROOT/'outputs'/'Black_Bear_atualizacao_Mercenarios_2026-10-13.md').write_text(rule,encoding='utf-8')
full=COMMON+'\n\n'+ '\n\n'.join(mds)+'\n\n'+rule
(EDIT/'Briefings_completos.md').write_text(full,encoding='utf-8')
(OUT/'conteudo_briefings.json').write_text(json.dumps(EVENTS,ensure_ascii=False,indent=2),encoding='utf-8')
for source,new in [('01_evento.png','Referencia_01_contexto.png'),('03_caixa_bloqueada.png','Referencia_02_bloqueio.png')]:
    shutil.copy2(ROOT/'output'/'imagegen'/'Mercenarios_sequencia_v1'/source,REF/new)

INK=colors.HexColor('#202522'); BG=colors.HexColor('#F1EFE6'); ACC=colors.HexColor('#D95527'); GRAY=colors.HexColor('#74786F')
W,H=595.2756,841.8898
styles={
    'title':ParagraphStyle('title',fontName='Heavy',fontSize=28,leading=32,textColor=INK,spaceAfter=13),
    'h':ParagraphStyle('h',fontName='Bold',fontSize=13,leading=17,textColor=INK,spaceBefore=8,spaceAfter=6),
    'b':ParagraphStyle('b',fontName='Body',fontSize=10.4,leading=14.8,textColor=INK,spaceAfter=6),
    'small':ParagraphStyle('small',fontName='Body',fontSize=9,leading=12.5,textColor=INK,spaceAfter=5),
    'label':ParagraphStyle('label',fontName='Bold',fontSize=9.5,leading=13,textColor=ACC,spaceAfter=7),
    'card':ParagraphStyle('card',fontName='Bold',fontSize=11.3,leading=15,textColor=INK,spaceBefore=3,spaceAfter=3),
}
def p(text,kind='b'):
    return Paragraph(escape(text).replace('\n','<br/>'),styles[kind])
def bullet(text,kind='b'):
    return p('• '+text,kind)
def heading(title,sub):
    return [p(sub,'label'),p(title,'title')]
def rule_box(text):
    t=Table([[p(text,'b')]],colWidths=[499]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#E9E3D5')),('BOX',(0,0),(-1,-1),0.6,ACC),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),7)])); return t
story=[]
story+=heading('Briefings para o Black','BLACK BEAR / CONTEÚDO E DIREÇÃO DE ARTE / 14.10.2026')
story+=[p('Sete sequências para explicar o funcionamento confirmado dos eventos: 7 capas quadradas de 1080 x 1080 px + 28 páginas de 1080 x 1350 px. Textos prontos, direção de arte e identidade visual comum.'),Spacer(1,10),rule_box('MERCENÁRIOS: primeiro acerto em qualquer bot define o claim. Se quem acerta está em grupo, o claim é do grupo. Eliminar todos continua liberando a caixa.'),Spacer(1,15),p('Como usar o pacote','h')]
for t in ['Leia a identidade comum antes dos roteiros.', 'Cada briefing tem duas páginas: textos e direção de arte. O contador acompanha a quantidade de peças do evento.', 'Texto público e instruções de produção estão separados. O designer não precisa decidir regras de gameplay.', 'As referências antigas de claim em Mercenários estão superadas. Usar somente a redação atual.']:
    story.append(bullet(t))
story+=[Spacer(1,8),p('Conteúdos desta rodada','h')]
rows=[[p('Evento','small'),p('Entrega','small'),p('Foco','small')]]
for e in EVENTS: rows.append([p(e['name'],'small'),p(f"1 capa + {len(e['cards'])} páginas",'small'),p(e['scope'],'small')])
t=Table(rows,colWidths=[105,98,296],hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3DDCF')),('LINEBELOW',(0,0),(-1,0),0.8,INK),('LINEBELOW',(0,1),(-1,-1),0.3,colors.HexColor('#C8C7BE')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5)]));story+=[t,Spacer(1,12),p('Este pacote não afirma que todas as etapas de localização, ativação e abertura já estão fechadas. Cada sequência tem um escopo confirmado; os dados ainda ausentes ficam no briefing interno.','small'),PageBreak()]

story+=heading('Identidade visual da série','01 / SISTEMA COMUM')
story+=[p('Guia de campo editorial: a ilustração explica a ação e a consequência. Fundo claro, tipografia limpa, pouca cor e leitura previsível. A direção escolhida vale para esta série, sem substituir uma marca oficial existente.'),p('Paleta de reprodução','h')]
palette=[('Marfim','#F1EFE6','Fundo'),('Carvão','#202522','Texto e contornos'),('Laranja','#D95527','Destaque e ação'),('Cinza','#74786F','Elementos secundários'),('Vermelho','#B93030','Braçadeira do chefe')]
draw=Drawing(499,100)
for i,(name,hx,role) in enumerate(palette):
    x=i*101;draw.add(Rect(x,50,91,43,fillColor=colors.HexColor(hx),strokeColor=colors.HexColor('#C5C3B8'),strokeWidth=.5));draw.add(String(x,36,name,fontName='Bold',fontSize=9,fillColor=INK));draw.add(String(x,22,hx,fontName='Body',fontSize=9,fillColor=INK))
story+=[draw,p('Predomínio de marfim e carvão. Laranja só onde orienta o olhar. Cinza não substitui o texto principal. A braçadeira do chefe é vermelha: não adaptar uma cor de gameplay à paleta.'),p('Tipografia','h'),p('Inter: ExtraBold 800 nos títulos, SemiBold 600 nas ações e chamadas, Regular 400 nos complementos. Uma família; sem compressão, alongamento ou desgaste artificial.'),p('Download oficial: https://rsms.me/inter/download/','small'),p('Tamanhos em uma arte de 1080 x 1350 px','h')]
for t in ['Título: 72 a 92 px, em até duas linhas.', 'Texto principal: 40 a 48 px. Complemento: 34 a 40 px.', 'Chamada essencial: pelo menos 32 px. Identificador e contador discretos.', 'Se a frase não couber, reescrever ou dividir a peça antes de tornar a letra pequena.']:
    story.append(bullet(t))
story+=[p('Identificador','h'),p('Usar BLACK BEAR em texto ou o logotipo oficial já existente, se fornecido pelo servidor. Não inventar símbolo de urso nem novo logotipo. O contador n/N aparece sempre na mesma posição.'),PageBreak()]

story+=heading('Composição replicável','02 / GRADE E LINGUAGEM')
story+=[p('Formato 1080 x 1350 px, proporção 4:5. Margens mínimas de 64 px. Uma ação por imagem e uma cena que deixe o resultado visível.'),Spacer(1,7)]
d=Drawing(499,285)
ox,oy,aw,ah=15,2,208,260
d.add(Rect(ox,oy,aw,ah,fillColor=BG,strokeColor=INK,strokeWidth=.8))
bands=[(224,26,'BLACK BEAR                 n/N'),(183,38,'Título de 1 ou 2 linhas'),(54,124,'Cena: ação e consequência'),(14,30,'Texto curto do resultado')]
for y,hh,txt in bands:
    d.add(Rect(ox+12,oy+y,aw-24,hh,fillColor=colors.HexColor('#E8E4D8'),strokeColor=colors.HexColor('#C9C7BC'),strokeWidth=.4));d.add(String(ox+20,oy+y+hh/2-3,txt,fontName='Body',fontSize=8.3,fillColor=INK))
d.add(String(249,237,'Cabeçalho consistente',fontName='Bold',fontSize=11,fillColor=INK));d.add(String(249,217,'Título menor que a cena',fontName='Body',fontSize=10,fillColor=INK));d.add(String(249,179,'Chamadas só quando ajudam',fontName='Bold',fontSize=11,fillColor=INK));d.add(String(249,159,'Uma ilustração central',fontName='Body',fontSize=10,fillColor=INK));d.add(String(249,116,'Divisória fina',fontName='Bold',fontSize=11,fillColor=INK));d.add(String(249,96,'Sem caixas e bordas em excesso',fontName='Body',fontSize=10,fillColor=INK));d.add(String(249,52,'Rodapé com consequência',fontName='Bold',fontSize=11,fillColor=INK));d.add(String(249,32,'Não repetir a regra três vezes',fontName='Body',fontSize=10,fillColor=INK))
story+=[d,p('Esquema de composição. Não é uma nova arte do evento. As posições podem ser ajustadas, preservando margens e hierarquia.','small'),p('Ilustração e continuidade','h')]
for t in ['Contornos consistentes, detalhes essenciais e acabamento plano. Repetir personagem, cenário e recipiente entre as etapas.', 'Jogador principal em laranja; inimigos neutros. Acerto sem morte: impacto. Eliminação: X. Bloqueio: cadeado fechado. Liberação: caixa aberta.', 'Setas e símbolos são anotações explicativas, não UI ou itens novos. Quantidade de figuras não define quantidade de bots.', 'Cerca de 20 a 35 palavras úteis por peça. Título não deve dominar metade da imagem.']:
    story.append(bullet(t,'small'))
story+=[p('Evitar','h'),p('Soldados com acabamento artificial, efeitos dramáticos, texturas sobre a letra, fontes comprimidas, cartões em excesso e explicações que dependam de uma tecla, preço, prazo ou mapa inventado.'),PageBreak()]

story+=heading('Exemplos para entender o estilo','03 / REFERÊNCIAS JÁ EXISTENTES')
story+=[p('Estas duas imagens mostram a linguagem escolhida: cena contextualizada, ação legível e chamadas úteis. Servem como referência de estilo; não são modelos reais do mapa, itens ou número de inimigos.'),Spacer(1,6)]
imgs=[]
for f in ('Referencia_01_contexto.png','Referencia_02_bloqueio.png'):
    imgs.append(Image(str(REF/f),width=237,height=296.25))
t=Table([imgs],colWidths=[249.5,249.5]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),5)]));story.append(t)
story+=[Spacer(1,12),p('O que replicar','h')]
for t in ['Personagem e objeto recorrentes, para o jogador acompanhar a mudança de estado.', 'Pouco texto dentro da cena, com chamadas apontando para a informação correta.', 'Contraste entre caixa fechada e aberta; inimigo vivo e eliminado.', 'Linguagem gráfica plana e legível, sem aparência de captura falsa.']:
    story.append(bullet(t))
story+=[rule_box('Não copiar os textos de claim das antigas peças 2/4 e 4/4 de Mercenários. A redação atual é primeiro acerto em qualquer bot, com claim individual ou de grupo. Os dois exemplos desta página não ensinam a regra antiga.'),PageBreak()]

story+=heading('Uma capa para cada tutorial','ATUALIZAÇÃO / 14.10.2026 / FORMATO QUADRADO')
story+=[p('Produzir 7 capas de 1080 x 1080 px, uma por evento, além das 28 páginas verticais. A capa identifica a postagem no fórum e não entra no contador n/N.'),p('Texto e direção comum','h'),p('Nome do evento como título; apoio opcional “Como funciona”; BLACK BEAR discreto. Uma única cena representativa. Paleta, Inter e acabamento plano iguais aos do tutorial. Sem lista de regras, claim, prazo ou instruções.'),p('Composição','h'),p('Título de 100 a 120 px, em até duas linhas. Apoio de 40 a 48 px. Manter título e elemento reconhecível dentro da área central proposta de 840 x 600 px: x=120 a 960 e y=240 a 840. Fundo e detalhes secundários podem ocupar as bordas.'),p('A área central é uma proposta de design para acomodar possíveis recortes, não uma medida oficial ou garantia do Discord. Conferir uma capa em lista e galeria, no computador e celular.','small'),p('Identidade por evento','h')]
for e in EVENTS:
    story+=[p(e['name'],'card'),p(e['cover']['scene'],'small')]
story+=[p('Entrega','h'),p('Uma prancheta própria para a capa. Exportar EVENTO_CAPA.png em 1080 x 1080, sRGB. Não transformar a primeira página vertical em capa por recorte. A composição quadrada precisa preservar título e imagem em miniatura.','small'),PageBreak()]

for e in EVENTS:
    story+=heading(e['name'],f"BRIEFING / 1 CAPA + {len(e['cards'])} PÁGINAS / TEXTOS PARA DIAGRAMAR")
    story+=[p('Escopo: '+e['scope']),p('Objetivo: '+e['objective']),Spacer(1,5)]
    story+=[p('Capa / 1080 x 1080 px','card'),p('Título: '+e['cover']['title']+'. Apoio opcional: Como funciona. Identificador: BLACK BEAR.','small'),p('Cena: '+e['cover']['scene'],'small'),p('A capa não entra no contador das etapas. As páginas abaixo continuam em 1080 x 1350 px.','small'),Spacer(1,7)]
    for i,c in enumerate(e['cards'],1):
        block=[p(f"{i:02d}/{len(e['cards'])}  {c['title']}",'card'),p(c['text']),p('Chamadas opcionais: '+c['labels'],'small'),Spacer(1,7)]
        story.append(KeepTogether(block))
    story+=[Spacer(1,5),p('Identidade comum','h'),p('1080 x 1350 px; Inter; marfim, carvão e laranja. BLACK BEAR e contador constantes. Uma cena por peça. As chamadas são opcionais: remover se o desenho já comunicar a informação.','small'),p('Base de redação','h'),p(e['source'],'small'),PageBreak()]
    story+=heading(e['name']+' / execução','BRIEFING / DIREÇÃO DE ARTE E CUIDADOS')
    for i,c in enumerate(e['cards'],1):
        story.append(KeepTogether([p(f"Peça {i:02d}: {c['title']}",'card'),p(c['scene'],'small'),Spacer(1,5)]))
    story+=[p('Não sugerir pelo desenho','h')]
    for s in e['avoid']: story.append(bullet(s,'small'))
    story+=[p('Dados ausentes: instruções internas, fora da arte','h')]
    for s in e['pending']: story.append(bullet(s,'small'))
    story+=[PageBreak()]

story+=heading('Conferência e entrega','FECHAMENTO / PRODUÇÃO PELO BLACK')
story+=[p('Antes de finalizar cada sequência','h')]
for t in ['A cena ensina uma ação ou mudança de estado, em vez de apenas decorar o título.', 'A regra pode ser compreendida pela cena e por uma frase curta. A leitura é confortável em largura de 360 px.', 'Todas as peças repetem personagem, cenário, item e posição dos elementos comuns.', 'Textos essenciais não são cortados nem dependem de ampliar a imagem.', 'Acerto, eliminação, claim, bloqueio e liberação não foram confundidos.', 'Não há nome, tecla, localização, prazo, preço, equipamento ou condição de grupo inventados.']:
    story.append(bullet(t))
story+=[p('Arquivos de produção','h'),p('Arquivo editável em camadas, com uma prancheta por peça e uma capa por evento. Exportar 7 capas PNG de 1080 x 1080 e 28 páginas PNG de 1080 x 1350, todas em sRGB. Nomear EVENTO_CAPA, EVENTO_01, EVENTO_02 etc. Guardar a fonte editável para acrescentar respostas e capturas reais.'),p('Para fechar um tutorial integral','h'),p('Conferir início identificável, requisito inicial, ações, conclusão ou cancelamento e acesso à recompensa. Se ainda faltar uma etapa necessária, publicar somente a explicação de escopo conhecido, sem anunciar um guia integral.'),p('Fora desta rodada','h'),p('Porto: ainda falta o comprador por cor. Olgas: identificação dos veículos participantes. Pedreiros: condições da variante de combate e posse. Novas progressões: ordem e acessos finais. Esses dados permanecem para o Alan; não cabe ao Black resolvê-los pelo desenho.'),PageBreak()]

story+=heading('Fontes e atualização de regras','REGISTRO / ATUALIZADO EM 14.10.2026')
story+=[p('Base factual','h'),p('Revisão das mecânicas da reunião de 05/10/2026, explicações confirmadas e auditoria dos tutoriais, produzidas neste chat. A usuária informou que Alan aprovou a revisão. Não houve teste de servidor durante a preparação destes briefings.'),p('Atualização recebida em 13/10/2026','h'),rule_box('Mercenários: o primeiro a acertar qualquer bot ganha o claim; se faz parte de um grupo, o claim é do grupo. Só Mercenários muda. Airdrop conserva a regra registrada de eliminar o primeiro bot e claim individual.'),Spacer(1,12),p('Referências de design e fonte','h')]
for s in ['Nielsen Norman Group: Good Visual Design, Explained. Grade, hierarquia, cor e imagem com função. https://www.nngroup.com/articles/good-visual-design/', 'IBM Design Language: Pictograms / Design. Consistência de contornos, poucos detalhes e símbolos úteis. https://www.ibm.com/design/language/iconography/pictograms/design/', 'Inter, site oficial. Família e download: https://rsms.me/inter/ e https://rsms.me/inter/download/']:
    story.append(p(s,'small'))
story+=[p('Conteúdo do pacote','h'),p('Este PDF; identidade visual editável; sete briefings individuais em Markdown; versão consolidada; atualização de Mercenários; duas referências PNG com conteúdo compatível; arquivos de fonte e licença quando disponíveis. As artes antigas de claim não entram no pacote.'),p('Como atualizar','h'),p('Acrescentar respostas do Alan ao briefing do evento, revisar textos e cenas juntos e só então alterar o número de peças. Esta entrega delega a execução das imagens ao Black. Nenhuma nova arte final foi gerada aqui e nenhum conteúdo foi publicado no Discord.'),p('Tipografia incorporada ao PDF: '+ ('Inter' if all('Arial' not in v for v in font_names.values()) else 'Arial; a especificação de produção continua Inter')+'.','small')]

def page_bg(c,doc):
    c.saveState();c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFont('Bold',8);c.setFillColor(INK);c.drawString(48,H-33,'BLACK BEAR  /  BRIEFINGS PARA PRODUÇÃO');c.setStrokeColor(INK);c.setLineWidth(.5);c.line(48,H-41,W-48,H-41)
    c.setFont('Body',8);c.drawString(48,27,'14.10.2026  /  DIREÇÃO VISUAL E CONTEÚDO');c.drawRightString(W-48,27,str(doc.page));c.restoreState()

pdf=OUT/'Black_Bear_briefings_para_Black.pdf'
doc=SimpleDocTemplate(str(pdf),pagesize=(W,H),rightMargin=48,leftMargin=48,topMargin=64,bottomMargin=47,title='Black Bear - briefings para o Black',author='Black Bear / organização do conteúdo')
doc.build(story,onFirstPage=page_bg,onLaterPages=page_bg)
r=PdfReader(str(pdf))
print('PDF:',len(r.pages),'paginas')
for i,pg in enumerate(r.pages):
    text=pg.extract_text() or ''
    if len(text)<80: raise RuntimeError(f'Pagina vazia ou insuficiente: {i+1}')
(OUT/'verificacao.json').write_text(json.dumps(dict(updated='2026-10-14',pages=len(r.pages),fonts=font_names,covers=7,tutorial_pages=28,total_assets=35,events=[dict(event=e['name'],cover_size=[1080,1080],pieces=len(e['cards'])) for e in EVENTS]),ensure_ascii=False,indent=2),encoding='utf-8')

import pypdfium2 as pdfium
doc_render=pdfium.PdfDocument(str(pdf))
for i in range(len(doc_render)):
    im=doc_render[i].render(scale=1.2).to_pil()
    im.save(ROOT/'tmp'/'pdfs'/'briefings_black'/f'pagina_{i+1:02d}.png')

# Contact sheets are PDF review aids, not new game artwork.
from PIL import Image as PILImage, ImageDraw
paths=list((ROOT/'tmp'/'pdfs'/'briefings_black').glob('pagina_*.png'))
for start in range(0,len(paths),8):
    batch=paths[start:start+8]
    sheet=PILImage.new('RGB',(1200,900),'#dddcd5');dr=ImageDraw.Draw(sheet)
    for j,f in enumerate(batch):
        with PILImage.open(f) as im:
            im.thumbnail((278,396))
            x=(j%4)*300+10;y=(j//4)*450+27
            sheet.paste(im,(x,y));dr.text((x,y-18),f.stem,fill='#202522')
    sheet.save(ROOT/'tmp'/'pdfs'/'briefings_black'/f'contato_{start//8+1:02d}.png')

package=ROOT/'output'/'Black_Bear_pacote_briefings_para_Black.zip'
with ZipFile(package,'w',ZIP_DEFLATED) as z:
    for f in OUT.rglob('*'):
        if f.is_file() and f.suffix in ('.pdf','.md','.png','.ttf','.txt'):
            z.write(f,f.relative_to(OUT))
print('PACOTE:',package)
print('PEÇAS:',sum(len(e['cards']) for e in EVENTS))
print('CAPAS: 7; TOTAL DE ARTES PLANEJADAS: 35')
