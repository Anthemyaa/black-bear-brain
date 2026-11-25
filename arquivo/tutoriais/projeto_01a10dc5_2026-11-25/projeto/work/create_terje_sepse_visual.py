from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
from zipfile import ZipFile,ZIP_DEFLATED
from pypdf import PdfReader
import pypdfium2 as pdfium
import json,shutil
from decimal import Decimal

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'/'terjemedicine'/'sepse_visual'
ASSETS=OUT/'ilustracoes'
FINAL=OUT/'artes_finais'
REVIEW=ROOT/'tmp'/'pdfs'/'sepse_visual'
FINAL.mkdir(parents=True,exist_ok=True);REVIEW.mkdir(parents=True,exist_ok=True)
for name,file in [('Inter','Inter-Regular.ttf'),('Inter600','Inter-SemiBold.ttf'),('Inter800','Inter-ExtraBold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(ROOT/'output'/'briefings_black'/'fontes'/file)))
BG=colors.HexColor('#F1EFE6');INK=colors.HexColor('#202522');ACC=colors.HexColor('#D95527');SOFT=colors.HexColor('#E7E2D5');GRAY=colors.HexColor('#74786F')
PDF=FINAL/'Black_Bear_TerjeMedicine_Sepse_visual.pdf'
c=canvas.Canvas(str(PDF),pagesize=(540,540))
c.setTitle('TerjeMedicine - Sepse | tutorial visual');c.setAuthor('Black Bear | conteúdo com referência a TerjeMods')

def text(value,x,y,size=20,font='Inter',color=INK,align='left'):
    c.setFillColor(color);c.setFont(font,size)
    if align=='center':c.drawCentredString(x,y,value)
    elif align=='right':c.drawRightString(x,y,value)
    else:c.drawString(x,y,value)

def paragraph(value,x,top,width=476,size=21,font='Inter',leading=None,color=INK):
    style=ParagraphStyle('body',fontName=font,fontSize=size,leading=leading or size*1.3,textColor=color,splitLongWords=False)
    p=Paragraph(escape(value).replace('\n','<br/>'),style);w,h=p.wrap(width,1000);p.drawOn(c,x,top-h);return top-h

def base(width,height,counter=None):
    c.setPageSize((width,height));c.setFillColor(BG);c.rect(0,0,width,height,fill=1,stroke=0)
    text('BLACK BEAR',32,height-38,14,'Inter800')
    end=width-81 if counter else width-32
    c.setStrokeColor(INK);c.setLineWidth(.8);c.line(166,height-34,end,height-34)
    if counter:text(counter,width-32,height-38,14,'Inter600',align='right')

def header(lines,counter):
    base(540,675,counter)
    text('TERJEMEDICINE / SEPSE',32,603,12,'Inter600')
    assert len(lines)<=2
    for i,line in enumerate(lines):
        assert pdfmetrics.stringWidth(line,'Inter800',39)<=476,line
        text(line,32,553-i*46,39,'Inter800')

def image_asset(name,x,y,w,h):
    reader=ImageReader(str(ASSETS/f'{name}.png'));iw,ih=reader.getSize();scale=min(w/iw,h/ih);dw,dh=iw*scale,ih*scale
    c.drawImage(reader,x+(w-dw)/2,y+(h-dh)/2,width=dw,height=dh,mask='auto')

def separator(y):
    c.setStrokeColor(INK);c.setLineWidth(.8);c.line(32,y,508,y)

def footer():
    text('BLACK BEAR  /  GUIA VISUAL DO JOGADOR',32,25,10,'Inter600')

def pill_label(value,x,y,w):
    c.setFillColor(SOFT);c.rect(x,y,w,29,fill=1,stroke=0);text(value,x+w/2,y+9,15,'Inter600',align='center')

# Cover: typography is rendered from the actual Inter font, not generated inside the artwork.
base(540,540)
text('TerjeMedicine',270,433,16,'Inter600',align='center')
text('Sepse',270,374,60,'Inter800',align='center')
text('Cuidados com feridas',270,341,22,'Inter',align='center')
image_asset('capa',83,45,374,286)
c.showPage()

# Page 1: causes and risk.
header(['Ferida aberta pode','infeccionar'],'1/4')
image_asset('risco',32,258,476,232)
pill_label('Arranhão',32,218,148);pill_label('Facada',196,218,148);pill_label('Tiro',360,218,148)
separator(197)
paragraph('Mãos sujas aumentam o risco.',32,180,size=23,font='Inter600',leading=28)
paragraph('Sem tratamento, a saúde pode piorar.',32,125,size=20,leading=26)
footer();c.showPage()

# Page 2: preparation and administration route.
header(['Prepare antes','de tratar'],'2/4')
image_asset('higiene',32,286,476,203)
separator(267)
paragraph('Desinfete mãos e materiais.',32,248,size=23,font='Inter600')
text('AMPOLA',32,178,14,'Inter800',ACC)
paragraph('Encha uma seringa desinfetada.',32,166,size=20,leading=25)
text('INJETOR',32,107,14,'Inter800',ACC)
paragraph('Aplique pelo próprio injetor.',32,95,size=20,leading=25)
text('Seringa usada? Desinfete antes de reutilizar.',32,49,16,'Inter600')
footer();c.showPage()

def med_icon(x,y,ampoule):
    c.saveState();c.translate(x,y);c.setLineWidth(2);c.setStrokeColor(INK);c.setFillColor(BG)
    if ampoule:
        path=c.beginPath();path.moveTo(7,0);path.lineTo(22,0);path.lineTo(22,28);path.lineTo(17,34);path.lineTo(17,45);path.lineTo(12,45);path.lineTo(12,34);path.lineTo(7,28);path.close();c.drawPath(path,fill=0,stroke=1)
        c.setFillColor(ACC);c.rect(10,7,9,15,fill=1,stroke=0);c.line(11,37,18,37)
    else:
        c.roundRect(7,4,16,32,2,fill=0,stroke=1);c.setFillColor(ACC);c.rect(9,16,12,11,fill=1,stroke=0);c.setStrokeColor(INK);c.line(11,0,19,0);c.line(15,0,15,4);c.line(15,36,15,47);c.line(10,47,20,47)
    c.restoreState()

# Page 3: all four therapies and source parameters, large readable rows.
header(['Tratamentos','para sepse'],'3/4')
text('Todos de nível 3',32,468,23,'Inter600',ACC)
data=json.loads((ROOT/'output'/'terjemedicine'/'dados_tutorial.json').read_text(encoding='utf-8'))
rows=data['tables']['sepse']['rows']
for i,(name,level,form,duration,od) in enumerate(rows):
    y=366-i*79
    c.setFillColor(SOFT if i%2==0 else BG);c.rect(32,y,476,72,fill=1,stroke=0)
    med_icon(43,y+12,form=='Ampola')
    text(name,90,y+43,27,'Inter800')
    percentage=int(Decimal(od.replace(',','.'))*100)
    details=f'{form}  •  {duration}  •  +{percentage}%'
    assert pdfmetrics.stringWidth(details,'Inter',17.5)<=400,details
    text(details,90,y+16,17.5)
    c.setStrokeColor(colors.HexColor('#C9C6BB'));c.setLineWidth(.6);c.line(32,y,508,y)
paragraph('Aumento da carga, não chance de overdose.\nA carga pode ultrapassar 100%.',32,109,size=16.5,leading=22)
text('Valores da documentação; podem variar no servidor.',32,46,11,'Inter')
footer();c.showPage()

# Page 4: aftercare, without implying that antisepsis alone cures infection.
header(['Acompanhe','a recuperação'],'4/4')
image_asset('acompanhamento',32,282,476,205)
text('Higiene das suturas',32,260,15,'Inter600');text('Observe a saúde',508,260,15,'Inter600',align='right')
separator(241)
paragraph('Se houve cirurgia,\ndesinfete as suturas regularmente.',32,222,size=22,font='Inter600',leading=28)
paragraph('Evite doses repetidas sem necessidade:\nhá risco de overdose.',32,150,size=20,leading=27)
footer();c.showPage();c.save()

names=['00_Sepse_CAPA.png','01_Sepse_Contaminacao.png','02_Sepse_Preparo.png','03_Sepse_Medicamentos.png','04_Sepse_Acompanhamento.png']
doc=pdfium.PdfDocument(str(PDF))
assert len(doc)==5
for i,name in enumerate(names):
    im=doc[i].render(scale=2).to_pil()
    expected=(1080,1080) if i==0 else (1080,1350)
    assert im.size==expected,(i,im.size)
    im.save(FINAL/name)

# A contact sheet is for design review only; it is not one of the delivered game images.
from PIL import Image,ImageDraw
sheet=Image.new('RGB',(1500,415),'#dcd9d0');draw=ImageDraw.Draw(sheet)
for i,name in enumerate(names):
    with Image.open(FINAL/name) as im:
        im.thumbnail((280,350));sheet.paste(im,(i*300+10,35));draw.text((i*300+10,12),name,fill='#202522')
sheet.save(REVIEW/'contato.png')

readme='''# Sepse - primeiro módulo visual de TerjeMedicine

05/11/2026. Entrega autorizada pela usuária: artes finais produzidas aqui, começando por um módulo. A escolha de sepse organiza causa, preparo, tratamento e acompanhamento.

## Arquivos de publicação

- 00_Sepse_CAPA.png: capa quadrada 1080 x 1080 px.
- 01_Sepse_Contaminacao.png: página 1/4, risco de contaminação.
- 02_Sepse_Preparo.png: página 2/4, desinfecção e diferença entre ampola e injetor.
- 03_Sepse_Medicamentos.png: página 3/4, os quatro medicamentos de nível 3, com forma, duração e overdose.
- 04_Sepse_Acompanhamento.png: página 4/4, acompanhamento e cuidado com suturas quando houve cirurgia.

As quatro páginas são 1080 x 1350 px. A capa fica fora da contagem. O PDF reúne as cinco artes para revisão; os PNGs são as peças finais para uso no fórum. Não houve publicação no Discord.

Correção solicitada pela usuária: a ficha passou a mostrar +80%, +70%, +60% e +65%, seguindo a função PercentValue do TerjeCore. O código multiplica o incremento por 100 para exibi-lo no item. O número é acréscimo à carga de overdose, não probabilidade. Não dividir pelo máximo interno de 5 ao converter para o percentual exibido pelo jogo. A carga pode ultrapassar 100%. Somente a ficha de medicamentos foi alterada visualmente; as outras quatro peças conservam o desenho e a redação.

## Conteúdo

Ferida aberta após arranhão, facada ou tiro pode infeccionar; mãos sujas aumentam o risco. A saúde pode piorar sem tratamento. Desinfecção de mãos e materiais e cuidado regular com suturas são orientações da documentação. Ampola requer seringa; injetor usa o aplicador próprio.

Tratamentos de sepse mantidos no nível 3: Flemoclav em ampola, 1.200 s, overdose 0,8; Imipenem em ampola, 900 s, overdose 0,7; Amoxiclav em injetor, 300 s, overdose 0,6; Topoisomerase em injetor, 600 s, overdose 0,65. Os valores vêm do tutorial conferido com o PDF fornecido e com a wiki oficial. Não são uma validação da configuração de produção do servidor.

O módulo não apresenta desinfecção como cura suficiente da sepse. A imagem de tratamento é parte necessária da sequência. Não foram inventados dose, intervalo, limite de overdose, diagnóstico por aparência da ferida ou tecla do servidor.

## Identidade e método

Fonte Inter real (Regular, SemiBold e ExtraBold) aplicada na diagramação e incorporada ao PDF. Paleta: #F1EFE6, #202522, #D95527 e #74786F. As ilustrações são assets originais gerados pela ferramenta integrada, com referência de estilo aprovada dos eventos. Elas foram mantidas como assets e colocadas na diagramação; o texto e os números não foram gerados dentro dos desenhos. Os PNGs finais são exportações das páginas diagramadas.

As ilustrações representam situações e formas de itens de maneira simbólica. Não reproduzem ícones, embalagens, feridas ou interface reais do mod. O roteiro e os prompts permitem continuar a série com consistência.

## Fontes

- PDF fornecido pela usuária: TerjeMedicine_Guia_PTBR.docx (1).pdf.
- Tutorial conferido: Black_Bear_TerjeMedicine_Tutorial_PTBR.pdf, na pasta principal de TerjeMedicine.
- Wiki original: https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md
- Mod original: Terje Bruoygard / TerjeMods. Crédito e licença do projeto: https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md
'''
(OUT/'LEIA_PRIMEIRO.md').write_text(readme,encoding='utf-8')
roteiro='''# Sepse - textos das artes

## Capa
TerjeMedicine / Sepse / Cuidados com feridas.

## 1/4 - Ferida aberta pode infeccionar
Arranhão / Facada / Tiro.
Mãos sujas aumentam o risco.
Sem tratamento, a saúde pode piorar.

## 2/4 - Prepare antes de tratar
Desinfete mãos e materiais.
Ampola: encha uma seringa desinfetada.
Injetor: aplique pelo próprio injetor.
Seringa usada? Desinfete antes de reutilizar.

## 3/4 - Tratamentos para sepse
Todos de nível 3.
Flemoclav / Ampola / 1.200 s / +80%.
Imipenem / Ampola / 900 s / +70%.
Amoxiclav / Injetor / 300 s / +60%.
Topoisomerase / Injetor / 600 s / +65%.
Aumento da carga, não chance de overdose. A carga pode ultrapassar 100%.
Valores da documentação; podem variar no servidor.

## 4/4 - Acompanhe a recuperação
Higiene das suturas / Observe a saúde.
Se houve cirurgia, desinfete as suturas regularmente.
Evite doses repetidas sem necessidade: há risco de overdose.
'''
(OUT/'roteiro_das_artes.md').write_text(roteiro,encoding='utf-8')
ver=dict(module='Sepse',date='2026-11-05',cover=[1080,1080],pages=[1080,1350],count=5,fonts=['Inter','Inter600','Inter800'],source_treatment_rows=rows)
(OUT/'verificacao.json').write_text(json.dumps(ver,ensure_ascii=False,indent=2),encoding='utf-8')
package=ROOT/'output'/'Black_Bear_TerjeMedicine_Sepse_artes_finais.zip'
with ZipFile(package,'w',ZIP_DEFLATED) as z:
    for f in FINAL.iterdir():z.write(f,'artes_finais/'+f.name)
    for f in ASSETS.iterdir():z.write(f,'ilustracoes/'+f.name)
    for f in ('LEIA_PRIMEIRO.md','roteiro_das_artes.md','prompts_ilustracoes_v1.txt'):z.write(OUT/f,f)
print('ARTES: 5; capa 1080x1080; páginas 1080x1350; Inter aplicada à tipografia.')
print('PDF',PDF)
print('PACOTE',package)
