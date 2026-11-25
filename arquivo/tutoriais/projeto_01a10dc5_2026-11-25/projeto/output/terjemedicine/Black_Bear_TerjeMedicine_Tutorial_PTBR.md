# TerjeMedicine - tutorial completo em português

Edição: 05/11/2026. Comunidade Black Bear.


## 01. TerjeMedicine

Reconheça o problema. Escolha o tratamento. Acompanhe a recuperação.

**Observação:** Tutorial em português para as mecânicas médicas do DayZ. Inclui prevenção, ferimentos, cirurgia, doenças, medicamentos, overdose, sono e proteção psíquica.

### Como o guia foi organizado

Cada assunto apresenta o que causa o problema, como ele afeta o personagem e o que fazer. As tabelas mantêm nomes, formas de uso, níveis, durações e valores de overdose disponíveis na documentação.

### Leia antes de usar

A base é o PDF fornecido, conferido com a documentação do TerjeMods. Os números são referências dessa documentação e podem mudar conforme a versão e a configuração do servidor. O guia não representa um teste da configuração atual do Black Bear.

Os nomes comerciais e identificadores dos itens foram preservados para facilitar a identificação no jogo. Todo o texto explicativo está em português.

### Como consultar

Comece pelo assunto relacionado ao problema do personagem. Use as tabelas para conferir o item exato, a forma e seus parâmetros. Os identificadores técnicos ficam no final para consulta, sem interromper as instruções de tratamento.

Edição: 05/11/2026. Mod original: TerjeMedicine, de Terje Bruoygard / TerjeMods.


## 02. Por onde começar

### Se o personagem está em dificuldade agora

1. Se há ferimento com sangramento, faça o curativo e consulte ferimentos e controle da perda de sangue. Se o sangramento continua após tiro ou facada, confira a necessidade de cirurgia.
2. Se há doença, identifique o contexto: frio, alimento ou água suspeitos, gás tóxico, contato com zumbis, ferida contaminada ou mordida de animal. Um sintoma isolado não identifica a doença com segurança.
3. Se o problema é exaustão ou alteração mental, consulte sono, saúde mental e zona PSI. Verifique também a possibilidade de overdose ao avaliar náusea ou alucinações.

- Página 3: Como ler os tratamentos
- Página 4: Como administrar os itens
- Página 5: Vacinas e prevenção
- Página 6: Hematomas e concussão
- Página 7: Tiro, facada e cirurgia
- Página 8: Perda e recuperação de sangue
- Página 9: Resfriado, gripe e pneumonia
- Página 10: Intoxicação alimentar
- Página 11: Intoxicação química
- Página 12: Vírus zumbi
- Página 13: Sepse
- Página 14: Raiva
- Página 15: Dor
- Página 16: Overdose
- Página 17: Sono e energéticos
- Página 18: Saúde mental
- Página 19: Zona psíquica: PSI
- Página 20: Aplique o que aprendeu
- Página 21: Identificadores dos itens
- Página 22: Identificadores: continuação
- Página 23: Fontes e notas de edição

**Observação:** A consulta rápida aponta o capítulo. O tratamento completo e suas limitações estão no respectivo assunto.


## 03. Como ler os tratamentos

### Estágio da doença e nível do medicamento são coisas diferentes

Estágio descreve a evolução da condição. Nível descreve a potência do medicamento para determinado efeito. Para resfriado/pneumonia e dor, a documentação orienta usar medicamento de nível correspondente ou superior. Não transforme isso numa regra automática para todo efeito do mod.

Um mesmo item pode ter níveis e tempos diferentes conforme o efeito. Erytromixelin aparece no nível 3 para hemostasia e no nível 2 para regeneração de sangue. Consulte a tabela do problema que está tratando.

### O que significa duração

É o tempo de ação listado para aquele efeito. Não significa cura instantânea, tempo de incubação nem intervalo obrigatório entre doses. O tempo necessário para se recuperar depende da condição e da configuração.

Conversões úteis: 120 s = 2 min; 300 s = 5 min; 600 s = 10 min; 900 s = 15 min; 1.200 s = 20 min; 1.800 s = 30 min; 7.200 s = 2 h; 14.400 s = 4 h.

### O que significa overdose

