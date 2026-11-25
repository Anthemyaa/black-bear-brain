from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
from urllib.request import Request, urlopen
from zipfile import ZipFile, ZIP_DEFLATED
import json, hashlib, shutil

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'/'terjemedicine'
TMP=ROOT/'tmp'/'pdfs'/'terjemedicine'
OUT.mkdir(parents=True,exist_ok=True);TMP.mkdir(parents=True,exist_ok=True)
SOURCE=Path(r'C:\Users\Izabella Villar\Desktop\TerjeMedicine_Guia_PTBR.docx (1).pdf')
WIKI='https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md'
DRINKS='https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Drinks/config.cpp'
SYRINGE='https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/Recipes/TerjeSyringeFill.c'
SLEEP='https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Scripts/4_World/Classes/UserActionsComponent/Actions/ActionUseTerjeSleepingBag.c'
TABLES={}
def tab(key,headers,rows,source):
    TABLES[key]=dict(headers=headers,rows=rows,source=source)

tab('vacinas',['Vacina','Proteção','Duração','Overdose'],[
 ['Vaxicam','Resfriado / gripe','14.400 s (4 h)','0,8'],['Zerivax','Vírus zumbi','7.200 s (2 h)','1,5'],['Rabivax','Raiva','14.400 s (4 h)','1,3']], 'PDF p. 1; wiki oficial: vacinas e doenças')
tab('desinfeccao',['Produto','Identificador do item','Uso'],[
 ['Tintura alcoólica','DisinfectantAlcohol','Desinfecção'],['Spray desinfetante','DisinfectantSpray','Desinfecção']], 'PDF p. 1')
tab('hematomas',['Pomada','Duração','Overdose'],[
 ['Viprosal','300 s','0,0'],['Capsicum','400 s','0,0'],['Finalgon','600 s','0,0']], 'PDF p. 1')
tab('concussao',['Medicamento','Forma','Duração','Overdose'],[
 ['Noopept','Comprimido','380 s','0,35'],['Neirox','Ampola','600 s','0,6'],['Neirox','Injetor','500 s','0,3']], 'PDF p. 2')
tab('cirurgia',['Ferramenta ou kit','Volume','Órgão interno','Bala','Perfuração'],[
 ['Instrumento cirúrgico cerâmico','1','5% / 90 s','20% / 40 s','40% / 30 s'],
 ['Instrumento cirúrgico branco','1','5% / 90 s','20% / 40 s','40% / 30 s'],
 ['Kit cirúrgico de campo','5','20% / 40 s','50% / 25 s','70% / 20 s'],
 ['IFAK','10','30% / 40 s','60% / 30 s','80% / 20 s'],
 ['AFAK','20','30% / 40 s','60% / 30 s','80% / 20 s']], 'PDF pp. 1-2; coeficientes de eficácia convertidos em porcentagens')
tab('hemostasia',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Vikasol','1','Comprimido','300 s','0,15'],['Erytromixelin','3','Injetor','300 s','0,32']], 'PDF p. 2')
tab('sangue',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Irovit','1','Comprimido','120 s','0,3'],['Sulfato de magnésio','1','Comprimido','120 s','0,3'],
 ['Eritropoetina','1','Ampola','600 s','0,4'],['Eritropoetina','1','Injetor','900 s','0,4'],
 ['Erytromixelin','2','Injetor','300 s','0,32']], 'PDF p. 2')
tab('resfriado',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Tetraciclina','1','Comprimido','300 s','0,45'],['Paracetamol','1','Comprimido','200 s','0,45'],['Amibaktam','1','Comprimido','60 s','0,05'],
 ['Ibuprofeno','2','Comprimido','300 s','0,35'],['Nurofen','2','Comprimido','300 s','0,52'],['Amoxiclav','2','Comprimido','1.200 s','0,75'],
 ['Piperacilina','2','Comprimido','1.100 s','0,45'],['Ketarol','2','Ampola','1.200 s','0,5'],['Amoxivan','2','Ampola','900 s','0,3'],
 ['Topoisomerase','3','Injetor','900 s','0,65'],['Imipenem','3','Ampola','900 s','0,7'],['Flemoclav','3','Ampola','1.200 s','0,8'],['Amoxiclav','3','Injetor','1.800 s','0,6']], 'PDF p. 3')
tab('alimentar',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Carvão','1','Comprimido','300 s','0,01'],['Polysorb','1','Comprimido','300 s','0,05'],['Phthalazole','1','Comprimido','1.200 s','0,25'],
 ['Mesalazine','2','Comprimido','600 s','0,35'],['Comprimidos quelantes','2','Comprimido','600 s','0,6'],['Metoclopramid','2','Ampola','1.200 s','0,4'],
 ['Heptral','3','Ampola','600 s','0,6'],['Stomaproxidal','3','Injetor','900 s','0,68']], 'PDF p. 4; linha de Zivirol deslocada no original foi classificada em vírus zumbi')
