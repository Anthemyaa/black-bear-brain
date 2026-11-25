# Registro de cobertura e revisão - TerjeMedicine

Edição de 05/11/2026. Fonte principal: PDF fornecido pela usuária, sete páginas. Complementos e correções conferidos na documentação e no código originais de Terje Bruoygard / TerjeMods. O material entregue é um tutorial em português, não uma reprodução do resumo nem um teste da configuração do Black Bear.

## Cobertura do arquivo recebido

| Conteúdo do PDF | Destino no tutorial |
| --- | --- |
| Visão geral e sistemas | Abertura e consulta inicial |
| Vacinas: Vaxicam, Zerivax e Rabivax; identificadores, durações e overdose | Prevenção e identificadores |
| Tintura alcoólica e spray; materiais e mãos | Administração e higiene |
| Hematomas: causas, dano e recuperação; três pomadas | Hematomas e concussão |
| Tiro/facada/órgãos internos; cinco ferramentas; volume e quinze pares eficácia/tempo | Ferimentos e cirurgia |
| Concussão: causas, sintomas e três formas de tratamento | Hematomas e concussão |
| Hemostasia: Vikasol e Erytromixelin | Perda e recuperação de sangue |
| Hematopoiese: cinco apresentações | Perda e recuperação de sangue |
| Resfriado/pneumonia: treze apresentações e regra de nível | Resfriado, gripe e pneumonia |
| Intoxicação alimentar: causas, sintomas e oito apresentações | Intoxicação alimentar |
| Intoxicação química: causas, progressão e três tratamentos | Intoxicação química |
| Vírus zumbi: transmissão, proteção, incubação, duas formas de Zivirol e Zerivax | Vírus zumbi |
| Sepse: contaminação, quatro tratamentos e tempos por efeito | Sepse |
| Raiva: três estágios, três tratamentos e vacina | Raiva |
| Dor: quinze tratamentos com níveis e parâmetros | Dor |
| Overdose: três estágios e água | Overdose |
| Sono: indicadores, ambientes, impedimentos, regeneração e cinco energéticos | Sono e energéticos |
| Saúde mental: causas, sintomas e sete apresentações | Saúde mental |
| PSI: intensidade, centro, estado crítico, antidepressivos e capacete de 95% | Zona psíquica |
| Regras rápidas de sobrevivência e interpretação dos níveis | Consulta inicial, fundamentos e exemplos práticos |

## Correções de classificação e leitura

1. A linha de Zivirol em ampola (1.000 s; overdose 2,35) aparecia sob o título de intoxicação alimentar. Na wiki original ela pertence ao vírus zumbi. Foi preservada ali, sem ensinar um tratamento alimentar incorreto.
2. Zivirol em injetor (1.200 s; 2,5) e Zerivax (7.200 s; 1,5) apareciam repetidos sob sepse. São itens do vírus zumbi; preservados no capítulo correto, sem atribuição à sepse.
3. Topoisomerase (nível 3, injetor, 600 s, 0,65) continuava na página 5 depois da quebra de página de sepse. Foi reunida à tabela de sepse.
4. Durações por efeito diferentes não foram uniformizadas: Amoxiclav injetor é 1.800 s no resfriado e 300 s na sepse; Topoisomerase é 900 s e 600 s, respectivamente; ibuprofeno e Nurofen também variam entre resfriado e dor.
5. Os valores cirúrgicos de eficácia foram convertidos em porcentagens sem alterar sua magnitude. O parâmetro de volume foi mantido sem atribuir unidade não documentada.
6. Os tempos dos energéticos foram identificados como segundos por mililitro, de acordo com o comentário do arquivo oficial Drinks/config.cpp. Os níveis numéricos foram preservados como potência de recuperação, evitando confundi-los com nível de doença.
7. IDs técnicos preservados. Espaços indevidos em TerjeAmpouleZivirol foram corrigidos; grafias diferentes de eritropoetina foram mantidas.
8. Nomes comuns traduzidos; nomes próprios e IDs mantidos para identificação. Não foram inseridos parágrafos explicativos em outro idioma.

## Complementos funcionais

Ampola requer seringa; combinação de seringa vazia com ampola; contaminação após injeção e desinfecção antes de reutilizar. Injetor dispensa seringa separada e é de uso único. Suturas requerem higiene posterior. Ação de uso do saco de dormir aciona postura deitada. Também foram incluídos o formato dos comprimidos, bandagens hemostáticas, hematoma após proteção balística, progressão terminal do vírus, sinais mais detalhados da raiva, redução gradual da sobrecarga e recuperação de doença leve durante o sono. Esses complementos vêm das fontes do mod, não de uma inferência a partir do PDF resumido.

## Limites preservados

Não foram inventados: teclas personalizadas, local ou fonte de obtenção dos itens, preço, limite de overdose, número seguro de doses, intervalo universal de reaplicação, unidade do volume cirúrgico, mapa das zonas, nem disponibilidade dos parâmetros no servidor. A integridade de conteúdo se refere aos assuntos do material recebido, com a conferência indicada; não há alegação de teste de todas as versões ou de configuração de produção.

## Identidade aplicada

Fonte Inter (Regular, SemiBold e ExtraBold). Marfim #F1EFE6; carvão #202522; laranja #D95527; cinza #74786F. Mesma identidade da série definida em 14/10/2026. Não foi gerada nova ilustração de jogo. A referência de produção continua sendo capa 1080 x 1080 e páginas visuais 1080 x 1350; o PDF de leitura usa páginas A4 para acomodar tabelas completas.

## Fontes de conferência

- Documentação: https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md
- Energéticos: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Drinks/config.cpp
- Encher seringa: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/Recipes/TerjeSyringeFill.c
- Aplicar seringa: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/UserActionsComponent/Actions/ActionInjectSyringeSelf.c
- Usar saco de dormir: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/UserActionsComponent/Actions/ActionUseTerjeSleepingBag.c
- Mod original: Terje Bruoygard / TerjeMods. O projeto informa licença CC BY-NC 4.0: https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md
