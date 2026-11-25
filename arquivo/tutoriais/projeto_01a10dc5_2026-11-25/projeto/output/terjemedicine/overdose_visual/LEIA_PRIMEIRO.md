# Overdose - módulo visual de TerjeMedicine

05/11/2026. Solicitado pela usuária e produzido como continuação da série aprovada. São cinco artes: capa 1080 x 1080 e quatro páginas 1080 x 1350. Nenhuma publicação foi feita no Discord.

## Ordem
00: capa. 01: leitura dos percentuais e soma didática da carga. 02: três estágios. 03: água e acompanhamento. 04: prevenção de repetição desnecessária.

## Percentual correto
O TerjeCore usa PercentValue(medValue, true) na descrição dos efeitos negativos. A função exibe (int)(value * 100) com sinal positivo. Portanto, 0,8 aparece como +80%, não 16% e não 0,8%.

É uma convenção de apresentação de incremento de carga, não uma probabilidade nem uma fração do máximo. O máximo interno é 5, mas a exibição dos itens não divide por 5. Assim, a carga pode ultrapassar 100%. A interpretação de 100% como imunidade, teto universal ou quantidade segura de doses não está autorizada.

O exemplo +80% +70% =150% ignora a eliminação ao longo do tempo e não recomenda usar dois medicamentos juntos. A aplicação real depende da quantidade usada e da configuração. O código reduz a carga com o tempo e pode variar com configurações/habilidades. Não foi testada a configuração do servidor.

## Estágios e cuidados
Mantidos os estágios do PDF fornecido e da wiki: náusea/alucinações; possível perda de consciência; deterioração crítica da saúde e risco de morte. A água está listada no guia com 300 s e carga 0,0, apresentada como +0%. Isso não garante cura total em cinco minutos. Não foi criado intervalo, dose segura, método de administrar água a personagem inconsciente ou tratamento de mundo real.

## Identidade e produção
Inter real incorporada ao PDF, marfim #F1EFE6, carvão #202522 e laranja #D95527. Ilustrações originais da capa e da água produzidas pela ferramenta integrada. O diagrama de estágios foi desenhado com elementos gráficos nativos para preservar a clareza; os rascunhos com brilho não entram no pacote. Texto e números foram diagramados com a fonte real. Os PNGs são exportações das páginas finais. As ilustrações são simbólicas, não capturas reais ou modelos confirmados de itens.

## Fontes
- PDF recebido: TerjeMedicine_Guia_PTBR.docx (1).pdf.
- Wiki: https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md
- Convenção do percentual: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeCore/Scripts/4_World/Classes/Medicine/TerjeConsumableEffects.c
- Acúmulo do efeito: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/TerjeConsumableEffects.c
- Limite interno: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/3_Game/Constants.c
- Evolução: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/TerjeModifiers/TerjePlayerModifierOverdose.c
- Mod original: Terje Bruoygard / TerjeMods. O projeto indica licença CC BY-NC 4.0: https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md