tab('quimica',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Rombiopental','1','Comprimido','30 s','0,15'],['Neirocetal','2','Ampola','500 s','1,25'],['AntiChem','3','Injetor','180 s','1,1']], 'PDF p. 4')
tab('virus',['Item','Função','Forma','Duração','Overdose'],[
 ['Zivirol','Tratamento','Ampola','1.000 s','2,35'],['Zivirol','Tratamento','Injetor','1.200 s','2,5'],['Zerivax','Prevenção','Ampola','7.200 s','1,5']], 'PDF pp. 3-4; agrupamento conferido na wiki oficial')
tab('sepse',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Flemoclav','3','Ampola','1.200 s','0,8'],['Imipenem','3','Ampola','900 s','0,7'],['Amoxiclav','3','Injetor','300 s','0,6'],['Topoisomerase','3','Injetor','600 s','0,65']], 'PDF pp. 4-5; excluída associação indevida de Zivirol/Zerivax, preservados em vírus zumbi')
tab('raiva',['Item','Nível','Forma / função','Duração','Overdose'],[
 ['Rifampicin','3','Ampola','300 s','1,35'],['Rabinoline','2','Ampola','600 s','0,8'],['Rabinucoline','3','Injetor','900 s','1,46'],['Rabivax','Não se aplica','Ampola / vacina','14.400 s','1,3']], 'PDF p. 5')
tab('dor',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Codeína','1','Comprimido','300 s','0,2'],['Analgin','1','Comprimido','500 s','0,15'],['Nimesulide','1','Comprimido','600 s','0,25'],
 ['Paracetamol','1','Comprimido','200 s','0,45'],['Ibuprofeno','1','Comprimido','600 s','0,35'],['Nurofen','1','Comprimido','350 s','0,52'],['Noopept','1','Comprimido','380 s','0,35'],
 ['Ketarol','1','Ampola','1.200 s','0,5'],['Novacaine','2','Ampola','1.200 s','0,4'],['Morphinocin','3','Ampola','850 s','0,52'],['Hexobarbital','3','Ampola','900 s','0,65'],
 ['Reanimatal','3','Injetor','240 s','1,85'],['Propital','2','Injetor','180 s','0,75'],['Morfina','3','Injetor','300 s','0,75'],['Promidol','3','Injetor','600 s','0,45']], 'PDF p. 6; nomes próprios preservados, nomes comuns traduzidos')
tab('overdose',['Tratamento','Item','Duração indicada','Overdose'],[['Água','WaterBottle','300 s','0,0']], 'PDF p. 6')
tab('sono',['Energético','Potência indicada','Tempo por 1 ml'],[
 ['MadBull','8','1,0 s'],['Gang','6','1,0 s'],['Yaguar','10','1,0 s'],['PrayBoy','4','1,0 s'],['6Energy','8','0,8 s']], 'PDF p. 6; unidade por ml conferida em TerjeMedicine/Drinks/config.cpp')
tab('mental',['Medicamento','Nível','Forma','Duração','Overdose'],[
 ['Adepress','1','Comprimido','150 s','0,2'],['Agteminol','1','Comprimido','120 s','0,2'],['Venlafaxine','1','Comprimido','250 s','0,3'],
 ['Actaparoxetine','2','Ampola','400 s','0,4'],['Amitriptyline','3','Ampola','600 s','0,4'],['Metralindole','2','Ampola','300 s','0,1'],['Amfitalicyne','3','Injetor','520 s','0,6']], 'PDF p. 7')
tab('psi',['Proteção','Identificador','Proteção padrão'],[['Capacete PSI','TerjeHeadgearPsiHelm','95%']], 'PDF p. 7')

IDS=[
 ['Vaxicam','Ampola','TerjeAmpouleVaxicam'],['Zerivax','Ampola','TerjeAmpouleZerivax'],['Rabivax','Ampola','TerjeAmpouleRabivax'],
 ['Tintura alcoólica','Desinfetante','DisinfectantAlcohol'],['Spray desinfetante','Desinfetante','DisinfectantSpray'],
 ['Viprosal','Pomada','TerjeSalveViprosal'],['Capsicum','Pomada','TerjeSalveCapsicum'],['Finalgon','Pomada','TerjeSalveFinalgon'],
 ['Noopept','Comprimido','TerjePillsNoopept'],['Neirox','Ampola','TerjeAmpouleNeirox'],['Neirox','Injetor','TerjeInjectorNeirox'],
 ['Vikasol','Comprimido','TerjePillsVikasol'],['Erytromixelin','Injetor','TerjeInjectorErytromixelin'],['Irovit','Comprimido','TerjePillsIrovit'],
 ['Sulfato de magnésio','Comprimido','TerjePillsMagnesiumSulfate'],['Eritropoetina','Ampola','TerjeAmpouleErythropoetin'],['Eritropoetina','Injetor','TerjeInjectorErythropoietin'],
 ['Zivirol','Ampola','TerjeAmpouleZivirol'],['Zivirol','Injetor','TerjeInjectorZivirol'],['Água','Garrafa','WaterBottle'],
 ['MadBull','Energético','TerjeDrinkMadBull'],['Gang','Energético','TerjeDrinkGang'],['Yaguar','Energético','TerjeDrinkYaguar'],['PrayBoy','Energético','TerjeDrinkPrayboy'],['6Energy','Energético','TerjeDrink6Energy'],
 ['Capacete PSI','Equipamento','TerjeHeadgearPsiHelm']]

# Text and tables share one source of authoring data for the PDF and editable version.
PAGES=[]
def page(title,kicker,blocks):
    PAGES.append(dict(title=title,kicker=kicker,blocks=blocks))
def h(t): return ('h',t)
def p(t): return ('p',t)
def note(t): return ('note',t)
def steps(*items): return ('steps',list(items))
def bullets(*items): return ('bullets',list(items))
def table(k): return ('table',k)

page('TerjeMedicine','BLACK BEAR / GUIA DO JOGADOR',[
 p('Reconheça o problema. Escolha o tratamento. Acompanhe a recuperação.'),
 note('Tutorial em português para as mecânicas médicas do DayZ. Inclui prevenção, ferimentos, cirurgia, doenças, medicamentos, overdose, sono e proteção psíquica.'),
 h('Como o guia foi organizado'),
 p('Cada assunto apresenta o que causa o problema, como ele afeta o personagem e o que fazer. As tabelas mantêm nomes, formas de uso, níveis, durações e valores de overdose disponíveis na documentação.'),
 h('Leia antes de usar'),
 p('A base é o PDF fornecido, conferido com a documentação do TerjeMods. Os números são referências dessa documentação e podem mudar conforme a versão e a configuração do servidor. O guia não representa um teste da configuração atual do Black Bear.'),
 p('Os nomes comerciais e identificadores dos itens foram preservados para facilitar a identificação no jogo. Todo o texto explicativo está em português.'),
 h('Como consultar'),p('Comece pelo assunto relacionado ao problema do personagem. Use as tabelas para conferir o item exato, a forma e seus parâmetros. Os identificadores técnicos ficam no final para consulta, sem interromper as instruções de tratamento.'),
 p('Edição: 05/11/2026. Mod original: TerjeMedicine, de Terje Bruoygard / TerjeMods.')])

page('Por onde começar','CONSULTA / ENCONTRE O ASSUNTO',[
 h('Se o personagem está em dificuldade agora'),
 steps('Se há ferimento com sangramento, faça o curativo e consulte ferimentos e controle da perda de sangue. Se o sangramento continua após tiro ou facada, confira a necessidade de cirurgia.',
 'Se há doença, identifique o contexto: frio, alimento ou água suspeitos, gás tóxico, contato com zumbis, ferida contaminada ou mordida de animal. Um sintoma isolado não identifica a doença com segurança.',
 'Se o problema é exaustão ou alteração mental, consulte sono, saúde mental e zona PSI. Verifique também a possibilidade de overdose ao avaliar náusea ou alucinações.'),
 ('toc',None),
 note('A consulta rápida aponta o capítulo. O tratamento completo e suas limitações estão no respectivo assunto.')])

page('Como ler os tratamentos','FUNDAMENTOS / NÍVEL, TEMPO E OVERDOSE',[
 h('Estágio da doença e nível do medicamento são coisas diferentes'),
 p('Estágio descreve a evolução da condição. Nível descreve a potência do medicamento para determinado efeito. Para resfriado/pneumonia e dor, a documentação orienta usar medicamento de nível correspondente ou superior. Não transforme isso numa regra automática para todo efeito do mod.'),
 p('Um mesmo item pode ter níveis e tempos diferentes conforme o efeito. Erytromixelin aparece no nível 3 para hemostasia e no nível 2 para regeneração de sangue. Consulte a tabela do problema que está tratando.'),
 h('O que significa duração'),p('É o tempo de ação listado para aquele efeito. Não significa cura instantânea, tempo de incubação nem intervalo obrigatório entre doses. O tempo necessário para se recuperar depende da condição e da configuração.'),
 p('Conversões úteis: 120 s = 2 min; 300 s = 5 min; 600 s = 10 min; 900 s = 15 min; 1.200 s = 20 min; 1.800 s = 30 min; 7.200 s = 2 h; 14.400 s = 4 h.'),
 h('O que significa overdose'),p('É o valor de sobrecarga indicado pelo mod para o item. Não é uma porcentagem de risco, uma quantidade em miligramas ou uma autorização para calcular um número seguro de doses. A documentação fornecida não fixa um limite universal de combinações.'),
 h('Forma do item importa'),p('Comprimido, ampola e injetor podem ter parâmetros diferentes mesmo com o mesmo nome. Exemplo: Neirox em ampola dura 600 s; em injetor, 500 s. A eritropoetina também difere entre as duas formas.'),
 note('Escolha pelo problema, nível e forma. Não use apenas o nome do medicamento como referência.')])

page('Como administrar os itens','PREPARO / MEDICAMENTOS E HIGIENE',[
 h('Comprimidos'),p('São os medicamentos em forma de pílula ou comprimido. A wiki descreve embalagens com dez comprimidos e permite combinar embalagens do mesmo tipo. Confira o nome e o efeito na tabela correspondente antes de usar. A forma em comprimido não garante que o item seja suficiente para uma condição avançada.'),
 h('Ampolas: precisam de seringa'),
 steps('Tenha a ampola correta e uma seringa vazia, em condições de uso e desinfetada.',
 'Combine a seringa vazia com a ampola e conclua a ação de encher.',
 'Use a seringa carregada para administrar o medicamento ao personagem. A ação de injetar em si próprio está prevista no mod; os atalhos dependem dos controles do jogo.',
 'Após a aplicação, a seringa fica vazia e contaminada. Desinfete antes de reutilizar. A documentação descreve álcool ou fervura em uma panela com água sobre o fogo.'),
 h('Injetores'),p('O medicamento já vem no aplicador. Não é necessária uma seringa separada. Os injetores são de uso único.'),
 h('Desinfecção antes de tratar'),p('Desinfete os materiais médicos contaminados e as mãos antes de procedimentos, especialmente cirurgias. Mexer em feridas com as mãos sujas aumenta o risco de sepse.'),table('desinfeccao'),
 note('A seringa usada fica contaminada. Desinfete-a antes de preparar outra aplicação.')])

page('Vacinas e prevenção','PREVENÇÃO / PROTEJA ANTES DA EXPOSIÇÃO',[
 p('As vacinas são prevenção: reduzem o risco de infecção durante o período de proteção. A vacina indicada para uma doença não deve ser confundida com o medicamento usado para tratar uma infecção já instalada.'),table('vacinas'),
 h('O que fazer'),steps('Identifique o risco da atividade: frio prolongado, contato com zumbis ou animais que possam transmitir raiva.',
 'Confira a vacina adequada. As três vacinas listadas são ampolas; prepare a seringa e siga a higiene descrita no capítulo anterior.',
 'Acompanhe o tempo de proteção e a necessidade de revacinação. Considere também o valor de overdose do item.'),
 h('Prevenção continua necessária'),bullets('Evite frio prolongado.', 'Evite comida estragada ou mal cozida, frutas podres, cogumelos venenosos e água suja.', 'Reduza o contato próximo com zumbis e proteja os ferimentos de contaminação.', 'Use a proteção adequada para áreas PSI.'),
 note('Vaxicam: resfriado/gripe. Zerivax: vírus zumbi. Rabivax: raiva. A proteção documentada não é uma promessa de imunidade absoluta em toda configuração.')])

page('Hematomas e concussão','FERIMENTOS / PANCADAS E IMPACTOS',[
 h('Hematomas'),p('Podem surgir após golpes de zumbis ou armas contundentes. Muitos hematomas podem reduzir a saúde. Eles desaparecem naturalmente; as pomadas aceleram a recuperação. A proteção balística pode impedir uma perfuração e ainda assim deixar um hematoma.'),table('hematomas'),
 h('Concussão'),p('Pode ocorrer após pancada forte na cabeça, explosão próxima ou impacto de munição de baixo calibre em capacete balístico. Os sintomas descritos são dor de cabeça, tontura, coordenação instável e visão borrada.'),
 p('Reconheça o contexto do impacto e consulte a forma correta do medicamento. A documentação do mod também descreve recuperação gradual com o tempo.'),table('concussao'),
 note('Pomada para hematoma e tratamento da concussão têm funções diferentes. Não atribua automaticamente visão borrada a uma única causa: o guia também a relaciona à falta de sono.')])

page('Tiro, facada e cirurgia','FERIMENTOS / CURATIVO E TRATAMENTO INTERNO',[
 p('Tiros e ferimentos perfurantes podem causar sangramento. O curativo é a primeira medida. A documentação descreve bandagens hemostáticas como mais eficazes que bandagens comuns ou pano. Mesmo depois do curativo, pode continuar existindo sangramento leve até a retirada do objeto por cirurgia. Lesões em órgãos internos são mais difíceis de tratar.'),
 h('Sequência de atendimento'),steps('Faça o curativo no ferimento.', 'Se a perda de sangue continua após tiro ou facada, avalie a necessidade de cirurgia e use a ferramenta ou kit correspondente.', 'Antes do procedimento, desinfete as mãos e os materiais contaminados.', 'Após a cirurgia, acompanhe o resultado e cuide da higiene das suturas. A documentação orienta desinfetá-las regularmente para reduzir o risco de sepse.'),
 h('Chance de sucesso / tempo do procedimento'),table('cirurgia'),
 p('A fonte apresenta eficácia como coeficiente: 0,05 = 5%; 0,2 = 20%; 0,3 = 30%; 0,4 = 40%; 0,5 = 50%; 0,6 = 60%; 0,7 = 70%; 0,8 = 80%. A tabela acima mantém esses valores em porcentagem.'),
 p('“Volume” é o parâmetro listado para cada ferramenta ou kit. A documentação fornecida não define ali uma unidade; não leia esse número como mililitros nem como garantia de uma quantidade de curas.'),
 note('Tempo curto não garante sucesso. Por exemplo, o IFAK tem 60% / 30 s para bala e 30% / 40 s para órgão interno. A coluna depende do tipo de lesão.')])

page('Perda e recuperação de sangue','SANGUE / DOIS EFEITOS DIFERENTES',[
 h('Hemostasia: reduzir a perda'),p('O tratamento hemostático diminui a velocidade da perda de sangue e dá tempo para tratar a lesão. Ele não substitui o curativo nem a cirurgia quando ela é necessária.'),table('hemostasia'),
 h('Hematopoiese: acelerar a regeneração'),p('A regeneração repõe sangue ao longo do tempo. Os itens abaixo aceleram esse processo; sua função é diferente da redução do sangramento.'),table('sangue'),
 h('Como usar essa diferença'),steps('Trate a origem do sangramento.', 'Use a tabela de hemostasia para o efeito de reduzir a perda de sangue.', 'Use a tabela de regeneração para apoiar a recuperação do sangue perdido e acompanhe o estado do personagem.'),
 note('Erytromixelin aparece nas duas tabelas porque possui dois efeitos documentados. Isso não é uma orientação para aplicar duas doses em sequência.')])

page('Resfriado, gripe e pneumonia','DOENÇAS / EXPOSIÇÃO AO FRIO',[
 p('Frio prolongado pode causar resfriado ou gripe. Sem tratamento, o quadro pode evoluir para pneumonia, que reduz a saúde lentamente.'),
 h('O que fazer'),steps('Reduza a exposição ao frio e procure um local aquecido.', 'Confira a evolução da doença. Para o tratamento descrito, use medicamento de nível correspondente ou superior.', 'Acompanhe a recuperação. A documentação admite mais de uma dose ao longo do tratamento, mas não determina aqui um intervalo universal para repetir ou combinar itens.'),
 table('resfriado'),
 p('A prevenção disponível nesta documentação é a vacina Vaxicam: 14.400 s, ou 4 h. Vacina e tratamento são funções distintas.'),
 note('Esta é a tabela de efeitos do mod. Os nomes e níveis são dados do jogo; não substitua seus valores por uma classificação de medicamentos do mundo real.')])

page('Intoxicação alimentar','DOENÇAS / ALIMENTOS, ÁGUA E INGESTÃO',[
 h('Causas e consequências'),p('Pode ocorrer após comida estragada ou mal cozida, frutas podres, cogumelos venenosos, água suja ou ingestão de substâncias como gasolina. Náusea e vômito podem levar à desidratação e à perda de saúde.'),
 h('O que fazer'),steps('Interrompa o consumo da fonte suspeita.', 'Acompanhe a hidratação e os sintomas. A documentação do mod também orienta beber água no tratamento; água suja aparece entre as causas do problema.', 'Consulte o tratamento específico abaixo, observando nível, forma e valor de overdose.'),table('alimentar'),
 note('Zivirol é o tratamento listado para o vírus zumbi. Para intoxicação alimentar, consulte os itens específicos desta tabela.')])

page('Intoxicação química','DOENÇAS / GASES TÓXICOS',[
 h('Como reconhecer o contexto'),p('É associada à inalação de gases tóxicos. Pode começar com tosse, evoluir para náusea e vômito e provocar perda severa de saúde.'),
 h('O que fazer'),steps('Saia da exposição ao gás e procure uma área segura.', 'Não trate o caso como intoxicação alimentar apenas porque há vômito: a origem por inalação de gás é diferente.', 'Consulte os medicamentos próprios para intoxicação química e acompanhe a evolução do personagem.'),table('quimica'),
 h('O que conferir no item'),p('Neirocetal é apresentado como ampola; precisa de seringa. AntiChem é injetor. O nome e o formato são parte da escolha, além do nível e da duração.'),
 note('Vômito pode ocorrer tanto na intoxicação alimentar quanto na química. A exposição a gás e a ingestão de alimento suspeito são contextos diferentes para reconhecer o problema.')])

page('Vírus zumbi','INFECÇÕES / CONTATO COM ZUMBIS',[
 p('A transmissão descrita ocorre por gotículas e fluidos corporais. Existe pequena chance durante combate próximo, com risco maior quando o zumbi causa ferimentos. Máscaras e armaduras podem reduzir esse risco.'),
 h('Tempo para agir'),p('A documentação descreve incubação longa, com mais de uma hora para procurar o antídoto. Esse intervalo é referência do material, não uma garantia para ignorar os sintomas ou uma contagem testada no servidor. No estágio terminal, a saúde passa a cair rapidamente.'),
 h('O que fazer'),steps('Após uma exposição suspeita, acompanhe o personagem e procure o tratamento específico.', 'Use a forma de Zivirol disponível conforme a tabela; ampola e injetor têm tempos e valores de overdose diferentes.', 'Para prevenção antes da exposição, consulte a vacina Zerivax.'),table('virus'),
 h('Prevenção e tratamento'),p('Zivirol é o tratamento listado. Zerivax é a vacina. Não troque as funções apenas porque os nomes começam de forma parecida.'),
 note('Após ferimentos causados por zumbis, também há risco de contaminação da ferida. O tratamento do vírus zumbi e o de sepse estão em capítulos diferentes.')])

page('Sepse','INFECÇÕES / CONTAMINAÇÃO DA FERIDA',[
 p('Pode surgir quando uma infecção entra numa ferida aberta, como após arranhões de zumbis, facadas ou tiros. O risco aumenta ao manipular o ferimento com mãos sujas. Sem tratamento, a saúde pode piorar com o tempo.'),
 h('O que fazer'),steps('Cuide da higiene das mãos e dos materiais usados na ferida.', 'Se houver cirurgia, mantenha o cuidado posterior com as suturas.', 'Consulte os tratamentos de sepse abaixo. Não use automaticamente a tabela de pneumonia ou do vírus zumbi.'),table('sepse'),
 h('O tempo depende do efeito'),p('Amoxiclav em injetor aparece com 300 s para sepse e 1.800 s para resfriado/pneumonia. Topoisomerase em injetor aparece com 600 s para sepse e 900 s para resfriado/pneumonia. Os valores diferentes foram preservados.'),
 note('Higiene da ferida, tratamento da infecção e controle da perda de sangue são cuidados diferentes. Confira o que continua afetando o personagem após cada procedimento.')])

page('Raiva','INFECÇÕES / MORDIDA DE ANIMAL',[
 p('É transmitida por mordidas de animais infectados, como lobos. A progressão é gradual, e os primeiros sinais podem ser leves.'),
 h('Progressão descrita'),bullets('Estágio inicial: fraqueza e alterações leves.', 'Segundo estágio: náusea e vômito, que podem impedir comer ou beber.', 'Terceiro estágio: febre intensa, perda rápida de saúde e exaustão.'),
 h('O que fazer'),steps('Considere a mordida e a evolução dos sinais ao avaliar o problema.', 'Procure o tratamento específico sem esperar o quadro se tornar crítico.', 'Para prevenção, consulte Rabivax antes da exposição.'),table('raiva'),
 note('Rabivax é vacina, não um dos medicamentos de tratamento da tabela. O traço de nível na fonte foi apresentado como “Não se aplica”, sem inventar um nível para a vacina.')])

page('Dor','SINTOMAS / ALÍVIO E CAUSA DO TRAUMA',[
 p('A intensidade da dor depende da gravidade do trauma. Analgésicos de nível correspondente ou superior reduzem os sintomas. Aliviar a dor não elimina, por si só, um sangramento, uma lesão interna ou uma infecção.'),table('dor'),
 h('O que fazer'),steps('Identifique o trauma ou condição que acompanha a dor e trate sua causa.', 'Escolha o analgésico pela forma e pelo nível do efeito de dor.', 'Observe a resposta e o risco de overdose ao usar outros medicamentos.'),
 note('Ibuprofeno: nível 1 e 600 s para dor, mas nível 2 e 300 s na tabela de resfriado. Nurofen: nível 1 e 350 s para dor; nível 2 e 300 s para resfriado. Não unifique esses valores em uma tabela genérica.')])

page('Overdose','SINTOMAS / EXCESSO DE MEDICAMENTOS',[
 p('A overdose ocorre por excesso de medicamentos ou substâncias tóxicas. A sobrecarga diminui gradualmente conforme as toxinas são eliminadas, mas o quadro pode progredir e comprometer a sobrevivência do personagem.'),
 h('Os três estágios'),bullets('Primeiro: náusea e alucinações.', 'Segundo: perda de consciência.', 'Terceiro: deterioração crítica da saúde, com risco de morte.'),
 h('O que fazer'),steps('Considere o que o personagem tomou ao avaliar náusea, alucinação ou perda de consciência.', 'Evite acrescentar novas doses ou combinações sem necessidade.', 'Consulte o tratamento documentado com água e acompanhe a evolução.'),table('overdose'),
 h('Como prevenir'),p('Confira o valor de overdose de cada item antes de combiná-lo com outros. O número é um parâmetro do mod, não um número permitido de doses. Os valores de água e pomadas listadas como 0,0 não autorizam extrapolar esse comportamento para outros itens.'),
 note('Os 300 s listados para água não são uma promessa de recuperação total em cinco minutos. As fontes não fornecem aqui uma fórmula universal de dose, limite ou intervalo seguro.')])

page('Sono e energéticos','RECUPERAÇÃO / EVITE A EXAUSTÃO',[
 h('Sinais de sono'),p('Com o indicador amarelo, surgem bocejos e piora da visão. No vermelho, o personagem pode perder a consciência por exaustão.'),
 h('Como descansar'),steps('Procure um lugar quente: perto de uma fogueira, dentro de casa, barraca ou saco de dormir.', 'Verifique frio, fome e doenças. Não é possível dormir congelando, com fome ou com doença grave de estágio 2 ou superior.', 'Use o gesto de deitar para iniciar o sono. Ficar apenas de bruços para se movimentar não é o mesmo gesto. No saco de dormir, a ação de uso inicia a postura deitada. Consulte o menu de gestos ou as ações do item; o atalho depende dos seus controles.', 'Acompanhe a recuperação. A documentação descreve recuperação rápida de saúde e sangue durante o sono, além de chance de recuperação de doença leve, como gripe de estágio 1.'),
 h('Energéticos'),p('São itens de recuperação do estado de sono, não medicamentos tradicionais para uma infecção. A potência abaixo corresponde ao efeito de recuperação, e não ao nível de uma doença.'),table('sono'),
 p('O código oficial identifica o tempo como valor por 1 ml consumido. Por isso, 1,0 s não significa que uma lata inteira tenha somente um segundo de efeito. O efeito total depende do volume consumido e das regras da versão em uso.'),
 note('O energético não resolve automaticamente os motivos que impedem o sono, como frio, fome ou doença grave.')])

page('Saúde mental','ESTADO DO PERSONAGEM / ESTRESSE E ALUCINAÇÕES',[
 p('Estresse extremo, ataques de zumbis, exposição prolongada a zonas PSI e consumo de carne humana podem prejudicar a saúde mental. Os efeitos incluem pânico, desorientação e alucinações.'),
 h('O que fazer'),steps('Identifique e reduza a exposição ao fator de estresse, quando possível.', 'Consulte os antidepressivos listados para estabilizar o estado mental.', 'Acompanhe a melhora sem esquecer o risco de overdose e outros problemas que possam causar sintomas parecidos.'),table('mental'),
 h('Atenção ao contexto'),p('Alucinações também aparecem no primeiro estágio de overdose. Por isso, o sintoma isolado não determina automaticamente que um antidepressivo seja a solução. Considere a exposição à zona PSI e os medicamentos usados.'),
 note('Saúde mental e sono são sistemas diferentes. Um energético não deve ser apresentado como tratamento da saúde mental.')])

page('Zona psíquica: PSI','PROTEÇÃO / SAÚDE MENTAL E EXPOSIÇÃO',[
 p('A zona PSI causa efeitos psicoativos. Quanto mais perto do centro, maior a intensidade. A saúde mental diminui, e podem surgir pânico, alucinações e perda de controle do personagem.'),
 h('O que acontece no limite'),p('Quando a saúde mental chega a zero, o personagem pode realizar ações imprevisíveis que resultam em morte. Acompanhar esse estado faz parte da sobrevivência na zona.'),
 h('Como se preparar e agir'),steps('Prepare a proteção antes de entrar.', 'Use o capacete PSI, quando disponível, e consulte os antidepressivos para estabilizar a saúde mental.', 'Acompanhe os efeitos durante a exposição. Se o estado piorar, reduza a exposição; aproximar-se do centro aumenta o efeito.', 'Cuide da recuperação do estado mental ao sair.'),table('psi'),
 p('A proteção padrão documentada é de 95%. Não é proteção total. Os valores e a intensidade da zona podem variar com a configuração do servidor.'),
 note('O capacete reduz a exposição psíquica; os antidepressivos ajudam a estabilizar a mente. Nenhum deles deve ser interpretado como garantia de poder permanecer indefinidamente na zona.')])

page('Aplique o que aprendeu','PRÁTICA / SITUAÇÕES COMUNS',[
 h('“Fiz curativo, mas continuo sangrando após um tiro.”'),p('O curativo pode não ter resolvido o objeto ou a lesão interna. Consulte cirurgia. O hemostático reduz a perda, enquanto o tratamento da ferida cuida da causa.'),
 h('“A caixa do remédio tem o mesmo nome; posso usar qualquer forma?”'),p('Confira a forma. Neirox em ampola e injetor têm durações e valores de overdose diferentes. Não transfira o valor de uma forma para a outra.'),
 h('“Estou vomitando. É sempre comida estragada?”'),p('Não. Vômito aparece na intoxicação alimentar, na química e na raiva. Considere o que comeu, a exposição a gases e mordidas de animais. Náusea também pode ocorrer por overdose.'),
 h('“A visão piorou e comecei a bocejar.”'),p('Consulte sono. Procure um local aquecido e confira se fome, frio ou doença grave estão impedindo o descanso.'),
 h('“Estou alucinando dentro de uma área PSI.”'),p('Consulte proteção PSI e saúde mental. Verifique também o uso recente de medicamentos, porque overdose pode causar alucinações.'),
 h('“Usei analgésico. O problema acabou?”'),p('Aliviar a dor não garante que a lesão ou doença foi tratada. Continue acompanhando feridas, sangue, infecção, sono e saúde mental.'),
 note('Estas situações ensinam a consultar a condição correta. Não substituem os tratamentos e parâmetros apresentados em cada capítulo.')])

tab('ids1',['Nome usado no guia','Forma','Identificador'],IDS[:14],'Identificadores presentes no PDF fornecido; grafia técnica preservada')
tab('ids2',['Nome usado no guia','Forma','Identificador'],IDS[14:],'Identificadores presentes no PDF fornecido; grafia técnica preservada')
page('Identificadores dos itens','CONSULTA / NOMES PRESERVADOS',[
 p('Os identificadores abaixo são nomes técnicos dos itens. Eles ajudam a evitar confusão entre formas ou nomes parecidos. Não são comandos nem instruções para usar o console.'),table('ids1'),
 p('Os nomes comuns foram traduzidos no texto: Codeine aparece como codeína; Ibuprofen, como ibuprofeno; Morphine, como morfina; Chelating Tablets, como comprimidos quelantes. Nomes de marca continuam reconhecíveis.'),
 note('Esta relação preserva os identificadores que o PDF fornecia. Os medicamentos cujos identificadores não estavam no PDF continuam integralmente nas tabelas de tratamento, sem nomes técnicos inventados.')])
page('Identificadores: continuação','CONSULTA / NOMES PRESERVADOS',[
 table('ids2'),p('As duas grafias de eritropoetina nos identificadores são diferentes na própria referência: a ampola usa TerjeAmpouleErythropoetin; o injetor usa TerjeInjectorErythropoietin. Elas foram preservadas.'),
 p('O espaçamento indevido de “Terje Ampoule Zivirol” no PDF foi normalizado para TerjeAmpouleZivirol, conforme a identificação do item na referência oficial.')])

page('Fontes e notas de edição','REFERÊNCIAS / EDIÇÃO DE 05.11.2026',[
 h('Base principal'),p('PDF fornecido pela usuária: TerjeMedicine_Guia_PTBR.docx (1).pdf, sete páginas. Todos os temas, medicamentos e parâmetros úteis foram contemplados, com reorganização das linhas deslocadas.'),
 h('Conferência com a fonte do mod'),p('TerjeMedicine, projeto TerjeMods, de Terje Bruoygard. Documentação consultada em 05/11/2026. As correções e os acréscimos foram identificados no registro de revisão que acompanha o material editável.'),
 ('link',('Documentação de medicina do projeto',WIKI)),
 ('link',('Parâmetros dos energéticos',DRINKS)),
 ('link',('Receita de enchimento da seringa',SYRINGE)),
 ('link',('Ação de uso do saco de dormir',SLEEP)),
 h('O que foi corrigido ou esclarecido'),bullets('Zivirol e Zerivax reunidos em vírus zumbi; não apresentados como tratamento de sepse ou intoxicação alimentar.', 'Topoisomerase mantida em sepse, com os 600 s que continuavam na página seguinte do original.', 'Tempos diferentes por efeito preservados, como Amoxiclav, Topoisomerase, ibuprofeno e Nurofen.', 'Tempos dos energéticos identificados por mililitro consumido.', 'Incluídos o uso de seringa e os cuidados com suturas; as fontes consultadas não são uma validação do servidor.'),
 h('Créditos'),p('Mod original e documentação: Terje Bruoygard / TerjeMods. Adaptação didática em português e organização visual para a comunidade Black Bear. O projeto informa licença Creative Commons Atribuição-NãoComercial 4.0 Internacional; esta é uma adaptação, sem vínculo de aprovação pelo autor do mod.'),
 ('link',('Licença indicada pelo projeto','https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md'))])

# Authoring assets: existing approved font files, no new game images.
for key,file in [('Corpo','Inter-Regular.ttf'),('Forte','Inter-SemiBold.ttf'),('Titulo','Inter-ExtraBold.ttf')]:
    pdfmetrics.registerFont(TTFont(key,str(ROOT/'output'/'briefings_black'/'fontes'/file)))
BG=colors.HexColor('#F1EFE6');INK=colors.HexColor('#202522');ACC=colors.HexColor('#D95527');LINE=colors.HexColor('#CAC8BD')
styles={
 'title':ParagraphStyle('title',fontName='Titulo',fontSize=27,leading=31,textColor=INK,spaceAfter=12),
 'h':ParagraphStyle('h',fontName='Forte',fontSize=12.1,leading=16,textColor=INK,spaceBefore=8,spaceAfter=5),
 'p':ParagraphStyle('p',fontName='Corpo',fontSize=10.5,leading=15,textColor=INK,spaceAfter=7),
 'small':ParagraphStyle('small',fontName='Corpo',fontSize=8.9,leading=12.4,textColor=INK,spaceAfter=5),
 'label':ParagraphStyle('label',fontName='Forte',fontSize=9,leading=12.5,textColor=INK,spaceAfter=7),
 'cell':ParagraphStyle('cell',fontName='Corpo',fontSize=9.1,leading=12,textColor=INK),
 'th':ParagraphStyle('th',fontName='Forte',fontSize=9,leading=11.8,textColor=INK),
}
WIDTH,HEIGHT=595.2756,841.8898;CONTENT=499.2756
def para(t,kind='p'):
    return Paragraph(escape(t).replace('\n','<br/>'),styles[kind])
def table_flow(key):
    data=TABLES[key];n=len(data['headers'])
    if key=='cirurgia': widths=[160,52,101,86,100.2756]
    elif key.startswith('ids'): widths=[136,78,285.2756]
    elif key=='desinfeccao': widths=[130,232,137.2756]
    elif key=='virus': widths=[96,114,89,100,100.2756]
    elif key=='raiva': widths=[125,78,115,91,90.2756]
    elif key=='psi': widths=[124,251,124.2756]
    elif n==5: widths=[148,49,93,108,101.2756]
    elif n==4: widths=[156,148,108,87.2756]
    else: widths=[207,146,146.2756]
    assert abs(sum(widths)-CONTENT)<.01
    rows=[[para(c,'th') for c in data['headers']]]+[[para(c,'cell') for c in row] for row in data['rows']]
    t=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E4DECF')),('ROWBACKGROUNDS',(0,1),(-1,-1),[BG,colors.HexColor('#EBE8DE')]),('LINEBELOW',(0,0),(-1,0),.9,INK),('LINEBELOW',(0,1),(-1,-1),.3,LINE),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t
def box(text):
    t=Table([[para(text,'small')]],colWidths=[CONTENT]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#E9E2D3')),('LINEBEFORE',(0,0),(0,-1),2,ACC),('LEFTPADDING',(0,0),(-1,-1),11),('RIGHTPADDING',(0,0),(-1,-1),11),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),5)]));return t

story=[];md=['# TerjeMedicine - tutorial completo em português','\nEdição: 05/11/2026. Comunidade Black Bear.\n']
for idx,pg in enumerate(PAGES,1):
    story.extend([para(pg['kicker'],'label'),para(pg['title'],'title')]);md.append(f"\n## {idx:02d}. {pg['title']}\n")
    for typ,data in pg['blocks']:
        if typ in ('p','h'):
            story.append(para(data,typ));md.append(('### ' if typ=='h' else '')+data+'\n')
        elif typ=='note':
            story.extend([Spacer(1,5),box(data),Spacer(1,6)]);md.append('**Observação:** '+data+'\n')
        elif typ in ('steps','bullets'):
            for j,item in enumerate(data,1):
                prefix=f'{j}. ' if typ=='steps' else '• '
                story.append(para(prefix+item));md.append((f'{j}. ' if typ=='steps' else '- ')+item)
            md.append('')
        elif typ=='table':
            story.extend([Spacer(1,4),table_flow(data),Spacer(1,9)])
            tb=TABLES[data];md.extend(['| '+' | '.join(tb['headers'])+' |','| '+' | '.join(['---']*len(tb['headers']))+' |'])
            md.extend('| '+' | '.join(row)+' |' for row in tb['rows']);md.append('')
        elif typ=='toc':
            rows=[[para('Assunto','th'),para('Página','th')]]
            for page_num,toc_pg in enumerate(PAGES[2:],3):
                rows.append([para(toc_pg['title'],'cell'),para(str(page_num),'cell')])
            toc=Table(rows,colWidths=[449.2756,50],hAlign='LEFT');toc.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),.3,LINE),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('VALIGN',(0,0),(-1,-1),'TOP')]))
            story.extend([toc,Spacer(1,8)])
            md.extend(f"- Página {n}: {d['title']}" for n,d in enumerate(PAGES[2:],3));md.append('')
        elif typ=='link':
            title,url=data
            story.append(Paragraph(f'<link href="{escape(url)}" color="#202522"><u>{escape(title)}</u></link>',styles['small']))
            md.append(f'[{title}]({url})\n')
    if idx<len(PAGES):story.append(PageBreak())

