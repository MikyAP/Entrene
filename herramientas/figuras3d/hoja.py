"""Hoja rápida de comprobación: python3 hoja.py id1,id2 (o 'todos') salida.png [t1,t2,...]"""
import sys;from poses import *;from PIL import Image,ImageDraw
ids=list(E) if sys.argv[1]=='todos' else sys.argv[1].split(',');ts=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '0,1').split(',')];n=300 if len(ids)*len(ts)>12 else 500
cols=max(1,4//len(ts)) if len(ts)<4 else 1;rows=-(-len(ids)//cols);o=Image.new('RGB',(cols*len(ts)*n,rows*n))
for i,k in enumerate(ids):
    for j,t in enumerate(ts):o.paste(render(E[k](t,t>=1),n,2),(((i%cols)*len(ts)+j)*n,(i//cols)*n))
    ImageDraw.Draw(o).text(((i%cols)*len(ts)*n+5,(i//cols)*n+4),k,fill=(40,40,60))
o.save(sys.argv[2])
