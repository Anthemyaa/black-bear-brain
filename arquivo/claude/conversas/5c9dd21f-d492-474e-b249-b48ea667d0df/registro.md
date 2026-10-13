# Análise comparativa de sites de servidores com foco em conversão

Origem: export Claude original recuperado em 10/10/2026.

Identificador da conversa: 5c9dd21f-d492-474e-b249-b48ea667d0df
Criada em UTC: 2026-08-12T22:39:43.913756Z
Atualizada em UTC: 2026-09-11T02:14:12.977819Z

Este registro é histórico. Falas da usuária, análises do assistente e propostas permanecem atribuídas; análise do assistente não equivale a confirmação de regra ou implementação.

## Usuária | 2026-08-12T22:39:56.676952Z
Mensagem: 019ff821-412e-7e76-b3a5-1b9c6aab3265

Boa noite, Claude. Tudo bem? Eu estou te enviando o PDF das páginas e também os links anexados aqui embaixo pra você poder ver. São dois sites de servidores distintos de dez i, um sendo do Black Bear e o outro de um servidor chamado Alfa. O que eu preciso é que você compare os dois sites ali, vê o que que falta no Black Bear em relação por exemplo, falta uma sessão de, sei lá, provas sociais, algo do tipo. E também verifique a o quão, a qual que é do jeito que está, qual que é a taxa de conversão ali, a média de conversão do site pelo que você lê. E o que que precisa ser melhorado? E também eu acho que valeria a pena a gente se basear no modelo AIDA. Quais são suas percepções sobre o site? O que acha que falta, que precisa melhorar pra converter mais? Me faça perguntas se e quando necessário, por favor.

Black Bear: https://blackbear.games/
Alfa: https://alfaserver.com.br/

Arquivos referenciados: FireShot Capture 001 - Black Bear Servidores - [blackbear.games].pdf, FireShot Capture 002 - ALFA Servidores - [alfaserver.com.br].pdf

## Assistente | 2026-08-12T22:41:21.020029Z
Mensagem: 019ff821-412e-7eec-93a4-9dff043b3e88

Boa noite, Iza! Tudo bem sim. Deixa eu olhar os dois sites ao vivo e consultar minhas referências antes de responder.

Analisei os dois PDFs e também acessei os sites ao vivo. Vou direto ao ponto, e no final deixo duas perguntas que mudam a recomendação.

## Percepção geral

O Black Bear tem um site de **loja**. O Alfa tem um site de **convencimento que termina em loja**. Essa é a diferença estrutural entre os dois, e ela explica quase tudo.

A página do Black Bear é visualmente bonita e coesa (identidade forte, o urso funciona), mas a jornada é: hero → dois cards de servidor → 14 pacotes de BearCoins → Discord. Ou seja, o visitante recebe o pedido de dinheiro antes de qualquer razão para confiar. Para quem já joga no servidor e entrou só pra comprar, funciona. Para um jogador novo que caiu ali pelo Google ou por indicação, não há nada que responda "por que EU jogaria aqui e não em outro servidor?"

## Problemas críticos que encontrei (antes até da comparação)

Alguns pontos que derrubam conversão independente de estratégia:

1. **Texto placeholder em produção.** Os dois cards de servidor exibem "Descrição provisória — editar depois" ao vivo no site. Isso está visível para qualquer visitante e comprador. É o item número 1 a corrigir, hoje.
2. **Links sociais quebrados.** Facebook, YouTube, Instagram e TikTok apontam para "#" (não levam a lugar nenhum). Termos de Compra e Privacidade no rodapé também apontam para "#", sendo que os termos existem em modal. Para quem está prestes a gastar R$ 419,90 no pacote topo, clicar em "Privacidade" e nada acontecer é um sinal ruim de confiança.
3. **SEO praticamente zero.** O site não tem meta description, Open Graph nem Twitter cards. O Alfa tem tudo isso configurado. Na prática: quando alguém compartilha o link do Black Bear no Discord ou WhatsApp, o preview aparece pobre; o do Alfa aparece com imagem, título e descrição.

## Leitura pelo AIDA

**Atenção:** o hero cumpre. "Sobreviva. Construa. Prospere." tem ritmo e o visual segura. Mas o subtítulo desperdiça a linha mais valiosa da página com genérico ("comunidade ativa, suporte dedicado e itens exclusivos" poderia ser de qualquer servidor de qualquer jogo). O Alfa abre com "Quem somos?" e um posicionamento específico: Vanilla+, público brasileiro, progressão equilibrada. Em 5 segundos você sabe o que o Alfa é. No Black Bear, você sabe que ele existe.

**Interesse:** aqui o Black Bear quebra. Os cards de servidor, que deveriam aprofundar o gancho, estão com placeholder e bullets telegráficos (PVE, sistema de skills, fila prioritária VIP). O Alfa dedica uma seção inteira a mecânicas, sistemas e comandos: eventos dinâmicos, mapa em dois modos, território inteligente. Ele educa o jogador e cria curiosidade de entrar no jogo.

**Desejo:** inexistente no Black Bear, e é a lacuna mais cara. Não há prova social de nenhum tipo: nenhum número (vocês têm ~2.200 membros no Discord e isso não aparece em lugar nenhum!), nenhuma foto ou clipe de jogadores, nenhum depoimento, nenhuma menção a tempo de servidor no ar. O Alfa tem galeria de momentos da comunidade com jogador nomeado (XROBSONX) e seção de criadores parceiros (MATTZ). O banner do Kodama no Black Bear é o único elemento nessa direção, mas está posicionado como propaganda do canal, não como prova de que a comunidade é viva.

**Ação:** o Black Bear tem CTA de sobra (14 botões "Comprar"), mas ação sem desejo construído é balcão vazio. E há uma fricção real: a compra exige login Steam, o que é correto tecnicamente, mas aparece sem aviso prévio no fluxo.

## O que o Alfa tem e o Black Bear não

- Seção "Quem somos" com posicionamento explícito
- Dados concretos do servidor (mapa, slots, wipe, perspectiva 1PP)
- Explicação de mecânicas e comandos in-game
- Regras publicadas (gerais e do Discord)
- Recrutamento ("Junte-se à administração")
- **Programa de monetização transparente**, com o argumento "justa, opcional e transparente" e destino do dinheiro (hospedagem, desenvolvimento). Isso mata a objeção "pay-to-win" antes dela nascer, que é A objeção do nicho DayZ
- Prova social: galeria da comunidade + criadores parceiros
- SEO/OG completo

O que o Black Bear tem e o Alfa não: loja integrada no próprio site com checkout direto (o Alfa parece depender mais do Discord). Isso é uma vantagem real. O problema não é a loja, é a loja sozinha.

## Sobre a taxa de conversão

Aqui preciso ser honesta contigo: **não existe como eu ler a taxa de conversão real de um site por screenshot ou pelo código**. Conversão só se mede com analytics (GA4, Plausible, ou até os logs de venda do próprio checkout cruzados com visitas). Se o Alan tiver acesso aos dados de acesso e vendas, dá pra calcular em 10 minutos: compras ÷ visitantes únicos.

O que posso te dar é referência de mercado: lojas de e-commerce em geral convertem na faixa de 1% a 3% dos visitantes, e lojas de servidor de jogo costumam ficar abaixo disso no tráfego frio, porque a maior parte da receita vem de jogadores já ativos que chegam pelo Discord com intenção de compra. Minha leitura heurística: do jeito que está, o site provavelmente converte bem o tráfego quente (quem já joga) e quase nada do tráfego frio (jogador novo avaliando servidores), porque não há nenhum elemento de convencimento entre o hero e o preço.

## Prioridades, na ordem que eu atacaria

1. Corrigir placeholders e links quebrados (hoje, custo zero)
2. Adicionar meta tags e OG (1 hora de dev do Alan ou Pedroso)
3. Prova social: contador de membros do Discord, jogadores online agora (dá pra puxar via API do Discord/BattleMetrics), galeria de clipes da comunidade
4. Reescrever os cards de servidor com descrição real + dados concretos (mapa, slots, wipe, estilo de jogo)
5. Seção de transparência de monetização, no estilo do Alfa mas com a voz do Black Bear
6. Uma seção curta "Por que a Toca" entre o hero e a loja, movendo a loja mais para baixo na página

## Minhas duas perguntas

1. **De onde vem o tráfego do site hoje?** Se 90% chega pelo Discord já decidido a comprar, a prioridade é reduzir fricção no checkout. Se o objetivo é captar jogador novo (Google, indicação, vídeos do Kodama), a prioridade é a camada de convencimento. As duas respostas levam a reformas diferentes.
2. **Qual é o objetivo primário da página inicial na visão do Alan: vender BearCoins ou trazer jogador novo pro servidor?** Hoje ela tenta ser as duas coisas e o layout diz que é loja. Talvez a resposta certa seja separar: home de convencimento + /loja dedicada.

