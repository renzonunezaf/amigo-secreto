# Pone un sello de versión nuevo en index.html y version.json.
# Correr antes de cada publicación: las páginas abiertas comparan su sello con version.json y se recargan solas.
import io, json, os, re, time

aqui = os.path.dirname(os.path.abspath(__file__))
sello = time.strftime('%Y%m%d-%H%M%S')
ruta = os.path.join(aqui, 'index.html')
s = io.open(ruta, encoding='utf-8').read()
s, n = re.subn(r'const V="[^"]*";', 'const V="%s";' % sello, s)
assert n == 1, 'no encontré el sello en index.html'
io.open(ruta, 'w', encoding='utf-8', newline='\n').write(s)
io.open(os.path.join(aqui, 'version.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps({'v': sello}) + '\n')
print('sello', sello)
