from pathlib import Path
import sys,json,math
sys.path.insert(0,r'C:\Users\Izabella Villar\Documents\Codex\2026-10-05\files-mentioned-by-the-user-1\work\asr-packages')
import av,numpy as np
from PIL import Image,ImageDraw,ImageFont
root=Path.cwd()/'work/video_refs';out=Path.cwd()/'work/ref_analysis';out.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17)
refs=json.loads((Path.cwd()/'work/referencias_usuario.json').read_text(encoding='utf-8'))
for ref in refs:
    meta_path=root/(ref['id']+'.json')
    if not meta_path.exists():continue
    meta=json.loads(meta_path.read_text(encoding='utf-8'))
    if meta.get('status')!='downloaded':continue
    if (out/(ref['id']+'.coverage.json')).exists():continue
    duration=meta['duration'];targets=sorted(set(list(range(0,min(21,duration)))+list(range(25,duration,5))+[max(0,duration-1)]))
    samples=[];idx=0;frames=0;last=0
    with av.open(meta['file']) as media:
        for frame in media.decode(video=0):
            t=float(frame.time or 0);frames+=1;last=t
            if idx<len(targets) and t>=targets[idx]:
                im=frame.to_image().resize((300,169))
                samples.append((t,im));idx+=1
    sheets=[]
    for page,start in enumerate(range(0,len(samples),36)):
        subset=samples[start:start+36];im=Image.new('RGB',(1800,50+math.ceil(len(subset)/6)*195),'#141414');draw=ImageDraw.Draw(im)
        draw.text((12,12),f"{ref['index']:02} {meta['title']} | pagina {page+1}",font=font,fill='white')
        for n,(t,frame) in enumerate(subset):
            x=(n%6)*300;y=50+(n//6)*195;im.paste(frame,(x,y));draw.text((x+6,y+171),f'{int(t)//60:02}:{t%60:05.2f}',font=font,fill='white')
        path=out/(f"{ref['index']:02}_{ref['id']}_{page+1}.jpg");im.save(path,quality=90);sheets.append(str(path))
    af=0;audio_end=0;audio_chunks=[]
    with av.open(meta['audio_file']) as media:
        for f in media.decode(audio=0):
            a=f.to_ndarray();r=float(np.sqrt(np.mean(a.astype(float)**2)));t=float(f.time or 0);audio_end=t+f.samples/f.sample_rate;af+=f.samples
            audio_chunks.append((t,r))
    record={'id':ref['id'],'duration_metadata':duration,'video_last_timestamp':last,'video_frames_decoded':frames,'sampled_frames':len(samples),'sample_interval_after_20s':5,'audio_end':audio_end,'audio_samples_decoded':af,'sheets':sheets,'limitations':'Frames selecionados para leitura visual. Decodificacao integral nao equivale a assistir continuamente ou escutar. Audio decodificado para disponibilidade, sem julgamento auditivo.'}
    (out/(ref['id']+'.coverage.json')).write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    (out/(ref['id']+'.audio_rms.json')).write_text(json.dumps(audio_chunks),encoding='utf-8')
    print(json.dumps({k:record[k] for k in ['id','video_last_timestamp','sampled_frames','audio_end','sheets']},ensure_ascii=False),flush=True)