Quer que eu já rascunhe a nova estrutura da home (wireframe em texto, seção por seção, com a copy no AIDA) pra você levar pro Alan?

## Usuária | 2026-08-12T22:47:31.275875Z
Mensagem: 019ff828-5380-7645-a9d1-d8ffb2bfbe7d

Tráfego frio ou vindo do Discord. Toda a monetização vai ser concentrada no site. Mas, também vai servir pra jogadores novos.

Rascunhe a nova estrutura, por favor.

## Assistente | 2026-08-12T22:48:22.288418Z
Mensagem: 019ff828-5380-745c-87ff-869ed67d9e8c

Perfeito. Com essas duas respostas a lógica fica clara: a home precisa fazer o trabalho de convencimento pro tráfego frio **sem atrapalhar** quem chega do Discord pronto pra comprar. A solução pra isso não é escolher um público, é dar um atalho pro tráfego quente e uma esteira pro frio.

O princípio: quem já joga clica em "Loja" no menu e cai direto na seção de compra em 1 clique. Quem é novo desce a página e passa por Atenção → Interesse → Desejo → Ação na ordem certa. A loja continua na home, só que no lugar certo dela: no fim da esteira, não no começo.

Aqui vai a estrutura, seção por seção:

---

## Nova home Black Bear (esteira AIDA)

**0. Navbar fixa**
Início · Servidores · Comunidade · **Loja** (botão destacado, cor de ação) · Entrar com Steam
O botão Loja é o atalho do tráfego quente. Âncora direta, zero scroll. Isso libera o resto da página pra vender a experiência, não o produto.

**1. Hero (Atenção)**
Mantém "Sobreviva. Construa. Prospere." A headline é boa. O que muda é o subtítulo, que hoje é genérico. Direção da copy: específico e verificável.

> *Servidor PVE brasileiro de DayZ em Chernarus. Mais de 2.200 sobreviventes na Toca, eventos toda semana e sistema de skills próprio.*

CTAs duplos com papéis distintos: **[Conhecer os servidores]** (primário, rola pra baixo, tráfego frio) e **[Ir para a loja]** (secundário, tráfego quente).
Elemento vivo no hero: contador de jogadores online agora (via BattleMetrics/API). Nada prova "comunidade ativa" melhor do que um número mexendo.

**2. Barra de prova rápida (Atenção → Interesse)**
Uma faixa fina logo abaixo do hero, 4 números: membros no Discord · jogadores online agora · tempo de servidor no ar · eventos realizados (ou outro número que vocês tenham). É a versão de 3 segundos da prova social, pra quem não vai descer a página inteira.

**3. Servidores (Interesse)**
Os dois cards de hoje, reescritos com dados reais no padrão que o jogador de DayZ procura: mapa, slots, perspectiva (1PP/3PP), frequência de wipe, estilo de jogo, o que tem de exclusivo. Cada card com CTA próprio: **[Ver detalhes]** ou **[Como entrar]**. Aqui morre de vez o "descrição provisória".

**4. A Toca por dentro (Interesse → Desejo)**
Seção nova. É o equivalente ao "Mecânicas e Sistemas" do Alfa, mas contado como experiência, não como changelog. 3 ou 4 blocos: sistema de skills, eventos da comunidade, suporte e atendimento (vocês têm supervisão de atendimento estruturada, isso é diferencial real e ninguém do nicho comunica isso), e o que mais for assinatura do servidor. Direção da copy: mostrar o momento do jogo, não a feature. "Você upou skill de medicina a noite inteira e agora é o médico do grupo" vende mais que "sistema de progressão de habilidades".

**5. Comunidade viva (Desejo)**
Galeria de clipes e prints dos jogadores (com nick, como o Alfa faz com o XROBSONX) + o Kodama reposicionado: em vez de banner de propaganda do canal, ele entra como **criador oficial da Toca**, com os últimos vídeos incorporados. Mesmo conteúdo, enquadramento diferente: deixa de ser anúncio e vira prova de que a comunidade produz história. Se conseguirem 2 ou 3 depoimentos curtos de jogadores antigos, entram aqui.

**6. Monetização justa (Desejo, mata a objeção)**
Seção curta antes da loja. A objeção número 1 do nicho é pay-to-win, e o Alfa neutraliza isso muito bem. O Black Bear precisa da versão própria: pra onde vai o dinheiro (hospedagem, dev, eventos), o que a compra NÃO dá (vantagem competitiva injusta), e o compromisso com o fair play do PVE. 3 parágrafos ou 3 cards, não mais que isso. Essa seção é a ponte perfeita: ela termina de construir confiança exatamente um scroll antes do preço.

**7. Loja (Ação)**
A loja atual, praticamente como está, com dois ajustes: reordenar destacando 2 ou 3 pacotes (o mais vendido + melhor custo-benefício), porque 14 opções com o mesmo peso visual gera paralisia de escolha. E um aviso discreto antes dos botões: "compra via login Steam, entrega automática". Elimina a surpresa do login no meio do checkout.

**8. FAQ curto (objeção final)**
5 ou 6 perguntas: como entro no servidor? BearCoin dá vantagem? E se eu for banido? Quanto tempo pra entregar? Tem reembolso? Cada resposta em 2 linhas. Serve tráfego frio e reduz ticket de suporte pro NarcoX.

**9. CTA final (Ação, segunda porta)**
Nem todo visitante frio compra na primeira visita, e tudo bem. A conversão secundária é o Discord: "Ainda decidindo? Entra na Toca primeiro." Quem entra no Discord vira tráfego quente depois. É o funil funcionando em duas etapas.

**10. Footer**
Links sociais reais (ou remover os que não existem, link morto é pior que ausência), Termos e Privacidade funcionando como página ou modal linkado de verdade.

---

O raciocínio da ordem, resumido: hoje o site pede dinheiro na seção 2. Nessa estrutura, o pedido vem na seção 7, depois de prova, experiência, comunidade e confiança. O tráfego quente não sente diferença nenhuma porque tem o atalho no menu. O tráfego frio ganha a esteira inteira.

Duas observações práticas antes de você levar pro Alan: as seções 1, 2, 3, 6, 7, 8 e 10 dependem só de conteúdo e ajuste de layout, dá pra fazer rápido. As seções 4 e 5 pedem material (clipes, prints, depoimentos) e talvez uma chamada no Discord pra coletar da comunidade, o que inclusive já vira engajamento.

Quer que eu escreva a copy completa de alguma seção agora? Eu começaria pela 6 (monetização justa), que é a mais sensível de tom e a que mais precisa da voz certa pra não soar defensiva.

## Usuária | 2026-08-13T00:05:23.705749Z
Mensagem: 019ff86f-a148-7b9e-b719-6006a5521a96

Algumas correções que eu acabei não te passando, existem alguns eventos dinâmicos no servidor que são eventos que ocorrem, sem sem algum administrador, ocorrem dentro do jogo, sabe? Cada um tem seu tempo de início e término ali, mas eles ocorrem de forma, automatizada. Os eventos para você poder entender? São, seguinte, tem um evento chamado arena do PseudoGiant. Esse PseudoGiant, ele é um um bicho de outro jogo mas tem o mod, fizeram o mod pro pro DayZ e tudo mais. E aí usa-se esse bicho nessa arena. Então ele está localizado ali na, ali pra cima de Tisy.  Tem as áreas tóxicas também. que elas são áreas radioativas, e aí todas as noites às oito da noite até cinco da manhã, do horário do jogo existem mutantes que aparecem lá nas áreas tóxicas. Então essas áreas são em Berezino e Pavlovo. Ah depois tem o covil do, covil do urso que é onde fica o black bear, ele é o boss principal do servidor, e é o que carrega o nome do servidor também. Então lá as pessoas podem vender as peles dele por um valor alto no caçador, E lá também existem cachorros mutantes e zumbis protegendo o urso. Além disso tem as missões de hipótese, que é um evento com duração de quarenta e cinco minutos no mapa então tem lugares fixos pra acontecer. Eles recebem avisos, e, quando a missão é finalizada o jogador vê uma paquecha preta. Tem os eventos de castelo também, então o evento de castelo tem o leve a um, leve a dois, leve a três, leve a quatro. Cada um tem probabilidade de atrapalhar em coisas ali. Então, quando a pessoa mata todos os botes que tem no castelo, tem uma probabilidade de que o cartão de acesso ao arsenal do chefe seja dropado. E aí cada chefão de cada castelo respalda de tempo em tempo. Né tem um um tempo ali pra eles respawnarem. Além disso, tem também a apicultura pros jogadores fazerem, tem mineração, tem produção de drogas, tem um negócio chamado p dois p trader, que é onde eles podem vender e comprar itens de jogadores. Tem também um mode chamado BBP de construção. Tem também evento dinâmico dos saqueadores, banco de Chernarus, petroleira, quartel general, bunkers. Esses eventos eles vão ser modificados nas na próxima temporada do servidor, porém eu não consigo te falar o que vai ficar e o que vai sair, tá? Eu mais pra frente também eu te dou um descritivo de cada evento pra poder saber o que vai ter de fato, mas só pra você poder entender um pouquinho. Ah, Macoiza, eu não sei se você vai achar muito na internet sobre, tá, mas dá uma pesquisadinha sobre o servidor também, pra você poder entender um pouquinho. Podem ser, provavelmente vai ter alguma informação desatualizada, mas aí você pode me perguntar aqui. Outra coisa, eu não sei se é válido falar do número do Discord, do número de de pessoas que estão no Discord, sabe? Porque é relativamente baixo, são duas mil e duzentos pessoas mas relativamente baixo pra um servidor de Daisy. Então eu não sei se vale a pena contabilizar isso como algo relevante. Uma coisa que eu preciso que você faça, é me listar o que você precisa que seja descrito, sabe? Por exemplo mapa, slot, perspectiva, frequência de wipe, enfim, que você precisa pra poder de fato complementar ali. Porque senão vai ficar muito vazio. Outra coisa, a loja, ela vai ficar no menu, porém ela só vai ser disponibilizada depois que a pessoa fizer o login com o instim no site. Aí vai aparecer um botão pra ela poder entrar na loja pelo menu, tá? Esse menuzinho ele vai ficar escondido, e vai ter uma, vai ter uma, uma aba ali pra pessoa acessar né, pra abrir o menu, mas não vai ficar visível na navbar né em nada assim. Footer vai ser atualizado quando o site estiver pronto, então pode pular isso. Você ficou com alguima dúvida? Pode me fazer perguntas. E sim, vou querer que você faça a copy da estrutura nova, por favor.

