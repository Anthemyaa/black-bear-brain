# Conteúdo documental recuperado

Fonte: [6ab6ab2d-1b38-83e9-b14d-99d494537f35](../../conversas/6ab6ab2d-1b38-83e9-b14d-99d494537f35/registro.md).

Estado: histórico de redação e propostas; não confirma implantação, publicação ou vigência atual.

# Analisar dashboard do bot

Identificador: `6ab6ab2d-1b38-83e9-b14d-99d494537f35`

Cobertura: conteúdo exposto pelo leitor de conversas. O fim da paginação não comprova a integralidade do histórico original.

## Turno 648cc78c-19a5-4867-9554-cfaaa3a5558a

Data registrada: 1790356254.036

### Usuária

Chat, seguinte, lê o chat, analisar a arquitetura do bot Discord, ver o que que é, tá? Entende? Só pra você entender o contexto, tá? Explicando aqui por cima, é um bot do Discord que eu tô fazendo pro BlackBerry, ele é com IA, tá? Ele é apenas pro tickets, pra poder ir respondendo de forma automática as perguntas mais feitas lá e tudo mais. E aí vai ter uma base de conhecimento pro bot, enfim. E só pra você entender o contexto, porque eu preciso que você... eu queria umas ideias, tipo, o que que é funcional, obviamente, mas que dá pra colocar no dashboard do bot, sabe? Se precisa de fato de mais alguma coisa. Dá uma olhadinha lá, por favor. Não sei se você consegue ver tudo que foi criado ali.

### Assistente

Pelo que você descreveu, eu trataria o sistema como um **atendente de suporte com IA**, não como um chatbot genérico. O fluxo ideal é simples:

**Ticket aberto no Discord → identificação do assunto → busca na base de conhecimento → IA monta a resposta → regras verificam se ela pode responder → responde ou chama a staff → tudo fica registrado.**

O dashboard existe para **controlar esse fluxo**, e não para ficar bonito ou parecer complexo.

Eu estruturaria assim:

1. **Visão Geral**  
Mostraria apenas dados realmente úteis: tickets abertos, tickets resolvidos pela IA, tickets que precisaram de staff, tempo médio até primeira resposta, taxa de escalonamento e principais assuntos dos últimos dias. Eu também colocaria um bloco de **“problemas que precisam de atenção”**, como perguntas sem resposta, documentos desatualizados ou aumento repentino de escalonamentos.

2. **Tickets**  
Essa provavelmente seria a área mais importante do painel. Cada ticket deveria mostrar a conversa inteira, quem abriu, categoria, status, quando foi criado, respostas da IA, fontes da base de conhecimento utilizadas e motivo de eventual encaminhamento para humano. A staff deveria conseguir assumir o ticket, devolver para a IA, encerrar, corrigir uma resposta e marcar aquela correção como material para a base de conhecimento.

3. **Base de Conhecimento**  
Eu faria essa parte bem completa. Pesquisa, categorias, criação e edição de artigos, status como rascunho e publicado, histórico de alterações, data da última atualização e quem alterou. Também seria importante mostrar **quais artigos a IA mais consulta** e quais nunca são usados. A base não deveria ser simplesmente um monte de arquivos jogados para o modelo.

4. **Fila de Conhecimento**  
Isso eu acho especialmente útil para o Black Bear. Quando a IA não souber responder, responder com baixa confiança ou a staff corrigir uma resposta, o sistema poderia criar automaticamente um item do tipo **“possível conteúdo para adicionar à base”**. Assim vocês vão descobrindo, através dos próprios tickets, o que falta documentar. É muito mais funcional do que depender de alguém lembrar de atualizar a FAQ manualmente.

5. **IA e Regras**  
Aqui ficariam comportamento e limites do bot. Tom de voz, instruções gerais, categorias que ele pode atender, assuntos em que deve chamar staff imediatamente, limite de confiança para responder e regras específicas. Por exemplo, determinados assuntos administrativos, denúncias, banimentos ou pagamentos poderiam exigir intervenção humana mesmo que a IA tenha encontrado alguma informação relacionada.

