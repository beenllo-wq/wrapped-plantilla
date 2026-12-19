"""
Genera los datos del Wrapped a partir de un CSV con una fila por alumno.

Uso:
    python3 herramientas/generar_datos.py alumnos.csv https://tu-dominio.vercel.app

Columnas obligatorias del CSV (una fila por alumno):
    email        email del alumno (NO se publica; solo va al listado de enlaces)
    nombre       nombre de pila tal y como se mostrará
    prog         clave del programa; tiene que existir en PROG dentro de index.html
    dias         días distintos con actividad en el campus durante el año
    mes          mes con más actividad (1-12)
    clases       clases en directo a las que asistió
    grab         grabaciones distintas que vio
    entregables  entregables completados en el año
    proyecto     1 si entregó el proyecto final, 0 si no
    noche        proporción de actividad entre las 22 h y las 6 h (0 a 1)
    finde        proporción de actividad en fin de semana (0 a 1)
    cohorte      personas de su misma edición

Qué hace:
    1. Crea un archivo d/<codigo>.json por alumno, con un código aleatorio
       imposible de adivinar. Ese código es el enlace personal.
    2. Escribe enlaces.csv (email + enlace) para importarlo en el CRM.
       enlaces.csv contiene emails: NO lo subas al repositorio.
"""
import csv, json, os, secrets, sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
entrada, dominio = sys.argv[1], sys.argv[2].rstrip('/')
os.makedirs('d', exist_ok=True)
NUM = ['dias', 'mes', 'clases', 'grab', 'entregables', 'cohorte']
filas = []
with open(entrada, newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        tok = secrets.token_urlsafe(9)
        datos = {'nombre': r['nombre'].strip(), 'prog': r['prog'].strip()}
        for k in NUM:
            datos[k] = int(float(r[k] or 0))
        datos['proyecto'] = str(r['proyecto']).strip() in ('1', 'true', 'True', 'sí', 'si')
        datos['noche'] = round(float(r['noche'] or 0), 3)
        datos['finde'] = round(float(r['finde'] or 0), 3)
        with open(f'd/{tok}.json', 'w', encoding='utf-8') as o:
            json.dump(datos, o, ensure_ascii=False)
        filas.append((r['email'].strip(), f'{dominio}/{tok}'))
with open('enlaces.csv', 'w', newline='', encoding='utf-8') as o:
    w = csv.writer(o); w.writerow(['Email', 'Enlace Wrapped']); w.writerows(filas)
print(f'{len(filas)} alumnos generados en d/ y enlaces.csv creado (no lo subas al repositorio).')