## Assistente | 2026-08-13T00:07:40.779265Z
Mensagem: 019ff86f-a148-77c9-8dcd-c09c414b3e23

Antes de escrever, deixa eu pesquisar o que existe sobre o servidor na internet, como você pediu, e consultar meu manual de processo criativo.

Pesquisei e achei coisa útil, inclusive uma que precisa de atenção. Vou na ordem: descobertas, minha opinião sobre o número do Discord, a lista de dados que preciso, os ajustes na estrutura por causa da loja escondida, e a copy completa. As perguntas ficam no final.

## O que encontrei na pesquisa

1. Existe um site antigo no ar, blackbeardayz.com.br, se apresentando como "o melhor servidor PVE de DayZ do Brasil". Isso significa que hoje existem **dois domínios ativos do Black Bear competindo entre si** no Google. Quando o site novo ficar pronto, o Alan precisa redirecionar o domínio antigo pro novo (redirect 301), senão o tráfego frio vai continuar caindo na versão desatualizada. Anota isso pra conversa com ele.
2. As listagens do servidor confirmam e complementam o que você me contou: bots que agem como jogadores pelo mapa inteiro, 4 castelos progressivos, hordas noturnas, áreas tóxicas em Berezino e Pavlovo, KOTH, e economia com apicultura, destilaria, mineração, BBP, produção ilícita e P2P Trader. Também aparecem traincrash, helicrash e um mapa Dust2 para PVP no site antigo. Isso me dá matéria-prima boa.
3. O posicionamento que emerge de tudo isso é claro e ninguém está usando bem: **Full PVE contra bots**. O perigo não vem de outro jogador, vem do mundo. Esse é o núcleo criativo da copy toda.

## Sobre o número do Discord

Sua intuição está certa, e a regra é simples: **número só entra na página quando impressiona sozinho**. 2.200 membros não impressiona quem compara servidores de DayZ, então não usamos como prova de tamanho. Mas não jogamos fora: a prova social muda de tipo. Em vez de tamanho, usamos **atividade**: jogadores online agora (número vivo, via API), eventos acontecendo hoje, tempo de servidor no ar. Um servidor com 80 pessoas online às 22h convence mais que um Discord de 50 mil parado. E o dado das reuniões bimestrais com a comunidade, que estava no site antigo, é prova de gestão que nenhum concorrente mostra.

## Ajuste na estrutura por causa da loja pós-login

Entendi a decisão: loja no menu escondido, visível só depois do login Steam. Funciona, mas cria um risco que a home precisa resolver: **o visitante frio nunca descobre que existe loja se ela só existe atrás do login**. A solução: a seção de Ação da home (antiga seção 7) deixa de mostrar os 14 pacotes e vira uma vitrine das categorias (BearCoins, VIP, Assinaturas, Doação) cujo CTA é o próprio login: "Entrar com Steam para acessar a loja". A página vende a ideia, o login abre o balcão. Também sugiro que, após o login, o site leve a pessoa direto pra loja em vez de só liberar o menu, senão ela loga e fica procurando.

## O que eu preciso de você (checklist de dados)

**Servidores (o mais urgente, pros cards):**
- Slots de cada servidor (Elite e Legacy)
- Perspectiva: 1PP, 3PP ou ambas
- Frequência de wipe / duração da temporada
- A diferença exata entre Elite e Legacy: o que o Legacy tem e não tem além de "sem sistema de skills"
- Quais skills existem no sistema do Elite (nomes bastam)
- Raid de base é permitido ou desligado?
- Horários de restart do servidor

**Prova social / números:**
- Desde quando o servidor existe (mês/ano)
- Pico de jogadores simultâneos já registrado
- Quantos eventos por semana em média
- Em qual temporada vocês estão

**Loja (pra copy da seção de apoio):**
- O que o VIP dá exatamente (fila prioritária e o que mais?)
- O que se compra com BearCoins (categorias de itens)
- O que são as assinaturas avulsas

**Comunidade:**
- 3 a 5 clipes/prints com nick dos jogadores
- Links reais das redes (ou confirmação de quais existem)
- 2 ou 3 depoimentos curtos, se conseguir puxar no Discord

Sem esses dados a copy abaixo usa colchetes [assim] nos pontos que dependem de você. Tudo que está fora de colchetes já está pronto pra uso.

---

# Copy da nova home

**Direção criativa escolhida:** direta com imagem, jogador falando com jogador. O fio condutor é o núcleo "o mundo se move sozinho". Nada de adjetivo vazio, nada de "melhor servidor" (todo concorrente diz isso, então a frase vale zero).

## 1. Hero

**Headline:** Sobreviva. Construa. Prospere.

**Subtítulo:**
> PVE brasileiro em Chernarus onde o perigo não é outro jogador. Bots pelo mapa inteiro, bosses guardando loot e eventos que começam e terminam com ou sem você por perto.

**CTAs:** [Conhecer o servidor] (primário, âncora pra baixo) · [Entrar com Steam] (secundário, abre login e leva à loja)

**Elemento vivo:** 🟢 [XX] sobreviventes em Chernarus agora

## 2. Barra de prova rápida

> [XX] online agora · [X] eventos dinâmicos por dia · No ar desde [ano] · Temporada [X]

## 3. Servidores

**Título da seção:** Escolha sua experiência
**Linha de apoio:** Dois servidores, duas formas de sobreviver. Nenhuma delas é fácil.

**Card BlackBear PVE Elite:**
> O servidor principal. Chernarus com mapa customizado, sistema de skills, economia completa e todos os eventos dinâmicos ativos. É aqui que o urso mora.
> • Chernarus · [X] slots · [1PP/3PP]
> • Sistema de skills: [lista]
> • Wipe [frequência]
> **[Ver detalhes]**

**Card BlackBear Legacy:**
> [Aguardando você me explicar a proposta real do Legacy pra escrever algo que não seja enchimento. "Servidor legado sem skills" descreve o que ele não tem; a copy precisa dizer pra quem ele é.]

## 4. A Toca por dentro

**Título:** O mundo não espera por você
**Intro:**
> Nada aqui depende de administrador apertando botão. Os eventos do Black Bear começam, avisam e acabam sozinhos, todos os dias. Você só decide se estava perto quando aconteceu.

**Cards de evento** (modulares, fáceis de trocar na virada de temporada):

> **Covil do Urso**
> O boss que dá nome ao servidor vive cercado por cães mutantes e zumbis. Quem sobrevive ao covil sai com peles que valem alto no caçador.

> **Arena do PseudoGiant**
> Ao norte de Tisy existe uma arena. Dentro dela, uma criatura que não deveria existir em Chernarus. Entre preparado.

> **Áreas Tóxicas**
> Das 20h às 5h do jogo, Berezino e Pavlovo deixam de ser cidades. Mutantes tomam as zonas radioativas e o loot compensa exatamente o tamanho do risco.