6. **Área de Teste**  
Eu colocaria obrigatoriamente. Antes de alterar a base ou alguma regra, vocês poderiam escrever uma pergunta exatamente como um jogador escreveria e ver a resposta que o bot daria, quais fontes ele encontrou e por que decidiu responder ou escalar. Isso evita descobrir erros diretamente em tickets reais.

7. **Revisão da IA**  
Um painel com respostas que merecem revisão: respostas negativamente avaliadas, tickets em que a staff precisou corrigir a IA, respostas dadas com confiança baixa, perguntas recorrentes que geraram escalonamento e situações em que não foi encontrada nenhuma fonte. Na prática, essa tela seria o centro de melhoria contínua do bot.

8. **Analytics**  
Além das métricas gerais, eu analisaria principalmente **quais dúvidas estão consumindo a staff**. Assuntos mais frequentes, perguntas que a IA resolve, perguntas que ela não resolve, quantidade de tickets evitados, horários com maior volume e evolução semanal ou mensal. Isso pode revelar até problemas do próprio servidor. Se cinquenta pessoas abrirem ticket sobre a mesma mecânica, talvez o problema não seja atendimento, mas comunicação.

9. **Logs e Auditoria**  
Muito importante porque é IA atendendo jogadores. Deveria ser possível descobrir exatamente o que aconteceu em determinado ticket: qual informação foi recuperada, qual resposta foi gerada, quais regras estavam ativas naquele momento e quem modificou alguma configuração. Também registraria alterações na base de conhecimento. Isso ajuda bastante quando surgir um “o bot falou isso aqui”.

10. **Equipe e Permissões**  
Eu separaria pelo menos administrador, gestor e suporte. Nem todo membro da staff precisa poder alterar instruções da IA ou editar a base. O suporte poderia consultar tickets e corrigir respostas, enquanto configurações críticas ficariam restritas.

Para mim, o recurso que mais facilmente seria esquecido e que **vale muito a pena colocar** é a combinação **correção da staff → fila de conhecimento → aprovação → base atualizada**.

Exemplo: alguém pergunta algo novo. A IA não sabe e chama um GM. O GM responde corretamente. No dashboard aparece:

**“Nova resposta identificada. Deseja transformar isso em conhecimento do bot?”**

Alguém revisa, organiza e publica. Na próxima vez, a IA já consegue responder.

Isso faz o bot melhorar operacionalmente sem vocês precisarem ficar revisando centenas de tickets procurando manualmente por coisas que deveriam entrar na base.

Também colocaria uma regra arquitetural importante: **não encontrou informação confiável na base, não inventa.** Nessa situação, o comportamento correto deve ser algo como reconhecer que precisa de suporte humano e encaminhar. A IA pode redigir e interpretar, mas a fonte de verdade do atendimento do Black Bear deveria continuar sendo a base aprovada por vocês.

### Como eu deixaria o menu

Eu usaria algo muito próximo de:

**Visão Geral | Tickets | Base de Conhecimento | Revisão | IA e Regras | Testar IA | Analytics | Logs | Equipe | Configurações**

E pararia aí.

Eu **não colocaria agora** coisas como gráficos demais, personalização visual extensa do dashboard, construtor de automações complexo, dezenas de métricas de modelo, vários prompts configuráveis por usuário ou qualquer sistema de “treinamento da IA” que na prática só complique a interface. Para esse projeto, quanto menos coisas a staff precisar entender para manter o bot funcionando, melhor.

O núcleo que eu consideraria realmente forte seria **Tickets + Base + Revisão + Teste + Regras + Logs**. O restante serve para administrar e medir isso.

Se a arquitetura que você já construiu estiver próxima desse modelo, provavelmente **não falta uma grande funcionalidade estrutural**. O ponto que eu examinaria com mais atenção é justamente o ciclo de aprendizado através dos tickets, porque é o que transforma uma base estática num sistema que vai ficando mais completo conforme o Black Bear usa o bot.

## Turno 09050069-d59c-4fe7-8bc2-11a459576206

Data registrada: 1790356950.947

### Usuária

Ó, seguinte então, faz uma documentação de tudo isso aí, que eu vou mandar pra parte de work, pro work, pro chat que tá realmente desenvolvendo o bot, pra ele poder ter noção dessas coisas aí, tipo ter adicionar na verdade e organizar melhor, entendeu? Porque algumas coisas já organizou, mas dá pra reestruturar melhor.

