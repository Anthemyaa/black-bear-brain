from pathlib import Path
import re, html, json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageOps, ImageDraw
base = Path.cwd()
source = base/'outputs/Black_Bear_mecanicas_do_servidor_revisao.md'
out = base/'output/pdf'
tmp = base/'tmp/pdfs'
out.mkdir(parents=True, exist_ok=True)
tmp.mkdir(parents=True, exist_ok=True)
pdf = out/'Black_Bear_revisao_completa_para_Alan.pdf'
for name, file in [('Calibri','calibri.ttf'),('Calibri-Bold','calibrib.ttf'),('Calibri-Italic','calibrii.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('Calibri', normal='Calibri', bold='Calibri-Bold', italic='Calibri-Italic', boldItalic='Calibri-Bold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleBB',fontName='Calibri-Bold',fontSize=23,leading=26,textColor=colors.HexColor('#172B39'),spaceAfter=10))
styles.add(ParagraphStyle(name='SectionBB',fontName='Calibri-Bold',fontSize=15,leading=18,textColor=colors.HexColor('#172B39'),spaceBefore=15,spaceAfter=9,keepWithNext=True))
styles.add(ParagraphStyle(name='TopicBB',fontName='Calibri-Bold',fontSize=11.5,leading=14,textColor=colors.HexColor('#22636D'),spaceBefore=10,spaceAfter=6,keepWithNext=True))
styles.add(ParagraphStyle(name='BodyBB',fontName='Calibri',fontSize=10,leading=13.2,spaceAfter=7))
styles.add(ParagraphStyle(name='CellBB',fontName='Calibri',fontSize=9.6,leading=12.4))
styles.add(ParagraphStyle(name='HeaderBB',fontName='Calibri-Bold',fontSize=9.5,leading=12,textColor=colors.white))
def clean(t):
    t=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',t)
    return t.replace('\u2011','-').replace('\u2013','-').replace('\u2014','-').replace('\u2192',' > ')
def markup(t):
    t=html.escape(clean(t))
    t=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',t)
    return t

def para(t,style='CellBB'):
    return Paragraph(markup(t),styles[style])
def table(rows, widths, header=True):
    cells=[[para(x,'HeaderBB' if header and i==0 else 'CellBB') for x in row] for i,row in enumerate(rows)]
    t=LongTable(cells,colWidths=widths,repeatRows=1 if header else 0,hAlign='LEFT')
    commands=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,-1),.35,colors.HexColor('#D9E2E5'))]
    if header: commands += [('BACKGROUND',(0,0),(-1,0),colors.HexColor('#22636D'))]
    for i in range(1 if header else 0,len(rows)):
        commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#F3F6F7') if i%2 else colors.white))
        if rows[i][0] in ['Pendente','Precisão','Planejamento']:
            commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#FFF4DE')))
    t.setStyle(TableStyle(commands))
    return t
W=178*mm
story=[para('BLACK BEAR','TitleBB'),para('Revisão completa para conferência com Alan','SectionBB'),para('Reunião de 05/10/2026 | Revisão de 06/10/2026','BodyBB'),para('**Foco:** eventos, missões, progressão, farms, traders e informações para tutoriais dos jogadores.','BodyBB'),para('Este material reúne o conteúdo da revisão ampliada, organizado em tabelas. As descrições registram o que foi explicado ou mostrado na reunião. As pendências e propostas estão identificadas; não representam confirmação de funcionamento no servidor.','BodyBB'),para('**Para conferir:** Alan pode apontar correções, confirmar valores e regras e indicar informações que ainda faltam. Os prazos incluídos são das atividades dentro do jogo.','BodyBB')]
text=source.read_text(encoding='utf-8-sig')
lines=text.splitlines()
i=0
started=False
plain=[]
def flush_plain():
    global plain
    if not plain:return
    rows=[['Tipo de informação','Conteúdo revisado']]
    for line in plain:
        if line.startswith('- '): label='Detalhe';line=line[2:]
        elif line.startswith(('O que ainda falta','Faltam:')):label='Pendente'
        elif line.startswith(('Fala:','Falas principais:','Referências de fala:','Fala inicial:')):label='Referência'
        elif line.startswith('**Correção'):label='Precisão'
        else:label='Explicação'
        rows.append([label,line])
    story.append(table(rows,[31*mm,W-31*mm]));story.append(Spacer(1,5*mm));plain=[]
