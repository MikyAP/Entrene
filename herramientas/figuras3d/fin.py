"""Imágenes finales para la app: python3 fin.py id1,id2 [carpeta]   (por defecto ../../mi3d)
   <id>-a.webp inicio · <id>-b.webp final con flecha (800 px) · <id>-m.webp animación (480 px, ida y vuelta)"""
import sys,os;from poses import *
out=sys.argv[2] if len(sys.argv)>2 else os.path.join(AQ,'..','..','mi3d');os.makedirs(out,exist_ok=True)
for k in(list(E) if sys.argv[1]=='todos' else sys.argv[1].split(',')):
    f=E[k];p=os.path.join(out,k)
    render(f(0,False),800,3).save(p+'-a.webp',quality=80,method=6);render(f(1,True),800,3).save(p+'-b.webp',quality=80,method=6)
    F=[render(f(i/13,False),480,3) for i in range(14)];F=F+F[12:0:-1]
    F[0].save(p+'-m.webp',save_all=True,append_images=F[1:],duration=[500]+[60]*12+[600]+[80]*12,loop=0,quality=62,method=4)
    print(k,[os.path.getsize(p+x)//1024 for x in('-a.webp','-b.webp','-m.webp')],flush=True)