É o valor de sobrecarga indicado pelo mod para o item. Não é uma porcentagem de risco, uma quantidade em miligramas ou uma autorização para calcular um número seguro de doses. A documentação fornecida não fixa um limite universal de combinações.

### Forma do item importa

Comprimido, ampola e injetor podem ter parâmetros diferentes mesmo com o mesmo nome. Exemplo: Neirox em ampola dura 600 s; em injetor, 500 s. A eritropoetina também difere entre as duas formas.

**Observação:** Escolha pelo problema, nível e forma. Não use apenas o nome do medicamento como referência.


## 04. Como administrar os itens

### Comprimidos

São os medicamentos em forma de pílula ou comprimido. A wiki descreve embalagens com dez comprimidos e permite combinar embalagens do mesmo tipo. Confira o nome e o efeito na tabela correspondente antes de usar. A forma em comprimido não garante que o item seja suficiente para uma condição avançada.

### Ampolas: precisam de seringa

1. Tenha a ampola correta e uma seringa vazia, em condições de uso e desinfetada.
2. Combine a seringa vazia com a ampola e conclua a ação de encher.
3. Use a seringa carregada para administrar o medicamento ao personagem. A ação de injetar em si próprio está prevista no mod; os atalhos dependem dos controles do jogo.
4. Após a aplicação, a seringa fica vazia e contaminada. Desinfete antes de reutilizar. A documentação descreve álcool ou fervura em uma panela com água sobre o fogo.

### Injetores

O medicamento já vem no aplicador. Não é necessária uma seringa separada. Os injetores são de uso único.

### Desinfecção antes de tratar

Desinfete os materiais médicos contaminados e as mãos antes de procedimentos, especialmente cirurgias. Mexer em feridas com as mãos sujas aumenta o risco de sepse.

| Produto | Identificador do item | Uso |
| --- | --- | --- |
| Tintura alcoólica | DisinfectantAlcohol | Desinfecção |
| Spray desinfetante | DisinfectantSpray | Desinfecção |

**Observação:** A seringa usada fica contaminada. Desinfete-a antes de preparar outra aplicação.


## 05. Vacinas e prevenção

As vacinas são prevenção: reduzem o risco de infecção durante o período de proteção. A vacina indicada para uma doença não deve ser confundida com o medicamento usado para tratar uma infecção já instalada.

| Vacina | Proteção | Duração | Overdose |
| --- | --- | --- | --- |
| Vaxicam | Resfriado / gripe | 14.400 s (4 h) | 0,8 |
| Zerivax | Vírus zumbi | 7.200 s (2 h) | 1,5 |
| Rabivax | Raiva | 14.400 s (4 h) | 1,3 |

### O que fazer

1. Identifique o risco da atividade: frio prolongado, contato com zumbis ou animais que possam transmitir raiva.
2. Confira a vacina adequada. As três vacinas listadas são ampolas; prepare a seringa e siga a higiene descrita no capítulo anterior.
3. Acompanhe o tempo de proteção e a necessidade de revacinação. Considere também o valor de overdose do item.

### Prevenção continua necessária

- Evite frio prolongado.
- Evite comida estragada ou mal cozida, frutas podres, cogumelos venenosos e água suja.
- Reduza o contato próximo com zumbis e proteja os ferimentos de contaminação.
- Use a proteção adequada para áreas PSI.

**Observação:** Vaxicam: resfriado/gripe. Zerivax: vírus zumbi. Rabivax: raiva. A proteção documentada não é uma promessa de imunidade absoluta em toda configuração.


## 06. Hematomas e concussão

### Hematomas

Podem surgir após golpes de zumbis ou armas contundentes. Muitos hematomas podem reduzir a saúde. Eles desaparecem naturalmente; as pomadas aceleram a recuperação. A proteção balística pode impedir uma perfuração e ainda assim deixar um hematoma.

| Pomada | Duração | Overdose |
| --- | --- | --- |
| Viprosal | 300 s | 0,0 |
| Capsicum | 400 s | 0,0 |
| Finalgon | 600 s | 0,0 |

### Concussão

Pode ocorrer após pancada forte na cabeça, explosão próxima ou impacto de munição de baixo calibre em capacete balístico. Os sintomas descritos são dor de cabeça, tontura, coordenação instável e visão borrada.

Reconheça o contexto do impacto e consulte a forma correta do medicamento. A documentação do mod também descreve recuperação gradual com o tempo.

