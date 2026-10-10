import pathlib,json,sys
root=pathlib.Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
cursor_path=root/'read_cursors.json'
cursors=json.loads(cursor_path.read_text(encoding='utf-8')) if cursor_path.exists() else {}
name=sys.argv[1] if len(sys.argv)>1 else '3-qmxhy2tczwfy.flac.jsonl'
p=root/name
if not p.exists():sys.exit(0)
lines=p.read_text(encoding='utf-8').splitlines()
start=cursors.get(name,0)
if len(sys.argv)>2:start=int(sys.argv[2])
for line in lines[start:]:
 s=json.loads(line);t=int(s['start']);print(f"{t//3600:02}:{t%3600//60:02}:{t%60:02} {s['speaker']}: {s['text']}")
cursors[name]=len(lines);cursor_path.write_text(json.dumps(cursors),encoding='utf-8')
