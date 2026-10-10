from pathlib import Path
import urllib.request,json,hashlib,zipfile,io,sys

target=Path.cwd()/'work/media_tools'
target.mkdir(parents=True,exist_ok=True)
for package in ['yt-dlp','yt-dlp-ejs']:
    metadata=json.load(urllib.request.urlopen('https://pypi.org/pypi/'+package+'/json'))
    item=next(x for x in metadata['urls'] if x['filename'].endswith('.whl'))
    content=urllib.request.urlopen(item['url']).read()
    assert hashlib.sha256(content).hexdigest()==item['digests']['sha256']
    with zipfile.ZipFile(io.BytesIO(content)) as z:
        for entry in z.infolist():
            path=(target/entry.filename).resolve()
            assert path.is_relative_to(target.resolve())
        z.extractall(target)
    print(package,metadata['info']['version'],'verified')
sys.path.insert(0,str(target))
import yt_dlp
print('Reader available')