### Assistente

Organizei como uma documentação funcional para você colar diretamente no Work. A ideia é servir tanto para **revisar o que já foi desenvolvido** quanto para **reestruturar o dashboard e adicionar o que ainda estiver faltando**, sem pressupor que tudo precisa ser reconstruído.

:::writing{variant="document" id="58314" title="Black Bear Bot IA para Tickets: Arquitetura Funcional e Reestruturação do Dashboard"}
# Black Bear Bot IA para Tickets

## Documento de arquitetura funcional, dashboard e evolução do sistema

### 1. Contexto do projeto

O projeto consiste em um bot para o Discord do Black Bear voltado especificamente ao atendimento através de tickets.

O objetivo não é criar um chatbot genérico para conversar com jogadores em qualquer canal do Discord.

O bot deve atuar como uma camada de suporte dentro dos tickets, utilizando inteligência artificial para interpretar as perguntas dos jogadores, consultar uma base de conhecimento aprovada pelo Black Bear e responder automaticamente sempre que houver informação suficiente e confiável.

Quando o sistema não possuir informação adequada, quando houver baixa confiança ou quando o assunto exigir decisão humana, o ticket deverá ser encaminhado para a staff.

O princípio central do projeto deve ser:

**Automatizar dúvidas repetitivas sem retirar da staff o controle sobre situações importantes.**

---

# 2. Fluxo principal do atendimento

O fluxo conceitual esperado é:

**Jogador abre ticket**

↓

**Sistema identifica o assunto e contexto**

↓

**Consulta a base de conhecimento**

↓

**Avalia se existe informação suficiente para responder**

↓

### Caso exista informação confiável

A IA gera uma resposta baseada exclusivamente nas informações autorizadas.

↓

Resposta enviada ao jogador.

↓

Sistema registra a interação e as fontes utilizadas.

### Caso não exista informação suficiente

A IA não deve tentar completar a informação por conhecimento próprio ou inventar uma resposta provável.

↓

Ticket é encaminhado para atendimento humano.

↓

Staff responde.

↓

A resposta humana pode posteriormente alimentar o processo de melhoria da base de conhecimento.

---

# 3. Princípio de segurança da IA

Uma das principais regras arquiteturais do sistema deve ser:

> Se a informação não estiver suficientemente sustentada pela base de conhecimento aprovada, a IA deve escalar para um humano em vez de improvisar.

O modelo pode interpretar linguagem, resumir, organizar informações e redigir respostas naturais.

Entretanto, a fonte de verdade operacional do atendimento deve continuar sendo o conteúdo aprovado pelo Black Bear.

Isso reduz situações como:

1. IA inventando regras do servidor.

2. Respostas baseadas em informações antigas.

3. Promessas que a staff não autorizou.

4. Informações incorretas sobre sistemas, punições, eventos ou funcionamento dos servidores.

5. Jogadores utilizando uma resposta errada do bot como argumento contra a administração posteriormente.

---

# 4. Papel do dashboard

O dashboard não deve existir apenas como painel visual.

Ele deve funcionar como o centro administrativo do sistema.

A partir dele, a equipe deve conseguir:

1. Acompanhar tickets.

2. Ver o que a IA respondeu.

3. Entender por que a IA respondeu.

4. Identificar a informação utilizada.

5. Intervir quando necessário.

6. Administrar a base de conhecimento.

7. Corrigir respostas.

8. Encontrar lacunas na documentação.

9. Testar mudanças antes de colocá las em produção.

10. Acompanhar a qualidade do atendimento.

11. Auditar comportamentos da IA.

12. Gerenciar permissões da equipe.

---

# 5. Estrutura recomendada para o dashboard

Estrutura principal sugerida:

**Visão Geral**

**Tickets**

**Base de Conhecimento**

**Revisão**

**IA e Regras**

**Testar IA**

**Analytics**

**Logs**

**Equipe**

**Configurações**

Essa estrutura pode ser adaptada ao que já existe atualmente.

O objetivo não é reconstruir telas que já estejam funcionando, mas verificar se as responsabilidades descritas neste documento estão contempladas de maneira clara.

---

# 6. Visão Geral