> **Eventos de Castelo**
> Quatro castelos, quatro níveis de dificuldade. Limpe os bots e dispute a chance do cartão de acesso ao arsenal do chefe. Os bosses voltam. Você também vai voltar.

> **Missões pelo mapa**
> Aviso no ar, 45 minutos no relógio, [paraquedas preto] marcando a conclusão. Quem chega primeiro, leva.

**Card de fechamento da seção (economia):**
> **E quando você não está caçando**
> Apicultura, mineração, destilaria, produção ilícita e construção com BBP. Vende o excedente pra outros jogadores no P2P Trader. A economia da Toca gira mesmo quando a arma está guardada.

*Nota de rodapé discreta pra proteger vocês na virada de temporada:* "Eventos ativos da temporada atual. A lista muda a cada temporada."

## 5. Comunidade

**Título:** Toda semana a Toca gera história
**Intro:**
> Clipes, emboscadas de bot que deram errado, bases que levaram um mês pra ficar de pé. Isso aqui é o que os sobreviventes andam vivendo.

*(galeria de clipes/prints com nick)*

**Bloco Kodama:**
> **Kodama, criador oficial da Toca**
> Vídeos toda segunda, quarta e sexta. Lives terça, quinta e sábado. Quer ver o servidor antes de entrar? Começa por aqui.
> [Assistir no YouTube]

## 6. Monetização justa

**Título:** De onde vem, pra onde vai
**Copy:**
> O Black Bear se sustenta com o apoio de quem joga. Cada compra paga servidor, desenvolvimento e os eventos da comunidade. E uma coisa a gente deixa escrita: **nenhum item da loja vence o jogo por você.** O bot não sabe quem é VIP. O urso muito menos.
> Comprar é opcional. Jogar bem, não.

*(a última linha é a frase de memória da página; se soar provocativa demais pro tom do Alan, a alternativa mais sóbria é: "Apoiar é opcional. A experiência completa está aberta pra todo mundo.")*

## 7. Apoie o projeto (Ação)

**Título:** Apoie o projeto
**Linha de apoio:** BearCoins, VIP, assinaturas ou doação. Tudo num lugar só.

*(4 cards de categoria, sem preço na home)*

**CTA único:**
> [Entrar com Steam e abrir a loja]
> Login identifica pra quem entregar. Pagamento confirmado, entrega automática no servidor.

## 8. FAQ

> **Como entro no servidor?** [resposta em 2 linhas com o passo a passo real]
> **Comprar dá vantagem sobre outros jogadores?** Não. A loja tem conveniência e apoio ao projeto, não poder. As regras de fair play valem pra todo mundo, VIP incluso.
> **Quanto tempo demora a entrega?** É automática após a confirmação do pagamento. Se algo falhar, o suporte resolve pelo Discord.
> **E se eu for banido?** Banimento por quebra de regras não gera reembolso. As regras estão publicadas em [link].
> **Tem reembolso?** Antes da entrega, sim. Depois de entregue, não.
> **O servidor wipa quando?** [resposta com a frequência real]

## 9. CTA final

**Título:** Ainda decidindo?
**Copy:**
> Entra na Toca primeiro. No Discord você vê os eventos do dia, fala com quem já joga e decide com calma. O urso não vai a lugar nenhum.
> [Entrar no Discord]

---

## Minhas perguntas

1. **"Missões de hipótese"**: a transcrição pode ter comido o nome. É esse o nome oficial do evento ou é o nome de um mod (tipo "Hypothesis")? E o marcador de conclusão: entendi "paquecha preta" como **paraquedas preto**, confirma?
2. **Legacy**: me explica a proposta dele em uma frase sua, do tipo "é pra quem quer X". Com isso eu fecho o card.
3. **VIP**: além da fila prioritária, o que inclui? Preciso pra seção 7 não prometer nem esconder nada.
4. O site antigo (blackbeardayz.com.br) vai ser desativado/redirecionado quando o novo entrar? Vale confirmar com o Alan.

Quando você me mandar os dados do checklist, eu fecho os colchetes e te entrego a versão final limpa, pronta pro dev.

## Usuária | 2026-08-13T00:40:27.493255Z
Mensagem: 019ff88f-b6a7-721f-96d4-20c30e2e793e

"Existe um site antigo no ar, blackbeardayz.com.br, se apresentando como "o melhor servidor PVE de DayZ do Brasil". Isso significa que hoje existem dois domínios ativos do Black Bear competindo entre si no Google. Quando o site novo ficar pronto, o Alan precisa redirecionar o domínio antigo pro novo (redirect 301), senão o tráfego frio vai continuar caindo na versão desatualizada. Anota isso pra conversa com ele." - pode ignorar isso, não tem o site ativo, confirmei aqui.

* Slots de cada servidor: 55 em cada servidor
* Perspectiva: Ambas, porém em algumas áreas 3pp é bloqueado;
* Frequência de wipe: não tem exatamente, depende muito das atualizações do DayZ;
* Raid de base é desligado;
* Restart do servidor às 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30, todos os dias;
* A única diferença é que o Legacy tem limite de defesa maior e não tem o Terje (sistema de skill);
* As skills existentes no Elite podem ser visualizadas procurando o mod Terje pra DayZ, pois ele que está no servidor;
* Eventos feitos pela administração ainda não temos, pois não tenho alguém específico pra isso;
* Pico de jogadores: 55 + fila;
* O servidor existe desde 2024;
* Não sei te informar em qual temporada estamos;
* Links das redes: Instagram: https://www.instagram.com/blackbearservidor/ YouTube: https://www.youtube.com/@blackbearservidores TikTok: https://www.tiktok.com/@blackbearservidores
* Dá pra comprar armaduras (skins totalmente personalizadas que nem o que eu tinha ideia de fazer no projeto do CREOV);
* Veículos exclusivos;
* Bases VIPS;
* Tô te mandando anexado sobre os VIPs pra você entender;
* Tem algumas regras do Discord, não sei se é válido pra algo;
* Temos um bônus de bear coins pra quem dá impulso no servidor do Discord, estou deixando o texto anexado.


Sobre os vídeos de depoimento de jogador, preciso solicitar pra gravarem. Mas, o que deveria estar como tópico pra perguntar pros jogadores? Tem que ser algo caseiro. Vou pegar também descritivo dos servidores e dos eventos. Me faça mais perguntas se necessário.

Anexo com texto extraído: [VIP ARMADURA.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_01_VIP_ARMADURA.txt.txt)

Anexo com texto extraído: [VIP OURO.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_02_VIP_OURO.txt.txt)

Anexo com texto extraído: [REGRAS GERAIS.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_03_REGRAS_GERAIS.txt.txt)

Anexo com texto extraído: [REGRAS SERVIDOR.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_04_REGRAS_SERVIDOR.txt.txt)

Anexo com texto extraído: [PROCEDIMENTOS.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_05_PROCEDIMENTOS.txt.txt)

Anexo com texto extraído: [IMPULSO BEAR COINS.txt](../../../../arquivo/claude/anexos_textuais/5c9dd21f-d492-474e-b249-b48ea667d0df/019ff88f-b6a7-721f-96d4-20c30e2e793e_06_IMPULSO_BEAR_COINS.txt.txt)

Arquivos referenciados: 1786580818260_image.png, VIP ARMADURA.txt, VIP OURO.txt, REGRAS GERAIS.txt, REGRAS SERVIDOR.txt, PROCEDIMENTOS.txt, IMPULSO BEAR COINS.txt

## Assistente | 2026-08-13T00:41:41.261588Z
Mensagem: 019ff88f-b6a7-7374-9f8e-cdd4f1af682c

Perfeito, com isso o quebra-cabeça quase fecha. Vou atualizar o que muda na copy com os dados novos, te entregar o roteiro dos depoimentos, e deixar as perguntas finais. Mas antes, dois pontos importantes que os anexos revelaram.

## Ponto 1: a copy de monetização que escrevi estava errada

Eu tinha escrito "nenhum item da loja vence o jogo por você. O bot não sabe quem é VIP." Lendo o VIP Armadura, isso é falso: armadura indestrutível com resistência superior contra disparos, infectados e frio **é** vantagem de gameplay. Se o site prometer "sem vantagem" e o jogador descobrir a armadura depois, a seção de transparência vira prova contra vocês. A honestidade aqui não é só ética, é estratégia: o Alfa promete "monetização justa", não "monetização sem vantagem".

A defesa real do Black Bear é outra, e é boa: **é PVE com raid desligado**. Ninguém compra poder sobre outro jogador, porque o servidor não coloca jogador contra jogador. Vantagem contra bot não tira nada de ninguém. Reescrevi a seção 6 assim:

> **De onde vem, pra onde vai**
> O Black Bear se sustenta com o apoio de quem joga. Cada compra paga a hospedagem, o desenvolvimento e o que vem na próxima temporada.
> E uma coisa fica escrita: aqui ninguém compra vantagem sobre outro jogador. O servidor é PVE, raid é desligado e sua base não é alvo. O que a loja vende é conforto, estilo e apoio ao projeto. O seu progresso continua sendo seu.

