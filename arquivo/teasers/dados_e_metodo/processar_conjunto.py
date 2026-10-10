from pathlib import Path
import json,sys,subprocess,concurrent.futures
refs=json.loads((Path.cwd()/'work/referencias_usuario.json').read_text(encoding='utf-8'))
def run(ref):
    target=Path.cwd()/'work/video_refs'/(ref['id']+'.json')
    if target.exists() and json.loads(target.read_text(encoding='utf-8')).get('status')=='downloaded':
        return ref['id']+': ja acessivel'
    r=subprocess.run([sys.executable,'work/ler_referencias_video.py','--id',ref['id'],'--download'],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return r.stdout.strip()+' '+r.stderr[-500:]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    for result in pool.map(run,refs):
        print(result,flush=True)
