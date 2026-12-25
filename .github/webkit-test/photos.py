# stand-in photos (the real ones are not in the repo): photos.py page.html out_dir      needs Pillow, numpy
import re,sys,os
import numpy as np
from PIL import Image,ImageDraw
names=sorted(set(re.findall(r'assets/([\w.-]+)',open(sys.argv[1],encoding='utf8').read())));os.makedirs(sys.argv[2],exist_ok=True)
g=np.random.default_rng(1)
for n in names:
    im=Image.fromarray(g.integers(0,255,(90,72,3),dtype=np.uint8)).resize((720,900),Image.BICUBIC)
    im=Image.fromarray((np.asarray(im).astype(np.int16)+g.integers(-14,14,(900,720,3))).clip(0,255).astype('uint8'))
    d=ImageDraw.Draw(im);d.ellipse((160,120,560,780),fill=tuple(int(x) for x in g.integers(60,250,3)));d.text((300,440),n,fill=0)
    im.save(os.path.join(sys.argv[2],n),quality=78)
print(len(names),'photos')