A frase de memória mudou de "provocação" pra "garantia", porque agora ela é 100% verdadeira.

## Ponto 2: um risco jurídico/de confiança nos textos de VIP

Os dois VIPs anunciam "promoção de lançamento por tempo limitado" há mais de 30 dias (dá pra ver no print). Preço promocional permanente com aparência de urgência é escassez falsa, e escassez falsa corrói confiança quando o jogador percebe (e no site, com mais visibilidade, ele percebe). Pro site, minha sugestão: ou o preço promocional vira o preço oficial, ou a promoção ganha data de fim de verdade. Leva essa pro Alan junto com a decisão de fluxo, porque hoje o VIP é vendido "chamando a administração no canal" e a meta é concentrar tudo no site.

## Atualizações na copy com os dados novos

**Barra de prova (seção 2)**, agora com números reais e um achado: pico de 55 + fila significa que **o servidor lota**. Isso é a melhor prova social que vocês têm, melhor que qualquer contagem de Discord:

> No ar desde 2024 · 55 vagas por servidor · Lota com fila nos horários de pico · Eventos automáticos todos os dias

*(e o "lota com fila" ainda prepara o terreno pra fila prioritária do VIP sem precisar vender nada)*

**Card Elite:**
> **BlackBear PVE Elite**
> O servidor principal. Chernarus customizada, sistema de skills Terje, economia completa e todos os eventos dinâmicos ativos. É aqui que o urso mora.
> • 55 slots · 1PP e 3PP (áreas restritas só em 1PP)
> • Progressão de skills com o mod Terje
> • Raid desligado: sua base não é alvo
> • Wipe só quando uma atualização do DayZ obriga

**Card Legacy:**
> **BlackBear Legacy**
> A mesma Chernarus, sem sistema de skills. Pra quem prefere o personagem raiz do DayZ e quer construir mais: o limite de defesa da base aqui é maior.
> • 55 slots · 1PP e 3PP (áreas restritas só em 1PP)
> • Sem Terje: habilidade é do jogador, não da ficha
> • Limite de construção de base ampliado
> • Raid desligado

**Sobre "temporada":** como você não sabe em qual estão e o wipe não tem calendário, tirei "Temporada X" da barra de prova. E o "wipe sem data fixa" virou argumento a favor: no DayZ, wipe frequente é reclamação clássica de jogador. "Seu progresso dura" vende.

**Sobre eventos de administração:** você disse que ainda não têm ninguém pra isso, e a copy já estava protegida: a seção 4 vende exatamente o contrário ("o mundo não espera por você, nada depende de administrador"). A fraqueza operacional virou o posicionamento. Quando o Organizador de Eventos for contratado, aí adicionamos uma linha sobre eventos especiais.

**FAQ, duas entradas novas:**
> **O servidor reinicia em quais horários?** Todos os dias às 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30.
> **Quando tem wipe?** Não temos wipe programado. Ele só acontece quando uma atualização do DayZ torna necessário. Seu progresso está seguro.

## Roteiro pros depoimentos caseiros

O objetivo não é elogio, é **história**. Elogio genérico ("servidor muito bom, staff atenciosa") não converte ninguém; história específica converte. Peça pros jogadores gravarem respondendo 4 perguntas, e deixa claro que é pra falar como quem conta causo pro amigo, não como propaganda:

1. **Como você chegou no Black Bear e por que ficou?** (gera a identificação: "eu era esse cara procurando servidor")
2. **Qual foi o momento mais marcante que você viveu aqui?** (gera a cena: o covil, a área tóxica, o castelo que deu errado. É o ouro do depoimento)
3. **O que o Black Bear tem que você não achou em outro servidor?** (gera o diferencial dito por terceiro, que vale 10x mais do que dito por vocês)
4. **O que você diria pra alguém que tá decidindo se entra?** (gera o CTA em voz de jogador)

Instruções práticas pra passar junto: 30 a 90 segundos por resposta, pode ser áudio do jogo com clipe de gameplay por cima (fica até melhor que rosto na câmera e é mais confortável pra maioria), falar o nick no começo. Se alguém mandar texto em vez de vídeo, também serve pra galeria. E não precisa das 4 respostas de todo mundo: com 5 jogadores respondendo, a gente monta o mosaico.

Dica de coleta que já vira engajamento: em vez de pedir 1 a 1, posta a chamada no Discord como "conta teu melhor causo da Toca" com uma recompensa pequena em BearCoins pros escolhidos (vocês já têm o precedente do bônus por impulso, é o mesmo mecanismo).

## Perguntas finais

1. Ficaram duas da rodada passada sem resposta: **"missões de hipótese"** é o nome certo do evento? E o marcador de conclusão é mesmo um **paraquedas preto**?
2. **KOTH e Prisão** aparecem nas regras como eventos ativos. Entram nos cards da seção 4 ou ficam de fora por causa da mudança de temporada?
3. **"Assinaturas" no menu da loja**: são os VIPs mensais (Ouro e Armadura) ou existe outro produto de assinatura? Preciso pra nomear certo os 4 cards da seção 7.
4. **Legacy**: o limite maior de defesa é quantas partes? (no Elite as regras dizem 45 no máximo do zero)
5. Os textos de VIP que você mandou são em formato Discord. Quando fecharmos a home, quer que eu escreva a **versão web das páginas de VIP** (Ouro e Armadura) no mesmo padrão de voz? É o próximo passo natural, já que a monetização vai concentrar no site.

Quando chegarem os descritivos dos eventos e servidores que você vai pegar, eu fecho os últimos colchetes e te entrego a copy final limpa, seção por seção, pronta pro dev.

## Usuária | 2026-08-13T00:49:15.503176Z
Mensagem: 019ff897-bbdb-723a-b327-37ac11ec86da

Acho que precisamos adicionar um pouco de Sexy Canvas também. Porque veja bem: o jogador quer sim ter vantagem sobre a outra pessoa. Brasileiro ama isso e jogadores de PVE também.

Sobre o ponto 2: todos os textos que tô te enviando (tirando as regras) precisam ser reformulados, não estão no modelo AIDA, nem Sexy Canvas. Acho que em todos os textos poderíamos misturar AIDA + Sexy Canvas.

Ahh, tome cuidado com a robotização no texto. Evite isso e evite usar "—".

Esses vídeos de prova quase ninguém assiste, então precisa ser algo dinâmico, que chame a atenção e prenda a pessoa. Quero deixar no máximo 30 segundos de vídeo (esoturando).

Sobre as assinaturas, por enquanto tempos só essas duas que te enviei.

Quando fecharmos pode sim escrever a versão web das páginas.

KOTH e Prisão são eventos que ficam, não vão mudar.

"Missões de hipóteses" na verdade são as missões de bot, é que no microfone saiu errado.

O limite de defesa do Legacy creio que seja de 95%.

## Assistente | 2026-08-13T00:50:49.874289Z
Mensagem: 019ff897-bbdb-7db2-b1c0-e7dffdd26caa

Deixa eu confirmar uma coisa sobre o Sexy Canvas antes de aplicar, pra não trabalhar em cima do framework errado.

Achei o framework: Sexy Canvas do André Diamand, emoções primárias mapeadas nos sete pecados. E você tem razão no ponto central, eu pequei por excesso de cautela. Jogador de PVE quer poder sim. Ele só não quer que o poder do outro custe o jogo dele. E o Black Bear tem uma condição que quase nenhum produto tem: **dá pra vender cobiça, orgulho e preguiça sem culpa nenhuma, porque raid é desligado e a vantagem comprada nunca tem vítima**. Isso libera a copy pra ser desejosa sem virar armadilha. AIDA segue sendo o esqueleto, o Sexy Canvas vira o combustível de cada seção.

O mapa emocional que vou usar daqui pra frente:

- **Cobiça**: loot, peles do urso, arsenal do chefe, o hangar da Prisão
- **Orgulho**: armadura que todo mundo vê, killfeed com a sua cor, skins exclusivas
- **Inveja** (a boa, a que faz comprar): o outro jogador passa de armadura vermelha e você de jaqueta rasgada
- **Preguiça**: spawn na base, fila prioritária, inventário que não morre com você
- **Ira**: o urso te matou. Você vai voltar.

## Seção 6 reescrita (monetização)

**Título:** Aqui, poder não é pecado

> Vamos falar a verdade: você quer ser mais forte. Todo jogador quer. A diferença é que no Black Bear isso não custa o jogo de ninguém. O servidor é PVE e raid é desligado. A vantagem que você compra é contra o mundo, nunca contra outro sobrevivente.
>
> Armadura que aguenta o que derrubaria qualquer um. Spawn na sua base enquanto os outros atravessam o mapa a pé. Fila prioritária enquanto o servidor lota.
>
> E cada centavo volta pra cá: hospedagem, desenvolvimento e o que vem na próxima temporada.

