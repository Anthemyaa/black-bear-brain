# Dossiê de recuperação documental
## Black Bear — Bot Discord com IA para Tickets

**Data da consolidação:** 14/10/2026  
**Projeto de destino informado pela Iza:** `Anthemyaa/black-bear-brain`  
**Ação externa realizada:** nenhuma. Este dossiê **não foi escrito nem enviado ao GitHub**.  
**Escopo:** recuperar, reconciliar e documentar o conteúdo realmente acessível sobre o bot de suporte do Black Bear, distinguindo decisões confirmadas, implementação histórica, propostas, decisões superadas e lacunas.

---

# 1. Convenções deste dossiê

Para evitar que uma ideia antiga seja registrada como arquitetura atual, cada item é marcado conforme a natureza da evidência:

- **[CONFIRMADO — IZA]** decisão, requisito ou correção expressamente indicada pela Iza.
- **[IMPLEMENTADO — HISTÓRICO]** há registro de que código, interface ou teste foi realizado no ambiente de desenvolvimento consultado. Isso não prova, por si só, que o mesmo estado ainda esteja implantado em produção hoje.
- **[PROPOSTA]** sugestão do assistente ou direção ainda não comprovada como aprovada/implementada.
- **[SUPERADO]** solução considerada anteriormente e posteriormente substituída.
- **[PENDENTE]** trabalho explicitamente apontado como não concluído.
- **[INCERTO]** não há evidência suficiente para afirmar o estado atual.
- **[CONTEXTO]** informação útil para entender o projeto, mas não é requisito técnico do bot.

Quando um texto original é reproduzido, a autoria é indicada.

---

# 2. Resumo executivo

O projeto é um **bot de Discord do Black Bear dedicado exclusivamente a tickets de suporte**. A finalidade é responder automaticamente dúvidas recorrentes usando **IA + base de conhecimento oficial**, sem transformar o bot em um chatbot genérico do servidor.

O princípio funcional consolidado é:

**Ticket no Discord → identificação da dúvida → busca na base aprovada → decisão de responder ou escalar → resposta automática ou atendimento humano → registro do resultado.**

O princípio de segurança mais importante é:

**se a informação não estiver sustentada de forma suficiente pela base aprovada, a IA não deve inventar nem completar por conhecimento próprio; deve pedir esclarecimento quando aplicável ou encaminhar para a staff.**

A arquitetura evoluiu historicamente:

1. Supabase + Gemini foi a especificação inicial.
2. Neon foi avaliado como substituto mais adequado ao MVP em nuvem.
3. A Iza perguntou se o próprio computador/servidor poderia ser o banco.
4. A decisão mudou para **Python + SQLite local + Gemini**, com uma única instância do bot.
5. Para evitar edição manual de arquivos, foi construído um **painel web administrativo**.
6. A tela de login inicialmente criada foi posteriormente **removida por decisão da Iza**.
7. O acesso ao painel passou a ser pensado como privado via **Tailscale**, limitado essencialmente ao Alan e à Iza.
8. O dashboard recebeu configuração operacional, base de conhecimento, fila de perguntas não resolvidas, backup e identidade visual do Black Bear.
9. Uma revisão posterior constatou que ainda faltavam partes importantes para o desenho mais completo: **tela de tickets com histórico e ações da staff, ambiente de teste da IA, versionamento dos artigos e métricas baseadas em resultados reais**.
10. Uma página de **Histórico administrativo** foi adicionada depois, mas ela registra alterações administrativas e **não substitui o histórico das conversas dos tickets**.
11. Uma métrica rotulada como “taxa de resolução” foi corrigida porque não media resolução real de tickets.
12. O próximo passo técnico recomendado na última revisão recuperada foi registrar, para cada resposta da IA, **quais artigos e quais decisões sustentaram aquela resposta**.

O chat atual de 25/09 acrescentou uma camada de **reestruturação funcional do dashboard**, incluindo ideias como Tickets, Fila de Conhecimento, Revisão da IA, Testar IA, Analytics, Logs, permissões, versões e ciclo de melhoria contínua. Essas ideias **não devem ser confundidas com funcionalidades já implementadas**.

---

# 3. Identidade e contexto do projeto

## 3.1 Finalidade

**[CONFIRMADO — IZA]** O bot é para o Black Bear e atua **somente nos tickets**.

Texto original da Iza, 25/09/2026:

> “é um bot do Discord que eu tô fazendo pro BlackBerry, ele é com IA, tá? Ele é apenas pro tickets, pra poder ir respondendo de forma automática as perguntas mais feitas lá e tudo mais. E aí vai ter uma base de conhecimento pro bot”

Observação documental: no áudio/transcrição aparece “BlackBerry”, mas todo o restante da conversa, os nomes de arquivos e o projeto técnico identificam o projeto como **Black Bear**. Não há evidência de um segundo projeto chamado BlackBerry.

## 3.2 O que o bot não é

**[CONFIRMADO POR CONTEXTO + REVISÃO POSTERIOR]**

- Não é um chatbot geral para todos os canais.
- Não depende de o jogador executar um comando como `/duvida` para a função principal.
- O comportamento pretendido é acompanhar os tickets configurados e responder automaticamente quando houver informação oficial adequada.
- Um fluxo que exigisse comando explícito mudaria o produto e não foi tratado como equivalente ao requisito original.

## 3.3 Pessoas ligadas ao projeto

**[CONTEXTO]**

- Iza conduz o projeto e as decisões funcionais documentadas.
- Alan é identificado em documentação importada do Claude como proprietário do Black Bear.
- O painel sem login foi justificado pela Iza porque, segundo ela, “ninguém mais vai ter acesso além do Alan e no máximo, eu caso precise de alguma manutenção”.

---

# 4. Fontes recuperadas e nível de cobertura

## 4.1 Fonte: conversa atual do ChatGPT

**Status: RECUPERADA INTEGRALMENTE no contexto disponível desta conversa.**

Conteúdo recuperado:

- pedido inicial da Iza para entender a arquitetura;
- explicação do bot de tickets com IA;
- pedido de ideias úteis para o dashboard;
- análise funcional do assistente;
- pedido de documentação para transferir ao Work;
- documentação funcional completa entregue nesta conversa;
- pedido atual de recuperação para o repositório central.

Esta é a fonte primária para a **reestruturação funcional proposta em 25/09/2026**.

## 4.2 Fonte: `Texto colado.txt`

**Localização lógica:** Library do projeto.  
**Tamanho indexado:** 7.487 linhas.  
**Status: PARCIAL NO NÍVEL DE LOG BRUTO, MAS AMPLAMENTE RECUPERADA NOS TRECHOS RELEVANTES AO BOT.**

O arquivo é um grande registro histórico de sessões de desenvolvimento no Codex, com mensagens, comandos, resultados, logs de ferramentas e conteúdo de sistema. Foram recuperados por busca e leitura direcionada os trechos referentes a:

- arquitetura original;
- comparação Supabase x Neon;
- decisão por SQLite;
- construção do projeto;
- painel web;
- remoção de login;
- Python 3.14;
- Tailscale;
- opções de hospedagem;
- configurações do dashboard;
- design e logos;
- testes;
- correções;
- revisão posterior contra a documentação funcional;
- criação do histórico administrativo;
- correção de métricas;
- documentação explicativa para o Alan.