A página inicial deve mostrar principalmente informações que indiquem o estado atual do sistema.

Não é necessário preencher o dashboard com gráficos sem finalidade operacional.

## Indicadores recomendados

1. Tickets atualmente abertos.

2. Tickets aguardando staff.

3. Tickets respondidos automaticamente pela IA.

4. Tickets resolvidos sem intervenção humana.

5. Tickets escalados para humanos.

6. Tempo médio até a primeira resposta.

7. Tempo médio de resolução.

8. Taxa de resolução automática.

9. Taxa de escalonamento.

10. Principais categorias de tickets.

11. Perguntas sem resposta encontradas recentemente.

## Área de atenção

Pode existir um bloco chamado:

**Precisa de atenção**

Exemplos:

1. Perguntas frequentes que a IA ainda não consegue responder.

2. Aumento incomum de escalonamentos.

3. Artigos da base potencialmente desatualizados.

4. Respostas da IA marcadas como problemáticas.

5. Muitos tickets relacionados ao mesmo assunto.

6. Erros de integração.

7. Falhas de acesso à base.

Isso transforma a página inicial em uma ferramenta de gestão, não apenas em um painel estatístico.

---

# 7. Tickets

A área de Tickets deve ser uma das partes centrais do sistema.

Cada ticket deve possuir uma visão completa da interação.

## Informações importantes

1. Jogador responsável pelo ticket.

2. ID do Discord.

3. Data e horário de abertura.

4. Categoria.

5. Status.

6. Histórico completo da conversa.

7. Mensagens enviadas pela IA.

8. Mensagens enviadas pela staff.

9. Momento em que a IA respondeu.

10. Momento em que houve intervenção humana.

11. Fontes consultadas pela IA.

12. Motivo de eventual escalonamento.

13. Indicação de confiança ou qualidade da recuperação da informação, quando disponível.

## Ações recomendadas

A staff deve conseguir:

1. Assumir o ticket.

2. Encaminhar para outro membro ou setor, caso esse sistema exista.

3. Pausar a IA naquele ticket.

4. Permitir novamente a atuação da IA.

5. Responder manualmente.

6. Encerrar o ticket.

7. Reabrir quando necessário.

8. Marcar uma resposta da IA como incorreta.

9. Sinalizar informação desatualizada.

10. Enviar uma resposta humana para análise como possível novo conhecimento.

---

# 8. Base de Conhecimento

A base de conhecimento deve ser tratada como um componente central do sistema.

Não deve funcionar apenas como uma pasta contendo arquivos enviados para a IA.

O dashboard deve facilitar a manutenção do conhecimento utilizado pelo bot.

## Funções recomendadas

1. Criar conteúdo.

2. Editar conteúdo.

3. Excluir ou arquivar conteúdo.

4. Pesquisar.

5. Filtrar.

6. Organizar por categoria.

7. Utilizar tags quando forem úteis.

8. Visualizar histórico de alterações.

9. Ver quem realizou cada alteração.

10. Mostrar data da última atualização.

11. Trabalhar com rascunho antes da publicação.

12. Publicar somente informações aprovadas.

13. Desativar temporariamente uma informação sem necessariamente apagá la.

## Status possíveis

**Rascunho**

**Publicado**

**Arquivado**

Também pode existir:

**Em revisão**

caso o fluxo interno do Black Bear justifique.

## Informações úteis por artigo

1. Título.

2. Categoria.

3. Conteúdo.

4. Status.

5. Última atualização.

6. Autor da última alteração.

7. Quantidade de vezes que foi recuperado pela IA.

8. Tickets recentes em que foi utilizado.

9. Sinalizações de possível desatualização.

---

# 9. Fila de Conhecimento

Esta é uma das funcionalidades mais importantes recomendadas para o projeto.

O sistema não deve depender apenas de atualizações manuais da base.

Os próprios tickets podem revelar continuamente quais informações estão faltando.

## Funcionamento sugerido

Quando ocorrer alguma destas situações:

1. A IA não encontrar resposta.

2. A IA escalar por baixa confiança.

3. Um membro da staff corrigir uma resposta da IA.

4. Um membro da staff responder uma pergunta que aparece frequentemente.

5. Uma resposta receber avaliação negativa.

