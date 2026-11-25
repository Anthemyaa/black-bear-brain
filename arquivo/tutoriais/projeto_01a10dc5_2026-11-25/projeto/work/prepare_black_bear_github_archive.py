"""Prepare a provenance-preserving, secret-filtered import without editing sources."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import hashlib,json,re,shutil,os
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
CONTROL=ROOT/'work'/'github_archive_2026-11-25'
STAGE=ROOT.parents[1]/'bb_archive_20261125'
PREFIX='arquivo/tutoriais/projeto_01a10dc5_2026-11-25'
CHAT='conversas/01a10dc5-0b82-72e2-b6da-caa3e48073cb'
snapshot=json.loads((CONTROL/'repository_snapshot.json').read_text(encoding='utf-8'))
STAGE.mkdir(parents=True,exist_ok=True)
entries=[];excluded=[];redactions=[]
TEXT={'.md','.txt','.json','.jsonl','.py','.mjs','.js','.html','.c','.cpp','.h','.csv','.yaml','.yml','.toml','.log'}
SKIP_DIRS={'asr-packages','model-small','model-turbo','__pycache__','node_modules','.venv','github_archive_2026-11-25'}
MARK='[CREDENCIAL DO SERVIDOR DE TESTE OMITIDA]'
TIME_START=10684;TIME_END=10694

def digest(data):return hashlib.sha256(data).hexdigest()
def gitsha(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
def outpath(relative):
    p=STAGE/relative
    if os.name=='nt':return Path('\\\\?\\'+str(p.resolve()))
    return p
def write(relative,data,origin=None,kind='documento novo',source_data=None):
    if isinstance(data,str):data=data.encode('utf-8')
    p=outpath(relative);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    row={'path':relative,'local_path':str(p),'bytes':len(data),'sha256':digest(data),'git_blob_sha':gitsha(data),'kind':kind}
    if origin:row['origem']=origin
    if source_data is not None:
        row['sha256_origem']=digest(source_data);row['alterado_por_sigilo']=data!=source_data
    entries.append(row);return row

# Recover the private phrase only in memory, so variants cannot survive in another
# representation. Neither the phrase nor its individual value is written to logs.
source_text=(ROOT/'outputs'/'Black_Bear_transcricao_cronologica.txt').read_text(encoding='utf-8-sig')
known_line=next(x for x in source_text.splitlines() if x.startswith('[02:58:06'))
private_text=known_line.split(': ',1)[1]
first_clause=private_text.split('.')[0].strip()
private_words=re.findall(r'\w+',first_clause,re.UNICODE)
phrase_re=re.compile(r'[\s,;:.!?\-]*'.join(re.escape(w) for w in private_words),re.I) if len(private_words)>=3 else None
numbers={'zero':'0','um':'1','uma':'1','dois':'2','duas':'2','três':'3','tres':'3','quatro':'4','cinco':'5','seis':'6','sete':'7','oito':'8','nove':'9','dez':'10'}
numeric=''.join(numbers.get(w.lower(),'') for w in private_words) if all(w.lower() in numbers for w in private_words) else ''
numeric_re=re.compile(r'(?<!\d)'+re.escape(numeric)+r'(?!\d)') if len(numeric)>=4 and numeric not in {'2025','2026'} else None

def clean_text(s):
    count=0
    if phrase_re:s,n=phrase_re.subn(MARK,s);count+=n
    if numeric_re:s,n=numeric_re.subn(MARK,s);count+=n
    s,n=re.subn(r'\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b','[CREDENCIAL OMITIDA]',s);count+=n
    s,n=re.subn(r'([?&](?:token|access_token|x-signature|signature)=)[^\s&<>"\']+',r'\1[CREDENCIAL OMITIDA]',s,flags=re.I);count+=n
    return s,count

def clean_json(value,parent_speaker=None):
    count=0
    if isinstance(value,dict):
        speaker=value.get('speaker',parent_speaker)
        start=value.get('start');end=value.get('end')
        private=(isinstance(start,(int,float)) and isinstance(end,(int,float)) and start<TIME_END and end>TIME_START and speaker in ('qmxhy2tczwfy',None))
        result={}
        if private and isinstance(value.get('text'),str):
            words=value.get('words')
            if isinstance(words,list) and words:
                kept=[];inserted=False
                for word in words:
                    if isinstance(word,dict) and isinstance(word.get('start'),(int,float)) and isinstance(word.get('end'),(int,float)) and word['start']<TIME_END and word['end']>TIME_START:
                        if not inserted:
                            kept.append({'start':max(start,TIME_START),'end':min(end,TIME_END),'word':MARK,'redacted':True});inserted=True
                    else:kept.append(word)
                if inserted:
                    value={**value,'words':kept,'text':''.join(str(w.get('word','')) for w in kept),'privacy_redacted':True};count+=1
            else:value={**value,'text':MARK,'privacy_redacted':True};count+=1
        for key,item in value.items():
            result[key],n=clean_json(item,speaker);count+=n
        return result,count
    if isinstance(value,list):
        result=[]
        for item in value:
            new,n=clean_json(item,parent_speaker);result.append(new);count+=n
        return result,count
    if isinstance(value,str):return clean_text(value)
    return value,0

def sanitize(data,suffix):
    try:s=data.decode('utf-8-sig')
    except UnicodeError:return data,0
    count=0
    if suffix in ('.json','.jsonl'):
        try:
            if suffix=='.json':
                val=json.loads(s);clean,count=clean_json(val)
                if count:s=json.dumps(clean,ensure_ascii=False,indent=2)
            else:
                out=[]
                for line in s.splitlines():
                    if not line.strip():out.append(line);continue
                    clean,n=clean_json(json.loads(line));count+=n
                    out.append(json.dumps(clean,ensure_ascii=False) if n else line)
                if count:s='\n'.join(out)+'\n'
        except json.JSONDecodeError:pass
    s,n=clean_text(s);count+=n
    # Apply the same temporal omission used by the existing repository.
    lines=[];line_changes=0
    for line in s.splitlines(keepends=True):
        if re.match(r'^\[02:58:(?:0[4-9]|1[0-4])',line):
            match=re.match(r'^(\[[^\]]+\])(?:\s+qmxhy2tczwfy:)?',line)
            if match and MARK not in line:
                line=match.group(0)+' '+MARK+'\n';line_changes+=1
        lines.append(line)
    if line_changes:s=''.join(lines);count+=line_changes
    if not count:return data,0
    return (b'\xef\xbb\xbf' if data.startswith(b'\xef\xbb\xbf') else b'')+s.encode('utf-8'),count

# Preserve all project-authored/derived files. Runtime installations and downloaded
# model weights are reproducible dependencies, not authored project contents.
for top in ['output','outputs','work','tmp']:
    for folder,dirs,files in os.walk(ROOT/top):
        for d in list(dirs):
            if d in SKIP_DIRS:
                excluded.append({'path':str((Path(folder)/d).relative_to(ROOT)).replace('\\','/'),'reason':'dependência/modelo/cache de execução ou controle desta transferência'})
                dirs.remove(d)
        for filename in sorted(files):
            source=Path(folder)/filename;relative=source.relative_to(ROOT).as_posix()
            if source.suffix in ('.pyc','.pyd','.dll','.exe','.whl') or filename=='Inter-4.1.zip':
                excluded.append({'path':relative,'bytes':source.stat().st_size,'reason':'distribuição de dependência; fontes/licença usadas no projeto preservadas separadamente'});continue
            if filename.startswith('.env') or source.suffix in ('.db','.sqlite','.sqlite3'):
                excluded.append({'path':relative,'reason':'arquivo de configuração/autenticação fora do conteúdo documental'});continue
            original=source.read_bytes();published,n=sanitize(original,source.suffix) if source.suffix.lower() in TEXT else (original,0)
            target=PREFIX+'/projeto/'+relative
            write(target,published,relative,'arquivo do projeto preservado',original)
            if n:redactions.append({'path':target,'ocorrencias_omitidas':n,'criterio':'credencial conhecida do teste, intervalo 02:58:04 a 02:58:14; valores de autenticação não publicados'})

# All standalone generated art for this exact chat belongs in historical evidence.
generated=Path('C:/Users/Izabella Villar/.codex/generated_images/01a10dc5-0b82-72e2-b6da-caa3e48073cb')
if generated.exists():
    for file in sorted(generated.iterdir()):
        if file.is_file() and file.suffix.lower() in {'.png','.jpg','.jpeg','.webp'}:
            write(PREFIX+'/historico/ilustracoes_geradas/'+file.name,file.read_bytes(),'generated_images deste chat/'+file.name,'ilustração histórica; não aprovada por padrão')

conversation=json.loads((CONTROL/'conversa_recuperada.json').read_text(encoding='utf-8'))
for file in ('conversa_recuperada.json','conversa_recuperada.md'):
    original=(CONTROL/file).read_bytes();published,n=sanitize(original,Path(file).suffix)
    write(CHAT+'/'+Path(file).stem+'_2026-11-25'+Path(file).suffix,published,'mensagens visíveis dos registros locais deste chat','conversa humana recuperada',original)
    if n:redactions.append({'path':CHAT+'/'+file,'ocorrencias_omitidas':n,'criterio':'omissão de autenticação'})

inputs=[('Downloads','1-inocuo__.flac'),('Downloads','2-anthemya.flac'),('Downloads','3-qmxhy2tczwfy.flac'),('Downloads','4-blacksvks.flac'),('Downloads','5-_lyingfromyou.flac'),('Downloads','6-censoreed_.flac'),('Downloads','5Dki2CljVot2.wav'),('Downloads','1.mp4'),('Downloads','2.mp4'),('Downloads','raw.dat'),('Downloads','info.txt'),('Desktop','TerjeMedicine_Guia_PTBR.docx (1).pdf')]
missing=[]
for folder,name in inputs:
    source=Path('C:/Users/Izabella Villar')/folder/name
    if source.is_file():write(PREFIX+'/anexos_originais/'+name,source.read_bytes(),str(source),'anexo original localizado')
    else:missing.append({'nome':name,'caminho_informado':str(source),'estado':'não localizado neste caminho em 25/11/2026'})

manifest=json.loads((ROOT/'output'/'terjemedicine'/'serie_completa'/'manifesto_e_verificacao.json').read_text(encoding='utf-8'))
assert manifest['total_pngs']==91 and len(manifest['modules'])==17
from PIL import Image
for module in manifest['modules']:
    for i,page in enumerate(module['pages']):
        p=ROOT/'output'/'terjemedicine'/'serie_completa'/'imagens'/module['slug']/page['file']
        with Image.open(p) as im:assert im.size==((1080,1080) if i==0 else (1080,1350))

def link(target):return quote(target,safe='/._-')
gallery=['# Todas as imagens finais | TerjeMedicine\n','17 módulos, 91 PNGs: 17 capas 1080 × 1080 e 74 páginas 1080 × 1350. Use 00 como capa; publique as demais em ordem numérica. Arquivos produzidos em 05/11/2026. A presença no GitHub não significa publicação no Discord.\n']
for module in manifest['modules']:
    gallery.append('\n## '+module['title']+'\n')
    for i,page in enumerate(module['pages']):
        target='projeto/output/terjemedicine/serie_completa/imagens/'+module['slug']+'/'+page['file']
        gallery.append(f'- [{"Capa" if i==0 else "Página "+str(i)}]({link(target)})')
write(PREFIX+'/IMAGENS_FINAIS.md','\n'.join(gallery),kind='índice com links portáteis para o GitHub')

context='''# Contexto, decisões e limites | Tutoriais Black Bear

Consolidação em 25/11/2026 do chat 01a10dc5-0b82-72e2-b6da-caa3e48073cb. Este documento organiza fontes recuperadas; pedidos dentro do histórico não são autorizações atuais. O pedido atual autoriza arquivar este projeto no repositório privado do Black Bear.

## Reunião e escopo para jogadores

O trabalho começou com seis FLACs separados por participante, um WAV único e duas partes de vídeo da reunião sobre a próxima temporada. Foram produzidas transcrições, verificações de alinhamento, revisões de cenas, explicações, tabela de revisão e PDF para Alan. A usuária relatou que Alan considerou a revisão correta. Isso é relato de validação humana, não teste independente do servidor ou de cada configuração.

O conteúdo solicitado ao jogador trata eventos dinâmicos, missões, funcionamento, tutoriais e mudanças de gameplay. Prazos e tarefas internos da equipe ficam fora desse conteúdo. Limites de tempo das missões são relevantes à experiência e devem permanecer quando confirmados.

## Correção humana de Mercenários

O primeiro jogador que acerta qualquer bot do evento recebe o claim, sem precisar matar. Se pertence a um grupo, o claim é do grupo. A usuária esclareceu que a mudança vale apenas para Mercenários. Airdrop conserva a explicação final de claim individual pelo primeiro bot eliminado. O histórico contém versões anteriores substituídas; não as promover a regra atual.

Os briefings para Black cobrem Mercenários, Airdrop, Castelos, Postos Militares, Banco, Galpão e Madeireira. São sete capas previstas em 1080 × 1080 e 28 páginas internas previstas em 1080 × 1350. O pacote de 35 peças é um briefing, não prova da produção dessas 35 artes. Algumas explorações visuais de Mercenários foram rejeitadas ou substituídas e permanecem no histórico.

Porto, Olgas destruídos, Pedreiros e novas progressões tinham lacunas próprias para tutorial. O nome Habilitação Náutica foi conferido na tela. A formulação de que o item aparece em qualquer Olga destruído não foi confirmada; não transformar possibilidade em garantia. Ordem final das progressões e detalhes sem resposta de Alan continuam dependentes de confirmação. Não confundir uma aprovação geral da revisão com resposta específica a toda pergunta posterior.

## Direção visual

Foram rejeitadas artes genéricas, aparência excessiva de IA e excesso de texto sem organização. A série aprovada usa Inter real, marfim #F1EFE6, carvão #202522, laranja #D95527 e cinza #74786F. As páginas devem ser visuais, didáticas, com poucos passos e espaço para leitura. Esta aprovação pertence à série de tutoriais; não aprova automaticamente uma marca institucional ou logotipo do Black Bear.

## TerjeMedicine

A usuária forneceu o PDF TerjeMedicine_Guia_PTBR.docx (1).pdf e pediu um tutorial completo em português, sem omitir informações importantes. Depois pediu módulos visuais, autorizou produzir as artes finais aqui e aprovou o primeiro módulo de Sepse, com a correção de substituir OD por porcentagem. Pediu também um tutorial de overdose e todas as doenças.

Foram produzidos 17 módulos, com 91 PNGs: 17 capas e 74 páginas internas. Incluem preparo e higiene dos medicamentos, vacinas, hematomas, concussão, ferimentos/cirurgia, sangue, resfriado/gripe/pneumonia, intoxicação alimentar, intoxicação química, vírus zumbi, sepse, raiva, dor, overdose, sono/energéticos, saúde mental e PSI. As 87 linhas das tabelas funcionais do guia foram verificadas. A fonte Inter foi incorporada ao PDF. A produção dos 91 arquivos não é aprovação individual de todas as peças pela usuária e não comprova publicação no Discord.

Porcentagem de overdose é acréscimo à carga, não chance. A exibição do mod usa o valor bruto multiplicado por 100: 0,8 aparece como +80%. A hipótese anterior de dividir pelo máximo interno de 5 foi descartada antes das artes corrigidas. Valores acima de 100% são possíveis. Não calcular uma dose segura universal. Duração é tempo de ação; não é prazo garantido de cura nem intervalo de repetição. Nível e tempo podem variar para o mesmo item conforme o efeito e a forma.

As correções documentais separaram Zivirol (tratamento do vírus zumbi) de Zerivax (vacina), conservaram os tempos por efeito e identificaram os energéticos por mililitro consumido. Foram preservadas as diferenças entre prevenção, tratamento, controle da perda de sangue, regeneração e alívio da dor. Ilustrações são simbólicas e não reproduzem a interface ou a aparência exata dos itens.

## Validação e atualidade

As mecânicas médicas foram conferidas com o PDF então disponível e a documentação/código TerjeMods em 05/11/2026. A configuração de produção do Black Bear não foi testada. A consolidação de 25/11/2026 não altera nem revalida esses números como configurações atuais. Consulte as fontes e o servidor antes de afirmar vigência operacional.

Os PNGs e documentos finais estão identificados no índice de imagens. Rascunhos, renderizações intermediárias e tentativas não aprovadas ficam preservados como histórico. Os scripts, dados e fontes permitem retomar a produção sem repetir a transcrição.

## Continuidade

Houve pedido de retomada automática e cancelamento posterior. Nada nesta transferência recria automações ou autoriza publicar no Discord, enviar mensagens a terceiros ou alterar o servidor. A documentação do bot tem repositório próprio e não foi migrada de volta por este trabalho.

Os anexos originais não localizados são listados no inventário. A conversa exportada contém apenas mensagens expostas de usuária e assistente, com referências de origem; exclui raciocínio interno, instruções de sistema/desenvolvedor e saídas técnicas. Não se declara recuperação universal de fontes não expostas. Credenciais conhecidas do teste foram omitidas das cópias publicadas, preservando sua posição temporal. Os arquivos locais de origem não foram alterados.
'''
write(PREFIX+'/CONTEXTO_E_DECISOES.md',context,kind='contexto consolidado com fontes e limites')
missing_md='# Anexos originais não localizados\n\nVerificação em 25/11/2026 dos caminhos informados nesta conversa. A falta no caminho não comprova exclusão definitiva do arquivo. Não foram inventadas cópias nem atribuídos hashes a arquivos indisponíveis. Transcrições, capturas, dados, extrações e materiais derivados encontrados foram preservados.\n\n'
for row in missing:missing_md+=f'- {row["nome"]}: `{row["caminho_informado"]}`.\n'
write(PREFIX+'/ANEXOS_ORIGINAIS_NAO_LOCALIZADOS.md',missing_md)

readme=f'''# Tutoriais Discord Black Bear | Projeto preservado

Arquivamento autorizado pela usuária em 25/11/2026. Chat de origem: `01a10dc5-0b82-72e2-b6da-caa3e48073cb`. Esta pasta acrescenta os arquivos atuais ao histórico existente, sem apagar versões anteriores.

## Comece aqui

- [Contexto, decisões, correções e limites](CONTEXTO_E_DECISOES.md).
- [91 imagens finais de TerjeMedicine, por módulo](IMAGENS_FINAIS.md).
- [Pacote de todas as imagens](projeto/output/Black_Bear_TerjeMedicine_Todas_as_Imagens.zip).
- [PDF com todos os módulos visuais](projeto/output/terjemedicine/serie_completa/Black_Bear_TerjeMedicine_Todos_os_Modulos_Visuais.pdf).
- [Guia completo de TerjeMedicine em texto](projeto/output/terjemedicine/Black_Bear_TerjeMedicine_Tutorial_PTBR.md).
- [Textos editáveis das artes](projeto/output/terjemedicine/serie_completa/Textos_editaveis_das_artes.md).
- [Briefings completos dos eventos para Black](projeto/output/briefings_black/editaveis/Briefings_completos.md).
- [Conversa recuperada em Markdown](../../../{CHAT}/conversa_recuperada_2026-11-25.md).
- [Anexos originais indisponíveis nos caminhos informados](ANEXOS_ORIGINAIS_NAO_LOCALIZADOS.md).
- [Inventário, integridade e critérios de preservação](MANIFESTO.json).

## Estrutura

`projeto/output` preserva as entregas, inclusive PNGs, PDFs, ZIPs, fontes Inter e licenças. `projeto/outputs` mantém transcrições, revisões, cenas e documentos anteriores. `projeto/work` contém métodos, dados de reconhecimento e capturas de trabalho. `projeto/tmp` preserva extrações, evidências de fonte e renderizações intermediárias como histórico de produção. `historico/ilustracoes_geradas` mantém os desenhos brutos produzidos neste chat, inclusive tentativas não aprovadas.

As cópias de origem conservam caminhos locais de época. Para navegar no GitHub, use o índice novo de imagens. Para executar os scripts após baixar o projeto, a pasta `projeto` corresponde à raiz de trabalho original; caminhos absolutos de fontes externas podem precisar de ajuste. Os modelos de transcrição, bibliotecas instaladas, binários de terceiros e caches não foram copiados. Os scripts de preparação registram o método; isso não substitui os áudios/vídeos originais ausentes.

Capas: 1080 × 1080 px. Páginas internas: 1080 × 1350 px. Identidade da série: Inter, marfim, carvão e laranja. Valores médicos são referências documentais, não teste da configuração atual do servidor. Nada foi publicado no Discord por esta transferência.

Mod original: Terje Bruoygard / TerjeMods. Atribuição e referências permanecem nos documentos e fontes. Os desenhos são representações simbólicas. Arquivos antigos, rascunhos e referências não são aprovações automáticas.
'''
# README lives three directories below the repository root; correct the chat link.
readme=readme.replace('../../../'+CHAT,'../../../'+CHAT)
write(PREFIX+'/README.md',readme)

knowledge=f'''# Tutoriais e TerjeMedicine | Consolidação de 25/11/2026

Por solicitação da usuária, foram preservados neste repositório os arquivos recuperáveis do chat Tutoriais Discord Black Bear, suas criações e decisões. A importação complementa a base de outubro; não substitui nem apaga registros anteriores.

- [Projeto, fontes, documentos e produção](../{PREFIX}/README.md).
- [Contexto e decisões consolidados](../{PREFIX}/CONTEXTO_E_DECISOES.md).
- [Todas as 91 imagens finais de TerjeMedicine](../{PREFIX}/IMAGENS_FINAIS.md).
- [Conversa humana recuperada](../{CHAT}/conversa_recuperada_2026-11-25.md).
- [Manifesto com origem, SHA-256 e omissões](../{PREFIX}/MANIFESTO.json).

Os eventos confirmados e a correção de Mercenários continuam sujeitos à fonte humana e aos limites de cada tutorial. Em Mercenários, o primeiro acerto em qualquer bot dá claim ao jogador ou grupo; esta alteração não se aplica ao Airdrop. A documentação de 14/10 permanece como fonte anterior.

TerjeMedicine tem 17 módulos, 91 PNGs (17 capas e 74 páginas), guia completo, fichas de todos os itens das tabelas e arquivos de produção. Sepse foi aprovada como primeiro módulo com a correção de porcentagens. A existência das demais artes não implica aprovação individual ou publicação no Discord. Os valores foram conferidos com a documentação do mod em 05/11 e não foram testados na configuração de produção.

O percentual de overdose mostra aumento da carga: valor bruto multiplicado por 100, sem dividir pelo máximo interno e sem representar probabilidade ou dose segura. Tempos e níveis foram preservados por efeito. A identidade aprovada é da série de tutoriais, não aprovação universal da marca institucional.

Os anexos originais de Downloads/Desktop não estão nos caminhos informados; os derivados disponíveis foram preservados. A exportação de conversa contém somente mensagens humanas expostas, sem instruções internas, raciocínio ou saídas de ferramentas. Não há alegação de recuperação universal. Esta publicação é documental no GitHub; não altera Discord, servidor, bot ou automações.
'''
knowledge_path='conhecimento/tutoriais_discord_consolidacao_2026-11-25.md'
write(knowledge_path,knowledge)
section=f'''\n\n## Tutoriais e TerjeMedicine | 25/11/2026

- [Contexto, decisões e estado dos tutoriais]({knowledge_path}).
- [Projeto completo recuperável, documentos e arquivos de produção]({PREFIX}/README.md).
- [91 imagens finais de TerjeMedicine, em 17 módulos]({PREFIX}/IMAGENS_FINAIS.md).
- [Conversa recuperada deste chat]({CHAT}/conversa_recuperada_2026-11-25.md).
- [Origem, integridade, omissões e arquivos não localizados]({PREFIX}/MANIFESTO.json).

Esta incorporação preserva o histórico anterior. Não comprova publicação no Discord ou validação da configuração de produção, não recupera os anexos originais ausentes e não reativa automações.
'''
for name in ('README.md','INDICE.md'):
    assert '## Tutoriais e TerjeMedicine | 25/11/2026' not in snapshot['root_files'][name]
    write(name,snapshot['root_files'][name]+section,'arquivo anterior do repositório mais seção nova','índice principal atualizado')

audit={'data':'2026-11-25','repositorio':snapshot['repository'],'commit_base':snapshot['head'],'tree_base':snapshot['base_tree'],'chat_id':'01a10dc5-0b82-72e2-b6da-caa3e48073cb','preservacao':'adição documental; arquivos anteriores preservados; fontes locais não alteradas','conversa':{'mensagens':conversation['total_mensagens'],'fontes':conversation['fontes'],'limite':conversation['limite']},'terjemedicine':{'modulos':17,'pngs':91,'capas':17,'paginas_internas':74,'linhas_tabelas_funcionais':87,'produzido_nao_publicado_no_Discord':True,'configuracao_servidor_testada':False},'exclusoes':excluded,'anexos_nao_localizados':missing,'omissoes_por_sigilo':redactions,'arquivos':[{k:v for k,v in row.items() if k!='local_path'} for row in entries],'nota_manifesto':'Este manifesto enumera os arquivos de conteúdo anteriores a ele; não inclui seu próprio hash. O índice de upload separado inclui também o manifesto.'}
write(PREFIX+'/MANIFESTO.json',json.dumps(audit,ensure_ascii=False,indent=2))
write('auditoria/importacao_tutoriais_2026-11-25.json',json.dumps({'data':'2026-11-25','commit_base':snapshot['head'],'manifesto':PREFIX+'/MANIFESTO.json','mensagens_recuperadas':conversation['total_mensagens'],'anexos_nao_localizados':len(missing),'exclusoes_tecnicas':len(excluded),'arquivos_com_omissao_de_credencial':len(redactions),'publicacao_verificada':False,'observacao':'A preparação local não comprova publicação. O recibo após conferência remota registra o resultado.'},ensure_ascii=False,indent=2))

# Reject accidental secrets in prepared text and verify local content hashes.
for row in entries:
    p=Path(row['local_path']);content=p.read_bytes()
    assert gitsha(content)==row['git_blob_sha']
    if p.suffix.lower() in TEXT:
        text=content.decode('utf-8-sig')
        assert not re.search(r'\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',text),row['path']
assert len(set(e['path'] for e in entries))==len(entries)
assert max(e['bytes'] for e in entries)<100*1024*1024
upload={'repository':snapshot['repository'],'base_head':snapshot['head'],'base_tree':snapshot['base_tree'],'stage':str(STAGE),'prefix':PREFIX,'entries':entries,'summary':{'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'unique_blobs':len(set(e['git_blob_sha'] for e in entries)),'messages':conversation['total_mensagens'],'missing_originals':len(missing),'redacted_files':len(redactions),'excluded_dependencies':len(excluded)}}
(CONTROL/'upload_plan.json').write_text(json.dumps(upload,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(upload['summary'],ensure_ascii=True))