O arquivo bruto **não é anexado a este dossiê**, porque inclui material operacional interno, logs extensos e strings de teste que não devem ser redistribuídas como documentação do projeto. Nenhuma credencial é reproduzida aqui.

## 4.3 Fonte: `arquitetura-bot-suporte-ia-black-bear.docx`

**Status: REFERENCIADA, MAS O ARQUIVO ORIGINAL NÃO ESTÁ DISPONÍVEL COMO ARTEFATO RECUPERÁVEL NESTA SESSÃO.**

Evidências históricas:

- o DOCX foi anexado ao fluxo original;
- o histórico informa que tinha cinco páginas;
- uma cópia foi localizada historicamente em uma pasta de outputs do Codex;
- trechos do seu conteúdo foram confrontados com a implementação;
- sabemos que descrevia quatro tabelas principais:
  - `knowledge_articles`;
  - `support_sessions`;
  - `escalations`;
  - `unresolved_questions`.

Não afirmar que o DOCX integral foi recuperado agora. O que temos é a reconstrução por registros históricos.

## 4.4 Fonte: `documentacao-black-bear-bot-para-alan.docx`

**Status: REFERENCIADA, MAS NÃO RECUPERADA COMO ARQUIVO ORIGINAL NESTA SESSÃO.**

O histórico registra que esse documento foi gerado para explicar ao Alan:

- como o bot funciona;
- fluxo visual;
- funções do painel;
- limites da IA;
- o que estava implementado;
- o que ainda faltava;
- a diferença entre primeira implementação e implantação definitiva.

O registro final dizia que o projeto ainda não estava instalado no servidor definitivo e que hospedagem sem cartão e aprovação das FAQs iniciais continuavam pendentes naquele ponto.

## 4.5 Fonte: `design-qa.md`

**Status: REFERENCIADA NO HISTÓRICO, NÃO RECUPERADA COMO ARQUIVO ORIGINAL NESTA SESSÃO.**

Há registros de que o QA final do painel chegou a `passed` e foi depois atualizado após correções tipográficas.

## 4.6 Logos usadas no dashboard

Arquivos históricos informados pela Iza:

- `Logo Com Titulo Padronizado Horizontal.png`
- `Logo Com Titulo Padronizado Vertical.png`
- `logo.png`

**Status: os três nomes aparecem integralmente no histórico, mas os arquivos originais não foram localizados na Library atual por esses nomes.**

O painel passou a usar:

- logo horizontal/wordmark no bloco principal da marca;
- símbolo do urso em áreas compactas.

## 4.7 Documentação importada do Claude

### `memoria-claude-izabella-villar-2026-09-15.md`

**Status: RECUPERADA INTEGRALMENTE — 436 linhas.**

O próprio arquivo informa:

- data de exportação: 15/09/2026;
- origem: memória persistente do Claude;
- formato literal;
- não contém o histórico completo de conversas.

Conteúdo relevante ao bot:

- confirma Black Bear como servidor DayZ;
- confirma o envolvimento da Iza com o projeto;
- registra Alan como proprietário do Black Bear.

**Não há registro da arquitetura do bot de tickets nessa exportação.** A busca por “ticket” não encontrou ocorrência relacionada ao bot. Portanto, ela é contexto geral do Black Bear, não fonte da arquitetura de suporte.

O restante da memória contém muitos temas pessoais e outros projetos sem relação com o bot. Eles foram deliberadamente excluídos deste dossiê.

### `Black_Bear_Diretrizes_Legendas_DayZ.md`

**Status: RECUPERADO INTEGRALMENTE — 61 linhas.**

É um documento editorial do Black Bear, atualizado em 03/10/2026, sobre legendas e descrições de vídeos DayZ. Não é documentação da arquitetura do bot e não deve ser fundido ao módulo de suporte.

### “O que aprendemos - Claude”

**Status: NÃO LOCALIZADO COMO ARQUIVO COM ESSE TÍTULO na Library consultada.**

Há referências indiretas, em outros contextos do projeto, a materiais oriundos do Claude, mas não foi possível recuperar um arquivo original com esse nome. Não reconstruir seu conteúdo por inferência.

---

# 5. Linha do tempo consolidada

## 5.1 18/09/2026 — especificação inicial e arquitetura

**[HISTÓRICO]**

O histórico recuperado identifica uma conversa chamada **“Bot Discord IA Black Bear”** e um DOCX de arquitetura criado como especificação inicial.

O núcleo fechado naquele estágio era descrito como:

**bot na máquina do servidor + Supabase gratuito + Gemini gratuito**

com:

- atuação somente em tickets;
- preservação da caixa de identificação do ticket;
- filtragem do que é enviado à IA;
- base oficial de perguntas/respostas;
- encaminhamento humano quando necessário.

A pendência naquele momento não era mais “pensar a ideia”, mas implementar a base oficial e o bot.

## 5.2 Reavaliação Supabase x Neon

**[SUPERADO COMO ARQUITETURA FINAL]**

A Iza pediu que fosse avaliado se Neon seria melhor que Supabase.

Foi recomendada temporariamente a arquitetura:

**Discord → bot na máquina do servidor → Neon Postgres → Gemini → resposta ou atendente humano**

Motivos registrados para a preferência por Neon naquele momento:

- PostgreSQL simples para o caso;
- suspensão e retomada automática de compute;
- recursos suficientes no plano gratuito;
- possibilidade de editar registros visualmente;
- branches úteis para teste;
- menos recursos extras desnecessários ao MVP.

A estrutura lógica das quatro tabelas continuaria válida.

## 5.3 Decisão por banco local

A Iza perguntou:

> “E se a gente usar como banco a própria máquina que vai hospedar o bot?”

A partir disso, a recomendação mudou.

**[CONFIRMADO — IZA / IMPLEMENTADO — HISTÓRICO]**

Arquitetura adotada para o MVP:

**Discord → bot + SQLite na máquina do servidor → Gemini → resposta ou atendente**

Motivos:

- uma única instância do bot;
- baixo volume de escrita;
- custo zero;
- pouca administração;
- resposta local rápida;
- backup simples;
- banco não exposto à internet;
- Alan teria acesso à máquina.

Estrutura de pasta sugerida historicamente:

```text
black-bear-bot/
├── app/
├── data/
│   └── blackbear-support.db
├── backups/
├── logs/
└── .env
```

Dados previstos no SQLite:

- artigos e respostas oficiais;
- fontes e datas de revisão;
- sessões de atendimento;
- encaminhamentos;
- perguntas não resolvidas;
- categorias e status do conteúdo.

Cuidados registrados:

- backup seguro;
- cópia em outro local;
- SQLite em WAL;
- não expor o banco diretamente;
- retenção limitada de sessões;
- reinicialização automática do serviço;
- separar o processo do bot do servidor DayZ;
- exportações periódicas em JSON ou CSV;
- manter uma camada de acesso ao banco que permita migrar para Neon futuramente sem reconstruir o sistema.

## 5.4 Pedido de painel web

Iza:

