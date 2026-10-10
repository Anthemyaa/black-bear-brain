# Black Bear — revisão das mecânicas do servidor
Revisão em 06/10/2026 da reunião de 05/10/2026. Escopo: gameplay, eventos, missões, farms, traders, progressão e informação necessária para tutoriais de jogadores.

Este documento amplia o resumo anterior. Usa as transcrições das seis fontes individuais, a conferência do WAV misto e as imagens dos dois vídeos. **Detalhes omitidos do resumo** e **detalhes que a reunião deixou sem definição** são situações diferentes.

Os horários das falas são aproximados e relativos ao início dos áudios. Os horários identificados como “vídeo 1” ou “vídeo 2” pertencem aos próprios arquivos. A transcrição continua automática; a análise registra explicações e demonstrações, sem testar o código ou confirmar o estado final do servidor.

## 1. Como interpretar os tipos de conteúdo
O Alan usa “missão” e “evento” de maneira alternada e, em alguns momentos, corrige a classificação durante a fala. A distinção funcional é:

| Tipo | O que o jogador faz |
|---|---|
| Missões em locais fixos | Encontra um item e vai ao local de galpão, porto ou madeireira para iniciar uma atividade. |
| Eventos independentes | Banco, postos militares e castelos/chefões podem ser enfrentados sem concluir uma cadeia anterior, conforme a capacidade do jogador e os requisitos daquele local. |
| Eventos dinâmicos | Aparecem em tempos aleatórios; a explicação cita **marcadores amarelos**. Incluem as missões de inimigos e o airdrop. |
| Eventos progressivos | Um item obtido numa etapa dá acesso à próxima. A ordem e os pré-requisitos precisam ser respeitados. |

**Não existe uma progressão obrigatória entre todos os eventos do mapa.** O jogador não precisa completar castelo nível 1 para poder enfrentar o nível 2, por exemplo. Isso é diferente das cadeias por chaves.

Referências de fala: aproximadamente 01:10:30; 01:17:55–01:18:15; 01:27:44–01:28:14; 01:59:12–02:01:04.

## 2. Missões de veículos e exploração

### Galpão
- É uma missão nova em local fixo.
- O item inicial é um **pé de cabra encontrado no mapa**.
- Abrir a porta terá **tempo de interação**; a demonstração instantânea não representa o tempo normal.
- O veículo disponibilizado é **aleatório**, e veículos diferentes terão valores de venda diferentes.
- O objetivo é vender o veículo no **desmanche**, situado no airfield segundo a apresentação.
- Alan menciona **cerca de dez minutos** para o trajeto no PvE. É o valor descrito no planejamento, não um timer final conferido na configuração.
- Ao vencer o prazo, o **veículo desaparece**, inclusive se o jogador ainda estiver dirigindo.
- Na recapitulação, Alan decide adicionar um gatilho para **bots seguranças**. A lista de ideias visível cita **dois ou três seguranças fracos**. É uma adição anotada para fazer, não implementação comprovada.

O que ainda falta para um tutorial definitivo: duração da abertura, tabela de veículos/valores, cooldown, confirmação do prazo por local e comportamento final dos seguranças.

Fala: 01:10:30–01:12:07; recapitulação 02:16:17–02:17:21. Nota sobre seguranças: vídeo 2, 26:30.

### Porto
- Há **quatro portos e quatro cores de barco**, conforme a explicação.
- Cada porto tem um trader que **compra uma cor específica**.
- O item mostrado posteriormente chama-se **Habilitação Náutica**. A descrição orienta a apresentá-lo no escritório do local da missão para iniciar a entrega.
- Usar a habilitação disponibiliza um barco, que deve ser vendido **em outro porto** que aceite sua cor.
- Existe prazo de entrega, mas **seu valor exato não foi informado**.
- A habilitação pode ser obtida nos Olgas destruídos.
- Na primeira demonstração o item não estava disponível naquele ambiente; na segunda parte sua arte e descrição aparecem.