| Medicamento | Forma | Duração | Overdose |
| --- | --- | --- | --- |
| Noopept | Comprimido | 380 s | 0,35 |
| Neirox | Ampola | 600 s | 0,6 |
| Neirox | Injetor | 500 s | 0,3 |

**Observação:** Pomada para hematoma e tratamento da concussão têm funções diferentes. Não atribua automaticamente visão borrada a uma única causa: o guia também a relaciona à falta de sono.


## 07. Tiro, facada e cirurgia

Tiros e ferimentos perfurantes podem causar sangramento. O curativo é a primeira medida. A documentação descreve bandagens hemostáticas como mais eficazes que bandagens comuns ou pano. Mesmo depois do curativo, pode continuar existindo sangramento leve até a retirada do objeto por cirurgia. Lesões em órgãos internos são mais difíceis de tratar.

### Sequência de atendimento

1. Faça o curativo no ferimento.
2. Se a perda de sangue continua após tiro ou facada, avalie a necessidade de cirurgia e use a ferramenta ou kit correspondente.
3. Antes do procedimento, desinfete as mãos e os materiais contaminados.
4. Após a cirurgia, acompanhe o resultado e cuide da higiene das suturas. A documentação orienta desinfetá-las regularmente para reduzir o risco de sepse.

### Chance de sucesso / tempo do procedimento

| Ferramenta ou kit | Volume | Órgão interno | Bala | Perfuração |
| --- | --- | --- | --- | --- |
| Instrumento cirúrgico cerâmico | 1 | 5% / 90 s | 20% / 40 s | 40% / 30 s |
| Instrumento cirúrgico branco | 1 | 5% / 90 s | 20% / 40 s | 40% / 30 s |
| Kit cirúrgico de campo | 5 | 20% / 40 s | 50% / 25 s | 70% / 20 s |
| IFAK | 10 | 30% / 40 s | 60% / 30 s | 80% / 20 s |
| AFAK | 20 | 30% / 40 s | 60% / 30 s | 80% / 20 s |

A fonte apresenta eficácia como coeficiente: 0,05 = 5%; 0,2 = 20%; 0,3 = 30%; 0,4 = 40%; 0,5 = 50%; 0,6 = 60%; 0,7 = 70%; 0,8 = 80%. A tabela acima mantém esses valores em porcentagem.

“Volume” é o parâmetro listado para cada ferramenta ou kit. A documentação fornecida não define ali uma unidade; não leia esse número como mililitros nem como garantia de uma quantidade de curas.

**Observação:** Tempo curto não garante sucesso. Por exemplo, o IFAK tem 60% / 30 s para bala e 30% / 40 s para órgão interno. A coluna depende do tipo de lesão.


## 08. Perda e recuperação de sangue

### Hemostasia: reduzir a perda

O tratamento hemostático diminui a velocidade da perda de sangue e dá tempo para tratar a lesão. Ele não substitui o curativo nem a cirurgia quando ela é necessária.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Vikasol | 1 | Comprimido | 300 s | 0,15 |
| Erytromixelin | 3 | Injetor | 300 s | 0,32 |

### Hematopoiese: acelerar a regeneração

A regeneração repõe sangue ao longo do tempo. Os itens abaixo aceleram esse processo; sua função é diferente da redução do sangramento.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Irovit | 1 | Comprimido | 120 s | 0,3 |
| Sulfato de magnésio | 1 | Comprimido | 120 s | 0,3 |
| Eritropoetina | 1 | Ampola | 600 s | 0,4 |
| Eritropoetina | 1 | Injetor | 900 s | 0,4 |
| Erytromixelin | 2 | Injetor | 300 s | 0,32 |

### Como usar essa diferença

1. Trate a origem do sangramento.
2. Use a tabela de hemostasia para o efeito de reduzir a perda de sangue.
3. Use a tabela de regeneração para apoiar a recuperação do sangue perdido e acompanhe o estado do personagem.

**Observação:** Erytromixelin aparece nas duas tabelas porque possui dois efeitos documentados. Isso não é uma orientação para aplicar duas doses em sequência.


## 09. Resfriado, gripe e pneumonia

Frio prolongado pode causar resfriado ou gripe. Sem tratamento, o quadro pode evoluir para pneumonia, que reduz a saúde lentamente.

### O que fazer