> “outra coisa, a gente poderia fazer uma página na web pra poder configurar tipo o que precisasse de manualmente de manual ali, no caso, nas perguntas no banco, sabe? Que a gente nem precisaria acessar a máquina, na verdade.”

**[CONFIRMADO — IZA]**

O painel web passou a fazer parte do projeto.

Objetivo:

- cadastrar respostas;
- revisar respostas;
- ativar/desativar conteúdo;
- consultar dúvidas não resolvidas;
- manter fontes;
- evitar editar diretamente banco ou arquivos.

## 5.5 Primeira implementação funcional

**[IMPLEMENTADO — HISTÓRICO]**

O pacote registrado passou a conter módulos como:

- `config.py`
- `database.py`
- `gemini_client.py`
- `privacy.py`
- `retrieval.py`
- `security.py`
- `discord_bot.py`
- `main.py`
- `web.py`
- templates HTML;
- CSS;
- README;
- script de instalação;
- script de execução;
- backup de banco;
- importação CSV;
- testes.

Primeira versão funcional registrada:

- bot Discord com IA;
- encaminhamento humano;
- SQLite local;
- painel web;
- fila de perguntas sem resposta;
- sanitização de dados sensíveis;
- backup;
- importação por CSV;
- instalação documentada para Windows.

## 5.6 Login removido

Versão inicial do painel incluía login.

Iza:

> “Não precisa de tela de login. Ninguém mais vai ter acesso além do Alan e no máximo, eu caso precise de alguma manutenção.”

**[CONFIRMADO — IZA / IMPLEMENTADO — HISTÓRICO]**

A tela de login e dependências associadas foram removidas.

Estado registrado depois da mudança:

- painel abre diretamente;
- acesso externo é pensado como controlado pelo Tailscale;
- proteção de formulários foi mantida;
- não há contas internas de usuário no painel nesse desenho.

**Consequência importante:** a sugestão posterior de “Administrador / Gestor / Suporte” na documentação funcional de 25/09 é uma **proposta de expansão**, não o modelo de autenticação implementado.

## 5.7 Python 3.14

Iza informou que tinha Python 3.14 e perguntou se seria problema.

**[IMPLEMENTADO — HISTÓRICO]**

Foi registrado teste no Python 3.14.3, com os testes então existentes aprovados. O projeto passou a ser tratado como compatível com Python 3.12, 3.13 e 3.14 no instalador daquela versão.

## 5.8 Acesso privado via Tailscale

**[IMPLEMENTADO COMO DESENHO / DEPENDENTE DA IMPLANTAÇÃO]**

O painel local foi projetado para ficar em `127.0.0.1` e ser acessado privadamente por Tailscale Serve.

Motivação:

- evitar porta pública;
- não expor SQLite;
- permitir Alan e Iza acessarem remotamente;
- dispensar login do próprio painel.

Não há evidência neste material de que a implantação final em servidor tenha sido concluída.

## 5.9 Hospedagem gratuita

Foram avaliadas opções em nuvem.

### Oracle Cloud

**[PROPOSTA NÃO CONSOLIDADA]**

Foi sugerida como possível combinação:

- Oracle Cloud Always Free;
- SQLite persistente;
- painel;
- Tailscale;
- Gemini.

Problema: cadastro/uso exigia cartão para verificação.

### Sem cartão

**[PENDENTE]**

Em revisão posterior, a hospedagem gratuita 24/7 sem cartão continuava não resolvida.

Foi observado que alternativas baseadas em requisição/slash command poderiam reduzir o problema de conexão contínua, mas alterariam o comportamento original do produto. Portanto, não foram consideradas equivalentes ao requisito de resposta automática em tickets.

---

# 6. Arquitetura funcional consolidada

## 6.1 Fluxo central

```text
Jogador abre / usa ticket configurado
              ↓
Bot acompanha mensagens do ticket
              ↓
Identifica intenção e contexto
              ↓
Sanitiza / filtra dados antes da IA
              ↓
Busca conteúdo relevante na base aprovada
              ↓
Avalia confiança / suficiência
      ↙                  ↓                  ↘
esclarecer         responder IA        escalar staff
      ↓                  ↓                  ↓
nova mensagem      registra sessão      humano assume
                                           ↓
                               pergunta pode virar
                               melhoria de conhecimento
```

## 6.2 Regra de fonte de verdade

**[CONFIRMADO COMO DIREÇÃO FUNCIONAL]**

A base aprovada deve ser a fonte de verdade para regras e procedimentos do Black Bear.

A IA pode:

- interpretar;
- selecionar informação;
- redigir de forma natural;
- pedir esclarecimento;
- resumir contexto.

A IA não deve:

- inventar regra;
- completar lacuna crítica com conhecimento externo;
- escolher arbitrariamente entre informações conflitantes;
- tomar decisões administrativas que exijam julgamento humano;
- continuar respondendo automaticamente depois de o ticket ter sido formalmente escalado, salvo regra explícita para retomada.

## 6.3 Privacidade

**[IMPLEMENTADO — HISTÓRICO]**

Há registro de sanitização/proteção de dados antes do envio ao Gemini.

Regra histórica:

- IDs podem permanecer no ticket e no sistema;
- somente dados indispensáveis devem ser enviados ao provedor de IA.

---

# 7. Modelo de dados histórico

A documentação inicial previa quatro entidades centrais:

## `knowledge_articles`

Conteúdo oficial que sustenta respostas.

Campos funcionais observados no painel:

- título interno;
- categoria;
- status;
- perguntas de exemplo;
- palavras-chave;
- resposta oficial;
- fonte oficial;
- pergunta de esclarecimento;
- orientação de escalonamento.

Estados vistos historicamente:

- rascunho;
- ativo;
- inativo.

## `support_sessions`

Sessões/atendimentos associados aos tickets.

Estados históricos citados em testes incluem pelo menos:

- respondido;
- escalado.

## `escalations`

Registro de encaminhamentos para atendimento humano.

## `unresolved_questions`

Perguntas que não conseguiram resposta adequada.

O painel chegou a permitir transformar uma pergunta não resolvida em novo artigo.

---

# 8. Dashboard efetivamente registrado antes da expansão de 25/09

**[IMPLEMENTADO — HISTÓRICO]**

Menu/áreas observadas:

- Visão geral;
- Base de conhecimento;
- Perguntas não resolvidas;
- Configurações.

Depois foi adicionada uma página de:

- Histórico administrativo.

## 8.1 Visão geral

Indicadores observados historicamente:

- artigos ativos;
- perguntas/itens sem resposta;
- indicador de sessões respondidas pela IA.

### Correção importante de métrica

Uma versão antiga chamava de **“taxa de resolução”** uma proporção ligada à revisão de perguntas não resolvidas.

**[CORRIGIDO — HISTÓRICO]**

A revisão posterior concluiu que isso não media resolução de ticket. O nome/indicador foi corrigido para não afirmar “resolução” sem dado real.

Essa correção deve ser preservada.

## 8.2 Base de conhecimento

Funções registradas:

- criar artigo;
- editar;
- ativar/desativar;
- trabalhar com rascunho;
- pesquisar;
- filtrar;
- registrar fonte;
- perguntas de exemplo;
- palavras-chave;
- orientação de esclarecimento;
- orientação de escalonamento.

