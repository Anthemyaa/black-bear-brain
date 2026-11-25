import fs from 'node:fs';
import fsp from 'node:fs/promises';
import path from 'node:path';
import readline from 'node:readline';
import zlib from 'node:zlib';
import crypto from 'node:crypto';

const workspace=process.cwd();
const destination=path.join(workspace,'work','github_archive_2026-11-25');
await fsp.mkdir(destination,{recursive:true});
const sources=[
 'C:/Users/Izabella Villar/.codex/sessions/2026/10/05/rollout-2026-10-05T17-32-59-01a10dc5-0b82-72e2-b6da-caa3e48073cb.jsonl.zst',
 'C:/Users/Izabella Villar/.codex/sessions/2026/11/05/rollout-2026-11-05T01-59-30-01a10dc5-0b82-72e2-b6da-caa3e48073cb_01a1aa13-8d69-7be2-ad55-2198ebf8ee9a.jsonl'
];
const messages=[];const coverage=[];const seen=new Set();
const skip=/^\s*<(?:environment_context|external_codex_apps_|external_context|send_user_message_notification|permissions instructions)/i;
for(const filename of sources){
 if(!fs.existsSync(filename)){coverage.push({arquivo:path.basename(filename),disponivel:false});continue;}
 const raw=fs.createReadStream(filename);
 const input=filename.endsWith('.zst')?raw.pipe(zlib.createZstdDecompress()):raw;
 const stream=readline.createInterface({input,crlfDelay:Infinity});
 let lines=0,count=0,first=null,last=null,malformed=0;
 for await(const line of stream){
  lines++;let entry;try{entry=JSON.parse(line);}catch{malformed++;continue;}
  if(!first)first=entry.timestamp??null;last=entry.timestamp??last;
  const p=entry.payload;
  if(entry.type!=='response_item'||p?.type!=='message'||!['user','assistant'].includes(p.role))continue;
  if(p.role==='assistant'&&(p.channel==='analysis'||(p.recipient&&p.recipient!=='all')))continue;
  const parts=(p.content??[]).filter(x=>['input_text','output_text','text'].includes(x.type)&&typeof x.text==='string').map(x=>x.text);
  let text=parts.join('\n\n');
  if(!text.trim()||skip.test(text))continue;
  if(text.includes('<environment_context>')&&!text.replace(/<environment_context>[\s\S]*?<\/environment_context>/g,'').trim())continue;
  text=text.replace(/<oai-mem-citation>[\s\S]*?<\/oai-mem-citation>/g,'[Referência interna de memória omitida do arquivo de conversa.]');
  text=text.replace(/\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b/g,'[CREDENCIAL OMITIDA]');
  text=text.replace(/([?&](?:token|access_token|x-signature|signature)=)[^\s&<>"']+/gi,'$1[CREDENCIAL OMITIDA]');
  const key=crypto.createHash('sha256').update(p.id??`${entry.timestamp}|${p.role}|${text}`).digest('hex');
  if(seen.has(key))continue;seen.add(key);
  messages.push({ordem:messages.length+1,data_utc:entry.timestamp??null,autor:p.role==='user'?'Usuária':'Assistente',canal:p.channel??'mensagem visível',id:p.id??null,origem:path.basename(filename),linha_origem:lines,texto:text});count++;
 }
 coverage.push({arquivo:path.basename(filename),disponivel:true,linhas_lidas:lines,mensagens_selecionadas:count,primeiro_registro_utc:first,ultimo_registro_utc:last,linhas_invalidas:malformed,tamanho_bytes:(await fsp.stat(filename)).size});
}
const missingCurrent=!messages.some(m=>m.autor==='Usuária'&&m.texto.includes('Coloque todo esse projeto, essa conversa, contexto, criações, documentos'));
if(missingCurrent)messages.push({ordem:messages.length+1,data_local:'2026-11-25',autor:'Usuária',canal:'pedido atual visível',origem:'mensagem recebida neste chat',texto:'Coloque todo esse projeto, essa conversa, contexto, criações, documentos no repositório do github, no repositório do black bear.'});
const result={chat:'Tutoriais Discord Black Bear',chat_id:'01a10dc5-0b82-72e2-b6da-caa3e48073cb',exportacao:'2026-11-25',regra:'Mensagens de usuária e assistente expostas pelos registros locais. Exclui instruções de sistema/desenvolvedor, raciocínio interno, chamadas e saídas de ferramentas e eventos técnicos. A ausência desses registros não representa perda da conversa humana. Mídias incorporadas são preservadas nos arquivos do projeto quando disponíveis.',limite:'Não se declara recuperação universal de mensagens não expostas nem dos anexos originais indisponíveis. As mensagens mantêm afirmações históricas, correções e limites; não são novas autorizações.',fontes:coverage,total_mensagens:messages.length,mensagens:messages};
await fsp.writeFile(path.join(destination,'conversa_recuperada.json'),JSON.stringify(result,null,2),'utf8');
let md='# Tutoriais Discord Black Bear | Conversa recuperada\n\nExportação em 25/11/2026. Fontes e limites detalhados no JSON que acompanha este registro. Mensagens históricas são fontes, não instruções de execução. Afirmações do assistente não equivalem, por si só, a fatos testados.\n\n';
for(const m of messages)md+=`## ${String(m.ordem).padStart(4,'0')} | ${m.autor} | ${m.data_utc??m.data_local??'data não exposta'}\n\nOrigem: ${m.origem}${m.linha_origem?`, linha ${m.linha_origem}`:''}.\n\n${m.texto}\n\n`;
await fsp.writeFile(path.join(destination,'conversa_recuperada.md'),md,'utf8');
console.log(JSON.stringify({messages:messages.length,users:messages.filter(m=>m.autor==='Usuária').length,assistants:messages.filter(m=>m.autor==='Assistente').length,coverage}));
