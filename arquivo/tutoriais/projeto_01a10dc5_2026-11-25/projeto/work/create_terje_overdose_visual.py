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
import json

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'/'terjemedicine'/'overdose_visual';ASSETS=OUT/'ilustracoes';FINAL=OUT/'artes_finais';REVIEW=ROOT/'tmp'/'pdfs'/'overdose_visual'
FINAL.mkdir(parents=True,exist_ok=True);REVIEW.mkdir(parents=True,exist_ok=True)
for name,file in [('Inter','Inter-Regular.ttf'),('Inter600','Inter-SemiBold.ttf'),('Inter800','Inter-ExtraBold.ttf')]:pdfmetrics.registerFont(TTFont(name,str(ROOT/'output'/'briefings_black'/'fontes'/file)))
BG=colors.HexColor('#F1EFE6');INK=colors.HexColor('#202522');ACC=colors.HexColor('#D95527');SOFT=colors.HexColor('#E7E2D5');GRAY=colors.HexColor('#74786F')
PDF=FINAL/'Black_Bear_TerjeMedicine_Overdose_visual.pdf';c=canvas.Canvas(str(PDF),pagesize=(540,540));c.setTitle('TerjeMedicine - Overdose | tutorial visual');c.setAuthor('Black Bear | referência TerjeMods')
def text(t,x,y,size=20,font='Inter',color=INK,align='left'):
 c.setFillColor(color);c.setFont(font,size)
 if align=='center':c.drawCentredString(x,y,t)
 elif align=='right':c.drawRightString(x,y,t)
 else:c.drawString(x,y,t)
def paragraph(t,x,top,width=476,size=21,font='Inter',leading=None,color=INK):
 st=ParagraphStyle('p',fontName=font,fontSize=size,leading=leading or size*1.3,textColor=color,splitLongWords=False)
 p=Paragraph(escape(t).replace('\n','<br/>'),st);w,h=p.wrap(width,1000);p.drawOn(c,x,top-h);return top-h
def base(w,h,counter=None):
 c.setPageSize((w,h));c.setFillColor(BG);c.rect(0,0,w,h,fill=1,stroke=0);text('BLACK BEAR',32,h-38,14,'Inter800');c.setStrokeColor(INK);c.setLineWidth(.8);c.line(166,h-34,w-(81 if counter else 32),h-34)
 if counter:text(counter,w-32,h-38,14,'Inter600',align='right')
def header(lines,counter):
 base(540,675,counter);text('TERJEMEDICINE / OVERDOSE',32,603,12,'Inter600')
 for i,line in enumerate(lines):
  assert pdfmetrics.stringWidth(line,'Inter800',39)<=476,line
  text(line,32,553-i*46,39,'Inter800')
def asset(name,x,y,w,h):
 r=ImageReader(str(ASSETS/f'{name}.png'));iw,ih=r.getSize();sc=min(w/iw,h/ih);dw,dh=iw*sc,ih*sc;c.drawImage(r,x+(w-dw)/2,y+(h-dh)/2,width=dw,height=dh,mask='auto')
def separator(y):c.setStrokeColor(INK);c.setLineWidth(.8);c.line(32,y,508,y)
def footer():text('BLACK BEAR  /  GUIA VISUAL DO JOGADOR',32,25,10,'Inter600')

# Cover, same system as the approved Sepse cover.
base(540,540);text('TerjeMedicine',270,433,16,'Inter600',align='center');text('Overdose',270,374,56,'Inter800',align='center');text('Entenda a carga dos remédios',270,341,19,'Inter',align='center');asset('capa',83,45,374,286);c.showPage()

# 1. Native display convention and arithmetic, no claim of probability.
header(['A carga','se acumula'],'1/4')
text('Percentual do item = carga adicionada',32,468,18,'Inter600')
for x,val in [(32,'+80%'),(300,'+70%')]:
 c.setFillColor(SOFT);c.rect(x,358,208,84,fill=1,stroke=0);text(val,x+104,383,42,'Inter800',align='center')
text('+',270,383,32,'Inter600',align='center')
c.setStrokeColor(ACC);c.setLineWidth(3);c.line(270,338,270,313);p=c.beginPath();p.moveTo(260,322);p.lineTo(270,310);p.lineTo(280,322);c.drawPath(p)
text('150%',270,242,68,'Inter800',ACC,align='center');text('de carga acumulada no exemplo',270,213,18,'Inter600',align='center')
separator(188)
paragraph('Não é chance de overdose.\nA carga pode ultrapassar 100%.',32,169,size=21,font='Inter600',leading=28)
paragraph('Exemplo didático sem descontar a eliminação\npelo tempo. Não é orientação para combinar itens.',32,91,size=14.5,leading=19)
footer();c.showPage()

def eye_icon(x,y):
 c.saveState();c.translate(x,y);c.setStrokeColor(INK);c.setLineWidth(2.6);p=c.beginPath();p.moveTo(-32,0);p.curveTo(-14,24,14,24,32,0);p.curveTo(14,-24,-14,-24,-32,0);c.drawPath(p);c.setFillColor(ACC);c.circle(0,0,8,fill=1,stroke=0)
 for off in (-19,-2,15):
  p=c.beginPath();p.moveTo(off,-33);p.curveTo(off-7,-28,off+7,-23,off,-18);c.drawPath(p)
 c.restoreState()