6. Uma dúvida começar a aparecer repetidamente.

O sistema pode criar automaticamente um item em uma:

**Fila de Conhecimento**

Essa fila funcionaria como uma caixa de entrada de possíveis melhorias da base.

## Exemplo

Jogador pergunta uma informação nova.

A IA não possui resposta.

O ticket chega para a staff.

Um GM fornece a resposta correta.

O sistema identifica que aquela pergunta não estava coberta pela base.

No dashboard aparece:

**Possível novo conhecimento detectado**

Pergunta original:

Resposta dada pela staff:

Categoria sugerida:

Tickets semelhantes:

Ações:

**Criar artigo**

**Adicionar a artigo existente**

**Ignorar**

**Arquivar sugestão**

A publicação nunca precisa ser automática.

O conteúdo deve passar por revisão antes de virar fonte oficial da IA.

---

# 10. Ciclo de melhoria contínua

O fluxo ideal do sistema pode ser representado como:

**Jogador pergunta**

↓

**IA consulta a base**

↓

**IA não encontra resposta**

↓

**Staff responde**

↓

**Sistema identifica uma lacuna de conhecimento**

↓

**Sugestão entra na fila**

↓

**Staff revisa**

↓

**Base atualizada**

↓

**Próximo jogador recebe resposta automática**

Esse ciclo é particularmente importante porque permite que o sistema fique mais completo conforme é utilizado.

---

# 11. IA e Regras

Deve existir uma área para controlar o comportamento da inteligência artificial sem precisar alterar código sempre que uma política operacional mudar.

## Configurações possíveis

1. Instruções gerais da IA.

2. Tom de comunicação.

3. Limites do que a IA pode responder.

4. Assuntos que exigem escalonamento.

5. Categorias em que a IA pode atuar.

6. Categorias em que a IA não pode atuar.

7. Critério mínimo para responder automaticamente.

8. Mensagem usada quando a IA não souber responder.

9. Regras especiais por categoria.

10. Comportamento em casos de informações conflitantes.

11. Regras relacionadas a linguagem ofensiva ou comportamento inadequado, caso sejam necessárias.

12. Quantidade de tentativas antes de encaminhar para staff.

## Exemplos de regras

Se o ticket envolver uma punição que exige análise individual, encaminhar para staff.

Se a base não contiver informação suficiente, não responder por inferência.

Se duas fontes da base apresentarem informações contraditórias, não escolher uma arbitrariamente.

Se houver dúvida relevante, encaminhar para humano.

---

# 12. Testar IA

Deve existir um ambiente de teste dentro do dashboard.

Essa área é recomendada para evitar que mudanças sejam testadas diretamente com jogadores reais.

## Fluxo de teste

O administrador digita uma pergunta.

Exemplo:

**Como funciona determinado sistema do servidor?**

O sistema retorna:

1. Resposta que seria enviada ao jogador.

2. Informações encontradas na base.

3. Fontes utilizadas.

4. Categoria identificada.

5. Decisão tomada.

6. Responder automaticamente ou escalar.

7. Motivo da decisão.

Isso permite avaliar alterações antes de publicá las.

---

# 13. Modo de pré publicação

Caso tecnicamente viável, alterações importantes na base ou nas regras podem possuir um estágio anterior à publicação.

Exemplo:

Um artigo é atualizado.

Antes de ativar a nova versão, o administrador testa perguntas relacionadas.

Apenas após validar as respostas, publica a alteração.

Isso reduz erros introduzidos durante a manutenção da base.

---

# 14. Revisão da IA

Deve existir uma área específica para encontrar situações que merecem avaliação humana.

## Exemplos de itens que devem aparecer

1. Respostas marcadas como incorretas.

2. Tickets em que a staff corrigiu a IA.

3. Respostas geradas com baixa confiança.

4. Tickets escalados por falta de informação.

5. Perguntas que não encontraram nenhuma fonte.

6. Perguntas muito recorrentes ainda não resolvidas automaticamente.

7. Respostas avaliadas negativamente.

8. Artigos frequentemente relacionados a problemas.

9. Possíveis inconsistências na base.

Essa tela deve ajudar a equipe a descobrir exatamente onde o sistema está falhando.

---