O que ainda falta: quais cores cada porto compra, local exato de cada ponto, valor de venda, timer, cooldown e destino da habilitação após o uso. Não aplicar automaticamente a todos os barcos o comportamento descrito especificamente para o veículo do galpão.

Fala: 01:12:15–01:13:37; 02:15:49–02:16:11; 02:18:13–02:18:40. **Evidência visual nova: vídeo 2, 19:16–19:20.**

### Madeireira
- O item inicial é a **Habilitação de Caminhão**.
- O jogador retira um caminhão caçamba/dumper e o leva a **uma das duas pedreiras**.
- Há duas opções de destino; não foi descrito como entrega a uma única pedreira obrigatória.
- O veículo deve ser estacionado no local, e a venda é feita pelo trader.
- Há prazo definido para a missão; a quantidade exata de minutos não foi informada.
- A arte da habilitação aparece ampliada no vídeo. Sua descrição relaciona o item à autorização para iniciar o serviço de transporte no escritório da missão.

O que ainda falta: tempo da missão, cooldown, valor de venda, regras de consumo/reutilização da habilitação, acesso e sinalização dos pontos.

Fala: 01:13:45–01:14:44; 02:17:28–02:18:20. Imagem: vídeo 2, 19:05.

### Olgas destruídos
- São carros **vanilla destruídos** distribuídos pelo mapa.
- O jogador precisa encontrar um **lockpick** e abrir o porta-malas com tempo de interação.
- Há **chance** de encontrar habilitação náutica ou de caminhão; não é recompensa garantida em cada carro.
- A fala também cita outros itens de loot, como arma simples e itens de farm ilegal do jogo.
- Esses carros **não terão marcador no mapa**.
- O tempo até a reposição do porta-malas **não ficará visível** para o jogador.
- Alan cita **mais de sessenta carros** e **aproximadamente doze horas de cooldown** como planejamento para incentivar exploração.
- O vídeo mostra uma Habilitação de Caminhão na bolsa de loot após um exemplo de abertura. Essa única ocorrência não permite calcular a chance de drop.

O que ainda falta: tempo de interação, porcentagens por item e confirmação da quantidade/cooldown final.

Fala: 01:14:44–01:17:05; 02:18:45–02:19:21. Imagem: vídeo 2, 20:05–20:10.

## 3. Eventos independentes: postos, castelos e banco

### Postos militares
- São **quatro postos novos de nível 1**.
- O loot foi descrito como equivalente entre os quatro.
- Há bots e zumbis defendendo a área.
- O acesso à sala de loot exige **Cartão do Posto Militar**; a mensagem da porta aparece no vídeo.
- Na configuração provisória descrita, esse cartão tem **chance de cair dos bots que circulam pelo mapa**. Não foi apresentado como drop garantido de todo bot.

Faltam: chance de drop, identificação dos bots elegíveis, conteúdo completo de loot, cooldown e eventuais mudanças da fonte do cartão. Fala: 01:18:21–01:19:34. Imagem: vídeo 1, 28:00.

### Castelos/chefões
- O evento já existia; recebe mudanças de terreno/layout.
- Entrar na área gera inimigos.
- O boss é identificado pela **braçadeira vermelha**.
- O jogador derrota o boss e usa o item de acesso obtido nele para abrir o compartimento de loot.
- Alan alterna entre cartão e chave e cogita mudar o item; **o tipo/nome final não fica fechado**.
- São **cinco níveis previstos**, com quatro configurados na demonstração.
- É possível enfrentar um nível mais alto sem completar os anteriores, desde que o jogador tenha condições.

Faltam: configuração final do nível 5, nomes de itens, localização/abertura dos compartimentos, loot e cooldown por nível. Fala: 01:19:44–01:23:57.

