import sys, pathlib, urllib.request, json, zipfile, io, re, hashlib, importlib.metadata
from pip._vendor.packaging.requirements import Requirement
from pip._vendor.packaging.version import Version
from pip._vendor.packaging.specifiers import SpecifierSet
ROOT=pathlib.Path(__file__).resolve().parent
PACKAGES=ROOT/'asr-packages'
PACKAGES.mkdir(exist_ok=True)
sys.path.insert(0,str(PACKAGES))
env={'implementation_name':'cpython','implementation_version':'3.12.14','os_name':'nt','platform_machine':'AMD64','platform_release':'11','platform_system':'Windows','platform_version':'','python_full_version':'3.12.14','python_version':'3.12','sys_platform':'win32','extra':''}
def compatible(name):
 if name.endswith('-none-any.whl'): return True
 if not name.endswith('-win_amd64.whl'): return False
 tags=name[:-4].split('-')[-3:]
 return tags[0]=='cp312' and tags[1]=='cp312' or tags[1]=='abi3' and tags[0].startswith('cp3') and int(tags[0][2:])<=312
seen=set()
queue=[Requirement(s) for s in ['ctranslate2>=4,<5','tokenizers>=0.13,<1','onnxruntime>=1.14,<2','av>=11','huggingface-hub==0.25.2','tqdm']]
while queue:
 req=queue.pop(0)
 if req.marker and not req.marker.evaluate(env): continue
 name=req.name.lower().replace('_','-')
 if name in seen: continue
 try:
  installed=importlib.metadata.version(name)
  if Version(installed) in req.specifier:
   seen.add(name); print('Available',name,installed,flush=True);continue
 except importlib.metadata.PackageNotFoundError: pass
 data=json.load(urllib.request.urlopen('https://pypi.org/pypi/'+name+'/json',timeout=30))
 versions=sorted((Version(v) for v in data['releases'] if not Version(v).is_prerelease and Version(v) in req.specifier),reverse=True)
 chosen=None
 for v in versions:
  wheels=[f for f in data['releases'][str(v)] if compatible(f['filename']) and not f.get('yanked') and (not f.get('requires_python') or Version('3.12.14') in SpecifierSet(f['requires_python']))]
  if wheels: chosen=wheels[0];version=str(v);break
 if chosen is None: raise RuntimeError('No compatible wheel for '+str(req))
 print('Downloading',name,version,round(chosen['size']/1e6,1),'MB',flush=True)
 b=urllib.request.urlopen(chosen['url'],timeout=90).read()
 assert hashlib.sha256(b).hexdigest()==chosen['digests']['sha256']
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  meta=next(n for n in z.namelist() if n.endswith('.dist-info/METADATA'))
  text=z.read(meta).decode()
  z.extractall(PACKAGES)
 queue.extend(Requirement(line.split(':',1)[1].strip()) for line in text.splitlines() if line.startswith('Requires-Dist:'))
 seen.add(name)
 print('Ready',name,flush=True)
print('Dependencies ready',flush=True)