# 15. Feedback sobre respostas

Quando adequado ao fluxo do Discord, pode existir algum mecanismo simples de feedback.

Não precisa necessariamente ser uma avaliação complexa.

Exemplos:

**Resolveu**

**Ainda preciso de ajuda**

Ou uma reação positiva e negativa.

Esse feedback pode ajudar a detectar respostas tecnicamente corretas, mas pouco úteis para os jogadores.

Uma resposta negativa não deve ser automaticamente interpretada como erro da IA, mas deve entrar como sinal para análise.

---

# 16. Analytics

O objetivo dos Analytics não deve ser apenas medir a IA.

Os dados podem mostrar problemas de operação e comunicação do próprio Black Bear.

## Métricas recomendadas

1. Quantidade de tickets por período.

2. Distribuição por categoria.

3. Assuntos mais frequentes.

4. Horários com maior volume.

5. Taxa de resolução automática.

6. Taxa de intervenção humana.

7. Tempo de primeira resposta.

8. Tempo de resolução.

9. Perguntas mais recorrentes.

10. Perguntas que mais geram escalonamento.

11. Conteúdos mais consultados da base.

12. Conteúdos pouco ou nunca utilizados.

13. Evolução da automação ao longo do tempo.

14. Taxa de correção das respostas da IA pela staff.

## Insight operacional

Se dezenas de jogadores abrirem tickets sobre exatamente a mesma coisa, isso também pode indicar um problema de comunicação fora do bot.

Exemplo:

Uma regra está pouco clara no Discord.

Uma mecânica do servidor não está bem explicada.

Uma alteração recente não foi comunicada adequadamente.

Assim, o bot também pode funcionar como uma fonte de inteligência operacional sobre as dúvidas da comunidade.

---

# 17. Logs e auditoria

Toda ação relevante deve possuir rastreabilidade.

Isso é especialmente importante porque o bot estará representando oficialmente o Black Bear durante o atendimento.

## Registrar

1. Mensagem recebida.

2. Resposta enviada.

3. Fonte utilizada.

4. Momento da resposta.

5. Escalonamentos.

6. Intervenções humanas.

7. Alterações na base de conhecimento.

8. Alterações nas regras da IA.

9. Usuário responsável pelas alterações.

10. Mudanças de permissões.

11. Erros técnicos.

12. Falhas de integração.

13. Versão ou configuração ativa quando a resposta foi gerada, quando tecnicamente possível.

## Objetivo

Quando surgir uma situação como:

**O bot me respondeu isso**

a equipe precisa conseguir reconstruir o ocorrido.

---

# 18. Histórico de versões da base

Idealmente, editar um artigo não deve apagar completamente sua versão anterior.

O sistema deve guardar:

1. Versão anterior.

2. Versão atual.

3. Data da alteração.

4. Responsável pela alteração.

5. Conteúdo modificado.

Isso facilita auditoria e correção de erros.

Também pode permitir restaurar uma versão anterior.

---

# 19. Equipe e permissões

Nem todo membro da staff precisa possuir acesso administrativo completo.

Uma estrutura inicial pode utilizar três níveis.

## Administrador

Pode:

1. Alterar configurações gerais.

2. Alterar regras da IA.

3. Gerenciar membros e permissões.

4. Alterar integrações.

5. Gerenciar a base.

6. Ver logs completos.

## Gestor

Pode:

1. Gerenciar tickets.

2. Editar base.

3. Aprovar sugestões de conhecimento.

4. Revisar respostas da IA.

5. Consultar analytics.

## Suporte

Pode:

1. Atender tickets.

2. Assumir conversas.

3. Corrigir respostas.

4. Sugerir novo conhecimento.

5. Consultar informações necessárias ao atendimento.

As permissões reais podem ser adaptadas à estrutura interna do Black Bear.

---

# 20. Categorias e roteamento

Caso existam diferentes tipos de ticket, o sistema deve utilizar categorias para auxiliar no fluxo.

Exemplos conceituais:

1. Dúvidas gerais.

2. Problemas técnicos.

3. Sistemas do servidor.

4. VIP ou pagamentos.

5. Denúncias.

6. Punições.

7. Recursos.

8. Outros assuntos.