### Roubo ao banco
- É evento existente, com alteração do item inicial: **chave de grifo / pipe wrench**, substituindo a marreta.
- O item é **consumido/destruído ao iniciar**.
- A duração explicada é de **cinco minutos**, com raio de **dez metros** e ondas de bots.
- Quando há outras pessoas acompanhando o roubo, **pelo menos uma precisa permanecer no raio**; outras podem sair.
- O indicador aparece para quem está sustentando o roubo. O iniciador sair e deixar de enxergar o indicador **não significa, por si só, que o evento acabou**, se outra pessoa ficou.
- Se todos saírem da área, o evento cancela.
- Existem **cooldown individual** e **cooldown global**. Isso permite que outra pessoa esteja apta antes do jogador que acabou de roubar, conforme os dois timers.

**Correção de precisão:** a fala descreve pessoas acompanhando o evento. Ela não estabelece claramente, nesse trecho, que precisam pertencer a um grupo formal do sistema do jogo. A redação anterior que dizia simplesmente “membro do grupo” era mais específica do que a fonte permite.

Faltam: números dos dois cooldowns, quantidade/valor de recompensa e confirmação de eventuais condições de grupo. Fala: 01:24:13–01:27:44. Indicador na imagem: vídeo 1, 35:00.

## 4. Dinâmicos: aparecimento, acesso ao loot e claim

### Airdrop
- É descrito com **bots e zumbis**, além do contêiner.
- A chave é procurada em um zumbi; a explicação não fornece uma tabela detalhada de drop.
- Na primeira explicação, Alan atribui o loot a quem abre o contêiner.
- Depois da discussão, a **recapitulação final muda o critério para quem mata o primeiro bot**.
- Outra pessoa pegar a chave e abrir o contêiner não lhe concede acesso ao loot, conforme a conclusão verbal.
- O claim foi descrito como **individual**. Integração com grupo é possibilidade futura.
- Claim e abertura são requisitos distintos: o jogador continua precisando da chave para abrir.
- O vídeo mostra contêiner, fumaça vermelha e inimigos. Isso não testa a exclusividade de loot entre dois jogadores.

Faltam: intervalo de aparecimento, duração do evento, tabela de loot, limites/expiração/transferência do claim, efeito da morte/desconexão de seu titular e configuração final de grupos.

Fala inicial: 01:28:21–01:29:35; discussão 01:31:45–01:34:05; conclusão: **02:20:22–02:20:41**, aproximadamente **21:22–21:41 no vídeo 2**.

### Mercenários
- É **uma revisão de missão que já existia**, recebendo nome e sistema de claim.
- Aparece um grupo de bots em uma **área militar**, com caixa.
- **Eliminar todos os bots** é a condição para liberar o loot.
- A regra inicial era claim por quem eliminasse o último bot; na discussão Alan aceita mudar para **quem elimina o primeiro bot**.
- O loot militar é relacionado a armas, segundo a descrição.
- Definir quem é o dono e liberar a caixa são etapas diferentes. Matar o primeiro bot não libera imediatamente todo o loot.

Faltam: quantidade/tipos de bots, localizações possíveis, intervalo/duração, loot detalhado e condições finais do claim. Fala: 01:29:53–01:31:42; 01:34:18–01:35:34; recapitulação 02:20:50–02:21:04.

### Pedreiros
- É **nova variante** da missão de inimigos, localizada em construções.
- Os inimigos foram descritos como **imunes a tiros** e derrotados **corpo a corpo**.
- É necessário derrotar **todos os pedreiros da construção** para liberar o loot.
- O loot é relacionado a **construção**, em contraste com o loot militar.
- A explicação usa “mesmo esquema”; isso não detalha todas as condições de claim específicas da variante. A conclusão sobre o primeiro bot não substitui essa confirmação específica.

Faltam: pontos de spawn, armas corpo a corpo elegíveis, quantidade/resistência dos inimigos, loot, timers e confirmação do claim da variante. Fala: 01:34:26–01:35:34; retomada 01:58:49–01:58:57.