while i<len(lines):
    line=lines[i].strip()
    if line.startswith('## '):
        flush_plain();started=True
        story.append(para(line[3:],'SectionBB'));i+=1;continue
    if not started:i+=1;continue
    if line.startswith('### '):
        flush_plain()
        if 'Imagens de referência' in line:
            i+=1
            while i<len(lines) and not lines[i].startswith('## '):i+=1
            continue
        story.append(para(line[4:],'TopicBB'));i+=1;continue
    if line.startswith('|'):
        flush_plain();rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            l=lines[i].strip()
            if not re.match(r'^\|[\s:|\-]+\|$',l):rows.append([x.strip() for x in l.strip('|').split('|')])
            i+=1
        widths=[W*.23,W*.58,W*.19] if len(rows[0])==3 else [W*.23,W*.77]
        story.append(table(rows,widths));story.append(Spacer(1,5*mm));continue
    if line and not line.startswith('[Guia da reunião]'):plain.append(line)
    i+=1
flush_plain()
page_sizes=[]
def footer(canvas,doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#D9E2E5'));canvas.line(16*mm,16*mm,194*mm,16*mm)
    canvas.setFont('Calibri',8);canvas.setFillColor(colors.HexColor('#596B74'))
    canvas.drawString(16*mm,11*mm,'BLACK BEAR | Revisão para conferência | 06/10/2026')
    canvas.drawRightString(194*mm,11*mm,f'Página {doc.page}')
    canvas.restoreState()
doc=SimpleDocTemplate(str(pdf),pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=17*mm,bottomMargin=23*mm,title='Black Bear - Revisão completa para conferência com Alan',author='Revisão da reunião Black Bear')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(str(pdf));extracted='\n'.join(p.extract_text() for p in reader.pages)
(pdf.parent/'Black_Bear_revisao_completa_para_Alan.txt').write_text(extracted,encoding='utf-8')
required=['Habilitação Náutica','Pedreiros','Segredos Militares','cinco minutos','vinte','25m55s','Inventário seguro','Missão Exóticos']
# Check the complete substantive source, allowing PDF whitespace and replacing layout markup.
def normalize(s):return re.sub(r'\s+',' ',re.sub(r'\*\*','',clean(s))).strip()
missing=[]
for l in lines:
    l=l.strip()
    if not l or l.startswith(('#','[','|')):continue
    n=normalize(l[2:] if l.startswith('- ') else l)
    if not started:continue
    if n not in normalize(extracted):
        if not l.startswith(('Revisão em','Este documento','Os horários')):missing.append(n[:120])
render=pdfium.PdfDocument(str(pdf));thumbs=[]
for j in range(len(render)):
    im=render[j].render(scale=1.25).to_pil().convert('RGB')
    im.save(tmp/f'page_{j+1:02d}.png')
    th=im.copy();th.thumbnail((298,422))
    tile=Image.new('RGB',(318,454),'#DCE3E6');tile.paste(th,((318-th.width)//2,8));ImageDraw.Draw(tile).text((12,434),f'Página {j+1}',fill='black');thumbs.append(tile)
for start in range(0,len(thumbs),9):
    subset=thumbs[start:start+9];sheet=Image.new('RGB',(318*3,454*((len(subset)+2)//3)),'white')
    for k,im in enumerate(subset):sheet.paste(im,((k%3)*318,(k//3)*454))
    sheet.save(tmp/f'contact_{start//9+1}.png')
print(json.dumps({'pdf':str(pdf),'pages':len(reader.pages),'bytes':pdf.stat().st_size,'substantive_source_lines_missing':missing,'contact_sheets':(len(thumbs)+8)//9},ensure_ascii=False))