from pathlib import Path
import sys,json,argparse,traceback

sys.path.insert(0,str(Path.cwd()/'work/media_tools'))
from yt_dlp import YoutubeDL

p=argparse.ArgumentParser();p.add_argument('--id',required=True);p.add_argument('--download',action='store_true');args=p.parse_args()
out=Path.cwd()/'work/video_refs';out.mkdir(parents=True,exist_ok=True)
node=r'C:\Users\Izabella Villar\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe'
opts={'quiet':True,'noprogress':True,'no_warnings':False,'noplaylist':True,'socket_timeout':20,'retries':1,
      'js_runtimes':{'node':{'path':node}},'format':'135/134/bestvideo[height<=480]',
      'outtmpl':str(out/(args.id+'.%(ext)s')),'cachedir':False}
try:
    with YoutubeDL(opts) as ydl:
        raw=ydl.extract_info('https://www.youtube.com/watch?v='+args.id,download=False,process=False)
        if args.download:
            data=ydl.process_ie_result(raw,download=True)
        else:
            data=raw
        record={k:data.get(k) for k in ['id','title','channel','channel_id','duration','upload_date','webpage_url','view_count','like_count','description']}
        record['file']=ydl.prepare_filename(data) if args.download else None
        if args.download:
            audio_opts=dict(opts,format='140/bestaudio',outtmpl=str(out/(args.id+'.audio.%(ext)s')))
            with YoutubeDL(audio_opts) as audio_reader:
                audio_data=audio_reader.process_ie_result(raw,download=True)
                record['audio_file']=audio_reader.prepare_filename(audio_data)
        record['formats']=[{k:f.get(k) for k in ['format_id','ext','height','vcodec','acodec']} for f in data.get('formats',[])]
        record['status']='downloaded' if args.download else 'metadata'
        (out/(args.id+'.json')).write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({k:record[k] for k in ['id','title','channel','duration','status','file']},ensure_ascii=False))
except Exception as e:
    record={'id':args.id,'status':'failed','error':str(e)}
    (out/(args.id+'.json')).write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(record,ensure_ascii=False));sys.exit(1)