def frame(c,doc):
    c.saveState();c.setFillColor(BG);c.rect(0,0,WIDTH,HEIGHT,fill=1,stroke=0);c.setFillColor(INK)
    c.setFont('Forte',8);c.drawString(48,HEIGHT-32,'BLACK BEAR  /  TERJEMEDICINE');c.setStrokeColor(INK);c.setLineWidth(.5);c.line(48,HEIGHT-40,WIDTH-48,HEIGHT-40)
    c.setFont('Corpo',8);c.drawString(48,26,'GUIA DO JOGADOR  /  05.11.2026');c.drawRightString(WIDTH-48,26,str(doc.page));c.restoreState()
pdf=OUT/'Black_Bear_TerjeMedicine_Tutorial_PTBR.pdf'
doc=SimpleDocTemplate(str(pdf),pagesize=(WIDTH,HEIGHT),leftMargin=48,rightMargin=48,topMargin=62,bottomMargin=47,title='TerjeMedicine - tutorial completo em português',author='Black Bear / adaptação didática com crédito a TerjeMods')
doc.build(story,onFirstPage=frame,onLaterPages=frame)
(OUT/'Black_Bear_TerjeMedicine_Tutorial_PTBR.md').write_text('\n'.join(md),encoding='utf-8')
(OUT/'dados_tutorial.json').write_text(json.dumps(dict(pages=PAGES,tables=TABLES),ensure_ascii=False,indent=2),encoding='utf-8')

