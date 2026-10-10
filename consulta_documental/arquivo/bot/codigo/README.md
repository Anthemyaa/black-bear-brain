# Black Bear Support Bot

MVP do bot de suporte da Black Bear para tickets do Discord. O projeto roda na própria máquina de hospedagem, usa SQLite local, consulta o Gemini somente depois de encontrar conteúdo oficial na base e oferece um painel web privado para a equipe editar as respostas sem acessar a máquina.

## O que já está implementado

- escuta apenas as categorias de tickets configuradas;
- ignora mensagens de bots e da equipe;
- remove IP, e-mail, menções, Steam ID e identificadores longos antes do envio à IA;
- busca respostas ativas na base local antes de consultar o Gemini;
- faz no máximo uma pergunta de esclarecimento;
- encaminha ao suporte quando não há base suficiente, o assunto é reservado ou o jogador pede uma pessoa;
- não volta a responder em um ticket depois de encaminhá-lo;
- registra perguntas não resolvidas sem guardar o texto completo das conversas;
- painel privado pelo Tailscale, com proteção CSRF, cadastro, edição, publicação e fila de dúvidas;
- histórico no painel das alterações administrativas; ele não armazena nem exibe conversas dos tickets;
- configuração do Discord, Gemini e comportamento do bot diretamente pelo painel;
- pausa das respostas automáticas e criação manual de backup pelo painel;
- banco SQLite em modo WAL, auditoria de alterações e backup consistente.

## Instalação no Windows

Requisitos: Python 3.12, 3.13 ou 3.14, uma aplicação no Discord, uma chave do Gemini e Tailscale na máquina do bot e nos computadores autorizados.

Abra o PowerShell na pasta do projeto e execute:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\install.ps1
```

O instalador usa a versão padrão mais recente do Python 3 instalada, cria o ambiente isolado e copia `.env.example` para `.env`. As credenciais e os IDs também podem ser cadastrados depois na página `Configurações` do painel, sem abrir esse arquivo.

Se o PowerShell estiver em outra pasta, use `Set-Location` para entrar primeiro na pasta que contém o `install.ps1`. Não é necessário executar como administrador.

## Configuração do Discord

No Developer Portal do Discord:

1. crie ou selecione a aplicação do bot;
2. ative o `Message Content Intent`;
3. convide o bot com permissão para ver os canais de ticket, ler o histórico, enviar mensagens e mencionar o cargo de suporte;
4. ative o modo desenvolvedor no Discord e copie os IDs necessários.

Esses dados podem ser preenchidos no painel. O `.env` continua disponível como alternativa para a configuração inicial:

- `DISCORD_GUILD_ID`: ID do servidor Black Bear;
- `TICKET_CATEGORY_IDS`: IDs das categorias de ticket, separados por vírgula;
- `SUPPORT_ROLE_ID`: cargo mencionado quando o bot encaminha o caso;
- `STAFF_ROLE_IDS`: cargos humanos que o bot deve ignorar;
- `DISCORD_TOKEN`: token secreto do bot.

## Configuração do Gemini

Preencha `GEMINI_API_KEY`. O modelo padrão está em `GEMINI_MODEL` e pode ser trocado sem alterar o código.

O Gemini não pesquisa regras por conta própria. Primeiro o sistema seleciona artigos ativos da base. O modelo recebe somente a pergunta sanitizada e esses artigos. Se o material não bastar, a orientação é encaminhar para uma pessoa.

## Painel web privado

Inicie o sistema:

```powershell
.\run.ps1
```

Mesmo sem token configurado, o painel inicia normalmente. Na própria máquina, abra `http://127.0.0.1:8787/settings`, preencha Discord e Gemini e salve. Depois de cadastrar ou trocar o token do Discord, reinicie o serviço uma vez. As demais opções são recarregadas automaticamente.

O painel fica escutando apenas em `127.0.0.1:8787`. Para acessá-lo remotamente sem abrir porta pública, conecte a máquina à mesma rede Tailscale dos administradores e execute nela:

```powershell
tailscale serve --bg 8787
```

O Tailscale exibirá o endereço HTTPS privado. Somente dispositivos ou usuários permitidos na rede Tailscale conseguem alcançá-lo. Não use `Tailscale Funnel`, pois ele tornaria o serviço público.

O painel não possui tela de login. O acesso é controlado pela própria rede Tailscale, que deve permitir somente Alan e Izabella. Mantenha `WEB_HOST=127.0.0.1` em produção e nunca exponha a porta 8787 diretamente na internet.

As chaves cadastradas pelo painel ficam no banco local e nunca são exibidas novamente. Por isso, os arquivos do banco e seus backups devem ter acesso restrito: um backup também contém essas chaves.

Na página `Configurações` é possível:

- ligar ou pausar as respostas automáticas;
- cadastrar servidor, categorias de ticket e cargos do Discord;
- cadastrar ou substituir os tokens do Discord e Gemini;
- escolher o modelo de IA;
- ajustar confiança, quantidade de fontes, intervalo e retenção;
- criar um backup imediatamente.

## Fluxo para cadastrar respostas

1. abra o endereço privado do painel;
2. crie a resposta como `Rascunho`;
3. preencha exemplos reais de como jogadores escrevem a pergunta;
4. registre a resposta e a fonte oficial;
5. revise e altere o status para `Ativo`.

Itens em rascunho ou inativos nunca são enviados ao Gemini. A fila `Não resolvidas` mostra o que o bot não conseguiu responder e permite abrir um novo artigo já com a pergunta preenchida.

Também é possível importar um CSV. Use `examples/faqs-template.csv` e separe múltiplas perguntas por ` | `:

```powershell
.\.venv\Scripts\python.exe scripts\import_faq_csv.py .\examples\minhas-respostas.csv
```

## Backup

Execute manualmente ou programe no Agendador de Tarefas do Windows:

```powershell
.\.venv\Scripts\python.exe scripts\backup_database.py --keep-days 30
```

O backup usa a API do SQLite e pode ser feito com o bot ligado. Guarde uma segunda cópia fora da máquina para se proteger contra falha de disco.

## Testes

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Antes de colocar no servidor

- preencher e proteger o `.env`;
- cadastrar as primeiras respostas oficiais, sem inventar regras;
- testar o bot em uma categoria privada;
- conferir o cargo mencionado no encaminhamento;
- instalar o projeto como tarefa de inicialização automática;
- agendar o backup diário;
- definir no Tailscale quais contas podem abrir o painel.

O banco está isolado atrás da classe `Database`. Se o volume ou a equipe crescerem, é possível migrar depois para PostgreSQL, Neon ou Supabase sem trocar o painel nem o fluxo do Discord.
