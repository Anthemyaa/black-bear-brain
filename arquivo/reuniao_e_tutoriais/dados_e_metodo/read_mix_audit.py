import pathlib,json,sys
root=pathlib.Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
p=root/'mix_audit.json';cursor=root/'mix_audit_seen.json'
if not p.exists():sys.exit(0)
seen=json.loads(cursor.read_text(encoding='utf-8')) if cursor.exists() else ['registro_da_tela']
for c in json.loads(p.read_text(encoding='utf-8'))['clips']:
 if c['name'] in seen:continue
 print('CLIP',c['name'],c['start'],c['end'])
 for s in c['segments']:print(round(s['start']),s['text'])
 seen.append(c['name'])
cursor.write_text(json.dumps(seen),encoding='utf-8')
