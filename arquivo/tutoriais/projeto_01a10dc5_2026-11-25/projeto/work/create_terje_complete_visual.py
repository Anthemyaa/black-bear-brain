"""Author the complete visual tutorial from the reviewed content and approved assets.

Illustrations are placed unchanged. All typography, diagrams and tables are native
document graphics. Pillow is used only for review thumbnails, never to edit art.
"""
from pathlib import Path
from decimal import Decimal
from collections import Counter
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED
import json, math, shutil, hashlib, re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader, PdfWriter
import pypdfium2 as pdfium

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'output'/'terjemedicine'
OUT=BASE/'serie_completa'
FINAL=OUT/'imagens'
ASSETS=OUT/'ilustracoes'
REVIEW=ROOT/'tmp'/'pdfs'/'terje_serie_completa'
FINAL.mkdir(parents=True,exist_ok=True)
REVIEW.mkdir(parents=True,exist_ok=True)
DATA=json.loads((BASE/'dados_tutorial.json').read_text(encoding='utf-8'))
for name,file in [('Inter','Inter-Regular.ttf'),('Inter600','Inter-SemiBold.ttf'),('Inter800','Inter-ExtraBold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(ROOT/'output'/'briefings_black'/'fontes'/file)))
BG=colors.HexColor('#F1EFE6'); INK=colors.HexColor('#202522')
ACC=colors.HexColor('#D95527'); SOFT=colors.HexColor('#E7E2D5')
GRAY=colors.HexColor('#74786F')
c=canvas.Canvas(str(REVIEW/'novas_paginas.pdf'),pagesize=(540,675))
c.setTitle('Black Bear | TerjeMedicine | Série visual completa')
pages=[]; modules=[]; coverage=[]; text_boxes=[]; current=None

def text(value,x,y,size=20,font='Inter',color=INK,align='left'):
    value=str(value)
    width=pdfmetrics.stringWidth(value,font,size)
    left=x-width if align=='right' else x-width/2 if align=='center' else x
    assert left>=29 and left+width<=511,(current['slug'] if current else '',value,width,left)
    c.setFillColor(color);c.setFont(font,size)
    if align=='center':c.drawCentredString(x,y,value)
    elif align=='right':c.drawRightString(x,y,value)
    else:c.drawString(x,y,value)
    text_boxes.append((len(pages),value,left,y,width,size))

def para(value,x,top,width=476,size=21,font='Inter',leading=None,color=INK,bottom=42):
    style=ParagraphStyle('p',fontName=font,fontSize=size,leading=leading or size*1.28,textColor=color,splitLongWords=False)
    p=Paragraph(escape(value).replace('\n','<br/>'),style)
    w,h=p.wrap(width,1000)
    assert top-h>=bottom,(current['slug'],value,top-h,bottom)
    c.setFillColor(color);p.drawOn(c,x,top-h)
    text_boxes.append((len(pages),value,x,top-h,width,h))
    return top-h

def line(y,x1=32,x2=508,color=INK):
    c.setStrokeColor(color);c.setLineWidth(.7);c.line(x1,y,x2,y)

def bg(h=675,counter=None):
    c.setPageSize((540,h));c.setFillColor(BG);c.rect(0,0,540,h,fill=1,stroke=0)
    text('BLACK BEAR',32,h-38,14,'Inter800')
    c.setStrokeColor(INK);c.setLineWidth(.8);c.line(166,h-34,459 if counter else 508,h-34)
    if counter:text(counter,508,h-38,14,'Inter600',align='right')

def wrap_title(title,size=39,maxwidth=476,maxlines=2):
    words=title.split(); lines=[];t=''
    for word in words:
        new=(t+' '+word).strip()
        if pdfmetrics.stringWidth(new,'Inter800',size)>maxwidth:
            if t:lines.append(t)
            t=word
        else:t=new
    if t:lines.append(t)
    assert len(lines)<=maxlines,(title,lines)
    return lines

def header(title,index,total):
    bg(counter=f'{index}/{total}')
    text('TERJEMEDICINE / '+current['label'].upper(),32,603,11.5,'Inter600')
    for i,t in enumerate(wrap_title(title)):
        text(t,32,553-i*46,39,'Inter800')

def footer():
    text('BLACK BEAR  /  GUIA VISUAL DO JOGADOR',32,25,10,'Inter600')

def asset(key,x,y,w,h):
    path=ASSETS/f'{key}.png'
    if key.startswith('sepse_'):path=BASE/'sepse_visual'/'ilustracoes'/(key[6:]+'.png')
    if key.startswith('overdose_'):path=BASE/'overdose_visual'/'ilustracoes'/(key[9:]+'.png')
    im=ImageReader(str(path));iw,ih=im.getSize();sc=min(w/iw,h/ih);dw,dh=iw*sc,ih*sc
    c.drawImage(im,x+(w-dw)/2,y+(h-dh)/2,width=dw,height=dh,mask='auto')

def icon(kind,x,y,scale=1):
    c.saveState();c.translate(x,y);c.scale(scale,scale)
    c.setStrokeColor(INK);c.setFillColor(BG);c.setLineWidth(2.2)
    if kind=='comprimido':
        c.roundRect(1,11,36,17,8.5,stroke=1,fill=0);c.line(19,12,19,27)
        c.setFillColor(ACC);c.circle(10,19.5,4,fill=1,stroke=0)
    elif kind=='ampola':
        p=c.beginPath();p.moveTo(10,0);p.lineTo(28,0);p.lineTo(28,26);p.lineTo(23,33);p.lineTo(23,45);p.lineTo(15,45);p.lineTo(15,33);p.lineTo(10,26);p.close();c.drawPath(p,stroke=1)
        c.setFillColor(ACC);c.rect(13,5,12,17,fill=1,stroke=0);c.line(14,38,24,38)
    elif kind in ('injetor','seringa'):
        c.rect(10,8,18,27,stroke=1,fill=0);c.line(19,35,19,46);c.line(12,46,26,46)
        c.line(19,0,19,8);c.line(7,35,31,35);c.setFillColor(ACC);c.rect(13,17,12,10,fill=1,stroke=0)
    elif kind=='pomada':
        p=c.beginPath();p.moveTo(5,9);p.lineTo(31,9);p.lineTo(26,39);p.lineTo(10,39);p.close();c.drawPath(p,stroke=1)
        c.setFillColor(ACC);c.rect(12,0,12,9,stroke=0,fill=1);c.line(8,32,28,32)
    elif kind=='gota':
        p=c.beginPath();p.moveTo(19,45);p.curveTo(8,28,0,18,4,9);p.curveTo(9,-5,29,-5,34,9);p.curveTo(38,18,29,30,19,45);p.close();c.setFillColor(ACC);c.drawPath(p,stroke=0,fill=1)
    elif kind=='curativo':
        c.roundRect(0,10,38,20,5,stroke=1);c.setFillColor(ACC);c.rect(13,12,12,16,stroke=0,fill=1)
        for a in (6,32):
            for b in (16,24):c.circle(a,b,1,fill=1,stroke=0)
    elif kind=='kit':
        c.roundRect(0,2,38,32,3,stroke=1);c.rect(12,34,14,8,stroke=1)
        c.setFillColor(ACC);c.rect(15,8,8,20,stroke=0,fill=1);c.rect(9,14,20,8,stroke=0,fill=1)
    elif kind=='escudo':
        p=c.beginPath();p.moveTo(1,35);p.lineTo(19,44);p.lineTo(37,35);p.lineTo(34,12);p.lineTo(19,0);p.lineTo(4,12);p.close();c.drawPath(p,stroke=1)
        c.setStrokeColor(ACC);c.setLineWidth(3);c.line(9,22,17,14);c.line(17,14,29,30)
    elif kind=='sono':
        c.line(0,4,0,36);c.line(0,14,38,14);c.line(38,4,38,28);c.roundRect(2,16,34,13,3,stroke=1)
        c.setFillColor(ACC);c.circle(9,24,4,fill=1,stroke=0)
    elif kind=='lata':
        c.roundRect(7,0,25,42,4,stroke=1);c.line(9,36,30,36);c.line(9,6,30,6)
        p=c.beginPath();p.moveTo(23,32);p.lineTo(14,20);p.lineTo(21,20);p.lineTo(17,11);p.lineTo(27,25);p.lineTo(20,25);p.close();c.setFillColor(ACC);c.drawPath(p,stroke=0,fill=1)
    elif kind=='alerta':
        p=c.beginPath();p.moveTo(19,43);p.lineTo(0,4);p.lineTo(38,4);p.close();c.drawPath(p,stroke=1)
        c.setStrokeColor(ACC);c.setLineWidth(3);c.line(19,28,19,16);c.setFillColor(ACC);c.circle(19,10,1.8,fill=1,stroke=0)
    else:
        c.setStrokeColor(ACC);c.circle(19,21,18,stroke=1);c.line(19,32,19,20);c.line(19,20,28,16)
    c.restoreState()

def finish(name,kind='card',data=None):
    name=re.sub(r'[<>:"/\\|?*]','',name)
    filename=f'{len(current["pages"]):02d}_{name}.png'
    entry={'file':filename,'type':kind,'new_page':len(pages)}
    if data:entry['data']=data
    current['pages'].append(entry);pages.append(entry);c.showPage()

def cover():
    bg(540);text('TerjeMedicine',270,437,16,'Inter600',align='center')
    title=current['title'];size=current.get('cover_size',50)
    lines=wrap_title(title,size,476,2)
    top=385 if len(lines)==1 else 397
    for j,t in enumerate(lines):text(t,270,top-j*(size+5),size,'Inter800',align='center')
    subtitle_y=(top-(len(lines)-1)*(size+5))-34
    text(current['subtitle'],270,subtitle_y,19,'Inter',align='center')
    image_top=subtitle_y-15
    asset(current['asset'],46,45,448,image_top-45)
    finish('CAPA','cover')

def scene(title,art,blocks,note=None):
    header(title,len(current['pages']),current['count'])
    asset(art,32,280,476,208)
    line(267)
    y=248
    for tag,body in blocks:
        text(tag.upper(),32,y-13,13,'Inter800',ACC)
        y=para(body,32,y-24,size=21,leading=27)-18
    if note:
        assert y>=70,(title,y)
        para(note,32,min(y,85),size=16.5,leading=21,bottom=42)
    footer();finish(title.replace(' ','_'))

def steps(title,rows,note=None):
    header(title,len(current['pages']),current['count'])
    assert len(rows)<=3
    y=467
    for i,(kind,tag,body) in enumerate(rows):
        icon(kind,38,y-52,1.05)
        text(str(i+1).zfill(2),97,y-1,12,'Inter800',ACC)
        text(tag,126,y-1,22,'Inter800')
        end=para(body,97,y-18,width=411,size=20,leading=26)
        next_y=end-44 if i<len(rows)-1 else end-20
        if i<len(rows)-1:line(end-17)
        y=next_y
    if note:
        end=para(note,32,min(y,112),size=17.5,leading=23)
        assert end>=42
    footer();finish(title.replace(' ','_'))

def percent(raw):
    v=Decimal(raw.replace(',','.'))*100
    return '+'+format(v.normalize(),'f')+'%'

def med_rows(key):
    out=[]
    for row in DATA['tables'][key]['rows']:
        if key=='vacinas':
            name,protection,duration,raw=row
            out.append(dict(name=name,tag='PREVENÇÃO',form='Ampola',duration=duration,raw=raw,detail=protection))
        elif key in ('hematomas','concussao'):
            if key=='hematomas':name,duration,raw=row;form='Pomada'
            else:name,form,duration,raw=row
            out.append(dict(name=name,tag='',form=form,duration=duration,raw=raw))
        elif key=='virus':
            name,function,form,duration,raw=row
            out.append(dict(name=name,tag=function.upper(),form=form,duration=duration,raw=raw))
        else:
            name,level,form,duration,raw=row
            if 'vacina' in form:
                tag='PREVENÇÃO';form='Ampola'
            else:tag='NÍVEL '+level
            out.append(dict(name=name,tag=tag,form=form,duration=duration,raw=raw))
    return out

def medicines(key,title='Medicamentos',size=4):
    allrows=med_rows(key)
    chunks=[allrows[i:i+size] for i in range(0,len(allrows),size)]
    for chunkid,rows in enumerate(chunks):
        header(title,len(current['pages']),current['count'])
        part=f'CONSULTA {chunkid+1}/{len(chunks)}' if len(chunks)>1 else 'CONSULTA DOS ITENS'
        text(part,32,469,13,'Inter600',ACC)
        top=445
        for i,row in enumerate(rows):
            y=top-81
            c.setFillColor(SOFT if i%2==0 else BG);c.rect(32,y,476,76,fill=1,stroke=0)
            icon(row['form'].lower(),42,y+17,.88)
            name=row['name'];tag=row['tag']
            namesize=25
            rightwidth=pdfmetrics.stringWidth(tag,'Inter600',11.5) if tag else 0
            while pdfmetrics.stringWidth(name,'Inter800',namesize)>402-rightwidth-12:namesize-=.5
            assert namesize>=19,(name,namesize)
            text(name,86,y+53,namesize,'Inter800')
            if tag:text(tag,498,y+57,11.5,'Inter600',ACC,'right')
            form=row['form']
            if row.get('detail'):form+=' • '+row['detail']
            text(form,86,y+32,16.8,'Inter')
            text(row['duration'],86,y+10,18,'Inter600')
            text(percent(row['raw']),498,y+10,23,'Inter800',ACC,'right')
            line(y,color=colors.HexColor('#C9C6BB'))
            coverage.append({'table':key,'row':DATA['tables'][key]['rows'][chunkid*size+i], 'percentage':percent(row['raw']),'page':len(pages)})
            top-=83
        para('Tempo de ação • acréscimo à carga de overdose.\nA porcentagem não é chance de overdose.',32,101,size=16.5,leading=22)
        text('Valores da documentação; podem variar no servidor.',32,46,11)
        footer();finish(f'{key}_Itens_{chunkid+1:02d}','medicines',rows)

def surgery(group):
    header('Chance e tempo da cirurgia',len(current['pages']),current['count'])
    rows=DATA['tables']['cirurgia']['rows']
    selected=[rows[i] for i in group]
    title='Instrumentos cirúrgicos' if group==[0,1] else 'Kit cirúrgico de campo' if group==[2] else 'IFAK e AFAK'
    text(title,32,467,24,'Inter800')
    if group==[0,1]:para('Cerâmico e branco • volume 1 em cada.',32,443,size=18.5)
    elif group==[2]:text('Volume 5',32,426,18.5)
    else:text('IFAK: volume 10 • AFAK: volume 20',32,426,18.5)
    for i,(label,col) in enumerate([('ÓRGÃO INTERNO',2),('BALA',3),('PERFURAÇÃO',4)]):
        y=322-i*81
        c.setFillColor(SOFT);c.rect(32,y,476,66,fill=1,stroke=0)
        icon('kit',44,y+13,.85)
        text(label,97,y+43,13,'Inter800')
        chance,seconds=selected[0][col].split(' / ')
        text(chance,97,y+12,25,'Inter800',ACC)
        text('de sucesso',97+pdfmetrics.stringWidth(chance,'Inter800',25)+9,y+15,16.5)
        text(seconds,493,y+17,23,'Inter600',align='right')
    para('Volume é o parâmetro do kit, sem unidade indicada.\nChance de sucesso não garante a cura.',32,122,size=17.5,leading=24)
    text('Valores da documentação; podem variar no servidor.',32,46,11)
    footer();finish('Cirurgia_'+('_'.join(str(v) for v in group)),'surgery',selected)
    for row in selected:coverage.append({'table':'cirurgia','row':row,'page':len(pages)-1})

def energy_cards():
    rows=DATA['tables']['sono']['rows']
    for n,subset in enumerate([rows[:3],rows[3:]]):
        header('Energéticos',len(current['pages']),current['count'])
        text(f'CONSULTA {n+1}/2',32,468,13,'Inter600',ACC)
        for i,row in enumerate(subset):
            name,power,seconds=row;y=348-i*101
            c.setFillColor(SOFT);c.rect(32,y,476,87,fill=1,stroke=0)
            icon('lata',44,y+20,1.0)
            text(name,100,y+53,26,'Inter800')
            text('Potência '+power,100,y+21,19,'Inter600')
            text(seconds+' / ml',490,y+23,22,'Inter800',ACC,'right')
            coverage.append({'table':'sono','row':row,'page':len(pages)})
        para('Tempo por 1 ml consumido, não por lata.\nPotência é recuperação do sono, não nível de doença.',32,114,size=17.5,leading=24)
        text('Valores da documentação; podem variar no servidor.',32,46,11)
        footer();finish(f'Energeticos_{n+1:02d}','energy',subset)

def sleep_signs():
    header('O sono dá sinais',len(current['pages']),current['count'])
    asset('sono',32,296,476,180);line(280)
    text('INDICADOR AMARELO',32,254,14,'Inter800',ACC)
    para('Bocejos e piora da visão.',32,239,size=23)
    text('INDICADOR VERMELHO',32,175,14,'Inter800',ACC)
    para('Pode haver desmaio por exaustão.',32,159,size=23)
    footer();finish('Sinais_do_sono')

def stages_rabies():
    header('A raiva pode avançar',len(current['pages']),current['count'])
    entries=[('1','INÍCIO','Fraqueza e alterações leves.'),('2','EVOLUÇÃO','Náusea e vômito podem impedir comer e beber.'),('3','QUADRO GRAVE','Febre intensa, exaustão e perda rápida de saúde.')]
    for i,(num,tag,body) in enumerate(entries):
        y=438-i*112
        c.setFillColor(ACC);c.circle(57,y-11,25,fill=1,stroke=0)
        text(num,57,y-21,29,'Inter800',BG,'center')
        text(tag,104,y,14,'Inter800')
        para(body,104,y-15,width=398,size=21,leading=27)
        if i<2:line(y-83)
    para('Procure tratamento após a exposição suspeita.\nEvite esperar o quadro ficar crítico.',32,105,size=18.5,leading=25)
    footer();finish('Progressao_da_raiva')

def psi_protection():
    header('Proteja-se antes de entrar',len(current['pages']),current['count'])
    c.setStrokeColor(INK);c.setLineWidth(6);c.circle(133,360,78,stroke=1)
    text('95%',133,350,45,'Inter800',ACC,'center')
    para('Proteção padrão\ndo capacete PSI',240,398,width=268,size=24,font='Inter600',leading=31)
    line(245)
    para('A proteção não é total.',32,225,size=24,font='Inter800')
    para('Antidepressivos ajudam a estabilizar a mente.\nSe o estado piorar, reduza a exposição.',32,172,size=21,leading=29)
    text('Intensidade e proteção podem variar no servidor.',32,65,13)
    footer();finish('Protecao_PSI','equipment')
    coverage.append({'table':'psi','row':DATA['tables']['psi']['rows'][0],'page':len(pages)-1})

def foundations_read():
    header('Como ler as fichas',len(current['pages']),current['count'])
    for y,kind,tag,body in [
        (465,'escudo','NÍVEL','É a potência para aquele efeito. Estágio é a evolução da condição.'),
        (342,'tempo','DURAÇÃO','É o tempo de ação. Não é prazo para cura nem intervalo entre doses.'),
        (219,'alerta','PORCENTAGEM','É acréscimo à carga de overdose. +80% não é 80% de chance.')]:
        icon(kind,38,y-50,1.1);text(tag,102,y-5,14,'Inter800',ACC)
        para(body,102,y-22,width=406,size=21,leading=28)
    para('A carga pode ultrapassar 100%. Consulte a ficha\ndo efeito: o mesmo item pode ter valores diferentes.',32,104,size=17.5,leading=23)
    footer();finish('Como_ler_as_fichas')

def forms():
    header('Três formas de usar',len(current['pages']),current['count'])
    rows=[('comprimido','COMPRIMIDO','Use o item correto. Embalagens têm dez unidades e podem ser combinadas com as do mesmo tipo.'),('ampola','AMPOLA','Precisa de seringa vazia e desinfetada para preparar a aplicação.'),('injetor','INJETOR','Já vem no aplicador. É de uso único e dispensa seringa separada.')]
    for i,(kind,tag,body) in enumerate(rows):
        y=465-i*129;icon(kind,42,y-55,1.1);text(tag,105,y-2,14,'Inter800',ACC)
        para(body,105,y-20,width=403,size=21,leading=28)
    footer();finish('Formas_dos_itens')

def disinfectants():
    header('Higiene evita complicações',len(current['pages']),current['count'])
    asset('sepse_higiene',32,292,476,195);line(278)
    para('Desinfete mãos e materiais contaminados antes dos procedimentos.',32,256,size=23,font='Inter600',leading=30)
    text('PRODUTOS LISTADOS',32,158,13,'Inter800',ACC)
    para('Tintura alcoólica\nSpray desinfetante',32,139,size=22,leading=31)
    footer();finish('Higiene','disinfection')
    for row in DATA['tables']['desinfeccao']['rows']:coverage.append({'table':'desinfeccao','row':row,'page':len(pages)-1})

def start(slug,title,label,subtitle,art,count,cover_size=50):
    global current
    current=dict(slug=slug,title=title,label=label,subtitle=subtitle,asset=art,count=count,cover_size=cover_size,pages=[])
    modules.append(current);(FINAL/slug).mkdir(exist_ok=True);cover()

def end():
    assert len(current['pages'])==current['count']+1,(current['slug'],len(current['pages']),current['count'])

def existing(slug,title,source):
    global current
    folder=BASE/source/'artes_finais'
    files=sorted(folder.glob('*.png'))
    assert len(files)==5
    pdf=next(folder.glob('*.pdf'))
    current=dict(slug=slug,title=title,count=4,pages=[],existing_pdf=str(pdf))
    (FINAL/slug).mkdir(exist_ok=True)
    for i,file in enumerate(files):
        dst=FINAL/slug/file.name;shutil.copy2(file,dst)
        assert hashlib.sha256(file.read_bytes()).digest()==hashlib.sha256(dst.read_bytes()).digest()
        current['pages'].append({'file':file.name,'type':'cover' if i==0 else 'card','existing_page':i})
    modules.append(current)
    key='sepse' if source=='sepse_visual' else 'overdose'
    for row in DATA['tables'][key]['rows']:coverage.append({'table':key,'row':row,'module':slug,'existing':True})

# 01. Foundations, route and hygiene.
start('01_Como_usar_os_medicamentos','Medicamentos','PREPARO','Uso e higiene dos itens','sepse_higiene',5,47)
foundations_read();forms()
steps('Ampola: prepare e aplique',[
    ('ampola','Separe os itens','Tenha a ampola correta e uma seringa vazia, desinfetada e em condições de uso.'),
    ('seringa','Encha a seringa','Combine a seringa vazia com a ampola e conclua a ação de encher.'),
    ('injetor','Aplique','Use a seringa carregada. Após o uso, ela fica vazia e contaminada.')])
steps('Reutilize com higiene',[
    ('seringa','Seringa usada?','Desinfete antes de preparar outra aplicação.'),
    ('escudo','Métodos descritos','Álcool ou fervura em panela com água sobre o fogo, conforme a documentação.'),
    ('alerta','Antes de tratar','Desinfete as mãos e os materiais contaminados, especialmente na cirurgia.')])
disinfectants();end()

# 02. Vaccines.
start('02_Vacinas_e_prevencao','Vacinas','PREVENÇÃO','Proteção antes da exposição','sepse_higiene',3)
steps('Previna antes de se expor',[
    ('escudo','Escolha pelo risco','Vaxicam para resfriado e gripe; Zerivax para vírus zumbi; Rabivax para raiva.'),
    ('ampola','Prepare a aplicação','As três vacinas são ampolas. Use seringa desinfetada.'),
    ('tempo','Acompanhe a proteção','Confira duração e carga de overdose antes de revacinar.')],
    'Vacina previne. Infecção já instalada exige o tratamento específico.')
medicines('vacinas','Vacinas e duração',3)
steps('A prevenção continua',[
    ('escudo','Frio e alimentação','Evite frio prolongado, comida estragada ou mal cozida e água suja.'),
    ('curativo','Contato e feridas','Reduza o contato com zumbis e proteja as feridas de contaminação.'),
    ('alerta','Proteção correta','Prepare a proteção para PSI. Vacina não é promessa de imunidade absoluta.')]);end()

# 03. Bruising.
start('03_Hematomas','Hematomas','HEMATOMAS','Pancadas e recuperação','hematomas',3)
scene('Pancada também machuca','hematomas',[
    ('Origem','Golpes de zumbis e armas contundentes podem causar hematomas.'),
    ('Efeito','Muitos hematomas podem reduzir a saúde do personagem.')])
steps('Ajude a recuperação',[
    ('pomada','Use a pomada','As pomadas listadas aceleram a recuperação dos hematomas.'),
    ('tempo','Acompanhe','Hematomas também desaparecem naturalmente com o tempo.'),
    ('escudo','Mesmo com proteção','A armadura pode impedir a perfuração e ainda deixar um hematoma.')]);medicines('hematomas','Pomadas para hematomas',3);end()

# 04. Concussion.
start('04_Concussao','Concussão','CONCUSSÃO','Depois de um impacto na cabeça','concussao',3)
scene('Impacto na cabeça','concussao',[
    ('Contexto','Pancada forte, explosão próxima ou tiro de baixo calibre no capacete podem causar concussão.'),
    ('Sinais','Dor de cabeça, tontura, visão borrada e coordenação instável.')])
steps('Observe e trate',[
    ('alerta','Considere o impacto','Visão borrada também pode aparecer por falta de sono. Observe o contexto.'),
    ('comprimido','Escolha a forma','Noopept é comprimido. Neirox existe em ampola e injetor, com tempos diferentes.'),
    ('tempo','Acompanhe a melhora','A documentação também descreve recuperação gradual com o tempo.')]);medicines('concussao','Tratamentos da concussão',3);end()

# 05. Wounds and surgery.
start('05_Ferimentos_e_cirurgia','Ferimentos e cirurgia','FERIMENTOS','Curativo, procedimento e suturas','sangue',6,43)
scene('Faça o curativo primeiro','sangue',[
    ('Tiro ou facada','Podem causar sangramento. Comece pelo curativo.'),
    ('Bandagem','A hemostática é mais eficaz que a comum ou o pano, segundo a documentação.')])
steps('O sangue continua saindo?',[
    ('curativo','Confira a lesão','Sangramento leve pode continuar até retirar o objeto por cirurgia.'),
    ('kit','Use a ferramenta adequada','Lesões em órgãos internos são mais difíceis. A chance depende do kit e da lesão.'),
    ('escudo','Prepare a higiene','Desinfete mãos e materiais contaminados antes do procedimento.')])
for group in ([0,1],[2],[3,4]):surgery(group)
scene('Depois da cirurgia','sepse_acompanhamento',[
    ('Suturas','Desinfete regularmente para reduzir o risco de sepse.'),
    ('Acompanhe','Observe a saúde e o sangramento. Alívio da dor não garante que a lesão foi resolvida.')]);end()

# 06. Hemostasis and blood recovery.
start('06_Perda_e_recuperacao_de_sangue','Sangue','SANGUE','Reduzir a perda e recuperar','sangue',5)
steps('São dois efeitos diferentes',[
    ('curativo','Trate a causa','Faça o curativo e cuide da lesão. Cirurgia pode ser necessária.'),
    ('gota','Hemostasia','Reduz a velocidade da perda de sangue e dá tempo para tratar a lesão.'),
    ('gota','Regeneração','Acelera a reposição do sangue perdido ao longo do tempo.')])
medicines('hemostasia','Para reduzir a perda',4)
medicines('sangue','Para recuperar sangue',4)
scene('Acompanhe a recuperação','sangue',[
    ('Atenção ao efeito','Erytromixelin tem nível 3 para hemostasia e nível 2 para regeneração.'),
    ('Uma aplicação','Estar nas duas fichas não significa aplicar duas doses em sequência.')]);end()

# 07. Cold, flu and pneumonia.
start('07_Resfriado_gripe_e_pneumonia','Resfriado e pneumonia','RESFRIADO / GRIPE','Frio, evolução e tratamento','resfriado',7,44)
scene('Frio prolongado adoece','resfriado',[
    ('Começo','A exposição prolongada ao frio pode causar resfriado ou gripe.'),
    ('Evolução','Sem tratamento, pode avançar para pneumonia e reduzir a saúde lentamente.')])
steps('Aqueça e acompanhe',[
    ('escudo','Reduza o frio','Procure um lugar aquecido e interrompa a exposição prolongada.'),
    ('comprimido','Confira o nível','Para este efeito, use medicamento de nível correspondente ou superior.'),
    ('tempo','Observe a resposta','Podem ser necessárias outras doses, mas não há intervalo universal definido.')],
    'Duração do efeito não é intervalo para repetir doses. Considere a carga de overdose.')
medicines('resfriado','Tratamentos do resfriado',4)
scene('Previna a exposição','resfriado',[
    ('Vaxicam','Vacina de prevenção: 14.400 s (4 h) e +80% de carga de overdose.'),
    ('Descanso','Dormir pode ajudar na recuperação de gripe leve de estágio 1. Não substitua o tratamento de quadros graves.')]);end()

# 08. Food poisoning.
start('08_Intoxicacao_alimentar','Intoxicação alimentar','INTOXICAÇÃO ALIMENTAR','Alimentos, água e ingestão','alimentar',4,44)
scene('O que você ingeriu?','alimentar',[
    ('Risco','Comida estragada ou mal cozida, frutas podres, cogumelos venenosos, água suja ou gasolina.'),
    ('Efeito','Náusea e vômito podem levar a desidratação e perda de saúde.')])
steps('Pare a fonte e cuide',[
    ('alerta','Interrompa o consumo','Pare de consumir a fonte suspeita.'),
    ('gota','Cuide da hidratação','A documentação orienta beber água. Água suja pode causar o problema.'),
    ('comprimido','Use a ficha correta','Observe nível, forma, duração e carga de overdose dos itens a seguir.')])
medicines('alimentar','Tratamentos alimentares',4);end()

# 09. Chemical poisoning.
start('09_Intoxicacao_quimica','Intoxicação química','INTOXICAÇÃO QUÍMICA','Depois da inalação de gás','quimica',3,44)
scene('Saiu de uma área com gás?','quimica',[
    ('Origem','A inalação de gases tóxicos pode causar intoxicação química.'),
    ('Evolução','Tosse pode avançar para náusea, vômito e perda severa de saúde.')])
steps('Saia da exposição',[
    ('escudo','Procure uma área segura','Interrompa a exposição ao gás.'),
    ('alerta','Considere a origem','Vômito também aparece na intoxicação alimentar. As fichas de tratamento são diferentes.'),
    ('ampola','Confira o formato','Neirocetal é ampola; AntiChem é injetor. Prepare e use a forma correta.')])
medicines('quimica','Tratamentos químicos',3);end()

# 10. Zombie virus.
start('10_Virus_zumbi','Vírus zumbi','VÍRUS ZUMBI','Contato, prevenção e tratamento','virus',4)
scene('Contato próximo tem risco','virus',[
    ('Transmissão','Gotículas e fluidos corporais. Ferimentos aumentam o risco durante o combate próximo.'),
    ('Proteção','Máscaras e armaduras podem reduzir o risco, segundo a documentação.')])
steps('Procure o item específico',[
    ('tempo','Aja após a suspeita','Procure o tratamento específico. No estágio terminal do vírus, a saúde cai rapidamente.'),
    ('injetor','Trate com Zivirol','Confira a forma: ampola e injetor têm valores diferentes.'),
    ('escudo','Previna com Zerivax','É vacina para antes da exposição, não tratamento da infecção instalada.')],
    'A referência descreve mais de 1 h de incubação. Esse tempo pode variar no servidor.')
medicines('virus','Zivirol ou Zerivax?',3)
scene('Ferida e vírus são diferentes','virus',[
    ('Após o ataque','Também pode haver contaminação da ferida, com risco de sepse.'),
    ('Confira a condição','Zivirol trata o vírus zumbi. Para a ferida infectada, consulte Sepse.')]);end()

# 11. Reuse the approved, corrected sepsis module unchanged.
existing('11_Sepse','Sepse','sepse_visual')

# 12. Rabies.
start('12_Raiva','Raiva','RAIVA','Mordida, evolução e tratamento','raiva',4)
scene('Foi mordido por um animal?','raiva',[
    ('Transmissão','Animais infectados, como lobos, podem transmitir raiva pela mordida.'),
    ('Começo discreto','A progressão é gradual. Os primeiros sinais podem ser leves.')])
stages_rabies();medicines('raiva','Tratamento e prevenção',4)
steps('Trate cedo e previna',[
    ('alerta','Observe a exposição','Considere a mordida e a evolução dos sinais. Procure tratamento sem esperar piorar.'),
    ('ampola','Tratamento específico','Rifampicin, Rabinoline e Rabinucoline são os itens de tratamento listados.'),
    ('escudo','Rabivax é vacina','Use como prevenção antes da exposição. Duração documentada: 14.400 s (4 h).')]);end()

# 13. Pain.
start('13_Dor','Dor','DOR','Alívio dos sintomas e causa','dor',6)
scene('Aliviar não resolve a causa','dor',[
    ('Trauma','A intensidade da dor depende da gravidade do trauma.'),
    ('Tratamento','Analgésico pode aliviar, mas não resolve sozinho sangramento, lesão interna ou infecção.')])
steps('Escolha pelo efeito de dor',[
    ('curativo','Cuide da causa','Trate também o ferimento ou a condição que acompanha a dor.'),
    ('comprimido','Compare o nível','Para dor, use analgésico de nível correspondente ou superior.'),
    ('alerta','Considere outros itens','Acompanhe a resposta e a carga de overdose ao combinar medicamentos.')])
medicines('dor','Analgésicos',4);end()

# 14. Reuse the completed overdose module unchanged.
existing('14_Overdose','Overdose','overdose_visual')

# 15. Sleep and energy drinks.
start('15_Sono_e_energeticos','Sono e energéticos','SONO','Descanso e recuperação','sono',6,45)
sleep_signs()
steps('Prepare o descanso',[
    ('sono','Procure um local quente','Perto de uma fogueira, dentro de casa, barraca ou saco de dormir.'),
    ('alerta','Confira os impedimentos','Não é possível dormir congelando, com fome ou com doença grave de estágio 2 ou superior.'),
    ('sono','Use o gesto de deitar','O gesto inicia o sono. Ficar de bruços para se movimentar é uma postura diferente.')])
scene('No saco de dormir','sono',[
    ('Ação do item','Usar o saco de dormir inicia a postura deitada. O atalho depende dos seus controles.'),
    ('Recuperação','Dormir recupera saúde e sangue e pode ajudar na gripe leve de estágio 1.')])
energy_cards()
steps('Energético tem outra função',[
    ('lata','Recuperação do sono','É um efeito de recuperação, não tratamento de uma infecção.'),
    ('tempo','Tempo por mililitro','O efeito total depende do volume consumido e das regras da versão.'),
    ('alerta','O impedimento continua','O energético não resolve automaticamente frio, fome ou doença grave.')]);end()

# 16. Mental health.
start('16_Saude_mental','Saúde mental','SAÚDE MENTAL','Estresse, contexto e cuidados','mental',4,47)
scene('Pânico e desorientação','mental',[
    ('Fatores','Estresse extremo, ataques de zumbis, zona PSI e consumo de carne humana podem afetar a mente.'),
    ('Sinais','Pânico, desorientação e alucinações são efeitos descritos.')])
steps('Considere o contexto',[
    ('escudo','Reduza a exposição','Afaste-se do fator de estresse quando possível.'),
    ('comprimido','Consulte a ficha','Os antidepressivos listados ajudam a estabilizar o estado mental.'),
    ('alerta','Confira outras causas','Alucinações também podem ocorrer por overdose. Considere os medicamentos usados.')],
    'Sono e saúde mental são sistemas diferentes. Energético não é tratamento da mente.')
medicines('mental','Cuidados da saúde mental',4);end()

# 17. PSI.
start('17_Zona_PSI','Zona PSI','ZONA PSI','Proteção e exposição psíquica','psi',3)
scene('Mais perto, mais intenso','psi',[
    ('Exposição','Aproximar-se do centro aumenta o efeito da zona e reduz a saúde mental.'),
    ('Sinais','Podem surgir pânico, alucinações e perda de controle do personagem.')])
psi_protection()
steps('Prepare, observe e recue',[
    ('escudo','Antes de entrar','Prepare o capacete PSI e consulte o módulo de saúde mental.'),
    ('alerta','Durante a exposição','Observe a mente. Ao chegar a zero, podem ocorrer ações imprevisíveis e fatais.'),
    ('escudo','Se o estado piorar','Reduza a exposição e cuide da recuperação ao sair.')],
    'Capacete e antidepressivos não garantem permanência ilimitada na zona.');end()

c.save()

# Compile the final reading order while preserving the two approved modules.
new_reader=PdfReader(REVIEW/'novas_paginas.pdf');writer=PdfWriter()
for module in modules:
    first_page=len(writer.pages)
    if module.get('existing_pdf'):
        reader=PdfReader(module['existing_pdf'])
        for page in reader.pages:writer.add_page(page)
    else:
        for page in module['pages']:writer.add_page(new_reader.pages[page['new_page']])
    module['pdf_start_page']=first_page+1
    for i,page in enumerate(module['pages']):page['pdf_page']=first_page+i+1
    writer.add_outline_item(module['title'],first_page)
writer.add_metadata({'/Title':'Black Bear | TerjeMedicine | Todos os módulos visuais','/Author':'Black Bear | Adaptação da documentação TerjeMods','/Subject':'Série visual em português para jogadores de DayZ'})
PDF=OUT/'Black_Bear_TerjeMedicine_Todos_os_Modulos_Visuais.pdf'
with PDF.open('wb') as f:writer.write(f)
doc=pdfium.PdfDocument(str(PDF))
for module in modules:
    for page in module['pages']:
        target=FINAL/module['slug']/page['file']
        if not module.get('existing_pdf'):
            bitmap=doc[page['pdf_page']-1].render(scale=2)
            im=bitmap.to_pil();im.save(target)
            im.close();bitmap.close()
    print(module['slug']+' '+str(len(module['pages']))+' PNGs',flush=True)
doc.close()

# Verify table-row coverage, dimensions, text, numbers, ordering and font usage.
expected={k:v['rows'] for k,v in DATA['tables'].items() if k not in ('ids1','ids2')}
for key,rows in expected.items():
    got=[item['row'] for item in coverage if item['table']==key]
    assert Counter(map(tuple,got))==Counter(map(tuple,rows)),(key,len(got),len(rows))
reader=PdfReader(PDF)
alltext='\n'.join(p.extract_text() for p in reader.pages)
assert '\ufffd' not in alltext
assert len(reader.pages)==sum(len(m['pages']) for m in modules)
assert len(modules)==17
for item in coverage:
    if 'percentage' in item:
        page_text=new_reader.pages[item['page']].extract_text()
        assert item['percentage'] in page_text,(item['table'],item)
for phrase in ['Rombiopental','Neirocetal','AntiChem','Comprimidos quelantes','Piperacilina','Promidol','6Energy','95%','+235%','+250%','+185%']:
    assert phrase in alltext,phrase
from PIL import Image, ImageDraw, ImageFont
for module in modules:
    for i,page in enumerate(module['pages']):
        with Image.open(FINAL/module['slug']/page['file']) as im:
            assert im.size==((1080,1080) if i==0 else (1080,1350)),(module['slug'],page['file'],im.size)

# Review contact sheets, not publishable tutorial replacements.
font=ImageFont.truetype(str(ROOT/'output'/'briefings_black'/'fontes'/'Inter-Regular.ttf'),18)
for module in modules:
    n=len(module['pages']);cols=min(5,n);rows=math.ceil(n/cols)
    sheet=Image.new('RGB',(cols*285,rows*390),'#d8d5cc');draw=ImageDraw.Draw(sheet)
    for j,page in enumerate(module['pages']):
        x=(j%cols)*285;y=(j//cols)*390
        with Image.open(FINAL/module['slug']/page['file']) as im:
            im.thumbnail((265,340));sheet.paste(im,(x+10,y+34))
        draw.text((x+10,y+8),str(j).zfill(2)+' / '+module['title'][:23],font=font,fill='#202522')
    sheet.save(REVIEW/(module['slug']+'.jpg'),quality=85)
catalog=Image.new('RGB',(1600,math.ceil(len(modules)/4)*455),'#e7e2d5');draw=ImageDraw.Draw(catalog)
for j,module in enumerate(modules):
    x=(j%4)*400;y=(j//4)*455
    with Image.open(FINAL/module['slug']/module['pages'][0]['file']) as im:
        im.thumbnail((370,370));catalog.paste(im,(x+15,y+15))
    draw.text((x+15,y+397),module['title'],font=font,fill='#202522')
    draw.text((x+15,y+425),str(len(module['pages']))+' imagens',font=font,fill='#202522')
catalog.save(OUT/'Catalogo_dos_17_modulos.jpg',quality=90)

manifest=dict(edition='2026-11-05',modules=modules,total_pngs=sum(len(m['pages']) for m in modules),tables_covered={k:len(v) for k,v in expected.items()},coverage=coverage,fonts=['Inter','Inter600','Inter800'],palette=['#F1EFE6','#202522','#D95527','#74786F'],percent_rule='incremento bruto x 100; não normalizar pelo máximo interno; não é probabilidade',checks=['17 módulos','todas as linhas das tabelas funcionais','dimensões de todos os PNGs','números e percentuais extraídos do PDF','nenhum caractere de substituição','Sepse e Overdose preservados por hash na cópia'])
(OUT/'manifesto_e_verificacao.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
texts=['# TerjeMedicine | Textos das artes\n']
for module in modules:
    texts.append('\n## '+module['title'])
    for page in module['pages']:
        texts.append('\n### '+page['file']+'\n\n'+reader.pages[page['pdf_page']-1].extract_text())
(OUT/'Textos_editaveis_das_artes.md').write_text('\n'.join(texts),encoding='utf-8')

readme=f'''# TerjeMedicine | Série visual completa

Edição de 05/11/2026. {len(modules)} módulos, {manifest['total_pngs']} imagens PNG.

## Como usar no fórum

Cada pasta contém um assunto. Use o arquivo iniciado por 00 como capa. As capas têm 1080 × 1080 px. As páginas seguintes têm 1080 × 1350 px; publique na ordem numérica. O contador de cada módulo não inclui a capa. Os textos explicam a condição e as ações; as fichas seguintes mantêm todos os itens e parâmetros documentados. As listas maiores foram divididas para preservar a leitura.

Sepse inclui a ficha corrigida. Overdose está incluída como módulo próprio. Não houve publicação no Discord.

## Base e limite da informação

Material em português, a partir do PDF fornecido e do guia completo conferido com a documentação oficial. Os valores são da documentação e podem variar com a versão e a configuração do servidor; esta produção não testa a configuração de produção do Black Bear. Não se inventaram intervalos, dose segura, teclas ou locais de obtenção. As ilustrações são simbólicas e não reproduzem a interface ou aparência exata dos itens.

Porcentagem de overdose = incremento bruto × 100, seguindo a apresentação dos itens do mod. +80% é acréscimo de carga, não probabilidade. Valores maiores que 100% são possíveis. Chance de cirurgia e proteção PSI têm seus próprios rótulos e não representam carga de overdose. Duração é tempo de ação, não prazo de cura ou intervalo de repetição. Níveis e tempos foram preservados por efeito.

## Identidade e produção

Inter real (Regular, SemiBold, ExtraBold); marfim #F1EFE6, carvão #202522, laranja #D95527, cinza #74786F. As ilustrações originais foram produzidas pela ferramenta integrada de imagens com referência aprovada. Não se geraram textos ou números dentro das ilustrações. A tipografia e os diagramas foram diagramados separadamente. Os PNGs são exportações da arte diagramada. Os desenhos de Sepse e Overdose aprovados foram preservados.

As pastas de imagens e os ZIPs por módulo são as entregas para uso. O PDF permite revisar a sequência completa. Os textos editáveis e o manifesto preservam o conteúdo para futuras alterações. Os identificadores técnicos do PDF original permanecem nos dados e no guia de referência; não foram acrescentados como instruções de console nas artes.

## Créditos e fontes

Mod original e documentação: Terje Bruoygard / TerjeMods. Adaptação didática e visual para Black Bear. A licença indicada pelo projeto é CC BY-NC 4.0. Esta adaptação não implica aprovação pelo autor.

- PDF fornecido: TerjeMedicine_Guia_PTBR.docx (1).pdf.
- Documentação: https://github.com/TerjeBruoygard/TerjeMods/blob/master/WIKI/en/Medicine/README.md
- Exibição de porcentagem: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeCore/Scripts/4_World/Classes/Medicine/TerjeConsumableEffects.c
- Tempo dos energéticos por ml: https://github.com/TerjeBruoygard/TerjeMods/blob/master/TerjeMedicine/Drinks/config.cpp
- Licença: https://github.com/TerjeBruoygard/TerjeMods/blob/master/LICENSE.md
'''
(OUT/'LEIA_PRIMEIRO.md').write_text(readme,encoding='utf-8')
shutil.copy2(BASE/'dados_tutorial.json',OUT/'dados_tutorial_referencia.json')
ZIPDIR=OUT/'pacotes_por_modulo';ZIPDIR.mkdir(exist_ok=True)
for module in modules:
    zpath=ZIPDIR/(module['slug']+'.zip')
    with ZipFile(zpath,'w',ZIP_DEFLATED) as z:
        for file in sorted((FINAL/module['slug']).glob('*.png')):z.write(file,arcname=module['slug']+'/'+file.name)
        z.writestr('LEIA_PRIMEIRO.txt','Use 00 como capa. Publique as demais imagens em ordem numérica. Valores da documentação do mod, sujeitos à configuração do servidor. Créditos: Terje Bruoygard / TerjeMods; adaptação para Black Bear.\n')
index=['# TerjeMedicine | Todas as imagens\n',f'{len(modules)} módulos • {manifest["total_pngs"]} PNGs. Capas 1080 × 1080; páginas 1080 × 1350.\n']
html=['<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Black Bear | TerjeMedicine</title><style>body{margin:0;background:#f1efe6;color:#202522;font:18px system-ui,sans-serif}header,main{max-width:1120px;margin:auto;padding:32px}h1{font-size:40px}nav{display:flex;flex-wrap:wrap;gap:12px}a{color:#9c3513}section{margin:60px 0;border-top:1px solid;padding-top:16px}.pages{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px}img{width:100%;height:auto;border:1px solid #d3cfc3}figure{margin:0}figcaption{font-size:14px;margin:8px 0;overflow-wrap:anywhere}</style><header><b>BLACK BEAR</b><h1>TerjeMedicine</h1><p>Série visual completa. Abra uma imagem para ver ou salvar no tamanho original. Use 00 como capa e publique as demais em ordem.</p><nav>']
for module in modules:html.append(f'<a href="#{module["slug"]}">{escape(module["title"])}</a>')
html.append('</nav></header><main>')
for module in modules:
    index.append('\n## '+module['title']+'\n')
    index.append(f'[Baixar este módulo em ZIP](<{(ZIPDIR/(module["slug"]+".zip")).as_posix()}>)\n')
    html.append(f'<section id="{module["slug"]}"><h2>{escape(module["title"])}</h2><p>{len(module["pages"])} imagens. Abra cada imagem para salvar no tamanho original.</p><div class="pages">')
    for page in module['pages']:
        file=FINAL/module['slug']/page['file']
        index.append(f'- [{page["file"]}](<{file.as_posix()}>)')
        rel=f'imagens/{module["slug"]}/{page["file"]}'
        html.append(f'<figure><a href="{rel}"><img loading="lazy" src="{rel}" alt="{escape(module["title"])}: {escape(page["file"])}"></a><figcaption>{escape(page["file"])}</figcaption></figure>')
    html.append('</div></section>')
html.append('</main><footer style="padding:32px">Referência: TerjeMods / Terje Bruoygard. Adaptação para Black Bear. Valores podem variar no servidor.</footer></html>')
(OUT/'INDICE_Todas_as_imagens.md').write_text('\n'.join(index),encoding='utf-8')
(OUT/'Galeria_TerjeMedicine.html').write_text('\n'.join(html),encoding='utf-8')
FULLZIP=ROOT/'output'/'Black_Bear_TerjeMedicine_Todas_as_Imagens.zip'
with ZipFile(FULLZIP,'w',ZIP_DEFLATED) as z:
    for file in sorted(FINAL.rglob('*.png')):z.write(file,arcname=file.relative_to(OUT))
    for name in ('LEIA_PRIMEIRO.md','Textos_editaveis_das_artes.md','manifesto_e_verificacao.json','dados_tutorial_referencia.json','INDICE_Todas_as_imagens.md','Galeria_TerjeMedicine.html','Direcao_e_prompts_das_ilustracoes.md'):
        z.write(OUT/name,arcname=name)
print(json.dumps({'modules':len(modules),'images':manifest['total_pngs'],'pdf_pages':len(reader.pages),'zip_bytes':FULLZIP.stat().st_size,'pdf':str(PDF),'zip':str(FULLZIP)},ensure_ascii=False),flush=True)
