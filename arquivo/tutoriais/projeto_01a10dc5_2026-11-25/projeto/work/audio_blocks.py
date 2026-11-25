import av,numpy as np
def blocks(path,seconds=600):
 resampler=av.AudioResampler(format='s16',layout='mono',rate=16000)
 target=int(seconds*16000)
 parts=[];count=0;offset=0
 with av.open(str(path),mode='r') as container:
  for frame in container.decode(audio=0):
   for out in resampler.resample(frame):
    arr=out.to_ndarray().reshape(-1)
    parts.append(arr);count+=len(arr)
    if count>=target:
     a=np.concatenate(parts)
     yield offset,a[:target].astype(np.float32)/32768
     offset+=seconds;parts=[a[target:]];count=len(parts[0])
  for out in resampler.resample(None):
   arr=out.to_ndarray().reshape(-1);parts.append(arr);count+=len(arr)
  if count:yield offset,np.concatenate(parts).astype(np.float32)/32768
