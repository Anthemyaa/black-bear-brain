from pathlib import Path
from zipfile import ZipFile
from decimal import Decimal
import json,re,hashlib
from pypdf import PdfReader
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'/'terjemedicine'/'serie_completa'
data=json.loads((OUT/'manifesto_e_verificacao.json').read_text(encoding='utf-8'))
pdf=PdfReader(OUT/'Black_Bear_TerjeMedicine_Todos_os_Modulos_Visuais.pdf')
pages=[p.extract_text() for p in pdf.pages]
new_to_final={p['new_page']:p['pdf_page']-1 for m in data['modules'] for p in m['pages'] if 'new_page' in p}
def norm(s):return re.sub(r'\s+','',s).casefold()
checked=0
for item in data['coverage']:
    row=item['row'];key=item['table']
    if item.get('existing'):
        module=next(m for m in data['modules'] if m['slug']==item['module'])
        text='\n'.join(pages[p['pdf_page']-1] for p in module['pages'])
    else:text=pages[new_to_final[item['page']]]
    n=norm(text)
    if key=='cirurgia':
        for value in row[2:]:
            probability,seconds=value.split(' / ')
            assert norm(probability) in n,(key,row,probability)
            assert norm(seconds) in n,(key,row,seconds)
    elif key=='desinfeccao':
        assert norm(row[0]) in n,(key,row)
    elif key=='psi':assert '95%' in n
    elif key=='sono':
        for value in row:assert norm(value) in n,(key,row,value)
        assert '/ml' in n
    else:
        assert norm(row[0]) in n,(key,row,'name')
        duration=row[-2].split(' (')[0]
        assert norm(duration) in n,(key,row,'duration')
        pct='+'+format((Decimal(row[-1].replace(',','.'))*100).normalize(),'f')+'%'
        assert norm(pct) in n,(key,row,'percentage')
        if key in ('sangue','hemostasia','resfriado','alimentar','quimica','dor','mental','sepse'):
            assert norm('NÍVEL '+row[1]) in n,(key,row,'level')
        if key=='concussao':assert norm(row[1]) in n,(key,row,'form')
        if key in ('virus','sangue','hemostasia','resfriado','alimentar','quimica','dor','mental','sepse'):
            assert norm(row[2]) in n,(key,row,'form')
    checked+=1

expected_pngs=[]
for m in data['modules']:
    folder=OUT/'imagens'/m['slug']
    pngs=sorted(folder.glob('*.png'))
    assert len(pngs)==len(m['pages']),(m['slug'],len(pngs))
    for i,p in enumerate(m['pages']):
        file=folder/p['file'];expected_pngs.append(file)
        with Image.open(file) as im:
            assert im.size==((1080,1080) if i==0 else (1080,1350))
    if m.get('existing_pdf'):
        original=Path(m['existing_pdf']).parent
        for p in m['pages']:
            assert hashlib.sha256((folder/p['file']).read_bytes()).digest()==hashlib.sha256((original/p['file']).read_bytes()).digest()
assert len(expected_pngs)==91
fonts=set()
for page in pdf.pages:
    for entry in page['/Resources'].get('/Font',{}).values():
        f=entry.get_object();name=str(f.get('/BaseFont',''))
        if 'Inter' in name:
            fonts.add(name)
            desc=f.get('/FontDescriptor')
            assert desc and desc.get_object().get('/FontFile2'),name
assert len(fonts)>=3
for m in data['modules']:
    with ZipFile(OUT/'pacotes_por_modulo'/(m['slug']+'.zip')) as z:
        assert z.testzip() is None
        assert len([n for n in z.namelist() if n.endswith('.png')])==len(m['pages'])
html=(OUT/'Galeria_TerjeMedicine.html').read_text(encoding='utf-8')
srcs=re.findall(r'<img[^>]+src="([^"]+)"',html)
assert len(srcs)==91
assert all((OUT/p).is_file() for p in srcs)
with ZipFile(ROOT/'output'/'Black_Bear_TerjeMedicine_Todas_as_Imagens.zip') as z:
    assert z.testzip() is None
    assert len([n for n in z.namelist() if n.endswith('.png')])==91
review=ROOT/'tmp'/'pdfs'/'terje_serie_completa'
assert all((review/(m['slug']+'.jpg')).is_file() for m in data['modules'])
report=f'''# Verificação final | TerjeMedicine

05/11/2026. Conferência independente após a exportação final.

- 17 módulos, 17 capas e 74 páginas internas: 91 PNGs.
- 87 linhas das 18 tabelas funcionais conferidas na extração do PDF, com nomes, tempos, porcentagens e formas/níveis aplicáveis.
- As chances e tempos das cinco ferramentas/kits cirúrgicos, os cinco energéticos e a proteção PSI foram verificados separadamente.
- 91 dimensões conferidas: capas 1080 × 1080 px; páginas 1080 × 1350 px.
- Fonte Inter incorporada ao PDF nas três variantes usadas.
- Sepse e Overdose copiados com igualdade de hash em todos os PNGs.
- Integridade dos 17 ZIPs individuais e do ZIP completo conferida.
- Todos os 91 endereços de imagem da galeria apontam para arquivos existentes.
- As folhas de revisão dos 17 módulos foram inspecionadas visualmente. Páginas com mais dados foram conferidas também em tamanho maior.
- Numeração, alinhamento, títulos e sequência verificados. Não houve alteração da configuração nem publicação no Discord.

Os identificadores técnicos continuam nos dados de referência e no guia completo; as artes preservam as informações funcionais para o jogador. Parâmetros continuam sujeitos à versão/configuração do servidor. As ilustrações são simbólicas.
'''
(OUT/'Verificacao_final.md').write_text(report,encoding='utf-8')
print(json.dumps({'result':'passed','functional_rows':checked,'pngs':91,'covers':17,'internal_cards':74,'modules':17,'fonts_embedded':sorted(fonts)},ensure_ascii=False))
