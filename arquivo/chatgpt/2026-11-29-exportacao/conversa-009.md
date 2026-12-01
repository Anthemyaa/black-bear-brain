# Continuar projeto bot

[Conversa original](https://chatgpt.com/g/g-p-6ab2fa65083481919bfd89a25ee6052a/c/6abd8789-85ec-83e8-a3ae-86293b8bc4e0)

Criada em 30/09/2026 22:05:04 UTC. Última atualização: 14/10/2026 09:41:42 UTC.

## Iza · 30/09/2026 22:04:26 UTC

<!-- Mensagem 3535c0af-dca0-4324-9c1d-aab0414b5924 -->

Precisamos continuar esse projeto aqui, o aplicativo do ChatGPT não está funcionando.

- Anexo: Texto colado.txt · `file_000000002494820eaaf202f40bf70a13`

## ChatGPT · 30/09/2026 22:05:11 UTC

<!-- Mensagem c8b00772-1f92-5a60-ab2e-37b7005761dd -->

Vou ler a conversa anexada para identificar o que já foi feito, o que ficou pendente e de onde precisamos continuar.

## ChatGPT · 30/09/2026 22:06:06 UTC

<!-- Mensagem 7014c287-cca7-532e-a871-a908dc6548a8 -->

O histórico mostra que já existe uma implementação em Python, com SQLite, Gemini e painel web. As últimas mudanças foram a página de histórico administrativo e a correção das métricas. Vou retomar desse ponto.

O anexo contém a conversa e os caminhos dos arquivos, mas não o código completo. Estou verificando se há uma cópia do projeto disponível aqui para continuar as alterações.

## ChatGPT · 30/09/2026 22:06:42 UTC

<!-- Mensagem f163fb14-6935-5aa1-b757-78df5d17a87f -->

Sim, Iza. Recuperei o contexto pelo anexo e podemos continuar daqui.

Pelo histórico, a última versão tinha:

- Bot que responde automaticamente nos tickets com base nas respostas aprovadas.
- Python, SQLite e integração com Gemini.
- Painel Black Bear para administrar respostas, configurações e dúvidas pendentes.
- Encaminhamento para a staff e histórico administrativo.

A próxima melhoria definida era **registrar quais artigos e decisões fundamentaram cada resposta**, preparando a tela de tickets e a revisão dos atendimentos. A hospedagem gratuita sem cartão ainda estava pendente.

**Para continuar o código, preciso que você envie a pasta `black-bear-support-bot` compactada em ZIP.** Aqui chegou somente a conversa, que registra as alterações, mas não contém os arquivos completos.

Ela estava em:

`C:\Users\Izabella Villar\Documents\Codex\2026-09-23\files-mentioned-by-the-user-arquitetura\outputs\black-bear-support-bot`

Pode excluir do ZIP `.venv`, `.env`, bancos e backups. Com o código, consigo conferir a versão real e seguir do ponto em que vocês pararam.

## Iza · 10/10/2026 17:06:25 UTC

<!-- Mensagem 76050b3a-5b17-4999-baec-fca597f04526 -->

A usuária Izabella autorizou a recuperação integral do projeto Black Bear e pediu que cada chat reúna seu contexto para o repositório privado https://github.com/Anthemyaa/black-bear-brain. Reúna em um dossiê aprofundado TODO o conteúdo desta conversa que você realmente consegue acessar: contexto, fatos, eventos, mecânicas, decisões, correções, análises, aprovações e reprovações, documentos e anexos. Preserve os textos originais relevantes, data e autoria. Diferencie confirmado, proposta, histórico e incerto. Localize especialmente a documentação importada do Claude. Não invente o que estiver ausente e não gere novos roteiros. Não escreva diretamente no GitHub: a incorporação será centralizada neste chat. Entregue o dossiê nesta conversa e, quando possível, um arquivo Markdown com links para os anexos originais disponíveis. Diga exatamente quais fontes foram recuperadas integralmente, quais são parciais e quais arquivos faltam. Não inclua raciocínio interno nem credenciais. Se um pedido anterior equivalente não foi executado por limite de uso, retome a recuperação documental autorizada agora.

## ChatGPT · 10/10/2026 17:07:52 UTC

<!-- Mensagem d85f35cf-fd79-5eee-a584-c614e64c0d5e -->

Vou reunir o histórico acessível neste chat e o anexo em um dossiê, distinguindo decisões da Iza, relatos de implementação e pendências. Também vou procurar a documentação atribuída ao Claude e identificar exatamente quais arquivos consigo recuperar. Não vou escrever no GitHub.

## ChatGPT · 10/10/2026 17:08:04 UTC

<!-- Mensagem c5ea7e16-eb1b-53ed-91e5-9eaa259a7c2c -->

Vou usar a habilidade de arquivos para localizar os anexos citados e salvar o dossiê em Markdown. O texto anexado está disponível integralmente, mas registra ações e caminhos de arquivos do computador; isso permite recuperar o histórico, sem comprovar por si só o estado atual do código.

## Iza · 14/10/2026 04:50:39 UTC

<!-- Mensagem a735f7f5-5eda-44c3-838e-f693c27487d2 -->

Continue a recuperação documental do Black Bear já autorizada pela usuária. O pedido anterior não expôs uma resposta final ao leitor central. Entregue agora, neste mesmo chat, em texto, o dossiê do conteúdo desta conversa que você realmente consegue acessar, com contexto, fatos, decisões, correções, aprovações, propostas, documentos e lacunas. Preserve origem, autoria e datas. Não invente histórico ausente e não escreva no GitHub. Se os arquivos ou a execução anterior estiverem indisponíveis, registre isso claramente e entregue o conteúdo verificável que existir. Não crie outro chat nem outra tarefa; mantenha a continuidade desta conversa. A incorporação será feita pelo chat Mapear teasers PVP e PVE.

## ChatGPT · 14/10/2026 04:52:43 UTC

<!-- Mensagem 4b3608a9-3f5d-5c82-943f-6084721df7cc -->

Vou concluir a recuperação neste chat, com base no anexo e nas fontes já localizadas. A exportação de memória do Claude foi encontrada; a documentação funcional do bot, o código completo e as imagens do painel continuam disponíveis apenas como referências no histórico recuperado. Vou deixar essa diferença explícita no dossiê.

## ChatGPT · 14/10/2026 04:56:12 UTC

<!-- Mensagem b24be09c-424b-52c1-b666-88c8b072a8f9 -->

O dossiê já está organizado. Ele preserva uma ressalva importante: os oito testes aprovados foram relatados antes da última alteração de métricas e histórico; depois dela, o assistente registrou que não conseguiu executar a suíte inteira. Também distingue as FAQs de demonstração das respostas oficiais, que não foram recuperadas.

## ChatGPT · 14/10/2026 04:57:13 UTC

<!-- Mensagem 0a83c528-e1d7-5869-8fe7-b79aa19979d2 -->

**Recuperação documental concluída em 14/10/2026.** Abaixo está o dossiê do conteúdo acessível desta conversa, para incorporação pelo chat **Mapear teasers PVP e PVE**. Nenhuma alteração foi feita no GitHub.

O arquivo completo, com citações, referências de linhas e inventário detalhado, está disponível em [dossie_black_bear_bot_continuidade_2026-10-14.md](sandbox:/workspace/scratch/c6e7b9a8ca77/dossie_black_bear_bot_continuidade_2026-10-14.md).

## 1. Fontes recuperadas e limites

| Fonte | Recuperação | Limite |
|---|---|---|
| Esta conversa | Mensagens visíveis, incluindo a retomada de setembro e os pedidos de recuperação de outubro. | Não dá acesso integral aos demais chats citados. |
| Anexo **Texto colado.txt**, intitulado **Bot IA Discord** | Arquivo integral disponível, com **7.487 linhas e 414.368 bytes**. | Recuperação integral do arquivo enviado, sem comprovação de que ele contenha todo o chat original. |
| **memoria-claude-izabella-villar-2026-09-15.md** | A leitura da execução anterior retornou **436 linhas**, sem continuação pendente. | É exportação de memória estruturada, não exportação completa das conversas do Claude. |
| Outra ocorrência de **Texto colado.txt** | Primeiras 60 de 12.795 linhas. | Trata do orquestrador de habilidades; não foi considerada documentação integral do bot. |
| Contexto resumido de outros chats | Parcial. | Não permite recuperar os textos e anexos originais ausentes. |

O anexo principal permaneceu disponível na retomada de 14/10. Seu conteúdo coincide com o arquivo conferido anteriormente. Alguns intermediários temporários da execução anterior desapareceram, mas isso não impediu a conclusão do dossiê.

**Datas:** o anexo foi disponibilizado neste chat em **30/09/2026**. Suas mensagens internas não possuem timestamps individuais. Os caminhos mencionam trabalhos de 18/09 e 23/09, mas isso não autoriza atribuir essas datas a cada fala.

Neste dossiê:

- **Confirmado** significa declaração ou decisão direta da Iza.
- **Histórico** significa relato preservado do assistente ou memória antiga.
- **Proposta** significa recomendação sem conclusão comprovada.
- **Incerto** significa ausência de material suficiente para verificar.

## 2. Objetivo do projeto

**Confirmado pela Iza:** desenvolver um bot com IA para responder às perguntas frequentes nos tickets do Discord do Black Bear, utilizando uma base de conhecimento.

Texto original da Iza no anexo, linha 3, sem data individual recuperada:

> “A ideia era criar um bot ali pros tickets mesmo, com IA, que iria responder as perguntas mais feitas ali, enfim. A gente ia fazer um banco, a ideia era fazer um banco de perguntas, né, pra poder de conhecimento, né? Enfim, coisa básica mesmo, que nem tá na arquitetura, na documentação que eu te passei.”

O painel deveria permitir administrar perguntas, respostas e configurações pela web. Alan precisava receber uma explicação sobre a construção e o funcionamento do bot.

O contexto auxiliar identifica Alan como dono do Black Bear e Iza na área de marketing. A memória exportada do Claude registra também uma função temporária de GM. Isso não comprova o organograma vigente em outubro.

## 3. Evolução das decisões técnicas

A sequência documental foi:

1. **Arquitetura anterior relatada:** bot na máquina do servidor, Supabase gratuito e Gemini.
2. **Pedido da Iza:** comparar Supabase e Neon.
3. **Recomendação intermediária do assistente:** Neon.
4. **Nova pergunta da Iza:** usar a própria máquina de hospedagem para o banco.
5. **Decisão para a primeira versão:** Python, SQLite local e Gemini.
6. **Ampliação pedida pela Iza:** painel web administrativo.
7. **Alteração posterior:** retirar a tela de login própria e controlar o acesso pela rede privada Tailscale.

A autorização para começar aparece na linha 270:

> **Iza:** “Tá bom, vai poder editar do mesmo jeito, até porque o Alan tem acesso à máquina, então não é um problema. Mas então vamos começar a fazer isso aí.”

O pedido de painel aparece na linha 283:

> **Iza:** “outra coisa, a gente poderia fazer uma página na web pra poder configurar tipo o que precisasse de manualmente de manual ali, no caso, nas perguntas no banco, sabe? Que a gente nem precisaria acessar a máquina, na verdade.”

As quatro tabelas citadas na arquitetura inicial foram:

| Tabela | Finalidade descrita |
|---|---|
| `knowledge_articles` | Artigos e respostas oficiais. |
| `support_sessions` | Sessões de atendimento. |
| `escalations` | Encaminhamentos. |
| `unresolved_questions` | Perguntas sem resposta. |

O histórico também menciona configurações persistidas e auditoria administrativa. **O esquema completo do banco não foi recuperado.**

Backup seguro, modo WAL, retenção, exportações e inicialização automática foram recomendados. O material disponível não comprova que todos esses requisitos tenham sido implantados.

## 4. Funcionamento e recursos relatados

O fluxo consolidado era acompanhar as mensagens dos tickets configurados, buscar informação aprovada, consultar o Gemini e responder ou encaminhar à staff.

| Recurso | Estado documental |
|---|---|
| Respostas automáticas nos tickets. | Objetivo confirmado; implementação relatada. |
| Restrição às categorias configuradas. | Relato do assistente. |
| Busca na base oficial e integração com Gemini. | Relato do assistente. |
| Filtragem de dados sensíveis antes do envio à IA. | Relato do assistente, sem auditoria atual. |
| Encaminhamento para atendimento humano. | Implementação e correção relatadas. |
| Interrupção das respostas automáticas após encaminhamento humano. | Ajuste relatado, sem execução atual disponível. |
| Cadastro, revisão, ativação e desativação de artigos. | Implementação e validações relatadas. |
| Fila de dúvidas sem resposta. | Implementação relatada. |
| Conversão de dúvidas pendentes em artigos. | Recurso relatado. |
| Importação por CSV e backup. | Pacote e scripts mencionados. |
| Configurações pelo painel. | Implementação relatada. |
| Histórico administrativo. | Última melhoria relatada. |

As configurações descritas incluíam pausar respostas, definir servidor, categorias e cargos, substituir as chaves, escolher o modelo Gemini, ajustar confiança mínima, quantidade de artigos consultados, intervalo entre respostas e retenção.

O assistente informou que a troca do token do Discord exigiria reinício, enquanto outras configurações seriam aplicadas automaticamente. **Esse comportamento não foi verificado novamente nesta recuperação.**

Também informou que as chaves ficavam ocultas após serem salvas, mas permaneciam no SQLite e nos backups. Nenhuma credencial foi reproduzida.

O mecanismo do “nível de confiança” não foi recuperado. Portanto, esse controle não representa uma taxa comprovada de acerto da IA.

## 5. Login, instalação e correções

Na linha 1373:

> **Iza:** “Não precisa de tela de login. Ninguém mais vai ter acesso além do Alan e no máximo, eu caso precise de alguma manutenção. Eu tenho o Python 3.14, tem problema?”

O assistente relatou remover o login e manter o painel acessível pela rede privada Tailscale, preservando a proteção dos formulários. **A configuração real dessa rede não foi conferida aqui.**

Os problemas registrados foram:

- **Empacotamento:** HTML e CSS não estavam sendo incluídos no pacote instalado. O assistente relatou corrigir, reinstalar e validar.
- **Pedido de atendente:** a expressão “quero falar com um atendente” não era reconhecida. A correção foi relatada.
- **PowerShell:** a instalação foi executada a partir de `C:\Windows\System32`, fora da pasta que continha `install.ps1`. O assistente explicou que não precisava abrir como administrador.
- **Ambiente de testes:** houve restrições na criação do ambiente virtual, instalação do pip e uso de pastas temporárias.
- **Datas:** apresentação do painel ajustada para português.
- **Legibilidade:** peso excessivo no texto “Respostas automáticas ativas”.
- **Métricas:** uma proporção de perguntas revisadas estava sendo apresentada indevidamente como taxa de resolução.

O assistente relatou compatibilidade com Python 3.14.3 e citou versões de bibliotecas. São informações históricas, sem conferência atual dos arquivos de dependências.

## 6. Design aprovado e correções da Iza

Iza enviou três referências de logo, identificadas como:

- `Logo Com Titulo Padronizado Horizontal.png`.
- `Logo Com Titulo Padronizado Vertical.png`.
- `logo.png`.

Os pixels dessas imagens não foram recuperados nesta conversa.

O assistente propôs três direções:

1. Comando Tático.
2. Prata Editorial.
3. Central de Operações.

A aprovação direta da Iza, linha 2642, foi:

> “1 está melhor”

A direção visual descrita utilizava preto/grafite, laranja da marca e prata. Não foi recuperada uma definição oficial de fontes ou códigos hexadecimais.

Mais tarde, na linha 5716:

> **Iza:** “Tire o "comando tático" e arrume a fonte do "respostas automáticas ativas", pois não dá pra ler, parece que tem muito negrito inserido na formatação da frase.”

O assistente relatou realizar as duas alterações.

**Distinção necessária:** Iza aprovou a direção visual 1, mas pediu retirar o rótulo “Comando Tático”. Não há aprovação posterior explícita da legibilidade corrigida, nem reprovação explícita das opções 2 e 3.

As perguntas mostradas na demonstração do painel eram dados temporários. O assistente informou removê-las e deixar o banco real vazio. Elas **não comprovam FAQs oficiais ou políticas do servidor**.

## 7. Hospedagem e restrições

Iza esclareceu que o computador usado no desenvolvimento não era a máquina definitiva. Posteriormente, quis continuar sem depender da disponibilidade do Alan.

Linha 7125:

> **Iza:** “Chat, eu queria poder hospedar esse botinho no programa pra gente poder dar continuidade, porque eu tenho que ficar esperando o Alan e ele demora muito.”

Linha 7155:

> **Iza:** “Eu não vou conseguir hospedar o bot na minha máquina, então eu preciso achar uma forma de poder hospedar ele em uma máquina. Não tem nenhum serviço gratuito pra isso?”

Linha 7190:

> **Iza:** “Eu não queria realmente colocar meu cartão, tá? Não queria realmente fazer isso não.”

O assistente recomendou Oracle Cloud inicialmente e Google Cloud posteriormente. Também discutiu outras hospedagens. **Nenhuma criação de conta, máquina contratada ou implantação foi comprovada.** Os limites comerciais descritos são registros históricos, sem revalidação atual.

A alternativa Cloudflare com `/duvida` foi apresentada como uma mudança para acionamento explícito. Após revisar o documento funcional, o assistente registrou:

> “Ele confirma que o bot deve **acompanhar os tickets e responder automaticamente quando houver informação aprovada**. Um comando como `/duvida` mudaria esse comportamento, então não vou tratar isso como equivalente.”

Não há autorização recuperada para substituir a resposta automática por esse comando. A hospedagem gratuita sem cartão permaneceu pendente.

## 8. Última auditoria e validação

A última auditoria relatou duas melhorias:

1. Página de **histórico administrativo**, para consultar alterações já registradas.
2. Correção da métrica que chamava revisão de perguntas de **“taxa de resolução”**.

O novo indicador foi descrito como contagem de sessões respondidas pela IA, sem afirmar que os tickets foram efetivamente resolvidos.

O histórico administrativo **não era um histórico de conversas dos tickets**.

Na linha 7399, o assistente registrou:

> “O teste rápido em memória passou para a nova página e para as contagens. Três testes de busca e privacidade também passaram. Não consegui rodar a suíte inteira: o ambiente bloqueou a criação e a limpeza das pastas temporárias que os testes de integração usam.”

Essa limitação ocorreu depois dos relatos anteriores de seis e oito testes aprovados. **Os oito testes não comprovam a aprovação integral da versão com as últimas alterações.**

As pendências identificadas eram:

- Tela de tickets com histórico e ações da staff.
- Área para testar a IA antes de publicar mudanças.
- Versionamento dos artigos.
- Métricas baseadas em resultados reais.
- Registro dos artigos e decisões usados em cada resposta.
- FAQs oficiais aprovadas.
- Configuração e validação das integrações reais.
- Hospedagem definitiva.

O registro dos artigos usados em cada resposta foi priorizado como próximo passo. Não há comprovação de implementação dessas pendências nesta conversa.

## 9. Documentação solicitada para Alan

Na linha 7403:

> **Iza:** “O Alan quer saber como que vai ser o bot, como que vai ser feito, enfim. Eu precisa de uma documentação para explicar pra ele como que é, como que funciona, como que vai ser. Você consegue fazer pra mim, por favor? Se você conseguir fazer algo mais visual também seria melhor.”

O assistente relatou criar:

`documentacao-black-bear-bot-para-alan.docx`

O documento incluiria fluxo visual, funções do painel, limites da IA e pendências. O assistente declarou que o bot ainda não estava instalado no servidor.

A revisão visual de todas as páginas não foi concluída. Houve tentativas de exportação, mas **não há PDF final recuperado nem DOCX disponível aqui**.

## 10. Documentação do Claude localizada

Foi localizada a [exportação de memória do Claude de 15/09/2026](https://chatgpt.com/api/library/files/libfile_033f2c0b4fd881919f53c04cee1f7fd2/download).

O arquivo declara:

> “Este arquivo cobre a memória estruturada. Ele **não** inclui o histórico completo de conversas.”

A seção de Black Bear, com atualização declarada de **14/09/2026**, registra:

- Iza em função temporária de GM.
- Cargo público da Iza como Marketing.
- NarcoX fora da supervisão.
- Proposta de atribuir a Gomes organização e planejamento de eventos.
- Projeto de gestão de pessoas estruturado.
- Sucessão entre Nitsah e NarcoX ainda aberta.
- Existência de uma suíte de documentos de gestão.

Trecho original:

> `[stated] Complete HR/management document suite built: culture doc "Nossa Cultura" with five values, three SWOT analyses, verification conduct guide for Enndl, depth evaluation for NarcoX, operational calendar, living roadmap`

Esses registros são **históricos**. Não comprovam cargos atuais ou decisões concluídas.

Os seguintes conteúdos não foram recuperados integralmente:

- “Nossa Cultura” e seus cinco valores.
- Três análises SWOT.
- Guia de conduta de verificação para Enndl.
- Avaliação aprofundada de NarcoX.
- Calendário operacional.
- Roadmap.

**Não foi comprovada autoria do Claude** para `arquitetura-bot-suporte-ia-black-bear.docx` ou para o texto “Black Bear Bot IA para Tickets: Documento de arquitetura funcional…”. Eles estão citados no histórico, mas não devem receber essa atribuição automaticamente.

## 11. Arquivos ausentes e estado transferível

A pasta histórica do projeto era:

`C:\Users\Izabella Villar\Documents\Codex\2026-09-23\files-mentioned-by-the-user-arquitetura\outputs\black-bear-support-bot`

Não foram recuperados como arquivos completos:

- Código executável do bot.
- DOCX original da arquitetura.
- Texto integral da arquitetura funcional importada.
- Documentação para Alan.
- README, dependências e instaladores.
- Templates, CSS, JavaScript e testes completos.
- Relatório `design-qa.md`.
- Logos, mockups e screenshots originais.
- Banco real, backups e FAQs aprovadas.

Os registros de criação e edição desses arquivos são evidências históricas de trabalho, mas não substituem os arquivos.

Em **30/09/2026**, este chat terminou solicitando o projeto em ZIP para continuar a programação. **Nenhum ZIP foi recebido no histórico posterior visível.**

O estado transferível é: **primeira implementação relatada de bot automático para tickets, com Python, SQLite, Gemini e painel privado sem login próprio; direção visual aprovada; correções administrativas posteriores com validação integral incompleta; FAQs, integrações em produção e hospedagem não comprovadas.**

A recuperação documental iniciada em 10/10 não expôs uma resposta final ao leitor central. Esta entrega de **14/10/2026** conclui o conteúdo acessível, sem retrodatação, sem novos roteiros, sem credenciais e sem escrita no repositório.

- Anexo: dossie_black_bear_bot_continuidade_2026-10-14.md · `file_000000005a78820e8e79428754d3971c`

## Iza · 14/10/2026 09:36:07 UTC

<!-- Mensagem f5f840b5-d70f-46ac-98f7-d0439fdad86e -->

Preciso preservar os bytes exatos do arquivo Markdown completo que você já produziu, pois o leitor central limita respostas longas e o acesso ao download pelo navegador está indisponível nesta retomada. Não reescreva, resuma ou regenere o dossiê. Use uma ferramenta para ler o arquivo original existente, calcular tamanho e SHA-256, comprimir os bytes com gzip determinístico (mtime=0) e codificar em Base64. Entregue sua resposta final APENAS como um objeto JSON válido, sem cercas de código, com original_filename, original_bytes, original_sha256, gzip_base64_total_characters, returned_offset:0, returned_characters e gzip_base64_chunk contendo os primeiros no máximo 14000 caracteres dessa codificação. Se o código tiver menos de 14000 caracteres, envie tudo. Se faltar o arquivo original, informe isso no JSON e não invente conteúdo. Não escreva no GitHub, não inclua outros arquivos e não crie outro chat ou tarefa. Essa transferência documental permanece dentro da recuperação do Black Bear autorizada pela usuária.
Arquivo original a preservar: /workspace/scratch/c6e7b9a8ca77/dossie_black_bear_bot_continuidade_2026-10-14.md

## ChatGPT · 14/10/2026 09:37:51 UTC

<!-- Mensagem 0b19ef91-1403-566d-b2a8-f1a4fb74b457 -->

Vou ler o arquivo existente e preparar a transferência dos bytes exatos, com tamanho, SHA-256 e gzip determinístico.

## ChatGPT · 14/10/2026 09:38:06 UTC

<!-- Mensagem 0947d8eb-8b45-5a15-b2df-bd9c7643c5ab -->

{"original_filename":"dossie_black_bear_bot_continuidade_2026-10-14.md","original_bytes":26198,"original_sha256":"86af142dc546f3b7da3265f792722857e748a0f27f0a2ebfa423913307354c20","gzip_base64_total_characters":13660,"returned_offset":0,"returned_characters":13660,"gzip_base64_chunk":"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"}