1. Reduza a exposição ao frio e procure um local aquecido.
2. Confira a evolução da doença. Para o tratamento descrito, use medicamento de nível correspondente ou superior.
3. Acompanhe a recuperação. A documentação admite mais de uma dose ao longo do tratamento, mas não determina aqui um intervalo universal para repetir ou combinar itens.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Tetraciclina | 1 | Comprimido | 300 s | 0,45 |
| Paracetamol | 1 | Comprimido | 200 s | 0,45 |
| Amibaktam | 1 | Comprimido | 60 s | 0,05 |
| Ibuprofeno | 2 | Comprimido | 300 s | 0,35 |
| Nurofen | 2 | Comprimido | 300 s | 0,52 |
| Amoxiclav | 2 | Comprimido | 1.200 s | 0,75 |
| Piperacilina | 2 | Comprimido | 1.100 s | 0,45 |
| Ketarol | 2 | Ampola | 1.200 s | 0,5 |
| Amoxivan | 2 | Ampola | 900 s | 0,3 |
| Topoisomerase | 3 | Injetor | 900 s | 0,65 |
| Imipenem | 3 | Ampola | 900 s | 0,7 |
| Flemoclav | 3 | Ampola | 1.200 s | 0,8 |
| Amoxiclav | 3 | Injetor | 1.800 s | 0,6 |

A prevenção disponível nesta documentação é a vacina Vaxicam: 14.400 s, ou 4 h. Vacina e tratamento são funções distintas.

**Observação:** Esta é a tabela de efeitos do mod. Os nomes e níveis são dados do jogo; não substitua seus valores por uma classificação de medicamentos do mundo real.


## 10. Intoxicação alimentar

### Causas e consequências

Pode ocorrer após comida estragada ou mal cozida, frutas podres, cogumelos venenosos, água suja ou ingestão de substâncias como gasolina. Náusea e vômito podem levar à desidratação e à perda de saúde.

### O que fazer

1. Interrompa o consumo da fonte suspeita.
2. Acompanhe a hidratação e os sintomas. A documentação do mod também orienta beber água no tratamento; água suja aparece entre as causas do problema.
3. Consulte o tratamento específico abaixo, observando nível, forma e valor de overdose.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Carvão | 1 | Comprimido | 300 s | 0,01 |
| Polysorb | 1 | Comprimido | 300 s | 0,05 |
| Phthalazole | 1 | Comprimido | 1.200 s | 0,25 |
| Mesalazine | 2 | Comprimido | 600 s | 0,35 |
| Comprimidos quelantes | 2 | Comprimido | 600 s | 0,6 |
| Metoclopramid | 2 | Ampola | 1.200 s | 0,4 |
| Heptral | 3 | Ampola | 600 s | 0,6 |
| Stomaproxidal | 3 | Injetor | 900 s | 0,68 |

**Observação:** Zivirol é o tratamento listado para o vírus zumbi. Para intoxicação alimentar, consulte os itens específicos desta tabela.


## 11. Intoxicação química

### Como reconhecer o contexto

É associada à inalação de gases tóxicos. Pode começar com tosse, evoluir para náusea e vômito e provocar perda severa de saúde.

### O que fazer

1. Saia da exposição ao gás e procure uma área segura.
2. Não trate o caso como intoxicação alimentar apenas porque há vômito: a origem por inalação de gás é diferente.
3. Consulte os medicamentos próprios para intoxicação química e acompanhe a evolução do personagem.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Rombiopental | 1 | Comprimido | 30 s | 0,15 |
| Neirocetal | 2 | Ampola | 500 s | 1,25 |
| AntiChem | 3 | Injetor | 180 s | 1,1 |

### O que conferir no item

Neirocetal é apresentado como ampola; precisa de seringa. AntiChem é injetor. O nome e o formato são parte da escolha, além do nível e da duração.

**Observação:** Vômito pode ocorrer tanto na intoxicação alimentar quanto na química. A exposição a gás e a ingestão de alimento suspeito são contextos diferentes para reconhecer o problema.


## 12. Vírus zumbi

A transmissão descrita ocorre por gotículas e fluidos corporais. Existe pequena chance durante combate próximo, com risco maior quando o zumbi causa ferimentos. Máscaras e armaduras podem reduzir esse risco.

### Tempo para agir