audit='''# Registro de cobertura e revisão - TerjeMedicine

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
'''
(OUT/'Registro_de_cobertura_e_revisao.md').write_text(audit,encoding='utf-8')
readme='''# TerjeMedicine - arquivos para leitura e continuidade

- Black_Bear_TerjeMedicine_Tutorial_PTBR.pdf: tutorial completo para leitura, com a identidade da série.
- Black_Bear_TerjeMedicine_Tutorial_PTBR.md: texto integral editável, com todas as tabelas.
- Registro_de_cobertura_e_revisao.md: cobertura da fonte, correções e limites.
- Identidade_visual_da_serie.md: identidade aprovada aplicada ao material de TerjeMedicine.

Para futura diagramação pelo Black: manter capa de 1080 x 1080 px e páginas de 1080 x 1350 px. Usar Inter e a paleta da série. Dividir capítulos e tabelas em quantas páginas forem necessárias; não reduzir a letra nem cortar uma linha de medicamento para caber em um número fixo de imagens. As tabelas completas fazem parte do tutorial. O PDF atual é de leitura, em A4, e não um conjunto de imagens de publicação no Discord.

Todo o texto explicativo está em português. Nomes próprios de itens e identificadores técnicos permanecem como dados de identificação. Nenhuma nova imagem final foi produzida e nada foi publicado no Discord.
'''
(OUT/'LEIA_PRIMEIRO.md').write_text(readme,encoding='utf-8')
identity='''# Identidade visual - TerjeMedicine / Black Bear

Aplicação em 05/11/2026 da identidade da série aprovada em 14/10/2026. Não substitui uma marca oficial pré-existente do servidor.

## Fonte
Inter: Regular 400 para explicações e tabelas; SemiBold 600 para ações e subtítulos; ExtraBold 800 para títulos. A fonte está incorporada ao PDF. Não comprimir nem alongar as letras.

## Paleta
- Marfim #F1EFE6: fundo.
- Carvão #202522: texto e contornos.
- Laranja #D95527: destaque pontual, divisórias ou chamada importante.
- Cinza #74786F: elementos secundários, sem substituir o texto principal.

## Hierarquia
BLACK BEAR discreto no cabeçalho, nome do assunto, explicação, ações e tabela. Linhas finas e espaço entre blocos. Não usar efeito militar desgastado, imagem genérica de soldado ou textura atrás das letras.

## Formatos
O PDF de leitura usa A4, com margens amplas e todas as tabelas completas. Para futura diagramação pelo Black, manter capa 1080 x 1080 px e páginas 1080 x 1350 px. A capa tem nome TerjeMedicine e apoio opcional Guia do jogador. Ela fica fora da numeração das etapas.

Nas páginas visuais, manter margens mínimas de 64 px. Título de 72 a 92 px; texto principal de 40 a 48 px; complemento de 34 a 40 px. Na capa, título de 100 a 120 px e elementos principais concentrados no centro. Essas medidas são referências de composição da série, não requisitos oficiais do Discord.

## Integridade do conteúdo
Dividir uma tabela em mais de uma peça se necessário e repetir o cabeçalho. Não retirar medicamento, nível, forma, duração ou valor de overdose para caber na imagem. O número de páginas é consequência do conteúdo. A adaptação visual deve preservar a distinção entre prevenção, tratamento, alívio de sintomas e recuperação.

Nenhuma nova ilustração foi gerada nesta entrega. O texto completo e as tabelas são a base de produção.
'''
(OUT/'Identidade_visual_da_serie.md').write_text(identity,encoding='utf-8')

