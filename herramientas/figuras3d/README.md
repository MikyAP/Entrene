# Figuras 3D de Mi_Entreno

Programa que dibuja las figuras de los ejercicios (carpeta `mi3d/`). No forma parte de la app: solo hace falta para crear o corregir imágenes. No contiene datos personales.

- `g.c`: motor de dibujo (C).
- `kit.py`: la persona, la ropa, los músculos en rojo y los objetos (bancos, gomas, mancuernas, flechas…).
- `poses.py`: una función por ejercicio, con el inicio (`t=0`) y el final (`t=1`).
- `hoja.py`: hoja rápida para revisar posturas.
- `fin.py`: imágenes finales para la app.

```
gcc -O3 -ffast-math -march=native -fopenmp g.c -o g -lm
pip install pillow
python3 hoja.py todos prueba.png 0,0.5,1
python3 fin.py bandrow,slcalf          # guarda en ../../mi3d
```

**Añadir un ejercicio:** copiar una función parecida de `poses.py`, cambiar las posiciones de manos y pies, revisarla con `hoja.py` y sacar las finales con `fin.py`. En la app hay que añadir el id a `M3`.

**Historia:** el 29/12/2026 se rehízo desde cero porque el primer programa se perdió. Las posturas de los 80 primeros ejercicios no están aquí (salvo las 12 que se rehicieron ese mismo día: `extrot`, `shoulderpress`, `barbellcurl`, `reversecurl`, `rdl`, `tpullband`, `wallhs`, `woodchop`, `ohtricepscable`, `smithincline`, `pistol` y `sideplank`), solo sus imágenes en `mi3d/`. Si hay que cambiar alguno, se escribe su postura de nuevo.