Repara no movimento: a primeira linha valida o desejo (ID), a segunda tira a culpa (Superego), o meio mostra o poder em cena concreta (Desejo do AIDA), o fim ancora a confiança. É o Sexy Canvas dentro do AIDA, exatamente a mistura que você pediu.

## Seção 7 reescrita (vitrine da loja)

**Título:** Apoie o projeto
**Linha de apoio:** Quatro jeitos de ficar mais forte. Todos sustentam a Toca.

> **🪙 BearCoins**
> A moeda que move a Toca. Veículo, base, seguro, conveniência. Quem tem BearCoin resolve.

> **⭐ VIP Ouro**
> Spawn na própria base, inventário de 200 slots que sobrevive à sua morte e fila prioritária quando o servidor lota. O conforto de quem joga todo dia.

> **🛡️ VIP Armadura**
> Tudo do Ouro, mais a armadura indestrutível de 300 slots que segura tiro, mordida e frio. Quem cruza com você no mapa, repara.

> **❤️ Doação**
> Sem contrapartida. Só quem quer ver a Toca ficar maior do que já é.

**CTA:** [Entrar com Steam e abrir a loja]

*(o "quem cruza com você no mapa, repara" é a inveja e o orgulho trabalhando juntos; e o "quando o servidor lota" conecta com a barra de prova lá de cima, que já plantou a fila)*

## Cards novos de evento (seção 4)

Com KOTH e Prisão confirmados como permanentes, entram assim:

> **KOTH**
> A bandeira sobe e o mapa inteiro fica sabendo. Cada jogador captura uma vez por dia. O resto do dia é pra ajudar o esquadrão ou defender o que é seu.

> **A Prisão**
> Lá dentro tem um hangar que abre uma vez por dia pra cada jogador. O que tem do outro lado da porta? Só descobre quem chega.

> **Missões de bot**
> Aviso no ar, 45 minutos no relógio, [paraquedas preto] marcando o fim. Quem chega primeiro, leva. Quem chega depois, conta história.

## Vídeos de prova, formato novo

Você está certa, depoimento parado ninguém assiste. Então a gente não faz depoimento, faz **clipe com voz**. Trinta segundos, formato Reels, e a regra de ouro: o gancho é visual e vem no segundo zero, antes de qualquer apresentação.

Estrutura dos 30 segundos:

- **0 a 3s**: o momento do clipe (o quase-morri, o urso vindo, o tiro que salvou) + primeira frase já em cima: "eu tinha 4 horas de loot no inventário quando isso apareceu"
- **3 a 22s**: o causo em duas frases, com o gameplay correndo atrás
- **22 a 30s**: o punch: "perdi tudo. Tô aqui desde 2024." Corta.

E em vez das 4 perguntas que te passei antes, **uma pergunta só por jogador**, porque pergunta única gera resposta com começo, meio e fim em 30 segundos. Rotaciona entre estas:

1. Qual foi a vez que você quase morreu na Toca?
2. Qual foi a coisa mais cara que você já perdeu aqui?
3. Como foi seu primeiro encontro com o urso?
4. O que te fez ficar depois do primeiro dia?

Pedido prático pros jogadores: manda o clipe bruto + áudio contando o causo, sem precisar editar nada. O William monta os 30s com legenda grande e corte a cada 2 ou 3 segundos, que é o que segura retenção. Isso inclusive dá esteira de conteúdo pro Instagram e TikTok, não só pro site: cada clipe vira post, e o site exibe os melhores.

## O que ainda preciso confirmar

1. **Legacy, "95%"**: 95% de quê? No Elite o limite é contado em partes (45 no máximo). Se o Legacy tem um limite em porcentagem, me explica como funciona na prática, porque no card eu preciso traduzir isso pra benefício ("construa X a mais"). Até lá deixo genérico: "limite de construção ampliado".
2. O **[paraquedas preto]** das missões de bot segue pendente: é isso mesmo que aparece quando a missão termina?
3. Sobre os **preços promocionais dos VIPs** (de R$109,90 por R$89,90 "por tempo limitado" há mais de um mês): quando eu escrever as páginas web, qual caminho o Alan prefere? Promocional vira preço oficial, ou promoção ganha prazo real? Essa decisão muda a copy da oferta, e com o Sexy Canvas dá pra criar urgência verdadeira de outros jeitos (lote de lançamento com vagas contadas, bônus de BearCoins pros primeiros do mês, esse tipo de mecânica).

Me manda os descritivos dos eventos e servidores quando pegar, e as respostas acima. Com isso eu fecho a home inteira em versão final e emendo nas páginas de VIP Ouro e VIP Armadura já nesse padrão AIDA + Sexy Canvas.

## Usuária | 2026-08-13T01:07:55.801745Z
Mensagem: 019ff8a8-d927-7f2a-9a71-144283c8bebb

Eu acho que poderia ter uma pitada a mais de inveja e orgulho. Jogadores querem ser melhores que o outro, mesmo que não seja PVP. Sobre o Legacy, acho que na verdade nem precisa ser uma preocupação; o servidor sairá do ar em breve.

"O [paraquedas preto] das missões de bot segue pendente: é isso mesmo que aparece quando a missão termina?" - não. Novamente, transcrição errada de quando falei. O que aparece é uma caixa preta, um baú.

Sobre os preços promocionais: promocional vira preço oficial.

Ah, quando refizer pra me enviar, envia tudo, não apenas uma seção, por favor.

## Assistente | 2026-08-13T01:09:30.460960Z
Mensagem: 019ff8a8-d927-75f8-b132-fc6f37394f49

Fechado: promocional vira oficial (então nada de preço riscado no site, o valor entra limpo e a urgência a gente cria com mecânica real quando quiser), a missão termina em caixa preta, e o Legacy sai da página. Aliás, isso simplifica e melhora a home: em vez de "escolha sua experiência" com dois cards, a seção vira um destaque único do Elite, com mais espaço pra vender o servidor de verdade. Se o Legacy ainda estiver no ar no dia do lançamento do site, me avisa que eu devolvo o card dele em cinco minutos.

Subi a inveja e o orgulho no texto inteiro. O princípio que apliquei: PVE não elimina competição, só muda o placar. Ninguém mata ninguém, mas todo mundo se compara. Base, armadura, patrimônio, história pra contar. A copy agora joga com isso do hero ao rodapé.

Segue tudo, do topo ao fim.

---

# HOME BLACK BEAR · COPY FINAL v1

## 1. Hero

**Headline:**
> Sobreviva. Construa. Prospere.

**Subtítulo:**
> PVE brasileiro em Chernarus onde o perigo não é outro jogador. Bots pelo mapa inteiro, bosses guardando loot e eventos que começam com ou sem você por perto. Sobreviver aqui é o mínimo. A disputa de verdade é quem prospera mais.

**CTAs:** [Conhecer o servidor] (primário, âncora) · [Entrar com Steam] (secundário, abre login e leva à loja)

**Elemento vivo:** 🟢 [XX] sobreviventes em Chernarus agora

## 2. Barra de prova

> No ar desde 2024 · 55 vagas por servidor · Lota com fila nos horários de pico · Eventos automáticos todos os dias

## 3. O servidor

**Título da seção:** BlackBear PVE Elite

> Chernarus customizada, 55 vagas e um mundo que não perdoa distração. Sistema de skills pra evoluir seu personagem, economia completa pra construir patrimônio e eventos rodando o dia inteiro, com ou sem você online.

**Ficha técnica:**
> • 55 slots · 1PP e 3PP (áreas restritas rodam só em 1PP)
> • Progressão de personagem com o mod Terje
> • Raid desligado: sua base não é alvo
> • Wipe sem calendário: só quando uma atualização do DayZ obriga. Seu progresso dura.
> • Restarts fixos: 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30

**[Como entrar]**

## 4. A Toca por dentro

**Título:** O mundo não espera por você

**Intro:**
> Nada aqui depende de administrador apertando botão. Os eventos do Black Bear começam, avisam e acabam sozinhos, todos os dias. Você só decide se estava perto quando aconteceu.

**Cards:**

> **Covil do Urso**
> O boss que dá nome ao servidor vive cercado de cães mutantes e zumbis. As peles dele valem caro no caçador. E vender uma é o jeito mais rápido de o servidor inteiro saber que você esteve lá.

> **Arena do PseudoGiant**
> Ao norte de Tisy existe uma arena, e dentro dela uma criatura que não deveria existir em Chernarus. Tem quem entre pelo loot. Tem quem entre só pra dizer que saiu vivo.