r=PdfReader(str(pdf));print('PAGINAS_PDF',len(r.pages),'PAGINAS_PLANEJADAS',len(PAGES))
for i,pg in enumerate(r.pages):
    text=pg.extract_text() or ''
    if len(text)<80:raise RuntimeError(f'Página vazia: {i+1}')

import pypdfium2 as pdfium
from PIL import Image,ImageDraw
rd=pdfium.PdfDocument(str(pdf));images=[]
for i in range(len(rd)):
    im=rd[i].render(scale=1.4).to_pil();path=TMP/f'tutorial_{i+1:02d}.png';im.save(path);images.append(path)
for start in range(0,len(images),8):
    sheet=Image.new('RGB',(1400,1060),'#deddd7');draw=ImageDraw.Draw(sheet)
    for j,path in enumerate(images[start:start+8]):
        with Image.open(path) as im:
            im.thumbnail((330,490));x=10+(j%4)*350;y=25+(j//4)*530;sheet.paste(im,(x,y));draw.text((x,y-20),f'Página {start+j+1}',fill='#202522')
    sheet.save(TMP/f'tutorial_contato_{start//8+1:02d}.png')
result=dict(data='2026-11-05',source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),source_pages=7,pages=len(r.pages),planned_pages=len(PAGES),table_rows={k:len(v['rows']) for k,v in TABLES.items()},font='Inter',source_ids=len(IDS))
(OUT/'verificacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
package=ROOT/'output'/'Black_Bear_TerjeMedicine_tutorial_editavel.zip'
with ZipFile(package,'w',ZIP_DEFLATED) as z:
    for f in OUT.iterdir():
        if f.suffix in ('.pdf','.md'):z.write(f,f.name)
print('PACOTE',package)
print('LINHAS_TABELAS',sum(len(t['rows']) for k,t in TABLES.items() if not k.startswith('ids')))
