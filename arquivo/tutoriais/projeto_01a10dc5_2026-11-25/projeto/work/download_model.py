import urllib.request,pathlib,time,sys,json
repo=sys.argv[1] if len(sys.argv)>1 else 'Systran/faster-whisper-small'
folder=sys.argv[2] if len(sys.argv)>2 else 'model-small'
root=pathlib.Path(__file__).resolve().parent/folder
root.mkdir(exist_ok=True)
data=json.load(urllib.request.urlopen('https://huggingface.co/api/models/'+repo,timeout=30))
names=[s['rfilename'] for s in data['siblings'] if s['rfilename'] in ['config.json','tokenizer.json','vocabulary.txt','vocabulary.json','preprocessor_config.json','model.bin']]
names.sort(key=lambda x:x=='model.bin')
for name in names:
 p=root/name
 if p.exists():continue
 print('Downloading',name,flush=True)
 with urllib.request.urlopen('https://huggingface.co/'+repo+'/resolve/main/'+name,timeout=90) as r,p.open('wb') as f:
  total=0;last=time.monotonic()
  while b:=r.read(4*1024*1024):
   f.write(b);total+=len(b)
   if time.monotonic()-last>15:
    print('Downloaded',round(total/1e6),'MB',flush=True);last=time.monotonic()
 print('Saved',name,p.stat().st_size,flush=True)