## 8.3 Perguntas não resolvidas

Funções:

- consultar o que o bot não respondeu;
- revisar;
- converter pergunta em novo artigo.

Essa fila já representa uma **forma inicial de fila de conhecimento**.

Ela ainda não equivale ao fluxo mais sofisticado proposto depois, que também captura:

- correções da staff;
- respostas negativas;
- dúvidas repetidas;
- conflitos;
- baixa confiança;
- sugestões automáticas de atualização.

## 8.4 Configurações

Funções historicamente implementadas:

- ligar ou pausar respostas automáticas;
- ID do servidor Discord;
- cargo de suporte;
- categorias de ticket;
- cargos da equipe ignorados pelo bot;
- token do Discord;
- chave do Gemini;
- modelo da IA;
- confiança mínima para responder;
- confiança mínima para pedir esclarecimento;
- máximo de artigos usados na resposta;
- intervalo entre respostas;
- retenção de sessões;
- backup manual.

As configurações foram registradas no SQLite e aplicadas em runtime sempre que possível.

Mudança de token do Discord continuava exigindo reinício do serviço.

### Valores vistos na implementação de teste

Estes são **defaults/valores históricos observados**, não políticas aprovadas pela Iza:

- modelo observado: `gemini-3.7-flash`;
- confiança mínima para responder: `0,34`;
- confiança mínima para esclarecer: `0,20`;
- máximo de artigos por resposta: `3`;
- intervalo entre respostas observado: `8 segundos`;
- retenção observada: `30 dias`.

Não promover esses números a requisito permanente sem nova validação.

## 8.5 Backup

**[IMPLEMENTADO — HISTÓRICO]**

O painel chegou a oferecer criação manual de cópia consistente do banco.

O projeto também continha script de backup e importação CSV.

---

# 9. Design do dashboard

## 9.1 Logos fornecidas

Iza enviou três versões:

- horizontal;
- vertical;
- símbolo/logo isolado.

## 9.2 Direções propostas

Foram criadas três rotas visuais:

1. **Comando Tático** — operacional e sóbria.
2. **Prata Editorial** — limpa e premium.
3. **Central de Operações** — compacta e direta.

Iza respondeu:

> “1 está melhor”

**[CONFIRMADO — IZA]**

A opção 1 foi implementada como referência visual.

## 9.3 Direção de marca

Elementos registrados:

- base preto/grafite;
- laranja da marca para ação e estados importantes;
- prata para estrutura/tipografia;
- logo horizontal no bloco da marca;
- urso/símbolo em espaços compactos;
- painel desktop, operacional, sem “cara de dashboard genérico”.

## 9.4 Correções pedidas pela Iza

Depois do QA, Iza pediu:

> “Tire o "comando tático" e arrume a fonte do "respostas automáticas ativas", pois não dá pra ler, parece que tem muito negrito inserido na formatação da frase.”

**[CONFIRMADO — IZA / IMPLEMENTADO — HISTÓRICO]**

Foram registrados:

- remoção do texto “COMANDO TÁTICO” da lateral;
- peso de fonte normal para “Respostas automáticas ativas”;
- console sem erros;
- oito testes aprovados após o ajuste.

## 9.5 QA visual

Registro final dessa etapa:

- visual comparado com referência escolhida;
- datas corrigidas para português;
- busca validada;
- filtros validados;
- cadastro validado;
- configurações validadas;
- console sem erros;
- 8 testes aprovados;
- `design-qa.md` marcado como `passed`;
- dados temporários removidos;
- banco real vazio e pronto para receber perguntas oficiais naquele momento.

---

# 10. Correções técnicas e falhas encontradas durante o desenvolvimento

## 10.1 Pedido explícito por humano

Um teste encontrou um caso real de linguagem natural:

> “quero falar com um atendente”

O sistema não reconhecia corretamente a intenção.

**[CORRIGIDO — HISTÓRICO]**

O reconhecimento foi ajustado.

## 10.2 Empacotamento do painel

A checagem visual revelou que HTML e CSS não estavam sendo incluídos corretamente no pacote de instalação.

**[CORRIGIDO — HISTÓRICO]**

O empacotamento foi ajustado e a interface foi validada novamente.

## 10.3 Testes

Estados recuperados em momentos diferentes:

- primeira implementação: 6 testes aprovados;
- após configuração/dashboard e compatibilidade Python 3.14: 8 testes aprovados;
- etapa final de design: 8 testes aprovados e QA visual `passed`;
- após uma revisão posterior que acrescentou Histórico e corrigiu métrica, houve teste rápido em memória + três testes de busca/privacidade, mas a suíte completa não pôde ser repetida naquele ambiente por bloqueio de pasta temporária.

**Conclusão documental:** não registrar simplesmente “tudo foi testado depois de todas as mudanças”. O último conjunto de alterações recuperado não teve a suíte integral comprovada naquele turno.

---

# 11. Estado observado na revisão posterior do projeto

Uma revisão posterior confrontou o código existente com a documentação funcional do dashboard.

## 11.1 Já existia

**[IMPLEMENTADO — HISTÓRICO]**

- monitoramento de categorias configuradas de tickets;
- busca na base;
- consulta ao Gemini;
- proteção de dados antes do envio;
- encaminhamento à staff;
- fila de perguntas sem resposta;
- painel de artigos;
- configurações;
- acesso privado desenhado via Tailscale;
- sem tela de login.

## 11.2 Ainda faltava

**[PENDENTE NA ÚLTIMA REVISÃO RECUPERADA]**

- tela completa de tickets;
- histórico da conversa por ticket;
- ações da staff dentro dessa tela;
- área de teste/sandbox da IA antes de publicar mudanças;
- versionamento de artigos;
- métricas baseadas no resultado real de tickets;
- associação explícita entre cada resposta da IA e os artigos/decisões usados.

## 11.3 Histórico administrativo

**[IMPLEMENTADO — HISTÓRICO]**

Foi criada uma página **Histórico**.

Limite explícito:

- mostra alterações administrativas;
- não contém as conversas dos tickets.

Não chamar essa página de “histórico de tickets”.

## 11.4 Próxima prioridade técnica sugerida

**[PROPOSTA DE ALTA PRIORIDADE]**

Registrar para cada resposta:

- artigos recuperados;
- decisões/regras aplicadas;
- confiança;
- motivo de resposta/escalonamento.

Isso cria a base necessária para:

- tela de ticket explicável;
- revisão de IA;
- auditoria;
- métricas reais;
- identificação de conteúdo ruim/desatualizado.

---

# 12. Reestruturação funcional proposta no chat de 25/09/2026

A Iza pediu ideias do que seria funcional para adicionar/organizar no dashboard e depois pediu documentação para transferir ao Work.

O objetivo indicado por ela não foi reconstruir tudo:

> “algumas coisas já organizou, mas dá pra reestruturar melhor.”

**Diretriz consolidada:** auditar o que já existe, reorganizar o que estiver ruim e adicionar somente o que estiver faltando e for operacionalmente útil.

## 12.1 Estrutura de menu proposta

```text
Visão Geral
Tickets
Base de Conhecimento
Revisão
IA e Regras
Testar IA
Analytics
Logs
Equipe
Configurações
```