A documentação descreve incubação longa, com mais de uma hora para procurar o antídoto. Esse intervalo é referência do material, não uma garantia para ignorar os sintomas ou uma contagem testada no servidor. No estágio terminal, a saúde passa a cair rapidamente.

### O que fazer

1. Após uma exposição suspeita, acompanhe o personagem e procure o tratamento específico.
2. Use a forma de Zivirol disponível conforme a tabela; ampola e injetor têm tempos e valores de overdose diferentes.
3. Para prevenção antes da exposição, consulte a vacina Zerivax.

| Item | Função | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Zivirol | Tratamento | Ampola | 1.000 s | 2,35 |
| Zivirol | Tratamento | Injetor | 1.200 s | 2,5 |
| Zerivax | Prevenção | Ampola | 7.200 s | 1,5 |

### Prevenção e tratamento

Zivirol é o tratamento listado. Zerivax é a vacina. Não troque as funções apenas porque os nomes começam de forma parecida.

**Observação:** Após ferimentos causados por zumbis, também há risco de contaminação da ferida. O tratamento do vírus zumbi e o de sepse estão em capítulos diferentes.


## 13. Sepse

Pode surgir quando uma infecção entra numa ferida aberta, como após arranhões de zumbis, facadas ou tiros. O risco aumenta ao manipular o ferimento com mãos sujas. Sem tratamento, a saúde pode piorar com o tempo.

### O que fazer

1. Cuide da higiene das mãos e dos materiais usados na ferida.
2. Se houver cirurgia, mantenha o cuidado posterior com as suturas.
3. Consulte os tratamentos de sepse abaixo. Não use automaticamente a tabela de pneumonia ou do vírus zumbi.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Flemoclav | 3 | Ampola | 1.200 s | 0,8 |
| Imipenem | 3 | Ampola | 900 s | 0,7 |
| Amoxiclav | 3 | Injetor | 300 s | 0,6 |
| Topoisomerase | 3 | Injetor | 600 s | 0,65 |

### O tempo depende do efeito

Amoxiclav em injetor aparece com 300 s para sepse e 1.800 s para resfriado/pneumonia. Topoisomerase em injetor aparece com 600 s para sepse e 900 s para resfriado/pneumonia. Os valores diferentes foram preservados.

**Observação:** Higiene da ferida, tratamento da infecção e controle da perda de sangue são cuidados diferentes. Confira o que continua afetando o personagem após cada procedimento.


## 14. Raiva

É transmitida por mordidas de animais infectados, como lobos. A progressão é gradual, e os primeiros sinais podem ser leves.

### Progressão descrita

- Estágio inicial: fraqueza e alterações leves.
- Segundo estágio: náusea e vômito, que podem impedir comer ou beber.
- Terceiro estágio: febre intensa, perda rápida de saúde e exaustão.

### O que fazer

1. Considere a mordida e a evolução dos sinais ao avaliar o problema.
2. Procure o tratamento específico sem esperar o quadro se tornar crítico.
3. Para prevenção, consulte Rabivax antes da exposição.

| Item | Nível | Forma / função | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Rifampicin | 3 | Ampola | 300 s | 1,35 |
| Rabinoline | 2 | Ampola | 600 s | 0,8 |
| Rabinucoline | 3 | Injetor | 900 s | 1,46 |
| Rabivax | Não se aplica | Ampola / vacina | 14.400 s | 1,3 |

**Observação:** Rabivax é vacina, não um dos medicamentos de tratamento da tabela. O traço de nível na fonte foi apresentado como “Não se aplica”, sem inventar um nível para a vacina.


## 15. Dor

A intensidade da dor depende da gravidade do trauma. Analgésicos de nível correspondente ou superior reduzem os sintomas. Aliviar a dor não elimina, por si só, um sangramento, uma lesão interna ou uma infecção.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Codeína | 1 | Comprimido | 300 s | 0,2 |
| Analgin | 1 | Comprimido | 500 s | 0,15 |
| Nimesulide | 1 | Comprimido | 600 s | 0,25 |
| Paracetamol | 1 | Comprimido | 200 s | 0,45 |
| Ibuprofeno | 1 | Comprimido | 600 s | 0,35 |
| Nurofen | 1 | Comprimido | 350 s | 0,52 |
| Noopept | 1 | Comprimido | 380 s | 0,35 |
| Ketarol | 1 | Ampola | 1.200 s | 0,5 |
| Novacaine | 2 | Ampola | 1.200 s | 0,4 |
| Morphinocin | 3 | Ampola | 850 s | 0,52 |
| Hexobarbital | 3 | Ampola | 900 s | 0,65 |
| Reanimatal | 3 | Injetor | 240 s | 1,85 |
| Propital | 2 | Injetor | 180 s | 0,75 |
| Morfina | 3 | Injetor | 300 s | 0,75 |
| Promidol | 3 | Injetor | 600 s | 0,45 |

