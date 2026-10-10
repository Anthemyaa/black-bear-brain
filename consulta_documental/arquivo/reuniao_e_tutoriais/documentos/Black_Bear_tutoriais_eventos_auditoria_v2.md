# Black Bear - auditoria dos tutoriais para iniciantes

Revisão em 08/10/2026. Solicitação: verificar a frase sobre qualquer Olga destruído, a clareza dos textos e as lacunas para alguém que nunca fez os eventos.

## Resultado

Os onze textos iniciais contêm o fluxo geral de dez atividades e da cadeia existente. Ainda não formam onze guias completos para iniciantes. A redação curta deixa locais, alvos de interação, identificação de itens e finalização implícitos. A revisão corrige a formulação, mas não inventa os dados que a reunião não fornece.

A confirmação de Alan valida o relatório da reunião conforme informado pela usuária. Não acrescenta respostas às dúvidas específicas que o relatório já deixava abertas. Não houve teste com um jogador iniciante nem teste funcional do servidor nesta revisão.

## Questão dos Olgas: elegibilidade e chance são perguntas diferentes

1. Elegibilidade: quais Olgas permitem participar do evento?
2. Chance: ao abrir um Olga que participa do evento, a habilitação sempre vem?

A segunda pergunta tem resposta: não, é uma possibilidade de recompensa. A primeira não está explicitamente respondida para todos os Olgas destruídos do servidor.

Alan descreve vários Olgas destruídos vanilla espalhados pelo mapa e a abertura de seus porta-malas com lockpick. Explica que pode vir habilitação de barco ou caminhão. A recapitulação repete a origem no porta-malas e mostra um exemplo com habilitação de caminhão. A fala não confirma se todo Olga destruído tem a interação, se existem pontos selecionados ou se um carro de jogador que foi destruído também participa.

Fontes: transcrição cronológica em 01:15:06-01:16:26, 01:16:49-01:17:02 e 02:18:45-02:19:16; recorte de missões do áudio misto em `work/server_details_audio_audit.json`; cena do vídeo 2 em 20:05. A cena mostra uma carcaça, mas um exemplo visual não comprova uma regra universal.

### Redação corrigida para a origem das habilitações

> A Habilitação Náutica pode aparecer no porta-malas dos Olgas do evento espalhados pelo mapa. A abertura é feita com lockpick e não garante uma habilitação.

Para Habilitação de Caminhão, usar a mesma explicação com o nome correto do item.

Essa frase limita a afirmação ao evento descrito. Ela ainda precisa de uma foto ou regra de identificação para o jogador reconhecer o Olga participante. Não significa que já sabemos que somente alguns Olgas participam: isso também não foi estabelecido.

## Auditoria dos onze textos

| Tema | Onde o iniciante pode ficar sem saber o que fazer | Correção da redação | Informação essencial ainda necessária |
|---|---|---|---|
| Olgas | Qualquer carcaça serve? O que é um Olga? Onde conseguir lockpick? Onde mirar ou interagir? | Não generalizar para qualquer destruído; informar porta-malas, lockpick, tempo de interação e chance. | Quais Olgas participam; foto de identificação; ação/interação exata; origem do lockpick. |
| Galpão | Qual galpão? Qual porta? Como vender o carro? Quando começa o prazo? | Separar abrir, retirar, transportar e vender; manter desaparecimento ao fim do prazo. | Galpão e desmanche identificáveis, ponto de interação/venda, prazo e seu início. |
| Porto | Onde é o escritório? Como usar a habilitação? Qual porto compra a cor recebida? | Incluir origem do item e comprador por cor; não esconder a escolha de destino em uma frase genérica. | Tabela cor x porto, local/escritório, interação, prazo e entrega/venda. |
| Madeireira | Onde começa? Qual a diferença de entregar e vender? Onde estacionar? | Usar Habilitação de Caminhão e explicar que precisa estacionar e vender pelo trader. | Madeireira, pedreiras/pontos de estacionamento, vendedor, interação e prazo. |
| Postos militares | Onde consegue o cartão antes de chegar? Qual porta abre? Qual bot fornece? | Trazer a origem descrita do cartão para a preparação, com ressalva de configuração provisória. | Fonte final do cartão, identificação do posto/sala e interação de abertura. |
| Castelos | Precisa de item antes de entrar? Qual é o item do boss? Onde fica a recompensa? | Explicar que o item é obtido no chefe e identificar a braçadeira vermelha. | Local/nível do castelo, item final e compartimento de loot. |
| Banco | Onde usar a chave? Os dez metros partem de onde? Precisa de grupo? Como recebe ao terminar? | Se estiver sozinho, ele próprio permanece; acompanhado, basta alguém dentro; separar consumo, defesa e cancelamento. | Interação inicial, área/indicador, participação formal, recompensa e modo de recebê-la. |
| Airdrop | Como acha o evento? O que é bot e o que é zumbi? Qual zumbi tem a chave? | Explicar primeiro inimigo controlado pelo jogo, chave e dono separadamente; não exigir todos mortos sem fonte. | Localizador/marcador exato, busca da chave, caixa e posse em morte/desconexão. |
| Mercenários | Como identifica evento e caixa? Se matou o primeiro mas falta um inimigo, pode abrir? | Primeiro bot define dono; todos eliminados liberam a caixa; não confundir com NPC Receptador. | Identificação do evento/caixa, abertura e casos de posse/morte/desconexão. |
| Pedreiros | Que arma corpo a corpo funciona? Quem pode pegar os itens? | Dizer que tiros não funcionam e todos precisam ser derrotados; retirar a quarta etapa que só repetia o resultado. | Armas elegíveis, construção/caixa e regra específica de posse/acesso. |
| Progressão | Como inicia cada etapa? Qual chave serve em qual acesso? Onde é o submarino? | Explicar a dependência dos níveis 2 e 3, sem chamar a cadeia antiga de mapa final da temporada. | Guias próprios do Quartel-General, Facção e plataforma; itens/acessos; ordem final nova. |

