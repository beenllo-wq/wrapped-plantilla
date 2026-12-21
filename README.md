# Wrapped anual · Plantilla

Web tipo "Spotify Wrapped" para que cada alumno vea su año de formación en unas pocas pantallas y lo comparta en Instagram (historias 9:16) o LinkedIn (carrusel 4:5).

Es la plantilla del **Wrapped 2026 de Nuclio Digital School**, sin datos de alumnos. Trae tres alumnos inventados para verla funcionando:

- `/ejemplo-ux-001`, alumna de UX/UI con proyecto final entregado
- `/ejemplo-data-02`, alumno de Data con perfil "Búho nocturno"
- `/ejemplo-auto-03`, alumna de Automation con perfil "Fines de semana en órbita"

## Cómo funciona

- **Una web estática** (un solo `index.html`), sin servidor ni base de datos.
- **Cada alumno tiene un enlace personal** con un código aleatorio: `tu-dominio.com/<codigo>`. La web lee el archivo `d/<codigo>.json` y monta sus pantallas. Nadie tiene que registrarse.
- **En la web solo va el nombre de pila y las cifras.** Los emails no se suben nunca: van únicamente al listado `enlaces.csv`, que se importa al CRM para enviar a cada alumno su enlace por email.
- Las imágenes para compartir se generan en el propio navegador del alumno. En el móvil se abre el menú de compartir del teléfono; en el ordenador se descargan.

## De dónde salen los datos (importante)

**En Nuclio, los datos salen de descargas de Moodle.** No hay ninguna conexión directa con la plataforma. Se descargaron dos informes estándar de cada curso del año:

1. **Registros (logs)** del curso: cada acción de cada alumno con fecha y hora. De aquí salen los días de actividad, el mes más intenso, las clases en directo (marcas de asistencia), las grabaciones vistas y el % de actividad de noche y en fin de semana.
2. **Informe de finalización de actividades**: qué actividades completó cada alumno. De aquí salen los entregables y si entregó el proyecto final.

Después se cruzaron esos informes con un script propio, se descartaron alumnos con muy poca actividad (menos de 5 días) y menores de edad, y se calcularon las cifras de cada alumno.

**Cada plataforma se tendrá que adaptar.** Otro Moodle puede servir casi igual, aunque los nombres de las actividades (clases, grabaciones, entregables) cambian de una escuela a otra y hay que revisar qué cuenta como cada cosa. Otra plataforma (Teachable, Kajabi, Thinkific, una propia…) tendrá otros informes o una API, y habrá que ver qué datos equivalentes ofrece. Lo único que la web necesita es, al final, **un CSV con una fila por alumno** con las columnas descritas en `herramientas/generar_datos.py`. Cómo se llega a ese CSV depende de cada plataforma.

Si una cifra no existe en vuestra plataforma (por ejemplo, no hay grabaciones), conviene quitar esa pantalla en `slides()` en lugar de mostrar ceros.

## Pasos para una nueva edición

1. **Sacar el CSV de alumnos** desde vuestra plataforma (ver apartado anterior).
2. **Generar los datos:**
   `python3 herramientas/generar_datos.py alumnos.csv https://vuestro-dominio`
   Crea la carpeta `d/` (un archivo por alumno) y `enlaces.csv` (email + enlace).
3. **Personalizar `index.html`:**
   - `PROG`: un bloque por programa, con nombre, frase de portada, perfil, 3 herramientas e hito. La clave tiene que coincidir con la columna `prog` del CSV.
   - `TOT`: las cifras globales de la escuela (alumnos, clases, asistencias…) que salen en la pantalla de comunidad.
   - `perfil()`: los perfiles de estudio y sus umbrales.
   - `postText()`: el texto que se copia al compartir en LinkedIn.
   - La marca (logo, colores, tipografías, imágenes): ver «Cómo poner vuestra marca».
4. **Publicar** en Vercel (o en cualquier hosting estático): "Add New Project", elegir el repositorio, preset "Other" y "Deploy". El archivo `vercel.json` ya hace que `/<codigo>` abra la web.
5. **Importar `enlaces.csv` al CRM** en una propiedad de contacto y mandar el email con el enlace personal como token.

## Cómo poner vuestra marca

La plantilla lleva la marca de Nuclio. Antes de publicar, cambiad esto (todo está en `index.html`, salvo las imágenes y las tipografías):

| Qué | Dónde |
|---|---|
| **Logo** | La constante `LOGO`: es el SVG del logo, en blanco. Pegad el vuestro en su lugar (en una sola línea, con `fill="white"`). En las pantallas amarillas se pasa a negro solo. |
| **Color principal** | La variable `--y` (al principio del `<style>`, ahora `#FFC630`). Además, los brillos usan ese mismo amarillo escrito como `rgba(255,198,48,…)`: buscadlo y sustituidlo por vuestro color en formato RGB. |
| **Tipografías** | Carpeta `fonts/` (Manrope para el texto y Space Mono para las etiquetas). Si cambiáis de letra, cambiad también los `@font-face` y las referencias a `Manrope` y `Space Mono` del CSS. |
| **Cifras de la escuela** | La constante `TOT` (alumnos, clases, asistencias…), que sale en la pantalla «La tripulación». **Ahora tiene las cifras de Nuclio: cambiadlas sí o sí.** |
| **Nombre de la escuela en los textos** | Buscad «Nuclio» en `index.html`: aparece en el título de la pestaña, en el texto que se copia para LinkedIn (`postText()`) y en algunos mensajes. |
| **Cuenta de Instagram** | Buscad `@nuclioschool` (instrucciones para compartir la historia) y poned la vuestra. |
| **Email de aviso** | El mensaje de «Este enlace no es válido» menciona el email que reciben los alumnos: ajustad el asunto al vuestro. |
| **Año** | El año aparece en los textos y en el «2026» de puntos de la portada (`dots26()`). Para otra edición, buscad «2026» y cambiadlo. |
| **Imágenes de fondo** | Carpeta `img/` (formato WebP, unos 720 px de ancho). Son de Nuclio: sustituidlas por las vuestras manteniendo el nombre del archivo, o cambiad los nombres en el objeto `FX`. |

Consejo: haced los cambios, abrid uno de los alumnos de ejemplo y repasad todas las pantallas, en historia y en carrusel, antes de generar los datos reales.

## Privacidad: tened en cuenta

- **No subáis nunca `enlaces.csv` ni ningún listado con emails** al repositorio.
- La carpeta `d/` con los datos reales tiene que ir en un **repositorio privado**, porque los nombres de esos archivos son los enlaces personales. Quien tenga acceso al repositorio puede ver el Wrapped de cualquier alumno.
- La web lleva `noindex` para que no aparezca en buscadores.
- Las imágenes de fondo y el logo de esta plantilla son de Nuclio: no los reutilicéis en vuestra versión.