### O que fazer

1. Identifique o trauma ou condição que acompanha a dor e trate sua causa.
2. Escolha o analgésico pela forma e pelo nível do efeito de dor.
3. Observe a resposta e o risco de overdose ao usar outros medicamentos.

**Observação:** Ibuprofeno: nível 1 e 600 s para dor, mas nível 2 e 300 s na tabela de resfriado. Nurofen: nível 1 e 350 s para dor; nível 2 e 300 s para resfriado. Não unifique esses valores em uma tabela genérica.


## 16. Overdose

A overdose ocorre por excesso de medicamentos ou substâncias tóxicas. A sobrecarga diminui gradualmente conforme as toxinas são eliminadas, mas o quadro pode progredir e comprometer a sobrevivência do personagem.

### Os três estágios

- Primeiro: náusea e alucinações.
- Segundo: perda de consciência.
- Terceiro: deterioração crítica da saúde, com risco de morte.

### O que fazer

1. Considere o que o personagem tomou ao avaliar náusea, alucinação ou perda de consciência.
2. Evite acrescentar novas doses ou combinações sem necessidade.
3. Consulte o tratamento documentado com água e acompanhe a evolução.

| Tratamento | Item | Duração indicada | Overdose |
| --- | --- | --- | --- |
| Água | WaterBottle | 300 s | 0,0 |

### Como prevenir

Confira o valor de overdose de cada item antes de combiná-lo com outros. O número é um parâmetro do mod, não um número permitido de doses. Os valores de água e pomadas listadas como 0,0 não autorizam extrapolar esse comportamento para outros itens.

**Observação:** Os 300 s listados para água não são uma promessa de recuperação total em cinco minutos. As fontes não fornecem aqui uma fórmula universal de dose, limite ou intervalo seguro.


## 17. Sono e energéticos

### Sinais de sono

Com o indicador amarelo, surgem bocejos e piora da visão. No vermelho, o personagem pode perder a consciência por exaustão.

### Como descansar

1. Procure um lugar quente: perto de uma fogueira, dentro de casa, barraca ou saco de dormir.
2. Verifique frio, fome e doenças. Não é possível dormir congelando, com fome ou com doença grave de estágio 2 ou superior.
3. Use o gesto de deitar para iniciar o sono. Ficar apenas de bruços para se movimentar não é o mesmo gesto. No saco de dormir, a ação de uso inicia a postura deitada. Consulte o menu de gestos ou as ações do item; o atalho depende dos seus controles.
4. Acompanhe a recuperação. A documentação descreve recuperação rápida de saúde e sangue durante o sono, além de chance de recuperação de doença leve, como gripe de estágio 1.

### Energéticos

São itens de recuperação do estado de sono, não medicamentos tradicionais para uma infecção. A potência abaixo corresponde ao efeito de recuperação, e não ao nível de uma doença.

| Energético | Potência indicada | Tempo por 1 ml |
| --- | --- | --- |
| MadBull | 8 | 1,0 s |
| Gang | 6 | 1,0 s |
| Yaguar | 10 | 1,0 s |
| PrayBoy | 4 | 1,0 s |
| 6Energy | 8 | 0,8 s |

O código oficial identifica o tempo como valor por 1 ml consumido. Por isso, 1,0 s não significa que uma lata inteira tenha somente um segundo de efeito. O efeito total depende do volume consumido e das regras da versão em uso.

**Observação:** O energético não resolve automaticamente os motivos que impedem o sono, como frio, fome ou doença grave.


## 18. Saúde mental

Estresse extremo, ataques de zumbis, exposição prolongada a zonas PSI e consumo de carne humana podem prejudicar a saúde mental. Os efeitos incluem pânico, desorientação e alucinações.

### O que fazer