**Status:** proposta de arquitetura funcional, não evidência de que todas essas telas existem.

## 12.2 Visão Geral proposta

Indicadores úteis:

- tickets abertos;
- tickets aguardando staff;
- tickets respondidos pela IA;
- tickets resolvidos sem intervenção humana;
- tickets escalados;
- tempo médio até primeira resposta;
- tempo médio de resolução;
- taxa de automação;
- taxa de escalonamento;
- assuntos principais;
- perguntas sem resposta.

Bloco sugerido:

**“Precisa de atenção”**

Possíveis alertas:

- perguntas frequentes sem resposta;
- aumento de escalonamento;
- artigos potencialmente desatualizados;
- respostas sinalizadas;
- muitos tickets sobre o mesmo tema;
- falha de integração;
- falha de acesso à base.

**Cuidado:** métricas como “resolvido” só podem existir se houver evento real que comprove resolução. A revisão posterior já identificou erro justamente nesse ponto.

## 12.3 Tickets proposta

Cada ticket deveria exibir:

- jogador;
- ID;
- data/hora;
- categoria;
- status;
- conversa;
- mensagens da IA;
- mensagens da staff;
- fontes recuperadas;
- motivo de escalonamento;
- confiança/qualidade da recuperação, quando aplicável.

Ações sugeridas:

- assumir ticket;
- encaminhar;
- pausar IA;
- reativar IA;
- responder manualmente;
- encerrar;
- reabrir;
- marcar resposta como incorreta;
- sinalizar conteúdo desatualizado;
- enviar resposta humana para fila de conhecimento.

**Status:** tela ainda não comprovada como implementada na última revisão.

## 12.4 Base de Conhecimento proposta

Além do CRUD já existente, foi sugerido:

- histórico de alterações;
- autor da mudança;
- última revisão;
- métricas de uso;
- tickets em que o artigo foi usado;
- status “em revisão”, se fizer sentido;
- desativação sem exclusão;
- indicação de possível desatualização.

## 12.5 Fila de Conhecimento proposta

Esta foi tratada como uma das ideias de maior valor.

Gatilhos possíveis:

- IA não encontra resposta;
- baixa confiança;
- staff corrige resposta;
- staff responde pergunta recorrente;
- avaliação negativa;
- dúvida repetida.

A fila deveria permitir:

- criar novo artigo;
- adicionar conteúdo a artigo existente;
- ignorar;
- arquivar.

### Diferença para a implementação existente

Já existia:

**pergunta não resolvida → transformar em artigo**

A proposta amplia para:

**qualquer sinal de lacuna/correção → sugestão de conhecimento → revisão humana → publicação**

## 12.6 Ciclo de melhoria contínua

```text
Jogador pergunta
      ↓
IA consulta base
      ↓
não há resposta segura
      ↓
staff responde
      ↓
sistema identifica lacuna
      ↓
fila de conhecimento
      ↓
revisão humana
      ↓
base atualizada
      ↓
dúvida futura pode ser automática
```

Esse ciclo é uma direção funcional forte e coerente com a fila já existente, mas ainda precisa ser reconciliado com a implementação real.

## 12.7 IA e Regras proposta

Configurações sugeridas:

- instruções gerais;
- tom de comunicação;
- categorias permitidas;
- categorias proibidas;
- assuntos que sempre escalam;
- limiar de confiança;
- mensagem de falha;
- regras especiais por categoria;
- conflito entre fontes;
- número de tentativas.

Exemplos:

- punição individual → staff;
- falta de base → não inferir;
- fontes conflitantes → não escolher arbitrariamente;
- dúvida relevante → humano.

Parte dessas funções já existe tecnicamente em forma de thresholds, categorias e orientações de escalonamento. A gestão semântica de regras mais avançadas não está comprovada.

## 12.8 Testar IA proposta

Área de sandbox para simular pergunta antes da publicação.

Mostrar:

- resposta produzida;
- fontes encontradas;
- categoria;
- decisão responder/escalar;
- motivo.

**Status:** apontada como ausente na revisão posterior.

## 12.9 Pré-publicação proposta

Fluxo sugerido:

- editar artigo;
- testar perguntas relacionadas;
- validar;
- só então publicar.

**Status:** proposta.

## 12.10 Revisão da IA proposta

Fila/tela com:

- respostas incorretas;
- correções humanas;
- baixa confiança;
- escalamentos por falta de informação;
- ausência de fonte;
- perguntas recorrentes;
- avaliações negativas;
- artigos associados a falhas;
- inconsistências da base.

**Status:** proposta. A fila de não resolvidas cobre apenas parte disso.

## 12.11 Feedback proposta

Possível interação:

- “Resolveu”
- “Ainda preciso de ajuda”

Ou reação simples.

A avaliação negativa deve ser sinal de revisão, não prova automática de erro.

**Status:** proposta.

## 12.12 Analytics proposta

Métricas:

- volume por período;
- categoria;
- assunto;
- horário;
- automação;
- intervenção humana;
- tempo;
- perguntas recorrentes;
- escalamentos;
- artigos mais/menos usados;
- correções pela staff.

Insight operacional proposto:

muitos tickets sobre a mesma regra/mecânica podem indicar problema de comunicação do servidor, não apenas problema do bot.

**Status:** proposta.

## 12.13 Logs e auditoria proposta

Registrar:

- mensagem recebida;
- resposta;
- fonte;
- horário;
- escalamento;
- intervenção humana;
- mudança de base;
- mudança de regra;
- responsável;
- permissões;
- erro;
- configuração/versão ativa.

**Status atual recuperado:** existe histórico administrativo parcial, mas não histórico completo da conversa e das fontes por resposta.

## 12.14 Versões da base proposta

Guardar:

- versão anterior;
- versão atual;
- data;
- responsável;
- diff/conteúdo modificado;
- possibilidade de restauração.

**Status:** apontado como ausente na revisão posterior.

## 12.15 Equipe e permissões proposta

Foram sugeridos três níveis:

- Administrador;
- Gestor;
- Suporte.

**Status:** proposta funcional que conflita com o modelo atual sem login. Não implementar automaticamente. Só faz sentido se o projeto passar a exigir autenticação multiusuário ou controle granular.

## 12.16 Categorias e roteamento proposta

Exemplos conceituais:

- dúvidas gerais;
- técnico;
- sistemas do servidor;
- VIP/pagamentos;
- denúncias;
- punições;
- recursos;
- outros.

A IA poderia responder automaticamente algumas categorias e apenas coletar contexto/escalar outras.

**Status:** a capacidade de configurar categorias existe; a taxonomia final real do Discord não foi recuperada como decisão fechada.

## 12.17 Escalonamento inteligente proposta

Motivos além de “não sei”:

- requer autorização;
- conflito;
- falta de dado;
- risco alto;
- pedido explícito de humano;
- fora de escopo;
- tentativas sem solução.

Motivo deve ser registrado.

## 12.18 Resumo para staff proposta

Ao escalar, mostrar:

- motivo;
- objetivo do jogador;
- o que a IA já explicou;
- informação relevante;
- motivo da transferência.

**Status:** proposta.

## 12.19 Busca global proposta

Buscar:

- tickets;
- jogadores;
- IDs;
- artigos;
- categorias;
- termos;
- respostas antigas.