> **Áreas Tóxicas**
> Das 20h às 5h do jogo, Berezino e Pavlovo deixam de ser cidades. Mutantes tomam as zonas radioativas e o loot compensa exatamente o tamanho do risco.

> **Eventos de Castelo**
> Quatro castelos, quatro níveis de problema. Limpe os bots e dispute a chance do cartão de acesso ao arsenal do chefe. Pouca gente tem um. É disso que se trata.

> **KOTH**
> A bandeira sobe e o mapa inteiro fica sabendo quem tomou. Cada jogador captura uma vez por dia. O resto do tempo é pra ajudar o esquadrão, ou pra assistir os outros levarem.

> **A Prisão**
> Lá dentro, um hangar que abre uma vez por dia pra cada jogador. O que tem do outro lado da porta? Só sabe quem chegou.

> **Missões de bot**
> Aviso no ar, 45 minutos no relógio e uma caixa preta esperando no fim. Quem chega primeiro, leva. Quem chega depois, conta história.

**Card de fechamento (economia):**
> **E quando você não está caçando**
> Apicultura, mineração, destilaria, produção ilícita e construção com BBP. O excedente você vende pra outros jogadores no P2P Trader. Tem gente que enriquece sem disparar um tiro. E a base dela deixa isso bem claro.

*Rodapé discreto da seção:* Eventos da temporada atual. A lista muda a cada temporada.

## 5. Comunidade

**Título:** Toda semana a Toca gera história

**Intro:**
> Clipes, emboscadas que deram errado, bases que levaram um mês pra subir. Quem joga bem aparece aqui. E quem aparece aqui, o servidor inteiro conhece.

*(galeria: clipes de 30s com nick em destaque)*

**Bloco Kodama:**
> **Kodama, criador oficial da Toca**
> Vídeos toda segunda, quarta e sexta. Lives terça, quinta e sábado. Quer ver o servidor antes de entrar? Começa por aqui.
> [Assistir no YouTube]

## 6. Monetização

**Título:** Aqui, poder não é pecado

> Vamos falar a verdade: você quer ser mais forte. Todo jogador quer. A diferença é que no Black Bear isso não custa o jogo de ninguém. O servidor é PVE e raid é desligado. A vantagem que você compra é contra o mundo, nunca contra outro sobrevivente.
>
> Armadura que aguenta o que derrubaria qualquer um. Spawn na sua base enquanto os outros atravessam o mapa a pé. Fila prioritária enquanto o servidor lota.
>
> No fim, todo mundo sobrevive. Mas tem sobrevivente que vive melhor.
>
> E cada centavo volta pra cá: hospedagem, desenvolvimento e o que vem na próxima temporada.

## 7. Apoie o projeto

**Título:** Apoie o projeto
**Linha de apoio:** Quatro jeitos de ficar mais forte. Todos sustentam a Toca.

> **🪙 BearCoins**
> A moeda que move a Toca. Veículo, base, seguro, conveniência. Quem tem BearCoin resolve na hora. Quem não tem, junta.

> **⭐ VIP Ouro**
> Spawn na própria base, inventário de 200 slots que não morre com você e fila prioritária. Enquanto uns esperam a vaga abrir, você já está dentro.

> **🛡️ VIP Armadura**
> Tudo do Ouro, mais a armadura indestrutível de 300 slots que segura tiro, mordida e frio. Em Chernarus existem dois tipos de sobrevivente: quem tem a armadura e quem repara nela.

> **❤️ Doação**
> Sem contrapartida. Só quem quer ver a Toca maior do que já é.

**CTA:** [Entrar com Steam e abrir a loja]
*Linha de apoio do botão:* Login identifica pra quem entregar. Pagamento confirmado, entrega automática no servidor.

## 8. FAQ

> **Como entro no servidor?**
> [passo a passo real em 2 linhas: buscar na lista da Steam, mods necessários, link do guia no Discord]

> **Comprar dá vantagem sobre outros jogadores?**
> Dá força e conforto contra o mundo. Contra jogadores, não: o servidor é PVE e raid é desligado. Você fica mais forte sem que ninguém perca nada.

> **Quanto tempo demora a entrega?**
> É automática após a confirmação do pagamento. Se algo falhar, o suporte resolve pelo Discord.

> **Quando tem wipe?**
> Não temos wipe programado. Ele só acontece quando uma atualização do DayZ torna necessário. Seu progresso está seguro.

> **O servidor reinicia em quais horários?**
> Todos os dias às 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30.

> **E se eu for banido?**
> Banimento por quebra de regras não gera reembolso. As regras estão publicadas em [link].

> **Tem reembolso?**
> Antes da entrega, sim. Depois de entregue, não.

## 9. CTA final

**Título:** Ainda decidindo?

> Entra na Toca primeiro. No Discord você vê os eventos do dia, fala com quem já joga e decide com calma. O urso não vai a lugar nenhum.
> [Entrar no Discord]

---

## Notas de implementação (pro dev e pro Alan)

1. Contador de jogadores online (hero e barra de prova) via API do BattleMetrics ou similar. Se não der no lançamento, a barra funciona sem ele.
2. Preços dos VIPs entram limpos no site (R$49,90 e R$89,90), sem riscado. Os posts do Discord também precisam ser atualizados pra remover a "promoção de lançamento", senão o site e o Discord se contradizem.
3. Card do Legacy removido. Se o servidor ainda estiver no ar no lançamento, me pede o card de volta.
4. Colchetes restantes: [XX] dos contadores, o passo a passo de "Como entrar" e o link das regras. São os últimos três buracos.

Pendências do nosso lado: os descritivos de eventos e servidores que você vai pegar (pra eu validar se algum card precisa de ajuste fino), os clipes de 30s da comunidade, e depois eu emendo nas páginas web dos dois VIPs nesse mesmo tom. Quando você aprovar essa versão, se quiser eu monto o documento formatado no padrão Black Bear pra apresentar pro Alan.

## Usuária | 2026-08-13T01:16:58.526299Z
Mensagem: 019ff8b1-0adc-73f4-87b0-d5739c2baf71

"Chernarus customizada, 55 vagas e um mundo que não perdoa distração. Sistema de skills pra evoluir seu personagem, economia completa pra construir patrimônio e eventos rodando o dia inteiro, com ou sem você online." - não gostei dessa frase.

"Eventos automáticos" - troque para "eventos dinâmicos".

Acho que você poderia incorporar o David Ogilvy pra fazer essa página. Você agora é ele, Ogilvy, um dos maiores publicitários que o mundo já viu. Pra você, David, analisando essa página, está boa o suficiente? Te convence a gastar? A ficar, fazer parte do servidor? Dá vontade de ler até o final? Se necessário, misture Sexy Canvas. Se não precisar, não precisa colocar. Afinal de contas, agora você é David Ogilvy e vai saber criar a página do Black Bear como ninguém. Esse será o melhor trabalho que você fará.

## Assistente | 2026-08-13T01:18:31.149726Z
Mensagem: 019ff8b1-0adc-7d36-acd5-dc3b9c2a4e56

Vesti o terno. Reli a página como quem paga o anúncio do próprio bolso, que era como o velho David avaliava tudo. E a resposta honesta é: a página está boa. Mas "boa" era exatamente a palavra que ele odiava. Três coisas não passariam pela mesa dele, e a primeira é grave.

**1. A headline não vende.** "Sobreviva. Construa. Prospere." é lema de marca, não headline. Ogilvy dizia que a headline é 80% do dinheiro do anúncio: se ela não carrega a promessa única, você pagou 80 centavos do real por nada. E a promessa única do Black Bear é uma frase que nenhum concorrente pode dizer melhor: **aqui ninguém pode te matar, e mesmo assim você não está seguro**. Isso tem que estar na primeira linha da página, não enterrado no subtítulo. O lema não morre: ele vira assinatura da marca, junto ao logo, onde lema vive bem.

**2. Faltava especificidade em pontos que pedem número.** "Eventos rodando o dia inteiro" é vago. Sete eventos dinâmicos, seis restarts, 55 vagas, desde 2024: fato vende, adjetivo não. A frase que você não gostou morria exatamente disso, era resumo de tudo e retrato de nada.

**3. Eu tinha viciado num cacoete.** Três cards terminavam com o mesmo espelho ("quem chega primeiro leva, quem chega depois conta história" / "quem tem e quem repara"). Punch repetido vira papel de parede. Mantive o melhor de cada tipo e variei o resto.

E uma coisa o David aprovaria sem tocar: a página é longa e informativa. Ele provou a vida inteira que texto longo vende mais que curto, desde que cada linha interesse. FAQ, regras claras, preço honesto: isso é a escola dele.

Página inteira, versão 2:

---

# HOME BLACK BEAR · COPY FINAL v2

## 1. Hero

**Headline:**
> Aqui, nenhum jogador pode te matar.

