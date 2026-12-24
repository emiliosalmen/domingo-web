"""Pone en /probar/ la Lite que construye el repositorio de la app, con los tres cambios del sitio: el enlace a la app completa,
los metadatos propios y el aviso para pantallas de menos de 760 px.
Uso: python3 _gen/lite.py [../domingo/web/lite.html]   (antes, en la app: node tools/build.mjs --lite)"""
import os, re, subprocess, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
org = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, '..', 'domingo', 'web', 'lite.html')
t = open(org, encoding='utf-8').read()
dst = os.path.join(RAIZ, 'probar', 'index.html')
def cambia(a, b):
    global t
    if t.count(a) != 1: raise SystemExit(f'«{a[:60]}» sale {t.count(a)} veces en la Lite; revisa el archivo')
    t = t.replace(a, b)
m = re.search(r"LITE_URL = '([^']+)'", t)
if not m: raise SystemExit('La Lite no trae LITE_URL')
cambia(m.group(0), "LITE_URL = 'https://domingo-app.com.mx/precio/'")
cambia('<title>Domingo Lite</title>', open(os.path.join(RAIZ, '_gen', 'lite-head.html'), encoding='utf-8').read().strip())
i = t.rindex('</body>')
t = t[:i] + open(os.path.join(RAIZ, '_gen', 'lite-aviso.html'), encoding='utf-8').read().strip() + t[i:]
open(dst, 'w', encoding='utf-8').write(t)
v = re.search(r"APP_VERSION = '([^']+)'", t)
print('probar/index.html, Lite', v.group(1) if v else '?', round(len(t.encode()) / 1e6, 1), 'MB')