### Patrol e helicóptero acionado por área
- O **Patrol** é uma novidade: helicóptero de patrulha com rota e tempo de aparecimento.
- Alan pensa usá-lo como **nível 1 comum**: a chave obtida encaminharia o jogador a uma das linhas de progressão.
- Esse desenho de entrada ainda é apresentado como proposta.
- Alan descreve **outro recurso** que cria gatilhos para gerar helicóptero ao entrar numa área. É uma forma adicional de aumentar a dificuldade de determinados eventos.
- A alegação de que seria desenvolvimento exclusivo é fala do Alan, não comprovação de exclusividade de mercado.

Faltam: rotas, frequência, duração, dificuldade, loot/chaves, probabilidade de cada linha e áreas que acionam o outro recurso. Fala: 02:02:19–02:03:47; 02:29:11–02:30:10.

### King of the Hill
Foi uma possibilidade de evento contra bots. **A decisão de incluir ainda não estava tomada.** Não há regras suficientes na reunião para descrever objetivo, duração e recompensa como se estivessem configurados. Fala: 01:36:04–01:36:18.

## 5. Progressões, laboratório, bunkers e bosses

### Cadeia existente e expansão proposta
A cadeia já existente é **Quartel-General (nível 2) → Facção (antigos Saqueadores) → plataforma/petroleira no mar**. O item adquirido na etapa anterior permite acessar a seguinte; os itens têm explicações de uso. O acesso final mencionado é **teleporte pelo submarino**. A cadeia pode ser feita novamente desde o início.

**Detalhe recuperado na revisão do áudio:** por volta de **01:59:58–02:00:14**, Alan explica que o **nível 2 fornece uma chave para o nível 4**, e que é preciso passar também pelo **nível 3 para obter outro acesso usado no nível 4**. Portanto, chegar ao último evento e acessar tudo nele exigem recursos de dois eventos anteriores. A forma linear resumida anteriormente não mostrava essa dependência dupla.

Esse trecho ficou prejudicado no corte de processamento original às duas horas de gravação. O novo reconhecimento do WAV recuperou a explicação, e um segundo modelo local, aplicado a um recorte curto sem essa divisão, reconheceu os mesmos níveis e a necessidade dos dois eventos. Continua sendo conferência automática, não escuta humana nem teste do servidor.

As propostas de expansão incluem:
- Patrol como entrada de nível 1, com chave que direciona à linha do quartel, à linha militar ou à linha de bunkers.
- Um novo item chamado **Segredos Militares** na linha militar.
- Laboratório aprimorado, **porta-aviões**, Pavlovo e área tóxica do navio.
- Integração dos **dois bunkers** à progressão, com mudança na obtenção de cartão: um evento dinâmico em área tóxica daria acesso ao bunker.
- Uma a quatro linhas possíveis; **quantidade e ordem final ainda sem definição**.

A existência de locais ou marcadores no mapa não estabelece que todos esses encadeamentos estejam prontos. O próprio Alan diz que passaria informações adicionais quando definisse a ordem.

Fala: 01:59:12–02:06:21. A área tóxica do navio e a plataforma aparecem no vídeo 2, respectivamente por volta de 06:00 e 30:30.

### PseudoGiant
O Pseudo deixaria a arena própria e passaria a integrar o **laboratório**, como inimigo forte/boss dentro da progressão, sem ser o inimigo principal daquele conteúdo.

Alan descreve:
- Remoção do ataque que arremessa o personagem para cima.
- Golpe que causa desmaio de forma garantida na lógica explicada.
- Intenção de resolver desync/arma presa e impedir que posição elevada evite o efeito.
- Geração de **mutantes junto da criatura**, comentada na demonstração.

A lista de alterações mostrada acrescenta correções de alvo: não manter foco indevido em jogador desmaiado e não ficar parado sem agir. São correções descritas/anotadas; não teste nosso de todos esses comportamentos.