**Subtítulo:**
> Todo o resto vai tentar. Bots patrulhando as cidades, mutantes tomando as ruas à noite e um urso que virou lenda. PVE brasileiro em Chernarus, no ar desde 2024. Lota com fila.

**CTAs:** [Conhecer o servidor] (primário, âncora) · [Entrar com Steam] (secundário, abre login e leva à loja)

**Elemento vivo:** 🟢 [XX] sobreviventes em Chernarus agora

**Assinatura da marca** (pequena, junto ao logo ou fechando o hero):
> Sobreviva. Construa. Prospere.

## 2. Barra de prova

> No ar desde 2024 · 55 vagas · Lota com fila nos horários de pico · 7 eventos dinâmicos por dia

## 3. O servidor

**Título da seção:** BlackBear PVE Elite

> A Chernarus daqui não é a que você decorou. Tem bot patrulhando cidade, chefe esperando dentro de castelo e sete eventos dinâmicos girando todos os dias, esteja você online ou não. Seu personagem evolui skill por skill no Terje. Seu patrimônio cresce na economia do servidor. São 55 vagas. No horário de pico, tem fila.

**Ficha técnica:**
> • 55 slots · 1PP e 3PP (áreas restritas rodam só em 1PP)
> • Progressão de personagem com o mod Terje
> • Raid desligado: sua base não é alvo
> • Wipe sem calendário: só quando uma atualização do DayZ obriga. Seu progresso dura.
> • Restarts fixos: 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30

**[Como entrar]**

## 4. A Toca por dentro

**Título:** O mundo não espera por você

**Intro:**
> Nada aqui depende de administrador apertando botão. Os eventos do Black Bear começam, avisam e acabam sozinhos, todos os dias. Você só decide se estava perto quando aconteceu.

**Cards:**

> **Covil do Urso**
> O boss que dá nome ao servidor vive cercado de cães mutantes e zumbis. As peles dele valem caro no caçador. E vender uma é o jeito mais rápido de o servidor inteiro saber que você esteve lá.

> **Arena do PseudoGiant**
> Ao norte de Tisy existe uma arena, e dentro dela uma criatura que não deveria existir em Chernarus. Tem quem entre pelo loot. Tem quem entre só pra dizer que saiu vivo.

> **Áreas Tóxicas**
> Das 20h às 5h do jogo, Berezino e Pavlovo deixam de ser cidades. Mutantes tomam as zonas radioativas e o loot compensa exatamente o tamanho do risco.

> **Eventos de Castelo**
> Quatro castelos, quatro níveis de problema. Limpe os bots e dispute a chance do cartão de acesso ao arsenal do chefe. Pouca gente tem um. É disso que se trata.

> **KOTH**
> A bandeira sobe e o mapa inteiro fica sabendo quem tomou. Cada jogador captura uma vez por dia. O resto do tempo é pra ajudar o esquadrão, ou pra assistir os outros levarem.

> **A Prisão**
> Lá dentro, um hangar que abre uma vez por dia pra cada jogador. O que tem do outro lado da porta? Só sabe quem chegou.

> **Missões de bot**
> Aviso no ar, 45 minutos no relógio e uma caixa preta esperando no fim. Chegou primeiro? É sua.

**Card de fechamento (economia):**
> **E quando você não está caçando**
> Apicultura, mineração, destilaria, produção ilícita e construção com BBP. O excedente você vende pra outros jogadores no P2P Trader. Tem gente que enriquece sem disparar um tiro. E a base dela deixa isso bem claro.

*Rodapé discreto da seção:* Eventos dinâmicos da temporada atual. A lista muda a cada temporada.

## 5. Comunidade

**Título:** Toda semana a Toca gera história

**Intro:**
> Clipes, emboscadas que deram errado, bases que levaram um mês pra subir. Quem joga bem aparece aqui. E quem aparece aqui, o servidor inteiro conhece.

*(galeria: clipes de 30s. Cada clipe com legenda de uma linha + nick, porque legenda é lida mais que texto corrido: "O dia que o [nick] entrou no covil de pistola. Spoiler: deu errado.")*

**Bloco Kodama:**
> **Kodama, criador oficial da Toca**
> Vídeos toda segunda, quarta e sexta. Lives terça, quinta e sábado. Quer ver o servidor antes de entrar? Começa por aqui.
> [Assistir no YouTube]

## 6. Monetização

**Título:** Aqui, poder não é pecado

> Vamos falar a verdade: você quer ser mais forte. Todo jogador quer. A diferença é que no Black Bear isso não custa o jogo de ninguém. O servidor é PVE e raid é desligado. A vantagem que você compra é contra o mundo, nunca contra outro sobrevivente.
>
> Armadura que aguenta o que derrubaria qualquer um. Spawn na sua base enquanto os outros atravessam o mapa a pé. Fila prioritária enquanto o servidor lota.
>
> No fim, todo mundo sobrevive. Mas tem sobrevivente que vive melhor.
>
> E cada centavo volta pra cá: hospedagem, desenvolvimento e o que vem na próxima temporada.

## 7. Apoie o projeto

**Título:** Apoie o projeto
**Linha de apoio:** Quatro jeitos de ficar mais forte. Todos sustentam a Toca.

> **🪙 BearCoins**
> A moeda que move a Toca. Veículo, base, seguro, conveniência. Quem tem BearCoin resolve na hora. Quem não tem, junta.

> **⭐ VIP Ouro · R$49,90/mês**
> Spawn na própria base, inventário de 200 slots que não morre com você e fila prioritária. Enquanto uns esperam a vaga abrir, você já está dentro.

> **🛡️ VIP Armadura · R$89,90/mês**
> Tudo do Ouro, mais a armadura indestrutível de 300 slots que segura tiro, mordida e frio. Em Chernarus existem dois tipos de sobrevivente: quem tem a armadura e quem repara nela.

> **❤️ Doação**
> Sem contrapartida. Só quem quer ver a Toca maior do que já é.

**CTA:** [Entrar com Steam e abrir a loja]
*Linha de apoio do botão:* Login identifica pra quem entregar. Pagamento confirmado, entrega automática no servidor.

## 8. FAQ

> **Como entro no servidor?**
> [passo a passo real em 2 linhas: buscar na lista da Steam, mods necessários, link do guia no Discord]

> **Comprar dá vantagem sobre outros jogadores?**
> Dá força e conforto contra o mundo. Contra jogadores, não: o servidor é PVE e raid é desligado. Você fica mais forte sem que ninguém perca nada.

> **Quanto tempo demora a entrega?**
> É automática após a confirmação do pagamento. Se algo falhar, o suporte resolve pelo Discord.

> **Quando tem wipe?**
> Não temos wipe programado. Ele só acontece quando uma atualização do DayZ torna necessário. Seu progresso está seguro.

> **O servidor reinicia em quais horários?**
> Todos os dias às 02h30, 06h30, 10h30, 14h30, 18h30 e 22h30.

> **E se eu for banido?**
> Banimento por quebra de regras não gera reembolso. As regras estão publicadas em [link].

> **Tem reembolso?**
> Antes da entrega, sim. Depois de entregue, não.

## 9. CTA final

**Título:** Ainda decidindo?

> Entra na Toca primeiro. No Discord você vê os eventos do dia, fala com quem já joga e decide com calma. O urso não vai a lugar nenhum.
> [Entrar no Discord]

---

## O que mudou da v1 pra v2

1. Headline nova carregando a promessa única; o lema virou assinatura da marca.
2. Subtítulo do hero mais curto e com fatos (2024, fila).
3. Parágrafo do servidor reescrito do zero, com número e imagem no lugar de resumo.
4. "Eventos automáticos" virou "eventos dinâmicos" em todo o texto, e a barra de prova ganhou o "7 por dia".
5. Punch das Missões de bot trocado pra quebrar a repetição de ritmo entre os cards.
6. Preços dos VIPs entraram na vitrine, limpos, sem riscado. Ogilvy tinha uma regra de ouro: o consumidor não é idiota. Preço escondido em página de venda só gera desconfiança e ticket de suporte.
7. Nota na galeria: legenda curta em cada clipe, porque legenda tem mais leitura que qualquer parágrafo da página.

Agora respondendo suas perguntas como quem assina o trabalho: te convence a gastar? A headline nova ganha o clique e a seção 6 valida o desejo sem mentir, então sim, o caminho do dinheiro está limpo. Dá vontade de ler até o final? A página tem 7 histórias no meio dela, e história é o que segura leitura. O que ainda falta pra ser "a melhor página do nicho" não é copy: são os três colchetes (contadores, como entrar, link das regras) e os clipes da galeria. Página sem prova viva é promessa; com os clipes, vira testemunho.

Me diz se a headline nova te desce bem ou se quer 2 ou 3 alternativas dela pra testar com o Alan. E quando aprovar, sigo pras páginas dos VIPs nesse mesmo nível.