**Status:** proposta. Busca de artigos já existe; busca global não comprovada.

## 12.20 Saúde do sistema proposta

Mostrar:

- Discord conectado;
- IA disponível;
- base disponível;
- busca funcionando;
- último erro.

**Status:** proposta.

---

# 13. Funcionalidades explicitamente despriorizadas na documentação de 25/09

Foi recomendado não transformar o MVP em um SaaS complexo.

Itens não prioritários:

- gráficos decorativos;
- personalização visual excessiva;
- dezenas de parâmetros técnicos expostos;
- múltiplos prompts configuráveis sem necessidade;
- construtor complexo de automações;
- gamificação;
- ranking da equipe;
- estatísticas sem ação;
- IA fora do escopo de tickets;
- chatbot geral para o Discord.

---

# 14. Prioridades propostas

## Críticas

- resposta segura;
- base estruturada;
- escalonamento humano;
- histórico suficiente dos tickets;
- fontes usadas;
- logs;
- controle adequado de acesso.

## Altas

- fila de conhecimento mais completa;
- revisão de IA;
- ambiente de teste;
- versões;
- analytics real;
- resumo de contexto para staff.

## Posteriores

- analytics avançado;
- tendência automática;
- sugestões inteligentes de atualização;
- recursos administrativos extras.

---

# 15. Matriz: o que existe, o que é parcial e o que falta

| Componente | Estado recuperado | Observação |
|---|---|---|
| Bot em tickets configurados | Implementado historicamente | Requisito central |
| IA Gemini | Implementado historicamente | Modelo configurável |
| SQLite local | Implementado historicamente | Escolha do MVP |
| Base de conhecimento | Implementada | CRUD, fonte, exemplos, status |
| Sanitização antes da IA | Implementada historicamente | Importante preservar |
| Escalonamento humano | Implementado historicamente | Inclui pedido explícito de atendente |
| Não voltar a responder após escalamento | Ajustado historicamente | Preservar |
| Fila de perguntas não resolvidas | Implementada | Base inicial da fila de conhecimento |
| Converter não resolvida em artigo | Implementado historicamente | Fluxo já existente |
| Dashboard web | Implementado | Sem login |
| Tailscale | Arquitetura de acesso | Implantação final não comprovada |
| Configuração Discord pelo painel | Implementada historicamente | IDs, categorias, cargos |
| Configuração IA pelo painel | Implementada historicamente | modelo/thresholds |
| Backup | Implementado historicamente | manual + script |
| Importação CSV | Implementada historicamente | |
| Busca/filtros de artigos | Implementados | QA visual |
| Identidade visual Black Bear | Implementada historicamente | opção 1 + correções |
| Tela de tickets completa | Pendente na última revisão | |
| Conversa por ticket no painel | Pendente | |
| Fontes por resposta | Pendente / prioridade sugerida | |
| Decisão por resposta | Pendente / prioridade sugerida | |
| Testar IA no painel | Pendente | |
| Versionamento de artigos | Pendente | |
| Review center completo | Parcial | não resolvidas existem |
| Histórico administrativo | Implementado depois | não inclui conversa |
| Analytics real | Pendente | evitar métrica falsa |
| Feedback do jogador | Proposta | |
| Resumo para staff | Proposta | |
| Saúde do sistema | Proposta | |
| Permissões multiusuário | Proposta | conflita com no-login atual |
| Implantação definitiva | Não comprovada | |
| FAQs oficiais iniciais | Incerto | banco real estava vazio em uma etapa; revisão posterior não inspecionou DB |
| Hospedagem grátis sem cartão | Pendente | |

---

# 16. Decisões superadas que não devem voltar como “arquitetura atual”

## Supabase como banco principal

**[SUPERADO]**

Foi parte da especificação original.

## Neon como banco principal

**[SUPERADO PARA O MVP ATUAL]**

Foi recomendado após comparação, mas substituído quando a Iza optou por usar a própria máquina.

## PostgreSQL local

**[NÃO ESCOLHIDO]**

SQLite foi considerado mais apropriado para uma única instância e baixo volume.

## Login interno no dashboard

**[REMOVIDO POR DECISÃO DA IZA]**

Não tratar arquivos antigos de `login.html`, senha administrativa ou perfis como arquitetura atual.

## Oracle Cloud como destino

**[PROPOSTA NÃO CONSOLIDADA]**

Dependia de cartão e não resolveu a exigência da Iza de evitar isso.

## Slash command como substituto da automação

**[NÃO EQUIVALENTE AO REQUISITO]**

Mudaria o comportamento do bot.

## “Taxa de resolução” antiga

**[CORRIGIDA]**

A métrica não media resolução real.

## Texto visual “COMANDO TÁTICO”

**[REMOVIDO POR DECISÃO DA IZA]**

A direção visual 1 permaneceu, mas o rótulo foi removido.

---

# 17. Pontos que o Work/desenvolvedor deve conferir antes de alterar código

1. Confirmar o estado atual do repositório/código, porque este dossiê registra uma implementação histórica e não substitui inspeção do código atual.
2. Não recriar recursos que já existam.
3. Não reintroduzir login sem nova necessidade.
4. Não reintroduzir Supabase/Neon como decisão automática.
5. Não afirmar que ticket foi “resolvido” sem evento real.
6. Registrar fonte/decisão por resposta antes de construir analytics sofisticado.
7. Priorizar tela de tickets + rastreabilidade + teste de IA + versionamento.
8. Tratar a fila de não resolvidas como ponto de partida para a fila de conhecimento, em vez de construir um sistema paralelo.
9. Reutilizar o visual aprovado, preservando a correção que removeu “COMANDO TÁTICO”.
10. Não preencher a base com regras inventadas. Conteúdo oficial precisa vir de fonte aprovada do Black Bear.

---

# 18. Perguntas ainda abertas / lacunas reais

## Implantação

- Em qual máquina o bot está hoje?
- O serviço chegou a ser instalado permanentemente?
- Tailscale foi configurado na máquina final?
- Existe inicialização automática real?

Nenhuma dessas respostas deve ser inventada a partir da implementação local.

## Base oficial

- Quais FAQs oficiais foram aprovadas?
- O banco real continua vazio ou já recebeu conteúdo?
- Qual é a fonte canônica de regras/procedimentos do Black Bear?

A revisão posterior explicitamente evitou inspecionar banco real/credenciais.

## Discord

- Quais categorias reais de ticket devem ser atendidas?
- Quais devem sempre escalar?
- Quais cargos reais devem ser ignorados?
- Qual regra de encerramento define “resolvido”?

## IA

- Os thresholds históricos continuam desejados?
- O modelo histórico continua o modelo escolhido?
- Há fallback quando cota/serviço de IA falha?

## Retenção e privacidade

- 30 dias era um valor observado no painel, não uma decisão funcional documentada da Iza.
- A retenção definitiva precisa ser validada.

## Dashboard

- A Iza quer manter sem login se outras pessoas da staff passarem a usar?
- Se houver equipe maior, será necessário autenticação e papéis?

---

# 19. Documentação do Claude: conclusão específica