Faltam: acesso e posição final no laboratório, recompensa, resistência/dano, frequência e configuração final dos mutantes. Fala: 02:07:03–02:10:09. Menu: vídeo 2, 08:30; notas: 28:00–28:30.

### Black Bear, ursos e prisão
- O covil antigo foi removido conforme a fala; a nova arena, maior e ao norte, **ainda precisava ser construída**.
- Alan pretende fortalecer o Black Bear e torná-lo boss principal.
- Os ursos especiais deixariam pontos fixos e a restrição noturna: no desenvolvimento, são descritos com **spawn aleatório em qualquer horário**.
- Manter as cores dos ursos ainda estava em discussão.
- **A forma final de acesso ao novo covil não foi definida.** A antiga obtenção de chave por ursos coloridos à noite não deve ser reapresentada automaticamente como regra nova.
- A fábrica de cimento ainda estava sob avaliação.
- A prisão continua descrita como evento final/mais difícil e **fonte exclusiva de armas de 20 mm**, segundo Alan. Isso não estabelece uma chave ou ordem de acesso que não foi explicada.

Faltam: nova arena, acesso, loot, spawn/dificuldade final dos ursos e eventuais alterações de gameplay da prisão. Fala: 02:10:12–02:14:23.

## 6. Traders, farms e mudanças para o jogador
| Local/atividade | Informação presente na reunião |
|---|---|
| Área segura | Primeira quest leva o jogador até lá. Traders básicos, quests principais, P2P, depósito/saque, garagens e veículos. Nome da localidade no áudio ainda requer conferência. |
| Moedas | Os menus mostram **Bear Cash** e **Bear Coin**. As regras completas de obtenção/conversão não foram explicadas nessa apresentação. |
| Armaduras VIP | Existe upgrade de armaduras/roupas VIP obtidas em eventos. Custos, requisitos e níveis não foram detalhados. |
| Bases VIP | Ponto de visualização para conhecer as bases; foi descrito como visita/visualização, com construção proibida nesse espaço. |
| Caçador | Compra peixes inteiros ou filés; Alan diz que filé paga mais. Compra carnes, partes/gordura, peles especiais e pele do Black Bear. |
| Lenhador | Novo farm inicial: toras, gravetos e cascas. Não confundir esse trader com a missão de caminhão da madeireira. |
| Black Bar | Mudança de localização; comércio/farm de bebidas e destilaria. Parte do mod não estava naquele ambiente inicial. |
| Pedreiras | Duas localizações; venda de minérios/lingotes e pedras pequenas/grandes, além da entrega de caminhão. O menu mostrado ainda diz Mineiro. |
| Agricultor | Vendas de frutas, cogumelos e plantações saem da safe para um ponto próprio; o jogador precisa deslocar os produtos até ele. |
| Apicultor | Farm de mel e equipamentos/roupas associados; mudança de localização foi explicada. O changelog mostrado registra ajustes adicionais de valor e tempo, listados abaixo. |
| Equipamentos de farm | Provisoriamente na safe: apicultura, mineração, produção de álcool e outros equipamentos. Impressão é mencionada, mas sua operação não é explicada. |
| Desmanche | Compra veículos e peças relacionados às missões, no airfield. |
| Área ilegal do jogo | Trader de produtos ilegais virtuais; cientista com NBQ e compra de item ligado ao Pseudo; colecionador transferido para essa região. |
| Receptador | É o antigo trader Mercenário renomeado, colocado fora da Black; paga menos por armas do que a Black. Não confundir esse NPC com o evento dinâmico Mercenários. |
| Black/mercado negro | Nova ponte e acesso descrito como obrigatório por ela; distribuição de compra e venda de armas em pontos separados. Dois ou três traders adicionais ainda sem função definida. |
| Cozinha | Possibilidade de receitas e trader específico; ainda não estava configurada. As notas identificam o mod CookZ e apontam configuração pendente. |
| Quests de NPC | Possíveis objetivos de matar, coletar, visitar e realizar atividades; inclusão condicionada ao tempo. |