def closed_eye(x,y):
 c.saveState();c.translate(x,y);c.setStrokeColor(INK);c.setLineWidth(3);p=c.beginPath();p.moveTo(-32,8);p.curveTo(-16,-10,16,-10,32,8);c.drawPath(p)
 for xx in (-23,0,23):c.line(xx,-1,xx*1.2,-14)
 c.setStrokeColor(ACC);c.line(-18,-29,18,-29);c.restoreState()
def heart_icon(x,y):
 c.saveState();c.translate(x,y);c.setStrokeColor(INK);c.setLineWidth(2.6);p=c.beginPath();p.moveTo(0,-25);p.curveTo(-65,10,-18,53,0,23);p.curveTo(18,53,65,10,0,-25);c.drawPath(p)
 c.setStrokeColor(ACC);c.line(0,12,0,-10);c.line(-8,-1,0,-11);c.line(8,-1,0,-11);c.restoreState()

# 2. Graphic timeline: illustrations with glows were discarded; native diagrams keep crisp edges.
header(['Reconheça os','três estágios'],'2/4')
rows=[(eye_icon,'1º estágio','Náusea e\nalucinações.'),(closed_eye,'2º estágio','Pode perder\na consciência.'),(heart_icon,'3º estágio','Saúde em estado crítico.\nHá risco de morte.')]
for i,(icon,label,body) in enumerate(rows):
 y=355-i*110;c.setFillColor(SOFT if i%2==0 else BG);c.rect(32,y,476,98,fill=1,stroke=0);icon(81,y+48);text(label,142,y+70,15,'Inter800',ACC);paragraph(body,142,y+58,width=350,size=21,leading=26)
separator(115);paragraph('Não espere o quadro piorar\npara acompanhar o personagem.',32,98,size=19.5,font='Inter600',leading=26)
footer();c.showPage()

# 3. The supplied guide lists water; no guarantee of full recovery in five minutes.
header(['Cuide e','acompanhe'],'3/4');asset('agua',32,275,476,218);separator(255)
paragraph('Evite novas doses sem necessidade.',32,237,size=21.5,font='Inter600',leading=28)
text('Água',32,169,27,'Inter800');text('300 s na referência  •  +0% de carga',32,139,18)
paragraph('É o tratamento informado no guia.',32,119,size=18,leading=24)
paragraph('Não significa cura garantida em 5 minutos.',32,72,size=15.5,font='Inter600',leading=21)
footer();c.showPage()

# 4. Prevention checklist, not a dosing schedule.
header(['Antes de usar','outro remédio'],'4/4')
items=['Confira o que já usou.','Veja a carga do próximo item.','Evite repetições\nsem necessidade.','Acompanhe os sintomas.']
c.setStrokeColor(GRAY);c.setLineWidth(1);c.line(52,409,52,167)
for i,value in enumerate(items):
 y=404-i*80;c.setFillColor(ACC);c.circle(52,y,18,fill=1,stroke=0);text(str(i+1),52,y-7,20,'Inter800',BG,align='center');paragraph(value,86,y+15,width=422,size=22,font='Inter600',leading=28)
separator(107);paragraph('Trate a doença sem ignorar\na carga dos medicamentos.',32,91,size=20,leading=26)
footer();c.showPage();c.save()

names=['00_Overdose_CAPA.png','01_Overdose_Carga.png','02_Overdose_Estagios.png','03_Overdose_Cuidados.png','04_Overdose_Prevencao.png']
d=pdfium.PdfDocument(str(PDF));assert len(d)==5
for i,name in enumerate(names):
 im=d[i].render(scale=2).to_pil();assert im.size==((1080,1080) if i==0 else (1080,1350));im.save(FINAL/name)
from PIL import Image,ImageDraw
sheet=Image.new('RGB',(1500,415),'#dcd9d0');draw=ImageDraw.Draw(sheet)
for i,name in enumerate(names):
 with Image.open(FINAL/name) as im:im.thumbnail((280,350));sheet.paste(im,(i*300+10,35));draw.text((i*300+10,12),name,fill='#202522')
sheet.save(REVIEW/'contato.png')

readme='''# Overdose - módulo visual de TerjeMedicine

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
'''
(OUT/'LEIA_PRIMEIRO.md').write_text(readme,encoding='utf-8')
r=PdfReader(str(PDF));roteiro=['# Overdose - texto das artes\n']
for i,page in enumerate(r.pages):roteiro.append(f"## {'Capa' if i==0 else str(i)+'/4'}\n\n"+(page.extract_text() or '')+'\n')
(OUT/'roteiro_das_artes.md').write_text('\n'.join(roteiro),encoding='utf-8')
(OUT/'verificacao.json').write_text(json.dumps(dict(module='Overdose',count=5,cover=[1080,1080],pages=[1080,1350],font='Inter',percent_formula='int(value * 100)',native_total_can_exceed_100=True),ensure_ascii=False,indent=2),encoding='utf-8')
package=ROOT/'output'/'Black_Bear_TerjeMedicine_Overdose_artes_finais.zip'
with ZipFile(package,'w',ZIP_DEFLATED) as z:
 for f in FINAL.iterdir():z.write(f,'artes_finais/'+f.name)
 for name in ('capa.png','agua.png'):z.write(ASSETS/name,'ilustracoes/'+name)
 for name in ('LEIA_PRIMEIRO.md','roteiro_das_artes.md','prompts_ilustracoes_v1.txt'):z.write(OUT/name,name)
print('OVERDOSE: capa + 4 páginas, PNGs nas dimensões exatas, PDF de revisão e pacote final.')
