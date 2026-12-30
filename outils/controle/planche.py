# Planche des images d une vidéo : python3 planche.py /tmp/dossier 1 40 /tmp/planche.png
import glob,sys
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/t*.png')); a,b=int(sys.argv[2]),int(sys.argv[3]); f=f[a:b]
c=Image.new('RGB',(2400,-(-len(f)//3)*450),'white')
for i,x in enumerate(f): c.paste(Image.open(x).convert('RGB').resize((800,450)),((i%3)*800,(i//3)*450))
c.save(sys.argv[4])