Falas principais: 00:51:53–01:09:22; 02:14:26–02:15:00; recapitulação 02:21:37–02:21:56.

## 7. Informações adicionais lidas nas telas
Esta seção traz **anotações visíveis de mudanças**, e não confirmação do estado ativo do servidor. É aqui que a revisão do vídeo encontrou detalhes que a análise anterior não tinha registrado.

| Anotação visível | O que pode ser registrado com segurança | Referência |
|---|---|---|
| Quest inicial | Lista alteração da recompensa de “Bem-vindo ao Black Bear” de **10 mil para 25 mil**. Conferir o valor final antes de publicar como regra. | Vídeo 2, 26:30 |
| Pendrives | Lista mudança do sistema de obtenção, com referência a **missões → trader**. Não descreve o fluxo nem os requisitos completos. | Vídeo 2, 26:30 |
| Missão Exóticos | O nome aparece listado, mas **a mecânica não é explicada de forma suficiente** nos trechos examinados. Não associar automaticamente a pedreiros, ursos ou outro evento. | Vídeo 2, 26:30 |
| Seguranças do galpão | Nota de **dois ou três fracos**, em bloco de ideias anterior ao changelog. Planejamento. | Vídeo 2, 26:30 |
| Itens do agricultor | Restrição de armazenamento em **garagem virtual e inventário seguro**. A lista não fornece identificação completa dos itens afetados. | Vídeo 2, 28:00–28:30 |
| Chaves de veículos | **Inventário seguro para chaves**, com anotação de disponibilização para todos os jogadores. Regras de uso e limites não descritos. | Vídeo 2, 28:00–28:30 |
| Mel | Valor do pote listado de **2 mil para 4 mil**; tempo de produção de **duas para cinco horas**. A moeda e a configuração final não são confirmadas por essa anotação isolada. | Vídeo 2, 28:00–28:30 |
| Comida | Redistribuição de alimentos do **MegaFoodPack**; pontos/chances de loot não detalhados. | Vídeo 2, 28:00–28:30 |
| Itens de base | Desativação de dano em itens do mod **Rag Base Items**. Não generalizar para toda construção do servidor. | Vídeo 2, 28:00–28:30 |
| Reparo de veículo | Redução do consumo do notebook no reparo de veículos no elevador; quantidade/custo final não informado. | Vídeo 2, 28:00–28:30 |
| Armaduras | Remoção de uma variação identificada como **95%**; a linha segue com texto cortado. Não reconstruir os ajustes não legíveis. | Vídeo 2, 28:30 |
| Perspectiva nos eventos | Nota de remoção de “force 1pp” em laboratório e nas arenas antigas de Pseudo/covil; alcance final requer confirmação, especialmente porque essas arenas são removidas. | Vídeo 2, 28:30 |
| Áreas e defesa | Modificação do aeroporto de Krasnostav, revisão de gatilhos da fortaleza e ajuste das barreiras da ilha Skalisty. O áudio explica a nova ponte e proibição de acesso nadando. | Vídeo 2, 28:30; fala 01:06:37–01:07:08 |

A mesma lista tem uma seção **Pensar**. Ali aparecem ideias de sistema de reputação que libera NPCs/quests, infestação manual de zumbis, ajustes de armas/VIP e claim por grupo. **São possibilidades de estudo, não novidades confirmadas para a abertura.** Fonte: vídeo 2, 28:40, com seção identificável pelo encadeamento das páginas.

O texto de “temporada atual” exibido no Discord por volta de 27:00 inclui informações de contexto de temporada anterior. Ele não deve ser usado automaticamente para preencher a configuração nova. Por exemplo, sua taxa de conversão e seus antigos timers não foram transferidos para as regras acima.

