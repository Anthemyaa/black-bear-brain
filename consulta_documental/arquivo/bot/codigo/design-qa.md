# Design QA — painel Black Bear

## Evidências

- Fonte visual: `design-reference-option-1.png`.
- Dimensão da fonte: 1487 × 1058 px.
- Implementação: painel renderizado no navegador interno, rota `/`, com banco visual temporário de oito artigos e uma pergunta não resolvida.
- Captura da implementação: evidência de tela cheia exibida na tarefa pelo navegador interno; a ferramenta não expôs um caminho de arquivo local para a captura.
- Dimensão da captura final da implementação: 923 × 1175 px.
- Viewport CSS da passagem final: 923 × 935 px, DPR 1.
- Normalização: comparação de composição feita com ambas as imagens exibidas juntas no mesmo resultado visual; diferenças de largura foram tratadas como diferença de viewport, não como defeito de layout.
- Estado: tema escuro, base preenchida, bot online, navegação `Base de conhecimento` ativa.

## Superfícies de fidelidade

### Fontes e tipografia

- A hierarquia do título, texto de apoio, métricas, navegação e tabela acompanha a referência.
- A implementação usa `Inter` quando disponível e `Segoe UI` como fallback local. O fallback apresenta diferença óptica pequena, classificada como P3.
- Pesos, quebras e truncamento permaneceram legíveis no viewport validado.

### Espaçamento e ritmo

- Sidebar fixa, topbar, cabeçalho, três métricas, busca, filtro, tabela e alerta final preservam a mesma ordem e proporção geral da referência.
- A implementação é responsiva e troca a sidebar por menu móvel abaixo de 860 px.
- O estado preenchido foi conferido em tela cheia; não houve sobreposição nem corte de controles persistentes.

### Cores e tokens

- Fundo obsidiana, superfícies grafite, tipografia prata, ação laranja, estado verde e separadores frios seguem a paleta escolhida.
- Contraste e estados de foco foram preservados para teclado.

### Imagens e marca

- Foram usados os arquivos oficiais enviados pela usuária, redimensionados sem distorção para web.
- O urso e o wordmark são assets PNG reais; não foram recriados com CSS, SVG artesanal ou texto.
- Os arquivos otimizados permanecem nítidos no tamanho exibido e evitam carregar as imagens originais de vários milhares de pixels.

### Conteúdo

- Título, descrição, navegação, métricas, busca, filtros, tabela e aviso de pergunta não resolvida correspondem à referência.
- Contagens, status e datas são dados reais do banco. A data foi alterada de ISO para português abreviado após a primeira comparação.
- A versão mostrada no rodapé permanece `0.1.0`, que é a versão real do projeto, em vez do `1.2.0` fictício do mockup.

## Comparação e histórico

### Passagem 1

- [P2] Datas da tabela estavam em formato ISO, enquanto a referência usa português abreviado.
  - Correção: criado o filtro Jinja `date_pt` e aplicado à tabela e à pergunta recente.
- [P3] O fallback `Segoe UI` pode diferir levemente da aparência do Inter na referência.
  - Mantido como fallback robusto, sem bloquear o uso.
- Busca testada no navegador: `ticket` reduziu a lista de oito para um artigo e atualizou o contador.
- Fluxo principal testado: o botão `Novo artigo` abriu o formulário correto.
- Navegação testada: `Configurações` abriu a página completa com campos editáveis.
- Console do navegador: nenhum erro JavaScript registrado antes do ajuste final de data.

### Passagem 2

- Correção de data aplicada no código.
- A recaptura visual final ficou temporariamente bloqueada pelo limite de uso do navegador interno.

### Passagem 3

- Recaptura pós-correção concluída no navegador interno com banco visual temporário de oito artigos e uma pergunta não resolvida.
- A fonte e a implementação foram exibidas juntas no mesmo resultado visual para comparação de composição, paleta, marca, hierarquia, métricas, busca, tabela e alerta final.
- As datas foram confirmadas visualmente em português abreviado, por exemplo `24 de set. de 2026`.
- Busca testada novamente: `ticket` reduziu a lista de oito para um artigo.
- Filtro testado novamente: `Inativos` exibiu o estado vazio e contador zero; o filtro foi restaurado ao final.
- Fluxos conferidos novamente: `Novo artigo` abriu o formulário e `Configurações` abriu o painel editável.
- Console final do navegador: nenhum erro ou aviso.
- Testes automatizados finais: 8 aprovados; permaneceu apenas o aviso de depreciação do `httpx`/Starlette, sem impacto funcional.

### Passagem 4 — ajuste solicitado na tela de configurações

- Fonte de verdade: implementação aprovada anteriormente mais a instrução explícita de remover `Comando tático` e reduzir o peso visual de `Respostas automáticas ativas`.
- Evidência da implementação: captura da rota `/settings` exibida no navegador interno em viewport de 923 × 935 px, DPR 1; a ferramenta não expôs caminho local para a captura.
- `Comando tático` foi removido sem alterar a marca, a descrição ou a navegação da lateral.
- O título do controle deixou de usar `<strong>` e passou a ter estilo próprio com `13px`, peso `400`, altura de linha `1.35` e contraste claro sobre o fundo escuro.
- A captura final confirmou leitura nítida, hierarquia preservada e ausência de quebra ou sobreposição.
- Console final do navegador: nenhum erro ou aviso.
- Testes automatizados após o ajuste: 8 aprovados; permaneceu apenas o aviso de depreciação do `httpx`/Starlette, sem impacto funcional.

## Achados pendentes

- Nenhum achado P0, P1 ou P2 permanece aberto.
- [P3] Hospedar localmente a fonte Inter se a equipe quiser fidelidade tipográfica idêntica mesmo sem internet.

## Testes funcionais

- Busca por texto: aprovada.
- Filtro por status e estado vazio: aprovado.
- Abertura do formulário de novo artigo: aprovada.
- Navegação para configurações: aprovada.
- Datas em português após o ajuste: aprovadas visualmente.
- Console JavaScript final: sem erros ou avisos.
- Testes Python: 8 aprovados, 1 aviso de depreciação do `httpx`/Starlette sem impacto funcional.

## Follow-up polish

- P3: hospedar localmente o Inter caso a equipe queira fidelidade tipográfica idêntica mesmo sem internet.

final result: passed