1. Identifique e reduza a exposição ao fator de estresse, quando possível.
2. Consulte os antidepressivos listados para estabilizar o estado mental.
3. Acompanhe a melhora sem esquecer o risco de overdose e outros problemas que possam causar sintomas parecidos.

| Medicamento | Nível | Forma | Duração | Overdose |
| --- | --- | --- | --- | --- |
| Adepress | 1 | Comprimido | 150 s | 0,2 |
| Agteminol | 1 | Comprimido | 120 s | 0,2 |
| Venlafaxine | 1 | Comprimido | 250 s | 0,3 |
| Actaparoxetine | 2 | Ampola | 400 s | 0,4 |
| Amitriptyline | 3 | Ampola | 600 s | 0,4 |
| Metralindole | 2 | Ampola | 300 s | 0,1 |
| Amfitalicyne | 3 | Injetor | 520 s | 0,6 |

### Atenção ao contexto

Alucinações também aparecem no primeiro estágio de overdose. Por isso, o sintoma isolado não determina automaticamente que um antidepressivo seja a solução. Considere a exposição à zona PSI e os medicamentos usados.

**Observação:** Saúde mental e sono são sistemas diferentes. Um energético não deve ser apresentado como tratamento da saúde mental.


## 19. Zona psíquica: PSI

A zona PSI causa efeitos psicoativos. Quanto mais perto do centro, maior a intensidade. A saúde mental diminui, e podem surgir pânico, alucinações e perda de controle do personagem.

### O que acontece no limite

Quando a saúde mental chega a zero, o personagem pode realizar ações imprevisíveis que resultam em morte. Acompanhar esse estado faz parte da sobrevivência na zona.

### Como se preparar e agir

1. Prepare a proteção antes de entrar.
2. Use o capacete PSI, quando disponível, e consulte os antidepressivos para estabilizar a saúde mental.
3. Acompanhe os efeitos durante a exposição. Se o estado piorar, reduza a exposição; aproximar-se do centro aumenta o efeito.
4. Cuide da recuperação do estado mental ao sair.

| Proteção | Identificador | Proteção padrão |
| --- | --- | --- |
| Capacete PSI | TerjeHeadgearPsiHelm | 95% |

A proteção padrão documentada é de 95%. Não é proteção total. Os valores e a intensidade da zona podem variar com a configuração do servidor.

**Observação:** O capacete reduz a exposição psíquica; os antidepressivos ajudam a estabilizar a mente. Nenhum deles deve ser interpretado como garantia de poder permanecer indefinidamente na zona.


## 20. Aplique o que aprendeu

### “Fiz curativo, mas continuo sangrando após um tiro.”

O curativo pode não ter resolvido o objeto ou a lesão interna. Consulte cirurgia. O hemostático reduz a perda, enquanto o tratamento da ferida cuida da causa.

### “A caixa do remédio tem o mesmo nome; posso usar qualquer forma?”

Confira a forma. Neirox em ampola e injetor têm durações e valores de overdose diferentes. Não transfira o valor de uma forma para a outra.

### “Estou vomitando. É sempre comida estragada?”

Não. Vômito aparece na intoxicação alimentar, na química e na raiva. Considere o que comeu, a exposição a gases e mordidas de animais. Náusea também pode ocorrer por overdose.

### “A visão piorou e comecei a bocejar.”

Consulte sono. Procure um local aquecido e confira se fome, frio ou doença grave estão impedindo o descanso.

### “Estou alucinando dentro de uma área PSI.”

Consulte proteção PSI e saúde mental. Verifique também o uso recente de medicamentos, porque overdose pode causar alucinações.

### “Usei analgésico. O problema acabou?”

Aliviar a dor não garante que a lesão ou doença foi tratada. Continue acompanhando feridas, sangue, infecção, sono e saúde mental.

**Observação:** Estas situações ensinam a consultar a condição correta. Não substituem os tratamentos e parâmetros apresentados em cada capítulo.


## 21. Identificadores dos itens

Os identificadores abaixo são nomes técnicos dos itens. Eles ajudam a evitar confusão entre formas ou nomes parecidos. Não são comandos nem instruções para usar o console.