### Imagens de referência desta revisão
[Habilitação Náutica — vídeo 2, 19:18](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_revisao_cenas/Habilitacao_Nautica_video2_19m18s.png) · [Alterações e ideias — vídeo 2, 26:30](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_revisao_cenas/Changelog_video2_26m30s.png) · [Farms, chaves e demais ajustes — vídeo 2, 28:30](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_revisao_cenas/Ajustes_video2_28m30s.png) · [Seção de possibilidades — vídeo 2, 28:40](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_revisao_cenas/Ideias_video2_28m40s.png)

## 8. O que efetivamente falta para os tutoriais
| Tema | Informação ainda ausente, provisória ou sem confirmação final |
|---|---|
| Galpão | Abertura, cooldown, tabela de veículos/preços, prazo final e seguranças implementados. |
| Porto | Mapeamento das cores/compradores, locais, prazo, recompensa, cooldown e consumo da habilitação. |
| Madeireira | Prazo, valor, cooldown, itens consumidos/reutilizáveis e pontos de venda. |
| Olga | Tempo de abertura, chances e confirmação do cooldown/quantidade. |
| Postos militares | Chance/fonte final do cartão, conteúdo de loot e cooldown. |
| Castelos | Item final, nível 5, loot/cooldown por nível e acesso aos compartimentos. |
| Banco | Números dos cooldowns individual/global, recompensa e condição formal de grupo, se houver. |
| Dinâmicos | Frequência, duração, locais possíveis, loot, condição de expiração do claim e efeito de morte/desconexão. |
| Pedreiros | Armas elegíveis, dificuldade, loot e claim específico da variante. |
| Patrol | Rotas/tempo, forma de enfrentar, drop e destino das chaves. |
| Progressões | Ordem final, chaves, locais, disponibilidade e cadeia militar/bunkers completa. |
| Pseudo/Black Bear | Acesso final, resistência/dano, loot, spawn e confirmação das mudanças descritas. |
| Farms | Receita/insumos, produção, custos, preços e mudanças de armazenamento por item. |
| Armaduras/moedas | Níveis/custos de upgrade e regras de obtenção/conversão. |
| Missão Exóticos/pendrives/impressão | Referências existem, mas faltam descrição e funcionamento suficientes. |
| Quests e propostas | Quais de fato entram, objetivos, recompensa e disponibilidade. |

A reunião já fornece o **fluxo básico de várias mecânicas**. Ela não fornece todos os parâmetros para um tutorial definitivo. Por volta de **02:54:38**, Alan diz que passaria detalhes como tempo de abertura, cooldown e loot quando fossem necessários, porque nem tudo estava pronto.

## 9. Precisão da revisão
- Os FLACs foram transcritos integralmente no trabalho anterior. Nesta revisão, foram relidas as falas pertinentes às mecânicas e feito novo reconhecimento automático de **quatro trechos do WAV, somando 25m55s**, sobre banco, dinâmicos, progressão e missões. Um recorte adicional de **43 segundos** foi conferido com outro modelo local para verificar a explicação dos níveis 2, 3 e 4. Resultados preservados separadamente.
- Foram revisitadas as referências dos dois vídeos e extraídos detalhes adicionais das páginas de alterações e da Habilitação Náutica.
- Os vídeos cobrem duas faixas da reunião: aproximadamente 00:50:49–01:36:30 e 01:58:59–02:33:45. Há áudio também fora dessas faixas.
- A análise visual é por cenas sequenciais e detalhes selecionados, não revisão contínua de cada quadro.
- “Alan explicou”, “tela mostra” e “anotação registra” identificam a fonte. Nenhuma dessas categorias equivale automaticamente a funcionamento testado no servidor principal.
- Não é possível garantir ausência de qualquer outra informação: falas com baixa qualidade, tela em movimento e campos sem explicação continuam exigindo confirmação específica.

[Guia da reunião](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_guia_da_reuniao.md) · [Índice dos materiais](C:/Users/Izabella Villar/Documents/Codex/2026-10-05/files-mentioned-by-the-user-1/outputs/Black_Bear_indice_dos_materiais.md)
