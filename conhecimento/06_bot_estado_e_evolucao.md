# Bot de suporte: estado documentado e evolução

## Finalidade

O bot acompanha tickets do Discord nas categorias autorizadas, consulta uma base de respostas oficiais e usa Gemini para redigir com fundamento nesse conteúdo. Sem base suficiente, assunto reservado ou pedido de humano, encaminha à staff. A IA não cria regras, preços, punições, exceções ou promessas do servidor.

## MVP local encontrado

Foi localizada a pasta Black Bear Support Bot no trabalho de 23/09. O código, testes, documentação, exemplos, identidade visual e arquivos de execução foram arquivados. Dependências instaladas, ambientes virtuais, caches e bancos com segredos não foram copiados.

O README dessa versão documenta Python, SQLite local em WAL e integração com Gemini, busca de artigos ativos antes da geração, sanitização de identificadores, no máximo uma pergunta de esclarecimento, escalonamento humano e interrupção da atuação depois de encaminhar. Há painel para artigos, configurações, dúvidas não resolvidas, pausa de respostas e backup. Proteção CSRF e histórico de alterações administrativas são descritos.

O painel escuta em 127.0.0.1:8787; acesso remoto previsto por Tailscale privado. A usuária pediu remover tela de login e restringir acesso a Alan e eventualmente Izabella. Credenciais ficam no banco local e backups, sem reexibição no painel.

Essa versão **não armazena nem exibe o histórico integral das conversas dos tickets**. Registra dúvidas não resolvidas sanitizadas e alterações administrativas. Isso é distinto de “Histórico completo de tickets”, proposto depois para a evolução do dashboard.

Não houve, nesta consolidação, execução do bot, teste de integração com Discord/Gemini, prova de serviço 24h, implantação ou teste real de permissões. Os testes de código são preservados como documentos do projeto, sem declarar novos resultados.

## Fluxo do conhecimento

Artigo começa como rascunho, recebe pergunta/exemplos, resposta e fonte oficial, passa por revisão e é ativado. Rascunhos e itens inativos não são enviados ao modelo. Fila de não resolvidas pode gerar novo rascunho; aprovação continua humana.

O banco local encontrado contém a tabela knowledge_articles com **zero artigos** na leitura imutável realizada em 09/10. Essa leitura não agrega WAL externo e não representa todos os possíveis bancos da operação. O export de conhecimento e a justificativa de exclusão de settings/sessões constam na auditoria.

## Evolução proposta no chat de dashboard

O documento posterior organiza Visão Geral, Tickets, Base de Conhecimento, Revisão, IA e Regras, Testar IA, Analytics, Logs, Equipe e Configurações. O núcleo é Tickets, Base, Revisão, Teste, Regras e Logs.

A evolução inclui:
- ver fontes e motivo da decisão de cada resposta;
- acompanhar conversa do ticket, intervenção, escalonamento e responsável;
- pausar/retomar IA e marcar respostas problemáticas;
- fila de conhecimento a partir de dúvidas, correções e recorrência;
- versionar artigos e trabalhar com rascunhos antes de publicar;
- testar respostas e regras antes de aplicar;
- controlar categorias e assuntos reservados;
- logs e rastreabilidade de fontes, configurações e autoria;
- métricas de atendimento com finalidade operacional;
- proposta de permissões Administrador, Gestor e Suporte.

Esses itens são recomendações. Não devem ser descritos como implementados somente porque constam no documento. O texto recomenda conferir o que existe e reestruturar o que faltar, evitando reconstrução indiscriminada.

## Conflitos que exigem decisão na evolução

A proposta de histórico integral dos tickets diverge do desenho de minimização de dados do MVP. Adotar esse requisito exigirá uma decisão explícita sobre o que guardar, finalidade, retenção e acesso. Não foi implementado por esta entrega de arquivo.

O histórico de desenvolvimento discutiu hospedagem gratuita sem cartão e necessidade de conexão persistente ao Discord Gateway. O caminho inicial usa máquina controlada por Alan. Não existe prova recuperada de escolha/implantação definitiva de um serviço gratuito 24h.

## Fontes completas

- [Código e README do MVP](../arquivo/bot/codigo/README.md).
- [DOCX para Alan](../arquivo/bot/codigo/documentacao-black-bear-bot-para-alan.docx).
- [Texto pesquisável do DOCX](../arquivo/bot/codigo/documentacao-black-bear-bot-para-alan.texto.md).
- [Export textual extenso do desenvolvimento](../arquivo/bot/historico_exportado.txt).
- [Arquitetura completa proposta para o dashboard](bot/arquitetura_dashboard.md).
- [Registro do chat relacionado à origem do bot](../conversas/01a0b6e0-3cd7-73f3-8c62-13dbf6f90618/registro.md).
