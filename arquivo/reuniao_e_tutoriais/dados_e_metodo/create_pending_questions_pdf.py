from pathlib import Path
import re, html, json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageDraw
base=Path.cwd()
source=base/'outputs/Black_Bear_perguntas_para_Alan.md'
out=base/'output/pdf'; out.mkdir(parents=True,exist_ok=True)
tmp=base/'tmp/pdfs/pendencias_alan'; tmp.mkdir(parents=True,exist_ok=True)
path=out/'Black_Bear_pendencias_e_perguntas_para_Alan.pdf'
for n,f in [('BB','calibri.ttf'),('BBBold','calibrib.ttf'),('BBItalic','calibrii.ttf')]:
    pdfmetrics.registerFont(TTFont(n,str(Path('C:/Windows/Fonts')/f)))
pdfmetrics.registerFontFamily('BB',normal='BB',bold='BBBold',italic='BBItalic',boldItalic='BBBold')
s=getSampleStyleSheet()
s.add(ParagraphStyle(name='TBB',fontName='BBBold',fontSize=22,leading=25,textColor=colors.HexColor('#173B44'),spaceAfter=9))
s.add(ParagraphStyle(name='SBB',fontName='BBBold',fontSize=14,leading=17,textColor=colors.HexColor('#173B44'),spaceBefore=12,spaceAfter=8,keepWithNext=True))
s.add(ParagraphStyle(name='BBB',fontName='BB',fontSize=10.2,leading=13.7,spaceAfter=8))
s.add(ParagraphStyle(name='CBB',fontName='BB',fontSize=10,leading=13))
s.add(ParagraphStyle(name='HBB',fontName='BBBold',fontSize=10,leading=13,textColor=colors.white))
def clean(t):
    return t.replace('\u2011','-').replace('\u2013','-').replace('\u2014','-').replace('\u2192',' > ')
def mark(t):
    t=html.escape(clean(t)); return re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',t)
def P(t,sty='BBB'):return Paragraph(mark(t),s[sty])
W=178*mm
expected=[]
def T(rows):
    expected.extend(cell for row in rows for cell in row)
    widths=[W*.235,W*.765] if len(rows[0])==2 else [W*.20,W*.32,W*.48]
    cells=[[P(c.replace('/',' / '),'HBB' if i==0 else 'CBB') for c in row] for i,row in enumerate(rows)]
    t=LongTable(cells,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#22636D')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F2F6F7'),colors.white]),('LINEBELOW',(0,0),(-1,-1),.35,colors.HexColor('#CFDDE1')),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return t
intro=[
'Informações a confirmar para concluir os tutoriais',
'Preparado em 08/10/2026 | Base: reunião de 05/10/2026 e revisão aprovada',
'Alan, precisamos completar as regras abaixo para escrever tutoriais que o jogador consiga seguir do início à recompensa. A lista contém informações que não ficaram completas e conteúdos que estavam em configuração ou avaliação na reunião. Parte pode já ter sido concluída desde então.',
'**Como responder:** por tema. Quando algo era planejamento, indicar: pronto, continua previsto ou não entra nesta temporada. Se ficou pronto, informar a regra final.',
'**Prioridade:** Olgas, cores dos portos, prazos das entregas, cartão militar, recompensa/participação do banco e armas/posse dos pedreiros.'
]
story=[P('BLACK BEAR','TBB'),P(intro[0],'SBB')]+[P(t) for t in intro[1:]]
expected.extend(intro)
lines=source.read_text(encoding='utf-8').splitlines()
i=0; active=False
while i<len(lines):
    l=lines[i].strip()
    if l.startswith('## '):
        heading=l[3:]
        if heading.startswith(('1.','2.','3.','4.')):
            active=True
            if heading.startswith(('2.','3.','4.')):story.append(PageBreak())
            story.append(P(heading,'SBB'));expected.append(heading)
        elif heading=='Ordem sugerida das respostas':active=True;story.append(P(heading,'SBB'));expected.append(heading)
        else:active=False
        i+=1;continue
    if not active or not l:i+=1;continue
    if l.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            line=lines[i].strip()
            if not re.match(r'^\|[\s:|\-]+\|$',line):rows.append([c.strip() for c in line.strip('|').split('|')])
            i+=1
        story.append(T(rows));story.append(Spacer(1,5*mm));continue
    story.append(P(l));expected.append(l);i+=1
story.append(P('Referências para localizar os pontos de interação','SBB'))
refs='Podemos registrar os nomes de marcadores, portas, escritórios, vendedores, caixas e pontos de entrega por capturas ou demonstração. O material visual precisa mostrar onde agir, mas uma imagem faltante não significa que a mecânica esteja sem desenvolvimento.'
story.append(P(refs));expected.append(refs)
end='Este documento reúne perguntas, não regras novas. Dados essenciais sem resposta não serão preenchidos por suposição. Preços e chances detalhadas podem ficar em complemento; destino, prazo, sucesso e acesso à recompensa precisam estar claros no tutorial correspondente.'
story.append(P(end));expected.append(end)
def footer(can,doc):
    can.saveState();can.setStrokeColor(colors.HexColor('#CFDDE1'));can.line(16*mm,16*mm,194*mm,16*mm)
    can.setFont('BB',8);can.setFillColor(colors.HexColor('#576C74'))
    can.drawString(16*mm,11*mm,'BLACK BEAR | Perguntas para Alan | 08/10/2026')
    can.drawRightString(194*mm,11*mm,'Página {}'.format(doc.page));can.restoreState()
doc=SimpleDocTemplate(str(path),pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=16*mm,bottomMargin=23*mm,title='Black Bear - Pendências e perguntas para Alan',author='Black Bear - preparação dos tutoriais')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
r=PdfReader(str(path));text='\n'.join(p.extract_text() for p in r.pages)
def norm(t):return re.sub(r'\s+','',clean(t).replace('**',''))
missing=[c for c in expected if norm(c) not in norm(text)]
assert not missing,missing
(tmp/'texto_extraido.txt').write_text(text,encoding='utf-8')
pdf=pdfium.PdfDocument(str(path));thumbs=[]
for j in range(len(pdf)):
    im=pdf[j].render(scale=1.5).to_pil().convert('RGB');im.save(tmp/'page_{:02d}.png'.format(j+1))
    im.thumbnail((298,422));tile=Image.new('RGB',(318,454),'#DCE3E6');tile.paste(im,((318-im.width)//2,8));ImageDraw.Draw(tile).text((12,434),'Página {}'.format(j+1),fill='black');thumbs.append(tile)
for first in range(0,len(thumbs),9):
    subset=thumbs[first:first+9];sheet=Image.new('RGB',(954,454*((len(subset)+2)//3)),'white')
    for k,im in enumerate(subset):sheet.paste(im,((k%3)*318,(k//3)*454))
    sheet.save(tmp/'contact_{}.png'.format(first//9+1))
print(json.dumps({'pdf':str(path),'pages':len(r.pages),'bytes':path.stat().st_size,'content_blocks_verified':len(expected),'missing_content':0,'rendered_pages':len(pdf)},ensure_ascii=False))