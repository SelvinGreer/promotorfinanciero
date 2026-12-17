import os, shutil, time, sys, json
print('Parche: PASOS_HILO_V1 + REQ_IGUALES_V1 (Como trabajamos con hilo; Requisitos con tarjetas iguales)')
T = '/tmp/pfpasos'; F = 'index.html'
if not os.path.exists(F): print('NO TOQUE NADA. PISTA no encuentro index.html: estas en la carpeta de la pagina?'); sys.exit(0)
s = open(F, encoding='utf-8').read()
if 'PASOS_HILO_V1' in s: print('Ya estaba puesto: no toque nada'); sys.exit(0)
for i, (f, a, b) in enumerate(json.load(open(T + '/pares.json', encoding='utf-8'))):
    n = s.count(a)
    if n != 1: print('NO TOQUE NADA. PISTA par %d aparece %d veces' % (i + 1, n)); sys.exit(0)
    s = s.replace(a, b, 1)
d = '.respaldos'; os.makedirs(d, exist_ok=True)
shutil.copy2(F, d + '/index_' + time.strftime('%Y%m%d_%H%M%S') + '.html')
open(F, 'w', encoding='utf-8').write(s); open(T + '/cambio', 'w').write('1')
print('Cambiado: index.html (respaldo en .respaldos)')