A recuperação integral da exportação de memória do Claude de 15/09/2026 é útil para provar o **contexto do Black Bear**, mas não deve ser citada como origem da arquitetura do bot.

Ela confirma:

- Black Bear é um servidor DayZ;
- Iza atua no projeto;
- Alan é identificado como proprietário.

Ela **não contém**:

- modelo de dados do bot;
- Gemini;
- SQLite;
- Supabase;
- Neon;
- ticket bot;
- dashboard de suporte;
- fila de conhecimento;
- Tailscale para este bot.

Portanto, a arquitetura técnica veio das conversas e documentos posteriores, não da memória estruturada do Claude.

---

# 20. Anexos originais recuperáveis nesta entrega

Foram materializadas cópias dos seguintes arquivos originais disponíveis na Library:

1. `memoria-claude-izabella-villar-2026-09-15.md`
2. `Black_Bear_Diretrizes_Legendas_DayZ.md`

Eles ficam fora do corpo do dossiê porque o primeiro inclui muitos assuntos não relacionados ao bot e o segundo é documentação editorial.

Arquivos técnicos mencionados no histórico, mas não disponíveis como original recuperável nesta sessão:

- `arquitetura-bot-suporte-ia-black-bear.docx`
- `documentacao-black-bear-bot-para-alan.docx`
- `design-qa.md`
- `Logo Com Titulo Padronizado Horizontal.png`
- `Logo Com Titulo Padronizado Vertical.png`
- `logo.png`
- diretório completo `black-bear-support-bot`

---

# 21. Registro textual do chat atual — elementos essenciais

## 21.1 Pedido inicial da Iza

**Autoria: Iza — 25/09/2026**

> “Chat, seguinte, lê o chat, analisar a arquitetura do bot Discord, ver o que que é, tá? Entende? Só pra você entender o contexto, tá? Explicando aqui por cima, é um bot do Discord que eu tô fazendo pro BlackBerry, ele é com IA, tá? Ele é apenas pro tickets, pra poder ir respondendo de forma automática as perguntas mais feitas lá e tudo mais. E aí vai ter uma base de conhecimento pro bot, enfim. E só pra você entender o contexto, porque eu preciso que você... eu queria umas ideias, tipo, o que que é funcional, obviamente, mas que dá pra colocar no dashboard do bot, sabe? Se precisa de fato de mais alguma coisa. Dá uma olhadinha lá, por favor. Não sei se você consegue ver tudo que foi criado ali.”

## 21.2 Síntese funcional respondida pelo assistente

**Autoria: Assistente — 25/09/2026**

Ideia central registrada:

> “Ticket aberto no Discord → identificação do assunto → busca na base de conhecimento → IA monta a resposta → regras verificam se ela pode responder → responde ou chama a staff → tudo fica registrado.”

Ponto considerado de maior valor:

> “correção da staff → fila de conhecimento → aprovação → base atualizada”

Princípio de segurança:

> “não encontrou informação confiável na base, não inventa.”

## 21.3 Pedido de documentação

**Autoria: Iza — 25/09/2026**

> “Ó, seguinte então, faz uma documentação de tudo isso aí, que eu vou mandar pra parte de work, pro work, pro chat que tá realmente desenvolvendo o bot, pra ele poder ter noção dessas coisas aí, tipo ter adicionar na verdade e organizar melhor, entendeu? Porque algumas coisas já organizou, mas dá pra reestruturar melhor.”

## 21.4 Diretriz da documentação entregue

A documentação foi feita para:

- revisar arquitetura atual;
- aproveitar o que já existe;
- reorganizar;
- adicionar ausências úteis;
- não jogar fora o que funciona.

Frase final central:

> “O sistema ideal não é aquele com mais telas.”

E o ciclo declarado como centro do sistema:

> “Tickets → IA → Base de Conhecimento → Escalonamento → Staff → Revisão → Atualização da Base”

---

# 22. Apêndice A — documentação funcional entregue ao Work em 25/09/2026

Abaixo está preservada, em conteúdo, a especificação funcional entregue nesta conversa. Ela deve ser tratada como **documento de orientação/revisão**, não como prova de implementação.

## Contexto

O projeto consiste em um bot para o Discord do Black Bear voltado especificamente ao atendimento através de tickets.

O objetivo não é criar um chatbot genérico para conversar com jogadores em qualquer canal do Discord.

O bot deve atuar como uma camada de suporte dentro dos tickets, utilizando inteligência artificial para interpretar as perguntas dos jogadores, consultar uma base de conhecimento aprovada pelo Black Bear e responder automaticamente sempre que houver informação suficiente e confiável.

Quando o sistema não possuir informação adequada, quando houver baixa confiança ou quando o assunto exigir decisão humana, o ticket deverá ser encaminhado para a staff.

Princípio:

**Automatizar dúvidas repetitivas sem retirar da staff o controle sobre situações importantes.**

## Fluxo principal

```text
Jogador abre ticket
↓
Sistema identifica o assunto e contexto
↓
Consulta a base de conhecimento
↓
Avalia se existe informação suficiente para responder
↓
Se existe: IA responde com base aprovada e registra fontes
Se não existe: escala para humano
↓
Resposta humana pode alimentar a melhoria da base
```

## Princípio de segurança

Se a informação não estiver suficientemente sustentada pela base aprovada, a IA deve escalar para humano em vez de improvisar.

## Papel do dashboard

O dashboard deve permitir:

- acompanhar tickets;
- ver resposta da IA;
- entender por que respondeu;
- identificar informação usada;
- intervir;
- administrar base;
- corrigir;
- encontrar lacunas;
- testar mudanças;
- acompanhar qualidade;
- auditar;
- gerenciar acessos conforme necessário.

## Estrutura sugerida

```text
Visão Geral
Tickets
Base de Conhecimento
Revisão
IA e Regras
Testar IA
Analytics
Logs
Equipe
Configurações
```

## Visão Geral

Mostrar dados que indiquem estado do sistema, não gráficos decorativos.

Possíveis indicadores:

- tickets abertos;
- aguardando staff;
- respondidos automaticamente;
- resolvidos sem humano;
- escalados;
- primeira resposta;
- resolução;
- automação;
- escalamento;
- categorias;
- perguntas sem resposta.

Criar área “Precisa de atenção” para lacunas, aumento de escalamento, conteúdo desatualizado, respostas problemáticas, temas repetidos e falhas.

## Tickets

Visão completa de cada interação, incluindo:

- jogador;
- ID Discord;
- abertura;
- categoria;
- status;
- conversa;
- mensagens IA/staff;
- fontes;
- motivo de escalamento;
- confiança quando aplicável.

Ações:

- assumir;
- encaminhar;
- pausar IA;
- reativar;
- responder;
- encerrar;
- reabrir;
- marcar incorreta;
- sinalizar conteúdo desatualizado;
- sugerir conhecimento.

## Base de Conhecimento

Funções:

- criar;
- editar;
- excluir/arquivar;
- pesquisar;
- filtrar;
- categorias;
- tags;
- histórico;
- responsável;
- última atualização;
- rascunho;
- publicação;
- desativação.

Por artigo:

- título;
- categoria;
- conteúdo;
- status;
- atualização;
- responsável;
- uso;
- tickets relacionados;
- alertas.