| Nome usado no guia | Forma | Identificador |
| --- | --- | --- |
| Vaxicam | Ampola | TerjeAmpouleVaxicam |
| Zerivax | Ampola | TerjeAmpouleZerivax |
| Rabivax | Ampola | TerjeAmpouleRabivax |
| Tintura alcoólica | Desinfetante | DisinfectantAlcohol |
| Spray desinfetante | Desinfetante | DisinfectantSpray |
| Viprosal | Pomada | TerjeSalveViprosal |
| Capsicum | Pomada | TerjeSalveCapsicum |
| Finalgon | Pomada | TerjeSalveFinalgon |
| Noopept | Comprimido | TerjePillsNoopept |
| Neirox | Ampola | TerjeAmpouleNeirox |
| Neirox | Injetor | TerjeInjectorNeirox |
| Vikasol | Comprimido | TerjePillsVikasol |
| Erytromixelin | Injetor | TerjeInjectorErytromixelin |
| Irovit | Comprimido | TerjePillsIrovit |

Os nomes comuns foram traduzidos no texto: Codeine aparece como codeína; Ibuprofen, como ibuprofeno; Morphine, como morfina; Chelating Tablets, como comprimidos quelantes. Nomes de marca continuam reconhecíveis.

**Observação:** Esta relação preserva os identificadores que o PDF fornecia. Os medicamentos cujos identificadores não estavam no PDF continuam integralmente nas tabelas de tratamento, sem nomes técnicos inventados.


## 22. Identificadores: continuação

| Nome usado no guia | Forma | Identificador |
| --- | --- | --- |
| Sulfato de magnésio | Comprimido | TerjePillsMagnesiumSulfate |
| Eritropoetina | Ampola | TerjeAmpouleErythropoetin |
| Eritropoetina | Injetor | TerjeInjectorErythropoietin |
| Zivirol | Ampola | TerjeAmpouleZivirol |
| Zivirol | Injetor | TerjeInjectorZivirol |
| Água | Garrafa | WaterBottle |
| MadBull | Energético | TerjeDrinkMadBull |
| Gang | Energético | TerjeDrinkGang |
| Yaguar | Energético | TerjeDrinkYaguar |
| PrayBoy | Energético | TerjeDrinkPrayboy |
| 6Energy | Energético | TerjeDrink6Energy |
| Capacete PSI | Equipamento | TerjeHeadgearPsiHelm |

As duas grafias de eritropoetina nos identificadores são diferentes na própria referência: a ampola usa TerjeAmpouleErythropoetin; o injetor usa TerjeInjectorErythropoietin. Elas foram preservadas.

O espaçamento indevido de “Terje Ampoule Zivirol” no PDF foi normalizado para TerjeAmpouleZivirol, conforme a identificação do item na referência oficial.


## 23. Fontes e notas de edição

### Base principal

PDF fornecido pela usuária: TerjeMedicine_Guia_PTBR.docx (1).pdf, sete páginas. Todos os temas, medicamentos e parâmetros úteis foram contemplados, com reorganização das linhas deslocadas.

### Conferência com a fonte do mod

TerjeMedicine, projeto TerjeMods, de Terje Bruoygard. Documentação consultada em 05/11/2026. As correções e os acréscimos foram identificados no registro de revisão que acompanha o material editável.

[Documentação de medicina do projeto](https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md)

[Parâmetros dos energéticos](https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Drinks/config.cpp)

[Receita de enchimento da seringa](https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/Recipes/TerjeSyringeFill.c)

[Ação de uso do saco de dormir](https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/UserActionsComponent/Actions/ActionUseTerjeSleepingBag.c)

### O que foi corrigido ou esclarecido

- Zivirol e Zerivax reunidos em vírus zumbi; não apresentados como tratamento de sepse ou intoxicação alimentar.
- Topoisomerase mantida em sepse, com os 600 s que continuavam na página seguinte do original.
- Tempos diferentes por efeito preservados, como Amoxiclav, Topoisomerase, ibuprofeno e Nurofen.
- Tempos dos energéticos identificados por mililitro consumido.
- Incluídos o uso de seringa e os cuidados com suturas; as fontes consultadas não são uma validação do servidor.

### Créditos

Mod original e documentação: Terje Bruoygard / TerjeMods. Adaptação didática em português e organização visual para a comunidade Black Bear. O projeto informa licença Creative Commons Atribuição-NãoComercial 4.0 Internacional; esta é uma adaptação, sem vínculo de aprovação pelo autor do mod.

[Licença indicada pelo projeto](https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md)