As categorias reais devem ser baseadas na estrutura existente do Discord.

Cada categoria pode ter regras próprias.

Por exemplo:

**Dúvida simples**

IA pode responder automaticamente.

**Situação administrativa individual**

IA apenas coleta contexto e encaminha.

**Denúncia**

IA não toma decisões sobre culpabilidade.

---

# 21. Escalonamento inteligente

Escalar não deve significar apenas:

**IA não sabe responder.**

Também pode acontecer quando:

1. O assunto exige autorização.

2. Existe conflito de informações.

3. A solicitação depende de dados que a IA não possui.

4. Existe risco de decisão incorreta.

5. O jogador pede explicitamente atendimento humano.

6. A conversa começa a fugir do escopo.

7. A IA detecta que já tentou ajudar, mas não resolveu.

O motivo do escalonamento deve ficar registrado.

---

# 22. Transferência de contexto para a staff

Quando o bot encaminhar um ticket, o membro da staff não deveria precisar reler dezenas de mensagens para descobrir o problema.

Quando possível, a interface pode mostrar um pequeno resumo como:

**Motivo do ticket**

**O que o jogador está tentando resolver**

**O que a IA já informou**

**Informações relevantes encontradas**

**Motivo do escalonamento**

Isso reduz tempo de atendimento.

O histórico completo deve continuar disponível.

---

# 23. Pesquisa global

Caso o dashboard ainda não possua, é recomendável considerar uma busca global.

Ela pode encontrar:

1. Tickets.

2. Jogadores.

3. IDs do Discord.

4. Artigos.

5. Categorias.

6. Termos específicos.

7. Respostas antigas.

Isso será particularmente útil conforme o volume de tickets crescer.

---

# 24. Estado e saúde do sistema

Também pode existir uma área simples mostrando se os principais componentes estão funcionando.

Exemplos:

**Discord conectado**

**IA disponível**

**Base disponível**

**Serviço de busca funcionando**

**Último erro registrado**

Não precisa se tornar um sistema complexo de observabilidade.

A função é apenas ajudar a equipe a diferenciar:

**A IA não sabe responder**

de

**O sistema está com problema técnico**

---

# 25. Funcionalidades que não devem ser prioridade agora

Evitar transformar o primeiro dashboard em um software excessivamente complexo.

Não são prioridades iniciais:

1. Gráficos decorativos.

2. Personalização visual extensa.

3. Dezenas de parâmetros técnicos do modelo expostos para a staff.

4. Vários prompts configuráveis sem necessidade operacional.

5. Construtor avançado de automações.

6. Gamificação do suporte.

7. Sistema complexo de pontuação da equipe.

8. Estatísticas que não levam a nenhuma ação.

9. Recursos de IA desconectados da finalidade de tickets.

10. Chatbot genérico para todo o Discord.

A prioridade deve permanecer no atendimento.

---

# 26. Funcionalidades centrais

Se houver necessidade de priorização do desenvolvimento ou da reorganização, o núcleo mais importante é:

**Tickets**

**Base de Conhecimento**

**Fila de Conhecimento**

**Revisão da IA**

**Testar IA**

**IA e Regras**

**Logs e Auditoria**

Esses componentes formam o ciclo central do produto.

---

# 27. Modelo conceitual resumido

O sistema deve operar aproximadamente assim:

### Entrada

Ticket do Discord.

### Interpretação

A IA entende o que o jogador deseja.

### Recuperação

O sistema procura informações relevantes na base.

### Decisão

Existe informação confiável?

### Sim

IA responde.

### Não

Staff assume.

### Aprendizado operacional

A resposta humana pode virar uma sugestão de conhecimento.

### Validação

A staff revisa.

### Publicação

A informação aprovada entra na base.

### Resultado

Dúvidas semelhantes passam a ser resolvidas automaticamente no futuro.

---

# 28. Critério para revisar a implementação atual

Antes de desenvolver novas telas, analisar o que já existe atualmente.

Para cada funcionalidade descrita neste documento, classificar como:

**Já existe e está adequada**

**Já existe, mas precisa ser reorganizada**

**Existe parcialmente**

**Ainda não existe**

**Não é necessária neste momento**

Evitar duplicar funcionalidades.

O objetivo deve s
