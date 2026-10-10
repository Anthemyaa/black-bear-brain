from pathlib import Path
import html, json, re, subprocess, sys
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding='utf-8')
base=Path.cwd()
source=base/'outputs/black_bear_teasers/20_roteiros_revisados_e_aprovacoes.json'
data=json.loads(source.read_text(encoding='utf-8'))
out=base/'output/pdf/black_bear_teasers'
tmp=base/'tmp/pdfs/black_bear_teasers_v20'
out.mkdir(parents=True,exist_ok=True)
tmp.mkdir(parents=True,exist_ok=True)
for name,file in [('BB','calibri.ttf'),('BBBold','calibrib.ttf'),('BBItalic','calibrii.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('BB',normal='BB',bold='BBBold',italic='BBItalic',boldItalic='BBBold')
ink=colors.HexColor('#202C33')
muted=colors.HexColor('#53646D')
accent=colors.HexColor('#B57922')
styles={
    'title':ParagraphStyle('title',fontName='BBBold',fontSize=25,leading=28,textColor=ink,spaceAfter=7),
    'meta':ParagraphStyle('meta',fontName='BB',fontSize=10.5,leading=14,textColor=muted,spaceAfter=9),
    'section':ParagraphStyle('section',fontName='BBBold',fontSize=11.5,leading=14,textColor=ink,spaceBefore=10,spaceAfter=4,keepWithNext=True),
    'body':ParagraphStyle('body',fontName='BB',fontSize=10.2,leading=13.5,textColor=ink,spaceAfter=5),
    'cell':ParagraphStyle('cell',fontName='BB',fontSize=9.6,leading=12.4,textColor=ink),
    'screen':ParagraphStyle('screen',fontName='BBBold',fontSize=10.1,leading=12.8,textColor=ink),
    'tablehead':ParagraphStyle('tablehead',fontName='BBBold',fontSize=10,leading=12,textColor=colors.white),
    'small':ParagraphStyle('small',fontName='BB',fontSize=9,leading=11.5,textColor=muted,spaceAfter=4),
    'status':ParagraphStyle('status',fontName='BBBold',fontSize=9.2,leading=12,textColor=colors.HexColor('#865414'),spaceAfter=7),
}
def esc(s):return html.escape(s).replace('\n','<br/>')
def p(s,style='body'):return Paragraph(esc(s),styles[style])
def norm(s):return re.sub(r'\s+','',s)
def ftime(x):return str(x).replace('.',',')
def page(canvas,doc):
    w,h=A4
    canvas.saveState()
    canvas.setFillColor(ink);canvas.rect(0,h-21*mm,w,21*mm,fill=1,stroke=0)
    canvas.setFont('BBBold',13);canvas.setFillColor(colors.white);canvas.drawString(16*mm,h-13.5*mm,'BLACK BEAR')
    canvas.setFont('BB',9);canvas.drawRightString(w-16*mm,h-13.5*mm,'TEASER | DIREÇÃO E CAPTAÇÃO')
    canvas.setStrokeColor(accent);canvas.setLineWidth(1.6);canvas.line(16*mm,h-25*mm,w-16*mm,h-25*mm)
    canvas.setStrokeColor(colors.HexColor('#D5DDE1'));canvas.setLineWidth(.4);canvas.line(16*mm,17*mm,w-16*mm,17*mm)
    canvas.setFont('BB',8.2);canvas.setFillColor(muted)
    canvas.drawString(16*mm,11*mm,'Roteiro proposto | 09/10/2026 | Sem diálogo e sem locução')
    canvas.drawRightString(w-16*mm,11*mm,f'{doc.page}')
    canvas.restoreState()

manifest=[]
for s in data['scripts']:
    if s['id'] not in [1,2,3,6,9]:continue
    beats=s['beats']
    assert beats[0][0]==0 and beats[-1][1]==s['duration']
    assert all(a[1]==b[0] for a,b in zip(beats,beats[1:]))
    assert all(a<b for a,b,_,_ in beats)
    pdf=out/f"{s['id']:02d}_{s['slug']}.pdf"
    story=[p(s['title'],'title'),p(f"{ftime(s['duration'])} segundos | {s['takes']} | AIDA + Ogilvy",'meta')]
    if s['conditional']:story.append(p('CAPTAÇÃO CONDICIONADA À VERSÃO PRONTA','status'))
    story+=[p('Contexto e ideia','section'),p(s['context']),p('Direção criativa, câmera e som','section'),p(s['direction']),p('Sequência e textos na tela','section')]
    cells=[[p('TEMPO','tablehead'),p('IMAGEM E AÇÃO','tablehead'),p('TEXTO NA TELA','tablehead')]]
    expected=[s['title'],s['context'],s['direction'],s['persuasion'],s['capture'],s['cta_note']]
    for a,b,im,txt in beats:
        cells.append([p(f'{ftime(a)} a {ftime(b)} s','cell'),p(im,'cell'),p(txt,'screen')])
        expected += [im,txt]
    t=Table(cells,colWidths=[23*mm,82*mm,73*mm],hAlign='LEFT')
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),ink),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F0F4F5'),colors.white]),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#D2DDE0')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story+=[t,p('Leitura persuasiva','section'),p(s['persuasion'],'small'),p('Orientação de captação','section'),p(s['capture'],'small'),Spacer(1,5),p('Textos: hook, nome da novidade e frase explicativa aparecem em momentos separados. O texto anterior sai antes do seguinte. Encerramento incluído na duração.','small'),p(s['cta_note'],'small'),p('Base: reunião de 05/10/2026 e revisão de mecânicas. Conteúdo detalhado no bloco PVE; distribuição no novo PVP não foi preenchida.','small')]
    doc=SimpleDocTemplate(str(pdf),pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=31*mm,bottomMargin=23*mm,title=f"Black Bear | {s['title']} | Roteiro de teaser",author='Black Bear | Direção criativa')
    doc.build(story,onFirstPage=page,onLaterPages=page)
    r=PdfReader(str(pdf));text='\n'.join(page.extract_text() for page in r.pages)
    missing=[x for x in expected if norm(x) not in norm(text)]
    assert not missing,(s['title'],missing)
    assert len(r.pages)==1,(s['title'],len(r.pages))
    (tmp/f"{s['id']:02d}_texto_extraido.txt").write_text(text,encoding='utf-8')
    poppler=Path(r'C:\Users\Izabella Villar\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe')
    renderprefix=tmp/f"{s['id']:02d}_{s['slug']}"
    subprocess.run([str(poppler),'-r','110','-png','-singlefile',str(pdf),str(renderprefix)],check=True,capture_output=True)
    manifest.append({'id':s['id'],'tema':s['title'],'duration_seconds':s['duration'],'pdf':str(pdf),'pages':len(r.pages),'bytes':pdf.stat().st_size,'png':str(renderprefix)+'.png','missing_text_blocks':0,'conditional':s['conditional']})

for group in range(3):
    subset=manifest[group*4:group*4+4]
    if not subset:continue
    sheet=Image.new('RGB',(920,670*((len(subset)+1)//2)),'#DCE3E6')
    for k,m in enumerate(subset):
        im=Image.open(m['png']).convert('RGB');im.thumbnail((440,623))
        x=(k%2)*460+(460-im.width)//2;y=(k//2)*670+8
        sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text(((k%2)*460+12,(k//2)*670+640),f"{m['id']:02d}. {m['tema']}",fill='#202C33')
    sheet.save(tmp/f'contact_{group+1}.png')
result={'date':data['date'],'status':'generated_rendered_text_checked_visual_review_pending','files':manifest,'mean_duration_seconds':sum(x['duration_seconds'] for x in manifest)/len(manifest)}
(base/'outputs/black_bear_teasers/20_manifesto_pdfs.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pdfs':len(manifest),'pages_total':sum(x['pages'] for x in manifest),'mean_duration_seconds':result['mean_duration_seconds'],'contact_sheets':3,'output_directory':str(out)},ensure_ascii=False))