## Fila de Conhecimento

Criar sugestão quando:

- sem resposta;
- baixa confiança;
- correção humana;
- resposta humana recorrente;
- avaliação negativa;
- dúvida repetida.

Ações:

- criar artigo;
- adicionar a existente;
- ignorar;
- arquivar.

Publicação sempre revisada por humano.

## Ciclo de melhoria

```text
Jogador pergunta
↓
IA consulta
↓
não encontra
↓
staff responde
↓
lacuna identificada
↓
fila
↓
revisão
↓
base atualizada
↓
futura automação
```

## IA e Regras

Possíveis controles:

- instruções gerais;
- tom;
- limites;
- assuntos que escalam;
- categorias permitidas;
- categorias bloqueadas;
- confiança;
- mensagem de falha;
- regras por categoria;
- conflito;
- abuso;
- tentativas.

## Testar IA

Sandbox com:

- pergunta;
- resposta;
- conteúdo encontrado;
- fontes;
- categoria;
- decisão;
- motivo.

## Pré-publicação

Testar alteração antes de ativar versão nova da base.

## Revisão da IA

Reunir:

- incorretas;
- correções;
- baixa confiança;
- escalamentos;
- ausência de fonte;
- perguntas recorrentes;
- avaliações negativas;
- artigos problemáticos;
- inconsistências.

## Feedback

Possível interface:

- Resolveu
- Ainda preciso de ajuda

Feedback negativo gera sinal de revisão, não veredito automático.

## Analytics

Medir:

- tickets;
- categoria;
- assuntos;
- horários;
- automação;
- humano;
- tempo;
- recorrência;
- escalamento;
- uso de conteúdo;
- correção humana.

Usar dados também para descobrir problemas de comunicação do próprio servidor.

## Logs

Rastrear:

- mensagens;
- respostas;
- fonte;
- tempo;
- escalamento;
- intervenção;
- alterações da base;
- regras;
- responsável;
- permissões;
- erros;
- integrações;
- configuração ativa.

## Histórico de versões

Guardar versões anterior/atual, data, responsável, diferença e possibilidade de restauração.

## Equipe e permissões

Proposta original:

- Administrador;
- Gestor;
- Suporte.

Observação atual: isso é expansão opcional e precisa ser reconciliado com a decisão posterior/atual de painel sem login.

## Categorias

Categorias podem definir regras diferentes. Exemplos conceituais incluíram dúvidas gerais, técnico, sistemas, VIP/pagamentos, denúncias, punições, recursos e outros.

## Escalonamento inteligente

Escalar quando:

- exige autorização;
- há conflito;
- faltam dados;
- risco;
- jogador pede humano;
- fora de escopo;
- tentativa falhou.

## Transferência de contexto

Ao escalar, resumir:

- motivo;
- objetivo;
- o que foi respondido;
- informação encontrada;
- motivo da transferência.

## Pesquisa global

Possível busca por tickets, jogadores, IDs, artigos, categorias, termos e respostas antigas.

## Saúde

Mostrar estado de Discord, IA, base, busca e último erro.

## Não priorizar

- gráficos decorativos;
- customização extensa;
- excesso de parâmetros;
- múltiplos prompts sem necessidade;
- automação complexa;
- gamificação;
- ranking;
- estatística sem ação;
- IA fora de tickets;
- chatbot genérico.

## Núcleo recomendado

```text
Tickets
Base
Fila de Conhecimento
Revisão
Testar IA
IA e Regras
Logs
```

## Critério de revisão de implementação

Para cada funcionalidade:

- já existe e está adequada;
- já existe, mas precisa reorganizar;
- existe parcialmente;
- não existe;
- não é necessária agora.

Não duplicar nem reescrever partes corretas sem necessidade.

## Diretriz final

Pergunta correta:

**“O que a equipe precisa para controlar, corrigir, melhorar e auditar o atendimento da IA com o menor esforço possível?”**

Ciclo central:

**Tickets → IA → Base → Escalonamento → Staff → Revisão → Atualização da Base**

---

# 23. O que NÃO foi incluído

Por segurança documental e relevância, este dossiê não inclui:

- credenciais;
- tokens;
- chaves;
- strings de autenticação;
- senhas de teste;
- conteúdo de políticas internas de ferramentas;
- logs genéricos não relacionados ao produto;
- memórias pessoais do Claude que não têm relação com Black Bear/bot;
- raciocínio interno do assistente.

---

# 24. Estado de recuperação

## Recuperado integralmente

- conversa atual visível sobre análise do dashboard e documentação para Work;
- `memoria-claude-izabella-villar-2026-09-15.md` — 436 linhas;
- `Black_Bear_Diretrizes_Legendas_DayZ.md` — 61 linhas.

## Recuperado parcialmente / por evidência textual

- `Texto colado.txt` — 7.487 linhas: fonte disponível, mas o log bruto completo não foi redistribuído; os blocos relevantes ao bot foram recuperados por leitura/busca direcionada;
- conteúdo do DOCX original de arquitetura, reconstruído parcialmente a partir do histórico;
- conteúdo do documento para Alan, reconstruído pelo registro de criação e resumo final;
- estado do código, inferido de logs de edição, testes e auditorias, não de inspeção direta do repositório atual nesta conversa.

## Ausente / não recuperado como arquivo

- `arquitetura-bot-suporte-ia-black-bear.docx`;
- `documentacao-black-bear-bot-para-alan.docx`;
- `design-qa.md`;
- logos originais do painel;
- diretório/código-fonte completo `black-bear-support-bot`;
- arquivo chamado “O que aprendemos - Claude”.

---

# 25. Conclusão para incorporação no `black-bear-brain`

O conhecimento seguro para consolidar no repositório é:

1. **Escopo:** bot automático de suporte apenas em tickets.
2. **Fonte de verdade:** base aprovada.
3. **Segurança:** sem base confiável, não inventar.
4. **Arquitetura do MVP historicamente implementado:** Python + SQLite local + Gemini + Discord + painel web.
5. **Acesso do painel:** sem login por decisão da Iza, com acesso privado planejado via Tailscale.
6. **Base existente:** artigos, perguntas de exemplo, palavras-chave, resposta oficial, fonte, esclarecimento e orientação de escalamento.
7. **Fila existente:** perguntas não resolvidas, com conversão para artigos.
8. **Configurações existentes:** operação Discord/IA, thresholds, intervalo, retenção e backup.
9. **Design aprovado:** direção visual 1 baseada na marca Black Bear, com “COMANDO TÁTICO” posteriormente removido.
10. **Correções a preservar:** intenção “quero falar com atendente”, empacotamento de HTML/CSS, remoção do login, correção da falsa taxa de resolução.
11. **Lacuna principal:** rastreabilidade de ticket e de fonte por resposta.
12. **Próximas capacidades mais úteis:** tela de tickets, fontes/decisões por resposta, testador de IA, versionamento, review center e analytics real.
13. **Não confundir proposta com implementação:** permissões multiusuário, feedback, busca global, saúde, analytics completo e fila de conhecimento avançada são propostas/expansões, não estado comprovado.
14. **Hospedagem final e FAQs oficiais permanecem sem confirmação neste conjunto documental.**

---

*Fim do dossiê.*
