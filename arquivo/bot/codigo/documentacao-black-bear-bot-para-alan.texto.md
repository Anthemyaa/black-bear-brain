# Texto extraído do DOCX


BOT DE SUPORTE PARA TICKETS DO DISCORD
Como vai funcionar
Uma explicação direta do fluxo, da inteligência artificial, do painel e do que falta para colocar o bot em operação.
Em uma frase
O bot acompanha as categorias de ticket configuradas, procura uma resposta oficial aprovada e usa a IA apenas para redigir com base nesse material. Se faltar informação ou o caso exigir análise humana, chama a equipe.
A proposta
Ajudar a equipe a responder dúvidas repetidas com rapidez, sem transformar a IA em autoridade sobre regras do servidor. A fonte de conhecimento é a base revisada pela equipe; a IA organiza a resposta, mas não inventa políticas nem decide casos delicados.
Respostas consistentes
As mesmas orientações oficiais servem de referência para dúvidas parecidas.
Equipe no controle
Artigos são criados, revisados, publicados ou pausados no painel web.
Escalonamento seguro
Casos sem fonte confiável ou que pedem análise individual vão para o suporte.
Sem guardar conversas
O projeto registra dúvidas não resolvidas de forma sanitizada, não o histórico integral dos tickets.
O que este documento cobre
Como a pergunta percorre o sistema; quais limites a IA segue; como a equipe administra a base; e o que ainda é necessário decidir e validar antes de ativar o bot no servidor.

1. O que acontece quando alguém abre um ticket
O fluxo é automático nas categorias autorizadas. A pessoa não precisa usar um comando especial para chamar a IA.

Etapa
O que o sistema faz
1. Recebe
Observa apenas as categorias de ticket configuradas; ignora mensagens da própria equipe e de bots.
2. Protege
Remove ou mascara dados desnecessários (por exemplo, IP, e-mail e identificadores) antes de consultar a IA.
3. Busca
Procura artigos ativos e aprovados, usando pergunta, exemplos e palavras-chave cadastrados.
4. Responde ou chama a equipe
Com base suficiente, a IA redige a resposta. Sem base, com conflito ou caso sensível, o bot encaminha para o suporte.
Importante: o Gemini não navega por conta própria na internet nem é a fonte das regras. Ele recebe a pergunta já tratada e o conteúdo oficial selecionado pelo sistema.

2. Limites da IA e passagem para o suporte
A ideia é automatizar o que é repetitivo e deixar com pessoas aquilo que depende de contexto, evidências ou decisão da equipe.
A IA pode
Explicar uma regra documentada, responder perguntas frequentes e fazer no máximo uma pergunta de esclarecimento.
A IA não pode
Inventar regras, preços, prazos, punições, exceções ou prometer uma decisão que cabe à equipe.
Vai para uma pessoa
Denúncias/evidências, banimentos e recursos, reembolsos, bugs que dependem de logs, informação contraditória, falta de fonte ou pedido explícito de atendimento humano.
Depois do encaminhamento
O bot deixa de responder naquele ticket para não competir com o atendente.
Privacidade e registros
O sistema remove dados pessoais e identificadores desnecessários antes de enviar uma pergunta ao Gemini.
A fila de dúvidas não resolvidas guarda a pergunta sanitizada para a equipe decidir se deve criar um artigo.
O histórico do painel registra alterações administrativas, como mudanças de artigos e configurações; não mostra nem armazena as conversas dos tickets.
As chaves do Discord e do Gemini ficam no banco local e não são exibidas novamente no painel. O banco e seus backups precisam de acesso restrito.
Como a equipe corrige uma resposta
Se a resposta estiver incompleta, a equipe pode pausar o artigo, corrigir sua fonte/conteúdo e publicar novamente. Uma pergunta não resolvida também pode virar um rascunho de artigo, que só entra na busca depois de revisado e ativado.

3. Como a equipe administra o bot
O painel web foi pensado para atualizar o conhecimento e a configuração sem abrir os arquivos do projeto nem entrar na máquina para editar código.
Base de conhecimento
Criar/editar respostas, exemplos de perguntas, palavras-chave, categoria, fonte oficial e critérios de encaminhamento; salvar rascunho, ativar ou desativar.
Dúvidas não resolvidas
Revisar perguntas sanitizadas que não encontraram uma resposta segura e aproveitá-las como ponto de partida para um novo artigo.
Configurações
Definir servidor/categorias/cargos, tokens, modelo de IA, comportamento, retenção, pausar respostas e criar backup.
Histórico administrativo
Conferir quem alterou dados do painel e quando, sem consultar conteúdo dos tickets.
Peças do sistema
Parte
Tecnologia / função
Bot Discord
Python + discord.py; mantém conexão com o Discord e acompanha eventos nas categorias permitidas.
Painel web
FastAPI; interface privada para administrar artigos, dúvidas, configuração e backups.
Banco inicial
SQLite local, com modo WAL e backup consistente; artigos e configurações ficam junto do serviço.
IA de redação
Gemini; recebe somente a pergunta sanitizada e os artigos oficiais encontrados.
Acesso remoto
Tailscale Serve; painel preso a 127.0.0.1, acessível apenas pela rede privada autorizada.
O desenho atual roda bot e painel no mesmo serviço/máquina. Se o volume ou a equipe crescerem, a camada do banco pode migrar para PostgreSQL; isso não é requisito para iniciar o MVP.

4. O que já existe e o que falta
O projeto tem uma primeira implementação funcional do fluxo e do painel. Isso não significa que esteja instalado no servidor Black Bear ou pronto para uso público.
Status
Situação
Implementado no projeto
Recepção de mensagens em categorias configuradas; busca em artigos ativos; sanitização; resposta/encaminhamento; fila de dúvidas; painel para artigos e configurações; auditoria administrativa; pausa e backup.
Ainda precisa de conteúdo
Reunir e aprovar as respostas oficiais iniciais, com fonte, exemplos reais de perguntas e critérios para chamar uma pessoa.
Ainda precisa de operação
Configurar aplicação e permissões no Discord, credenciais, categorias e cargos; restringir Tailscale; testar em categoria privada; instalar inicialização automática e backup agendado.
Decisão pendente
Escolher onde o serviço ficará ligado continuamente. A exigência atual é acompanhar tickets automaticamente; isso pede conexão persistente com o Discord. Ainda não foi confirmada hospedagem gratuita, confiável e sem cartão.
Para colocar em teste com segurança
Alan confirma quais categorias e cargos o bot pode observar ou mencionar.
A equipe escolhe um primeiro conjunto pequeno de FAQs com fontes oficiais e revisa cada resposta.
Configura-se o bot no Discord e o acesso privado do painel somente para Alan e Izabella (sem tela de login, protegido pela rede Tailscale autorizada).
Testa-se numa categoria privada: resposta conhecida, dúvida fora da base, pedido de atendente, caso sensível e falha da IA.
Só depois do teste a equipe decide se ativa em tickets reais e agenda cópia de segurança do banco.
Resumo para decisão
O maior próximo passo não é adicionar mais IA: é aprovar o conteúdo oficial e definir uma hospedagem que mantenha o bot conectado, respeitando a preferência de não cadastrar cartão.