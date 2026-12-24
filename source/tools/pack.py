import base64
from pathlib import Path
ROOT=str(Path(__file__).resolve().parent.parent)
b=base64.b64encode(open(ROOT+'/web/scene.bin','rb').read()).decode();open(ROOT+'/web/geometry.json','w').write('{"about":"mesh buffers for tour.js, base64; offsets are in scene.json","data":[\n'+',\n'.join('"'+b[i:i+4000]+'"' for i in range(0,len(b),4000))+'\n]}')