## Problemas comuns de compreensão

- A preparação precisa incluir onde obter o item, e não apenas seu nome.
- Um jogador deve conseguir identificar o ponto inicial e o destino. Nome de local sem mapa, marcador ou imagem pode ser insuficiente.
- "Use o item" precisa indicar o alvo da interação. Tecla e texto do comando só devem ser preenchidos a partir do jogo, de imagem legível ou de confirmação específica.
- O fim deve mostrar como pegar os itens ou receber o pagamento. "Evento terminou" e "recompensa recebida" não são necessariamente a mesma etapa.
- Cada tutorial deve funcionar sozinho. O jogador do porto não precisa ler todo o manual para descobrir onde vem a habilitação.
- Usar português simples e manter o nome que aparece no jogo. Explicar em contexto: lockpick para abrir o porta-malas; trader como vendedor/comprador; boss como chefe; bot como inimigo controlado pelo jogo; loot como itens da recompensa.
- Um passo deve pedir uma ação. Uma regra explicativa, como quem é dono do loot, fica fora da numeração se não for uma ação.
- Uma foto do item ou local reduz ambiguidade, mas não fornece uma regra que não foi explicada.

## O que bloqueia o tutorial e o que pode ser complemento

### Essencial para executar

Identificar evento e itens; saber onde começar; saber com o que interagir; cumprir requisitos; conhecer destino da entrega; entender condição de sucesso/falha; saber quem e como recebe a recompensa. Em missões com prazo, definir tempo e início da contagem.

### Útil, sem exigir tabela completa na imagem principal

Porcentagem exata de drop quando o item já foi explicado como aleatório; catálogo completo de loot; tabela detalhada de preços; atributos completos dos inimigos; número de pontos existentes. Esses dados podem ficar em texto complementar quando forem conhecidos.

Cooldown é relevante para repetição; mostrar como identificar indisponibilidade pode ser suficiente no tutorial básico, desde que essa indicação exista e seja conhecida. Não inventar mensagem ou contador.

## Demais conteúdos

Patrol, helicóptero acionado por área, laboratório, PseudoGiant, áreas tóxicas, bunkers, covil, ursos especiais e prisão continuam com descrição parcial, sem todos os passos de execução. Fábrica de cimento, Exóticos e King of the Hill não têm informação suficiente para um tutorial; em alguns casos, a inclusão também não foi decidida. Não completá-los com regras genéricas de DayZ.

## Perguntas objetivas para completar a base

1. Todos os Olgas destruídos vanilla do mapa têm a interação ou apenas determinados pontos? Um Olga de jogador destruído participa? Como o jogador reconhece os que funcionam?
2. Onde o jogador obtém lockpick e pé de cabra e qual é o comando/alvo de interação dos Olgas e do galpão?
3. Quais são os quatro portos e qual cor cada um compra? Onde a habilitação é usada e como a venda é concluída?
4. Qual madeireira inicia a missão e quais são os pontos de estacionamento e venda das duas pedreiras?
5. Quais são os prazos finais das três entregas e em que ação a contagem começa?
6. Qual a fonte final do Cartão do Posto Militar e qual porta abre? Como são identificados os bots que podem fornecê-lo?
7. Qual item o chefe do castelo entrega e onde ele é usado em cada nível?
8. Onde a chave de grifo é usada no banco, como a área aparece e como a recompensa é recebida? Acompanhantes precisam de grupo formal?
9. Como são identificados airdrop e mercenários e abertas as caixas? O que acontece com a posse depois de morte ou desconexão?
10. Quais armas funcionam nos pedreiros e quem pode pegar os itens depois de derrotar todos?
11. Qual é a ordem final das progressões e quais itens abrem cada acesso? Como iniciar e concluir cada etapa, incluindo o submarino?

## Arquivos revisados

`Black_Bear_tutoriais_eventos_textos_v2.md` contém os fluxos reescritos e as lacunas por atividade. Os arquivos v1 foram mantidos como histórico e marcados como substituídos. O relatório e o PDF da reunião permanecem registros da revisão anterior; esta auditoria trata da qualidade dos tutoriais, sem alterar retroativamente a reunião.
