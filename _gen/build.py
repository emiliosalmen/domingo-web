# Sitio de Domingo 4.0. Genera todas las páginas desde este archivo.
# Uso: python3 _gen/build.py   (desde la raíz del repositorio del sitio; lee el instructivo de ../domingo/src/guia)
# La carpeta _gen no se publica (GitHub Pages ignora carpetas que empiezan con guion bajo).
import os, re, json, html as H
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APP = os.environ.get('DOMINGO_APP', os.path.abspath(os.path.join(RAIZ, '..', 'domingo')))
SITIO = 'https://domingo-app.com.mx/'
esc = H.escape

PESTANAS = [('funciones/', 'Funciones'), ('estudios/', 'Estudios'), ('companeros/', 'Compañeros'), ('lite/', 'Lite'), ('precio/', 'Precio'), ('guia/', 'Instructivo')]
FUENTES = ('https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..600'
           '&family=Outfit:wght@300;400;500;600;700;800&display=swap')
FUENTES_EST = ('https://fonts.googleapis.com/css2?family=Gloock&family=Cinzel:wght@500&family=Young+Serif&family=Lora:ital@0;1'
               '&family=Instrument+Sans:wght@400;500&family=IBM+Plex+Serif:wght@600&family=Crimson+Pro:wght@600'
               '&family=Libre+Baskerville:wght@700&family=Work+Sans:wght@400;500&display=swap')
SVG_MAC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.5-1-2.5-3.9zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4z"/></svg>'
SVG_WIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 5.5 10.4 4.5v7H3zM11.4 4.3 21 3v8.5h-9.6zM3 12.5h7.4v7L3 18.5zM11.4 12.5H21V21l-9.6-1.3z"/></svg>'


def pagina(ruta, titulo, desc, cuerpo, *, noche=False, extra_head='', og=None, scripts=''):
    prof = ruta.count('/')
    R = '../' * prof
    actual = ruta.split('/')[0] + '/' if ruta else ''
    nav = ''.join(f'<a href="@R@{h}"{" aria-current=\"page\"" if h == actual else ""}>{t}'
                  f'{"<span class=gratis>gratis</span>" if h == "lite/" else ""}</a>' for h, t in PESTANAS)
    og = og or (actual.strip('/') or 'inicio')
    barra = (f'<header class="barra"><div class="w"><a class="marca" href="@R@" aria-label="Domingo, inicio">'
             f'<img src="@R@img/d4/logo-{"hoja" if noche else "tinta"}.png" alt="" width="42" height="26">Domingo</a>'
             f'<nav class="pestanas" aria-label="Secciones">{nav}</nav>'
             f'<button class="menu-btn" aria-label="Menú" aria-expanded="false"><span></span></button>'
             f'<a class="btn p" href="@R@precio/#descargas">Descargar<span class="largo">&nbsp;gratis</span></a></div></header>')
    pie = ('<footer class="pie"><div class="w"><div><a class="marca" href="@R@"><img src="@R@img/d4/logo-pelaje.png" alt="" width="42" height="26">Domingo</a>'
           '<p class="lema">Escribe como si fuera domingo</p><p>Un estudio de escritura en español para Mac y Windows, hecho en Monterrey por Emilio Saldaña.</p></div>'
           '<div><h4>La app</h4><ul><li><a href="@R@funciones/">Funciones</a></li><li><a href="@R@estudios/">Estudios</a></li><li><a href="@R@companeros/">Compañeros</a></li><li><a href="@R@novedades/">Lo nuevo en 4.0</a></li><li><a href="@R@guia/">Instructivo</a></li></ul></div>'
           '<div><h4>Empezar</h4><ul><li><a href="@R@precio/#descargas">Descargar</a></li><li><a href="@R@lite/">Domingo Lite</a></li><li><a href="@R@instalar/">Cómo instalar</a></li><li><a href="@R@precio/">Precio</a></li></ul></div>'
           '<div><h4>Domingo</h4><ul><li><a href="@R@historia/">Historia</a></li><li><a href="@R@historia/#convocatoria">Convocatoria</a></li><li><a href="@R@preguntas/">Preguntas</a></li><li><a href="@R@preguntas/#contacto">Contacto</a></li><li><a href="https://www.instagram.com/domingo.app/" rel="noopener">Instagram</a></li></ul></div>'
           '<div class="final"><span>© <span id="anio">2026</span> Domingo · domingo-app.com.mx</span><span>contacto@domingo-app.com.mx</span></div></div></footer>')
    if noche:
        cuerpo = cuerpo.replace('@BARRA@', barra)
    else:
        cuerpo = barra + cuerpo
    doc = f'''<!doctype html>
<html lang="es" data-raiz="@R@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITIO}{ruta}">
<link rel="icon" href="@R@img/icono-domingo.png"><link rel="apple-touch-icon" href="@R@img/icono-180.png">
<meta name="theme-color" content="{"#1C1915" if noche else "#ECE6DA"}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_MX"><meta property="og:site_name" content="Domingo">
<meta property="og:title" content="{esc(titulo)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITIO}{ruta}"><meta property="og:image" content="{SITIO}img/og/{og}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FUENTES}">{extra_head}
<link rel="stylesheet" href="@R@css/d4.css">
<script src="@R@novedades.js"></script>
<script defer data-auto-init src="https://cdn.jsdelivr.net/npm/@polar-sh/checkout@0.1/dist/embed.global.js"></script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
{cuerpo}
{pie}
<script src="@R@js/d4.js"></script>{scripts}
</body>
</html>
'''
    doc = doc.replace('@R@', R)
    destino = os.path.join(RAIZ, ruta, 'index.html')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, 'w', encoding='utf-8').write(doc)
    PAGS.append(ruta)


PAGS = []


def win(img, alt, cls='', lazy=True):
    return f'<div class="win {cls}"><img src="@R@img/d4/{img}.webp" alt="{esc(alt)}" width="1600" height="1000"{" loading=lazy decoding=async" if lazy else ""}></div>'


def sp(nombre, ancho, alt='', cls=''):
    return f'<img class="px {cls}" src="@R@img/d4/sp/{nombre}.png" alt="{esc(alt)}" style="width:{ancho}px">'


# ---------------------------------------------------------------- datos compartidos
AREAS = [
    dict(id='escribir', n='Escribir', img='w-editor', img2='w-cuarto', alt='El editor de Domingo con la estructura y el inspector',
         t='Escribir con todo a la mano', s='La hoja al centro, tu libro a la izquierda y la ficha de cada escena a la derecha. Detrás de la hoja, el cuarto de tu estudio con su ruido, y si quieres, una máquina de escribir que suena.',
         h=[('Editor', 'Formato, comentarios al margen y marcas que viven sobre la palabra.', 'formato'),
            ('Mesa', 'Corcho, Esquema y Carriles comparten lo que eliges.', 'vistas'),
            ('Comentarios', 'Notas atadas a un pasaje, sin ensuciar el texto.', 'comentarios'),
            ('Pantalla dividida', 'Escribe mirando tus notas, un mapa o un PDF.', 'division'),
            ('Captura rápida y mango', 'Anota la idea al vuelo y rompe el bloqueo.', 'captura'),
            ('Máquina de escribir', 'Diez máquinas, una por estudio, con su sonido. Al llenar la hoja entra otra.', 'concentracion'),
            ('El cuarto suena', 'Detrás de la hoja, la chimenea, la lluvia o el muelle, y tú mezclas lo que se oye.', 'cuarto'),
            ('Chats, cartas y noticias', 'Escribe una diagonal en un renglón vacío y el mensaje se ve como mensaje, dentro de la escena.', 'objetos'),
            ('Sinónimos', 'La otra palabra en el género, el número y el tiempo de la tuya.', 'sinonimos'),
            ('Una cita para compartir', 'Selecciona una frase y sale como imagen con la letra de tu estudio.', 'citas'),
            ('Buscar y reemplazar', 'En la escena o en todo el libro.', 'buscar'),
            ('Ir a', 'Llega a cualquier escena, vista o acción en dos segundos.', 'atajos'),
            ('Metas, si te ayudan', 'Mide tu avance o apágalo; nada te califica.', 'metas')]),
    dict(id='mundo', n='Mundo', img='w-geografico', img2='w-atlas', alt='Mapa del lugar de La casa del faro',
         t='Un mundo que se dibuja solo', s='Pintas tierra, agua y bosque, y el mapa se traza con la cartografía de tu estudio. Relaciones, Familia y Línea de tiempo saben en qué momento del libro estás, y el atlas lo junta todo en un volumen.',
         h=[('Mapa del lugar', 'Terreno, treinta sellos ilustrados y rutas que salen de tus escenas.', 'geografico'),
            ('Relaciones', 'Lazos con tipo, fuerza, dirección y capítulo.', 'relaciones'),
            ('Familia', 'El árbol en el año de la historia, con edades al día.', 'familia'),
            ('Línea de tiempo', 'Un carril por personaje y el orden de lectura abajo.', 'tiempo'),
            ('Etiquetas', 'Los nombres de tu texto se vuelven personajes, lugares y objetos.', 'etiquetas'),
            ('Lenguas inventadas', 'Sonidos, diccionario, gramática y traductor.', 'lenguas'),
            ('Fichas que preguntan', 'Doce plantillas para lugares, objetos, oficios y criaturas, contestadas con frases de tu libro.', 'fichas'),
            ('Atlas de tu mundo', 'Tu mapa, tu gente, tus palabras y lo que pasó, en un volumen aparte y sin adelantos si lo pides.', 'atlas')]),
    dict(id='relato', n='Relato', img='w-tramas', img2='w-secretos', alt='Tramas y tensión de La casa del faro',
         t='La forma de tu historia, a la vista', s='La curva de tensión arriba y los hilos de cada trama abajo, sobre las mismas escenas. Lo que abres y no cierras te lo dice antes de que lo diga un lector.',
         h=[('Tramas y tensión', 'La intensidad de cada escena y los hilos que abres, avanzas y cierras.', 'tramas'),
            ('Secretos', 'Quién sabe qué en cada capítulo. Si alguien escucha lo que aún no sabe, te lo dice al margen.', 'secretos'),
            ('Arcos de personaje', 'Qué quiere, qué necesita y cómo cambia.', 'arcos'),
            ('Ramas y variantes', 'Flashbacks, líneas paralelas y finales alternos.', 'ramas'),
            ('Guion y teatro', 'Formato de cine, series y teatro, con quien calla demasiado.', 'guion'),
            ('Plantillas', 'Tres actos, viaje del héroe, tesis, ensayo y formatos cortos.', 'plantillas')]),
    dict(id='revisar', n='Revisar', img='w-correccion', img2='w-poesia', alt='Corrección con marcas en el texto',
         t='Corrige donde escribes', s='Las marcas llegan sobre la palabra, con su nota al margen. Lo mecánico se arregla en un clic y el estilo se compara con tu propia costumbre, nunca con una fórmula.',
         h=[('Corrección y Mis reglas', 'Un primer corrector en español con tus propias reglas.', 'correccion'),
            ('Estilo', 'Tus frases contra tu promedio, el ritmo por frase y la presencia de cada personaje.', 'estilo'),
            ('Nombres', 'Erratas y parecidos entre personajes que comparten escena.', 'nombres'),
            ('Poesía', 'Sílabas, medida de cada verso, estrofas y rima.', 'poesia'),
            ('Versiones', 'Reescribe sabiendo que puedes volver.', 'versiones'),
            ('Colaborar', 'Manda tu texto a quien no usa Domingo y recibe sus notas.', 'revision-externa'),
            ('Marcapáginas', 'Tus lectores leen en su navegador y marcan dónde se detuvieron, se engancharon o se perdieron.', 'marcapaginas'),
            ('Las palabras que más usas', 'Tus muletillas a la vista, con un clic a cada aparición.', 'estilo')]),
    dict(id='libro', n='Libro', img='w-libro', img2='w-imprenta', alt='El libro de La casa del faro con el estilo de su estudio',
         t='Del manuscrito al libro impreso', s='Diez libros, uno por estudio, con su letra, su apertura y sus adornos. La prueba de imprenta marca lo que falta cerrar y la portada sale completa, con su lomo a la medida.',
         h=[('El libro de tu estudio', 'Diez estilos de libro con tus ilustraciones. Compara dos lado a lado.', 'compilar'),
            ('Prueba de imprenta', 'El libro en pliegos, con renglones sueltos e imágenes chicas marcados a lápiz.', 'compilar'),
            ('Portada y lomo', 'Contraportada, lomo y frente en una hoja, a la medida de Amazon KDP.', 'compilar'),
            ('PDF, ePub y Word', 'El mismo libro en los tres formatos, con su letra y sus títulos.', 'compilar'),
            ('El sello del libro', 'Un dibujo que se traza con tus meses de escritura y va en la última página.', 'sello'),
            ('Preparar tu libro', 'Datos de la edición, índice, dedicatoria y apéndices.', 'editorial'),
            ('Publicar por entregas', 'Un calendario para soltar tu libro capítulo por capítulo.', 'publicar')]),
    dict(id='estudio', n='Académico', img='w-academico', img2='w-editorial', alt='Modo académico con la tesis y las fichas',
         t='Para tu tesis, tu ensayo o tu investigación', s='Lee tus fuentes dentro de la app, subraya y la ficha se crea sola. Arrastra la cita al texto y Domingo arma la bibliografía.',
         h=[('Modo estudio', 'Domingo para ensayos, tesis y trabajos académicos.', 'modoestudio'),
            ('PDF al lado', 'Subrayar crea ficha; arrastrar inserta la cita.', 'investigacion'),
            ('Bibliografía', 'Guarda la fuente una vez y cita en APA, MLA o Chicago.', 'biblio'),
            ('Argumentos', 'Planea la tesis y descubre lo que falta.', 'argumentos'),
            ('Plan y fichas', 'Plan del trabajo, fichas de lectura y lista de entrega.', 'estudio-plan')]),
    dict(id='vida', n='Vida', img='w-diario', img2='w-vida-habito', alt='Diario con ánimo y pregunta del día',
         t='Tu vida también es material', s='Un diario con candado, un cuaderno de semana, mes y año, y un hábito que se llena solo mientras escribes. Lo tuyo no sale de tu computadora.',
         h=[('Diario', 'Ánimo en la hoja, una pregunta al día y candado si lo quieres.', 'diario'),
            ('Cuaderno', 'Semana, mes y año, conectados con tus metas y tu ánimo.', 'paginas-vida'),
            ('Hábito y semana', 'Tu constancia mirada con amabilidad; descansar no rompe la racha.', 'semana-habito'),
            ('Inspiración', 'Imágenes, frases y sonidos que dicen en qué escena se usaron.', 'inspiracion'),
            ('Línea de vida', 'Tus hitos y las personas que importan en un solo eje.', 'linea-vida'),
            ('Planes y metas', 'Proyectos con pasos pequeños, sin culpa.', 'planes'),
            ('Tu estudio se habita', 'Cada día escrito deja algo nuevo en el cuarto de tu estudio.', 'estudios')]),
]

ESTUDIOS = [
    dict(id='clasico', n='Clásico', per='la novelista de oficio', fil='Constancia. Una meta al día, una escena a la vez.', bg='#ECE6DA', cd='#FFFDF8', ink='#25211C', ac='#2E5E55', hi='#C27A2C', fh="'Source Serif 4',serif", fhw=400, img2='w-relaciones',
         mesa='Mesa de roble frente al ventanal, lámpara verde de banquero y carpetas numeradas.', comp='Tres columnas a la vista: tu libro, la hoja y la ficha. Es la casa de Domingo tal cual.'),
    dict(id='wabi', n='Wabi Sabi', per='el poeta que reescribe', fil='Nada se borra. Lo reparado es parte de la obra.', bg='#E9E3D7', cd='#F6F2EA', ink='#2B2722', ac='#5B5345', hi='#B08A3A', fh="'Lora',serif", fhw=400, img2='e-wabi-geografico',
         mesa='Papeles con tachones, un cuenco reparado con oro y una rama en un frasco.', comp='Una hoja suelta sobre papel con fibra, sin cifras a la vista. Lo reescrito queda subrayado en oro.'),
    dict(id='japandi', n='Japandi', per='la cuentista del foco', fil='Una cosa a la vez.', bg='#EEEAE3', cd='#FBFAF7', ink='#262421', ac='#3D3A35', hi='#A67C52', fh="'Crimson Pro',serif", fhw=600, img2='e-japandi-relaciones',
         mesa='Mesa baja de madera clara, un cuaderno, una taza de té y una planta.', comp='La hoja al centro con mucho aire. Las herramientas viven en una píldora que aparece cuando la pides.'),
    dict(id='midcentury', n='Mid-Century', per='el guionista productivo', fil='El oficio es ritmo.', bg='#EFE6D3', cd='#FFFAF0', ink='#2A211A', ac='#1F6F6B', hi='#E07A2E', fh="'Outfit',sans-serif", fhw=700, img2='e-midcentury-mesa',
         mesa='Escritorio de nogal, máquina de escribir, fichas de colores por acto y reloj de pared.', comp='Una consola de nogal con tus lecturas grandes y la Mesa ordenada por actos.'),
    dict(id='boceto', n='Boceto conceptual', per='la constructora de mundos', fil='Primero se piensa dibujando.', bg='#F2F0EB', cd='#FFFFFD', ink='#2D2D2B', ac='#35588F', hi='#F2C744', fh="'IBM Plex Serif',serif", fhw=600, img2='e-boceto-lienzo',
         mesa='Cuadernos con mapas, flechas y árboles, y notas adhesivas en la pared.', comp='Un lienzo cuadriculado donde la escena es una hoja más entre notas, personajes y lugares.'),
    dict(id='bohemio', n='Bohemio', per='el coleccionista de sagas', fil='Se escribe rodeado de lo que inspira.', bg='#EDE2D2', cd='#FCF6EC', ink='#2E211B', ac='#9F4929', hi='#D39A2B', fh="'Young Serif',serif", fhw=400, img2='e-bohemio-relaciones',
         mesa='Telas, postales, discos, frascos con cosas del mar y música siempre.', comp='Cada escena con su cajón de inspiración, y tus personajes como fotos clavadas en el corcho.'),
    dict(id='imprenta', n='Imprenta', per='la editora', fil='Un texto existe cuando se publica.', bg='#E9E6DF', cd='#FBF9F4', ink='#141414', ac='#141414', hi='#C8281E', fh="'Gloock',serif", fhw=400, img2='e-imprenta-escaleta',
         mesa='Pruebas de imprenta a secar, lápiz rojo y tipos móviles.', comp='Pliegos con folios y cabeceras, escaleta de editora y un margen de corrección en rojo.'),
    dict(id='acanthus', n='Acanthus', per='el historiador', fil='Se documenta antes de narrar.', bg='#E6DFD1', cd='#FBF7EE', ink='#24190F', ac='#6E1F2B', hi='#A88435', fh="'Cinzel',serif", fhw=500, img2='e-acanthus-estante',
         mesa='Biblioteca de lomos dorados, cajas de archivo y mapas antiguos.', comp='Un archivo simétrico: cada carpeta es un lomo dorado, la línea de tiempo son anales y los años van en romanos.'),
    dict(id='aurora', n='Aurora', per='la escritora nocturna', fil='Nada debe sacarte del flujo.', bg='#0F1424', cd='#1A2036', ink='#E9E7F1', ac='#8CC5B8', hi='#7B5CE0', fh="'Outfit',sans-serif", fhw=300, img2='e-aurora-rio',
         mesa='Cuarto a oscuras, una lámpara, audífonos y la ventana abierta al cielo.', comp='Sin barras. Paneles de cristal sobre el cielo que se apagan al escribir, y las escenas como un río.'),
    dict(id='bauhaus', n='Bauhaus', per='la investigadora', fil='La forma sigue a la función.', bg='#EFEBE3', cd='#FFFFFF', ink='#111111', ac='#1E4FB5', hi='#E8B21E', fh="'Outfit',sans-serif", fhw=800, img2='e-bauhaus-matriz',
         mesa='Estantes modulares, carpetas por color y una pizarra con diagramas.', comp='Rejilla de bloques: cada escena es un módulo y cada trama un color primario.'),
]
de = lambda p: 'del ' + p[3:] if p.startswith('el ') else 'de ' + p
for _e in ESTUDIOS: _e['de'] = de(_e['per'])
DIAL = json.dumps([{k: e[k] for k in ('id', 'n', 'de', 'fil', 'bg', 'cd', 'ink', 'ac', 'fh', 'fhw')} for e in ESTUDIOS], ensure_ascii=False)


def vestir(titulo, ver_mas=True):
    return f'''<section class="vestir" data-e='{esc(DIAL)}' aria-label="Estudios"><div class="w cuerpo">
 <div><p class="quien"><b>Clásico</b>, el estudio de la novelista de oficio</p>
  <h2>{titulo}</h2><p class="fil">Constancia. Una meta al día, una escena a la vez.</p>
  <p style="max-width:30em;opacity:.85">Diez estudios, cada uno con la manera de escribir de una persona. No solo cambia el color: cambia la forma de las herramientas. Toca uno.</p>
  {'<div class="acc" style="margin-top:22px"><a class="btn p ver-estudio" href="@R@estudios/">Conocer los diez estudios</a></div>' if ver_mas else ''}</div>
 <div class="pant">{win('e-clasico', 'Domingo en el estudio Clásico')}</div>
</div><div class="w"><div class="dial" role="group" aria-label="Elige un estudio"></div></div></section>'''


# ---------------------------------------------------------------- INICIO
REC = json.dumps([{'id': a['id'], 'n': a['n'], 'img': a['img'], 'alt': a['alt'], 'h': [[t, d] for t, d, _ in a['h'][:3]]} for a in AREAS if a['id'] != 'libro'], ensure_ascii=False)
OBRAS = [('o1', 'mapa', 'Un mapa', 'La casa del faro'), ('o2', 'poema', 'Un poema medido', 'Lo que quedó'), ('o3', 'familia', 'Un árbol familiar', 'La casa del faro'),
         ('o4', 'guion', 'Una obra de teatro', 'La vida es sueño'), ('o5', 'diario', 'Un diario', 'Martes 22 de diciembre'), ('o6', 'saga', 'Una saga en su estante', 'Don Quijote'),
         ('o7', 'libro', 'Un libro listo', 'Don Quijote'), ('o8', 'corcho', 'Un reparto en el corcho', 'Don Quijote')]
obras = ''.join(f'<figure class="obra {c}"><img src="@R@img/d4/obra/{i}.webp" alt="{esc(t)}, hecho en Domingo" loading="lazy" decoding="async"><figcaption><b>{t}</b><span>{esc(o)}</span></figcaption></figure>' for c, i, t, o in OBRAS)

inicio = f'''<div class="noche">@BARRA@
<main id="contenido">
<section class="w portada">
 <div><h1>Escribe como si fuera <i>domingo</i></h1>
  <p class="lead">Un estudio cálido para tu novela, tu tesis, tu guion o tu diario. Prende la lámpara, abre tu archivo y escribe con tu propia voz, acompañado.</p>
  <div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis · 14 días</a><a class="btn g" data-lite href="@R@lite/">Probar Domingo Lite</a></div>
  <p class="peq">Mac y Windows. Después, $<span data-precio>499</span> MXN una sola vez. <a class="al-trailer" href="#trailer">Ver el tráiler, 3 min</a></p></div>
 <div class="luz"><div class="detras"></div>{win('e-clasico-sepia', 'La app de Domingo con una escena abierta', lazy=False)}</div>
</section>
<div class="piso"></div>
<div class="caminan" aria-hidden="true"><div class="cam" data-c="misi"></div><div class="cam" data-c="domingo"></div><div class="cam" data-c="yoshi"></div></div>
</div>

<section class="banda lam ver" id="trailer"><div class="w">
 <div class="dos"><h2>Todo tu libro en un solo lugar</h2><p class="sub">Diez escritores, diez estudios y un libro que se termina. Todo lo que ves es Domingo de verdad, y la voz es de Emilio, quien lo hace.</p></div>
 <div class="trailer"><video id="video-domingo" src="@R@video/trailer-domingo.mp4" poster="@R@video/trailer-domingo.webp" preload="none" playsinline width="1920" height="1080" aria-label="Tráiler de Domingo"></video><button class="play" type="button" aria-label="Ver el tráiler"><span></span><b>Ver el tráiler</b><i>2:50</i></button></div>
</div></section>

<section class="banda hoja"><div class="w" id="recorrido" data-s='{esc(REC)}'>
 <div class="dos"><h2>Así se escribe en Domingo</h2><p class="sub">Seis secciones, un solo archivo. Lo que antes vivía en cuadernos, carpetas y notas sueltas ahora tiene su lugar. Cambia de sección como en la app.</p></div>
 <div class="seg" role="group" aria-label="Secciones de la app"></div>
 <div class="recorrido"><div><ul></ul><div class="ver"><a class="enl" href="@R@funciones/">Ver todo</a></div></div>{win('w-editor', 'El editor de Domingo')}</div>
</div></section>

<section class="banda"><div class="w">
 <div class="dos"><h2>Lo que puedes hacer aquí</h2><p class="sub">Un mapa con costa y bosque, un árbol de tres generaciones, un poema que se mide solo, una obra de teatro o un libro listo para imprimir. Todo sale de la misma app.</p></div>
 <div class="obras">{obras}</div>
 <p class="muestra" style="margin-top:14px">Capturas reales de la app con los manuscritos de muestra que trae Domingo.</p>
</div></section>

{vestir('Elige el estudio que se parece a ti')}

<section class="banda pan"><div class="w">
 <div class="dos"><h2>Nunca escribes solo</h2><p class="sub">Tres compañeros hechos en pixel art a partir de los animales de Emilio. Caminan por la orilla de la pantalla, nunca tapan tu texto y cada uno premia una forma distinta de escribir.</p></div>
 <div class="tres">
  <article class="comp"><div class="foto" style="background-image:url(@R@img/domingo-2.webp)">{sp('domingo-poses-sentado', 58, 'Domingo en pixel art')}</div><div class="tx"><h3>Domingo</h3><p class="rol">el editor en jefe</p><p>Celebra aunque no esté perfecto. Llega con el tiempo, si sigues volviendo.</p></div></article>
  <article class="comp"><div class="foto" style="background:#E2D2BA"><img class="real" src="@R@img/d4/misi-real.webp" alt="Misi, el gato de Emilio" loading="lazy">{sp('misi-poses-sentado', 94, 'Misi en pixel art')}</div><div class="tx"><h3>Misi</h3><p class="rol">estricto pero justo</p><p>Te mira escribir, se viste, come lo que le das y te invita a parar cuando hace falta.</p></div></article>
  <article class="comp"><div class="foto" style="background:#D5D8C6"><img class="real" src="@R@img/d4/yoshi-real.webp" alt="Yoshi, el gatito de Emilio" loading="lazy">{sp('yoshi-poses-sentado', 44, 'Yoshi en pixel art')}</div><div class="tx"><h3>Yoshi</h3><p class="rol">el tímido</p><p>Sale de su carro solo si dejas todo quieto. Escribir también es detenerse.</p></div></article>
 </div>
 <p style="margin-top:28px"><a class="enl" href="@R@companeros/">Conocer a los tres</a></p>
</div></section>

<section class="banda hoja" id="domingo-de-escritura"><div class="w reto">
 <div><h2>Una línea cada domingo</h2>
  <p class="sub" style="margin-top:16px">Cada domingo propongo un reto corto en Instagram. No pide un texto perfecto: pide una línea tuya. El lunes compartimos algunas respuestas con el nombre de quien las escribió, si lo permite.</p>
  <ol class="reto-pasos"><li><b>Domingo</b><span>Sale la consigna. Escribe tu línea en los comentarios.</span></li><li><b>Por la tarde</b><span>Te respondo, y Domingo da el ok aunque esté dormido.</span></li><li><b>Lunes</b><span>Algunas respuestas en historias, con tu nombre.</span></li></ol></div>
 <figure class="libreta" aria-live="polite"><div class="libreta-cab"><b id="reto-semana">Este domingo</b><span id="reto-fecha"></span></div>
  <p class="consigna" id="reto-consigna">Escribe la primera línea de la historia que nunca terminaste.</p>
  <div class="renglones" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="acc"><a class="btn p" href="https://www.instagram.com/domingo.app/" rel="noopener">Ir al reto en Instagram</a><a class="btn s" data-lite href="@R@lite/">Escribirla en Domingo Lite</a></div></figure>
</div></section>

<section class="banda pan" id="precio"><div class="w precio">
 <div><h2>Pruébala completa, quédatela para siempre</h2>
  <p class="sub" style="margin-top:16px">Catorce días con todas las herramientas, sin cuenta ni tarjeta. Si te quedas, pagas una vez y es tuya en dos computadoras.</p>
  <div class="dudas">
   <div><b>¿Y al terminar la prueba?</b><span>Tus manuscritos siguen ahí para abrir, leer y exportar.</span></div>
   <div><b>¿Necesito internet?</b><span>No. Domingo funciona sin conexión.</span></div>
   <div><b>¿Mis textos son míos?</b><span>Sí. Viven en tu computadora, en un archivo .mingo que tú guardas.</span></div>
   <div><b>¿Hay Linux o iPad?</b><span>Por ahora es para Mac y Windows. Sin instalar nada, prueba Domingo Lite.</span></div>
  </div>
  <p style="margin-top:24px"><a class="enl" href="@R@preguntas/">Más preguntas</a></p></div>
 <div class="tarjeta"><div class="num">$<span data-precio>499</span><small>MXN, pago único</small></div>
  <ul><li>Mac y Windows</li><li>Licencia para dos computadoras</li><li>Catorce días gratis con todo</li><li>Sin suscripción ni cuenta</li></ul>
  <div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a><a class="btn s" data-cta data-fijo href="@R@precio/">Comprar</a></div></div>
</div></section>
</main>

<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Esta noche, escribe una línea</h2><p>Abre Domingo, elige tu estudio y empieza por donde quieras.</p>
<div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a><a class="btn g" data-lite href="@R@lite/">Probar en el navegador</a></div></div></section>

<dialog class="pop" id="pop-nov" aria-labelledby="pop-t"><button class="x" data-cerrar aria-label="Cerrar">×</button>
 <div class="im"><img src="@R@video/trailer-4-3.webp" alt="Domingo, un estudio de escritura para Mac y Windows" width="1600" height="900" loading="lazy"></div>
 <div class="tx"><h2 id="pop-t">Llega Domingo 4.3</h2><p class="sub">Tu novela ya sabe quién sabe qué. Domingo 4.3 guarda los secretos de tu historia, arma el atlas de tu mundo y deja tu libro listo para la imprenta. Si ya tienes Domingo, es gratis.</p>
 <div class="acc" style="margin-top:18px"><a class="btn p" href="@R@novedades/#v43">Ver el tráiler de la 4.3</a><a class="btn s" href="@R@#trailer" data-cerrar-ir>Conocer Domingo</a></div></div></dialog>'''
pagina('', 'Domingo · Escribe como si fuera domingo', 'Un estudio de escritura en español para Mac y Windows: novela, tesis, guion o diario en un solo archivo tuyo, con diez estudios y tres compañeros.', inicio, noche=True, extra_head=f'\n<link rel="stylesheet" href="{FUENTES_EST}">')

# ---------------------------------------------------------------- FUNCIONES
subnav = ''.join(f'<a href="#{a["id"]}">{a["n"]}</a>' for a in AREAS) + '<a href="#talleres">Talleres</a><a href="#archivo">Tu archivo</a>'
areas = ''
for a in AREAS:
    herr = ''.join(f'<a href="@R@guia/{g}/"><b>{t}</b><span>{d}</span></a>' for t, d, g in a['h'])
    areas += f'''<section class="area" id="{a["id"]}"><div class="w">
 <div class="area-cab"><div><div class="cual">{a["n"]}</div><h2>{a["t"]}</h2></div><p class="sub">{a["s"]}</p></div>
 <div class="dupla">{win(a["img"], a["alt"])}{win(a["img2"], a["n"] + ", otra vista", "e2")}</div>
 <div class="herr">{herr}</div>
</div></section>'''
funciones = f'''<main id="contenido">
<section class="w cab"><h1>Todo tu oficio en un solo archivo</h1><p class="sub">Domingo junta el texto, el mundo de tu historia, la revisión, tus fuentes y tu diario. Cada herramienta enlaza a su página del instructivo, con pasos e imágenes.</p>
<div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis · 14 días</a><a class="btn s" data-lite href="@R@lite/">Probar Domingo Lite</a></div></section>
<section class="w nuevo43"><h2>Lo nuevo</h2><p class="sub">De la 4.1 a la 4.3: cartas y chats dentro de la escena, secretos, fichas, un atlas de tu mundo, el sello de tu libro y un estudio que se va habitando.</p><div class="nvs"><a class="nv" href="@R@guia/objetos/">{win('g-objetos', 'Chats y cartas en la escena')}<span>Chats y cartas en la escena</span></a><a class="nv" href="@R@guia/secretos/">{win('g-secretos', 'Secretos')}<span>Secretos</span></a><a class="nv" href="@R@guia/fichas/">{win('g-fichas', 'Fichas que preguntan')}<span>Fichas que preguntan</span></a><a class="nv" href="@R@guia/atlas/">{win('g-atlas-lineas', 'El atlas en Bauhaus')}<span>El atlas en Bauhaus</span></a><a class="nv" href="@R@guia/sello/">{win('g-sello', 'El sello del libro')}<span>El sello del libro</span></a><a class="nv" href="@R@guia/citas/">{win('g-citas', 'Una cita para compartir')}<span>Una cita para compartir</span></a><a class="nv" href="@R@guia/concentracion/">{win('g-maquina', 'Máquina de escribir')}<span>Máquina de escribir</span></a><a class="nv" href="@R@guia/estudios/">{win('g-habitar', 'Tu estudio se habita')}<span>Tu estudio se habita</span></a></div></section>
<nav class="subnav" aria-label="Secciones"><div class="w"><div class="seg">{subnav}</div></div></nav>
{areas}
<section class="area" id="talleres"><div class="w">
 <div class="area-cab"><div><div class="cual">Talleres</div><h2>Aprende a escribir escribiendo</h2></div><p class="sub">Un gato maestro con birrete te guía por talleres de poema, microrrelato, carta, crónica, columna, diario y una historia corta en cinco sesiones. Puedes retroceder y empezar de nuevo cuando quieras.</p></div>
 <div class="dupla">{win('w-taller-formatos', 'Talleres de escritura')}{win('w-inicio', 'Inicio de Domingo', 'e2')}</div>
 <div class="herr"><a href="@R@guia/talleres-escritura/"><b>Talleres de escritura</b><span>Seis formatos con su lección, su ejercicio y tu avance.</span></a><a href="@R@guia/recorrido/"><b>Taller guiado</b><span>Veinte minutos por las herramientas, practicando en un manuscrito aparte.</span></a><a href="@R@guia/ejemplos/"><b>Manuscritos de muestra</b><span>Cinco obras llenas para explorar cada herramienta.</span></a></div>
</div></section>
<section class="area" id="archivo"><div class="w">
 <div class="area-cab"><div><div class="cual">Tu archivo</div><h2>Tuyo, sin nube y sin cuenta</h2></div><p class="sub">Todo tu libro vive en un archivo .mingo que tú guardas donde quieras. Domingo hace copias al guardar y trae lo que ya escribiste en otra app.</p></div>
 <div class="dupla">{win('w-portada', 'Portada completa con lomo')}{win('w-configuracion', 'Configuración', 'e2')}</div>
 <div class="herr"><a href="@R@guia/compilar/"><b>Compilar y exportar</b><span>Páginas reales antes de exportar a PDF, Word o ePub.</span></a><a href="@R@guia/convertir/"><b>Convertir de otra app</b><span>Word, PDF, texto o Scrivener, con capítulos y personajes.</span></a><a href="@R@guia/copias/"><b>Copias de seguridad</b><span>Automáticas, y se recuperan por fecha.</span></a><a href="@R@guia/guardar/"><b>Archivos .mingo</b><span>Un formato abierto; nadie más lo necesita para abrirlo.</span></a><a href="@R@guia/nube/"><b>Nube y rescate</b><span>Guarda en tu nube y recupera tu texto.</span></a><a href="@R@guia/publicar/"><b>Publicar entradas</b><span>Calendario y salida para tu blog o boletín.</span></a></div>
</div></section>
</main>
<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Pruébalo con tu propio texto</h2><p>Catorce días con todo. Después, $<span data-precio>499</span> MXN una sola vez.</p><div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a></div></div></section>'''
pagina('funciones/', 'Funciones · Domingo', 'Todas las herramientas de Domingo: escribir, mundo, relato, revisar, libro, estudio y vida, en un solo archivo.', funciones)

# ---------------------------------------------------------------- ESTUDIOS
filas = ''
for i, e in enumerate(ESTUDIOS):
    oscuro = e['id'] == 'aurora'
    filas += f'''<section class="est-fila" id="{e["id"]}" style="background:{e["bg"]};color:{e["ink"]}"><div class="w">
 <div><p class="per">El estudio {de(e["per"])}</p><h2 style="font-family:{e["fh"]};font-weight:{e["fhw"]}">{e["n"]}</h2><p class="fil">{e["fil"]}</p>
  <p>{e["mesa"]}</p><p>{e["comp"]}</p>
  <div class="paleta"><i style="background:{e["bg"]}"></i><i style="background:{e["cd"]}"></i><i style="background:{e["ac"]}"></i><i style="background:{e["hi"]}"></i></div>
  <p style="margin-top:18px"><a class="enl" style="color:{e["ink"] if oscuro else e["ac"]}" href="@R@guia/est-{e["id"]}/">Cómo se usa {e["n"]}</a></p></div>
 <div class="pares">{win("e-" + e["id"], e["n"] + ", el editor")}{win(e["img2"], e["n"] + ", su vista propia", "e2")}</div>
</div></section>'''
estudios = f'''<main id="contenido">
{vestir('Diez estudios. Una sola casa.', ver_mas=False)}
<section class="w cab" style="padding-bottom:40px"><h2>Escribe en el estudio que se parece a ti</h2><p class="sub">Cada estudio es una persona que escribe de cierta manera. El mismo dato se ve en otra mesa: un mapa de relaciones es un reparto en Imprenta, una constelación en Aurora y fotos en el corcho en Bohemio. Cambias de estudio en Configuración y tus archivos no cambian.</p></section>
<section class="banda hoja"><div class="w"><div class="dos"><h2>¿Cuál va contigo?</h2><p class="sub">En Talleres hay un test de siete preguntas sobre cómo escribes: qué quieres tener enfrente, cómo te empieza una historia, qué te pasa al ver cuántas palabras llevas. Desde la 4.0.2 los diez estudios están abiertos desde el primer día; el test te dice cuál va contigo.</p></div>
{win('w-estudio-test', 'El resultado del test de estudios')}
<ol class="pasos" style="margin-top:34px"><li><b>Haz el test</b><span>Te dice cuál, por qué y el que le sigue.</span></li><li><b>Compáralos</b><span>Los diez en una tabla: qué ves al escribir, dónde están las herramientas y para qué va bien cada uno.</span></li><li><b>Prueba uno en tres minutos</b><span>Cada estudio tiene su taller corto sobre una obra de muestra. Tu manuscrito no se toca.</span></li></ol></div></section>
{filas}
</main>
<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Los diez vienen en la app</h2><p>Prueba todos durante catorce días.</p><div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a></div></div></section>'''
pagina('estudios/', 'Los diez estudios · Domingo', 'Clásico, Wabi Sabi, Japandi, Mid-Century, Boceto, Bohemio, Imprenta, Acanthus, Aurora y Bauhaus: diez maneras de escribir en Domingo.', estudios, extra_head=f'\n<link rel="stylesheet" href="{FUENTES_EST}">')
# la página vieja redirige
open(os.path.join(RAIZ, 'estilos', 'index.html'), 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8"><title>Estudios · Domingo</title><link rel="canonical" href="https://domingo-app.com.mx/estudios/"><meta http-equiv="refresh" content="0; url=../estudios/"><script>location.replace("../estudios/"+location.hash)</script><a href="../estudios/">Los diez estudios</a>')

# ---------------------------------------------------------------- COMPAÑEROS
PEL = [('gris-atigrado', 'Gris atigrado'), ('tigre-naranja', 'Tigre naranja'), ('gris', 'Gris'), ('naranja', 'Naranja'), ('tuxedo', 'Tuxedo'), ('gato-negro', 'Gato negro'), ('tigre-blanco', 'Tigre blanco'),
       ('morado', 'Morado'), ('leon', 'León'), ('pantera', 'Pantera'), ('guepardo', 'Guepardo'), ('leopardo', 'Leopardo'), ('lince', 'Lince')]
ACC = [('gorro-lana', 'Gorro de lana'), ('gorro-chef', 'Gorro de chef'), ('sombrero-copa', 'Sombrero de copa'), ('sombrero-fiesta', 'Sombrero de fiesta'), ('sombrero-bruja', 'Sombrero de bruja'),
       ('corona', 'Corona'), ('birrete', 'Birrete'), ('cuernos-diablo', 'Cuernos'), ('cascabel', 'Cascabel'), ('mono-rojo', 'Moño rojo'), ('mono-azul', 'Moño azul'), ('mono-verde', 'Moño verde')]
COM = [('croquetas', 'Croquetas'), ('pescado', 'Pescado'), ('taquitos', 'Taquitos de pastor'), ('pastel', 'Pastel'), ('pollo', 'Pollo rostizado'), ('albahaca', 'Plantita de albahaca'), ('sushi', 'Sushi'), ('pizza', 'Pizza'), ('libro', 'Un libro')]
APODOS = ['Misifú', 'Misisipi', 'Misael', 'El Misil', 'Sanchi', 'Tovarishch Mitsibiritsky', 'Messi', 'Bambino', 'Misifuster', 'Soy']
gal = lambda L, pre, z: ''.join(f'<figure><div>{sp(pre + k, z)}</div><figcaption>{n}</figcaption></figure>' for k, n in L)
companeros = f'''<div class="noche">@BARRA@
<section class="w portada" style="padding-bottom:120px">
 <div><h1>Nunca escribes <i>solo</i></h1><p class="lead">Domingo, Misi y Yoshi viven en la orilla de tu pantalla. Caminan, juegan, se duermen y llegan a su salita cuando se ganan su lugar. Son pixel art hecho a partir de los animales reales de Emilio.</p>
 <div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a><a class="btn g" href="@R@guia/misi/">Cómo funcionan</a></div></div>
 <div class="luz salita"><div class="detras"></div>{win('w-salita', 'La salita de los compañeros', lazy=False)}</div>
</section></div>
<main id="contenido">
<section class="banda pan"><div class="w">
 <div class="dos"><h2>Tres editores, tres formas de escribir</h2><p class="sub">Casi todas las apps premian hacer más. Aquí cada compañero premia algo distinto, y uno de ellos premia detenerte.</p></div>
 <div class="tres">
  <article class="comp"><div class="foto" style="background-image:url(@R@img/domingo-2.webp)">{sp('domingo-poses-sentado', 58, 'Domingo en pixel art')}</div><div class="tx"><h3>Domingo</h3><p class="rol">el editor en jefe</p><p>Escribe mucho, sin juzgar. Premia volver una y otra vez, porque avanzar importa más que acertar.</p></div></article>
  <article class="comp"><div class="foto" style="background:#E2D2BA"><img class="real" src="@R@img/d4/misi-real.webp" alt="Misi, el gato de Emilio">{sp('misi-poses-sentado', 94, 'Misi en pixel art')}</div><div class="tx"><h3>Misi</h3><p class="rol">estricto pero justo</p><p>Constante y presente, con tiempo para jugar. Premia la atención, porque mirar lo que haces te hace mejor.</p></div></article>
  <article class="comp"><div class="foto" style="background:#D5D8C6"><img class="real" src="@R@img/d4/yoshi-real.webp" alt="Yoshi, el gatito de Emilio">{sp('yoshi-poses-sentado', 44, 'Yoshi en pixel art')}</div><div class="tx"><h3>Yoshi</h3><p class="rol">el tímido</p><p>No escribe: se detiene y contempla. Sale de su carro solo cuando dejas todo quieto.</p></div></article>
 </div></div></section>

<section class="banda hoja"><div class="w">
 <div class="dos"><h2>Misi, un gato con muchos nombres</h2><p class="sub">Misi responde a {len(APODOS)} apodos, y cada uno le cambia algo: el pelaje, una bandita, el bigote o lo que pide de comer. Lo vistes, lo alimentas y lo dejas dormir donde quiera.</p></div>
 <p class="voz" style="font-size:22px;color:var(--tin2);max-width:44em">{", ".join(APODOS[:-1])} y {APODOS[-1]}.</p>
 <h3 style="margin:44px 0 16px">Pelajes</h3><div class="galeria">{gal(PEL, 'pelaje-', 57)}</div>
 <h3 style="margin:44px 0 16px">Su ropero</h3><div class="galeria">{gal(ACC, 'acc-', 70)}</div>
 <h3 style="margin:44px 0 16px">Su menú</h3><div class="galeria">{gal(COM, 'comida-', 80)}</div>
 <p class="chica" style="margin-top:18px">Los pelajes, la ropa y el menú llegan con el hábito de escribir. Nada se compra.</p>
</div></section>

<section class="banda lam"><div class="w dos" style="align-items:center;margin-bottom:0">
 <div><h2>Yoshi solo sale cuando te detienes</h2><p class="sub" style="margin-top:16px">Llega un día, sin aviso. Vive en su carro y se asoma si dejas de teclear y de mover el cursor; si te mueves, se esconde otra vez. Su confianza crece al mismo paso que la tuya. En este sitio también: quédate quieto unos segundos.</p></div>
 <div style="display:flex;gap:26px;align-items:flex-end;justify-content:center;flex-wrap:wrap">{sp('objetos-lugares-carro', 230, 'El carro de Yoshi')}{sp('yoshi-poses-caminando', 54, 'Yoshi caminando')}{sp('yoshi-poses-jugando', 60, 'Yoshi jugando')}{sp('yoshi-poses-durmiendo', 62, 'Yoshi dormido')}</div>
</div></section>

<section class="banda pan"><div class="w dos" style="align-items:center;margin-bottom:0">
 <div style="display:flex;justify-content:center;gap:30px;align-items:flex-end">{sp('objetos-lugares-sillon', 200, 'El sillón de Domingo')}</div>
 <div><h2>Domingo llega a los que perseveran</h2><p class="sub" style="margin-top:16px">El chihuahua de Emilio es el editor en jefe de esta casa. En la app aparece con el tiempo, si sigues volviendo. Nadie te dice cuándo: descubrirlo es parte del juego.</p></div>
</div></section>
</main>
<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Te esperan en la orilla</h2><p>Misi está desde el primer día.</p><div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar gratis</a></div></div></section>'''
pagina('companeros/', 'Compañeros · Domingo', 'Domingo, Misi y Yoshi: tres compañeros en pixel art que caminan por la orilla de tu pantalla mientras escribes.', companeros, noche=True)

# ---------------------------------------------------------------- LITE
lite = f'''<main id="contenido">
<section class="w cab" style="text-align:center"><h1 style="margin:0 auto">Domingo Lite</h1><p class="sub" style="margin:18px auto 0">Domingo en tu navegador, gratis y para siempre. Sin instalar nada y sin cuenta. Lo que escribes se guarda como archivo .mingo y lo abres después en la app completa.</p>
<div class="acc" style="justify-content:center"><a class="btn p" data-lite href="@R@probar/">Abrir Domingo Lite</a><a class="btn s" href="@R@precio/#descargas">Descargar la app completa</a></div></section>
<section class="w" style="padding-bottom:90px"><div class="suelta">{win('e-clasico', 'Domingo Lite en el navegador', lazy=False)}</div></section>
<section class="banda hoja"><div class="w">
 <div class="dos"><h2>Lite y la app completa</h2><p class="sub">Lite es una puerta: sirve para escribir un cuento, un poema o el primer capítulo. Cuando tu texto crece, la app completa lo abre tal cual.</p></div>
 <table class="compara"><thead><tr><th></th><th>Domingo Lite</th><th>Domingo completo</th></tr></thead><tbody>
 <tr><td>Precio</td><td class="si">Gratis</td><td>14 días gratis, después $<span data-precio>499</span> MXN una vez</td></tr>
 <tr><td>Dónde</td><td>En el navegador</td><td>Mac y Windows, sin conexión</td></tr>
 <tr><td>Manuscritos</td><td>Uno, hasta 5,000 palabras</td><td class="si">Los que quieras, sin tope</td></tr>
 <tr><td>Editor, corcho y relaciones</td><td class="si">Sí</td><td class="si">Sí, con todas las vistas</td></tr>
 <tr><td>Mapas</td><td>Hasta 6 elementos</td><td class="si">Sin tope, con mapa del lugar</td></tr>
 <tr><td>Estudios</td><td>Tres</td><td class="si">Los diez</td></tr>
 <tr><td>Taller de poema y Cuaderno</td><td class="si">Sí</td><td class="si">Sí, con todos los talleres</td></tr>
 <tr><td>Misi y los mangos</td><td class="si">Sí</td><td class="si">Sí, con Domingo y Yoshi</td></tr>
 <tr><td>Exportar a PDF, Word o ePub</td><td class="no">No</td><td class="si">Sí</td></tr>
 </tbody></table>
</div></section>
<section class="banda"><div class="w"><h2 style="margin-bottom:30px">Empieza en tres pasos</h2>
 <ol class="pasos"><li><b>Abre Lite</b><span>Se abre en tu navegador. En computadora se escribe mejor.</span></li><li><b>Escribe</b><span>Lo primero que te ofrece es un poema con Misi. También puedes empezar en blanco.</span></li><li><b>Guarda tu .mingo</b><span>Cuando quieras más, abre ese mismo archivo en la app completa.</span></li></ol>
</div></section>
</main>'''
pagina('lite/', 'Domingo Lite · gratis en tu navegador', 'Domingo Lite: escribe gratis en el navegador, sin instalar nada, y abre tu archivo después en la app completa.', lite)

# ---------------------------------------------------------------- PRECIO
precio = f'''<main id="contenido">
<section class="w cab"><h1>Una vez, y es tuya</h1><p class="sub">Descarga Domingo y úsalo catorce días con todo, sin cuenta ni tarjeta. Si te quedas, la licencia es tuya en dos computadoras, sin suscripción.</p></section>
<section class="w precio" style="padding-bottom:90px">
 <ol class="pasos" style="grid-template-columns:1fr;gap:12px"><li><b>Descarga gratis</b><span>Instala en Mac o Windows. La prueba empieza sola la primera vez que abres Domingo.</span></li><li><b>Escribe catorce días</b><span>Con todas las herramientas, los diez estudios y los compañeros.</span></li><li><b>Compra tu licencia</b><span>La clave llega por correo; la pegas en la app y sigues donde ibas. Si no compras, tus textos siguen abiertos para leer y exportar.</span></li></ol>
 <div class="tarjeta"><div class="num">$<span data-precio>499</span><small>MXN, pago único</small></div>
  <ul><li>IVA incluido</li><li>Actualizaciones incluidas, como la 4.0</li><li>Mac y Windows, para dos computadoras</li><li>Funciona sin conexión</li><li>Reembolso en 14 días si no te gusta</li></ul>
  <div class="acc"><a class="btn p" data-cta data-fijo href="#">Comprar Domingo</a><a class="btn s" href="#descargas">Primero probar</a></div></div>
</section>
<section class="banda hoja" id="descargas"><div class="w">
 <div class="dos"><h2>Descargar Domingo</h2><p class="sub">Descárgala gratis y úsala catorce días. Al terminar, tus manuscritos siguen ahí para leer y exportar; para seguir escribiendo, compra tu licencia.</p></div>
 <div class="descargas"><a class="descarga" id="descarga-mac" href="#">{SVG_MAC}<div><b>Domingo para Mac <em>v4.3.1</em></b><span>macOS 13 o posterior, Apple y también Intel</span></div></a><a class="descarga" id="descarga-win" href="#">{SVG_WIN}<div><b>Domingo para Windows <em>v4.3.1</em></b><span>Windows 10 u 11 de 64 bits</span></div></a><a class="descarga classic" id="descarga-classic" href="#">{SVG_MAC}<div><b>Domingo Classic para Mac <em>v3.1.3</em></b><span>Para macOS 11 y 12. Usa la misma licencia que la 4.0.</span></div></a><a class="descarga classic" id="descarga-classic-win" href="#">{SVG_WIN}<div><b>Domingo Classic para Windows <em>v3.1.3</em></b><span>Para Windows 10 u 11. Usa la misma licencia que la 4.0.</span></div></a></div>
 <p style="margin-top:20px" class="chica">¿Primera vez? La <a class="enl" href="@R@instalar/">guía de instalación</a> explica el aviso de Mac y el de Windows. Sin instalar nada, prueba <a class="enl" data-lite href="@R@lite/">Domingo Lite</a>.</p>
</div></section>
<section class="banda"><div class="w"><h2 style="margin-bottom:10px">Antes de comprar</h2>
 <div class="dudas">
  <div><b>¿Es una suscripción?</b><span>No. Pagas una vez y la licencia no caduca.</span></div>
  <div><b>¿En cuántas computadoras?</b><span>Dos, aunque una sea Mac y otra Windows. Puedes liberar una desde Configuración.</span></div>
  <div><b>¿Mis textos son míos?</b><span>Sí. Viven en tu computadora, en archivos .mingo que tú guardas.</span></div>
  <div><b>¿Y si no me gusta?</b><span>Tienes 14 días para pedir tu reembolso, sin preguntas.</span></div>
 </div><p style="margin-top:26px"><a class="enl" href="@R@preguntas/">Todas las preguntas</a></p></div></section>
</main>'''
pagina('precio/', 'Precio y descarga · Domingo', 'Domingo cuesta $499 MXN, pago único, para dos computadoras. Descárgalo gratis y úsalo 14 días con todo.', precio)

# ---------------------------------------------------------------- INSTALAR
instalar = f"""<main id="contenido">
<section class="w cab"><h1>Instala Domingo</h1><p class="sub">Tres pasos y a escribir. Toma unos cinco minutos, y la prueba de 14 días empieza sola, sin cuenta ni tarjeta.</p>
<div class="camino"><a href="#descarga"><i>1</i><div><b>Descarga</b><span>el instalador de tu sistema</span></div></a><a href="#instala"><i>2</i><div><b>Instala</b><span>y ábrelo por primera vez</span></div></a><a href="#escribe"><i>3</i><div><b>Escribe</b><span>y activa si te quedas</span></div></a></div></section>

<section class="paso banda hoja" id="descarga"><div class="w">
 <div><p class="num">Paso 1</p><h2>Descarga</h2><p class="sub" style="margin-top:14px">No necesitas clave para empezar. Si ya compraste, ten a la mano la clave de tu correo de compra.</p></div>
 <div><div class="descargas"><a class="descarga" id="descarga-mac" href="#">{SVG_MAC}<div><b>Domingo para Mac <em>v4.3.1</em></b><span>macOS 13 o posterior, Apple o Intel. Archivo .dmg</span></div></a><a class="descarga" id="descarga-win" href="#">{SVG_WIN}<div><b>Domingo para Windows <em>v4.3.1</em></b><span>Windows 10 u 11 de 64 bits. Archivo .exe</span></div></a><a class="descarga classic" id="descarga-classic" href="#">{SVG_MAC}<div><b>Domingo Classic para Mac <em>v3.1.3</em></b><span>Para macOS 11 y 12. Usa la misma licencia que la 4.0. Archivo .dmg</span></div></a><a class="descarga classic" id="descarga-classic-win" href="#">{SVG_WIN}<div><b>Domingo Classic para Windows <em>v3.1.3</em></b><span>Para Windows 10 u 11. Usa la misma licencia que la 4.0. Archivo .exe</span></div></a></div>
 <p class="chica" style="margin-top:16px">Descarga Domingo solo desde domingo-app.com.mx o desde los enlaces de tu correo de compra.</p></div>
</div></section>

<section class="paso" id="instala"><div class="w">
 <div><p class="num">Paso 2</p><h2>Instala</h2><p class="sub" style="margin-top:14px">La primera vez tu computadora muestra un aviso de seguridad, porque esta versión todavía no lleva la firma digital de Apple y Microsoft. Es normal y solo pasa una vez.</p></div>
 <div>
  <div class="seg so" role="group" aria-label="Sistema"><button type="button" data-so="mac" aria-pressed="true">En Mac</button><button type="button" data-so="win" aria-pressed="false">En Windows</button></div>
  <div class="so-panel" data-so="mac"><ol class="pasitos">
   <li><div>Abre <b>Domingo-mac.dmg</b> desde tu carpeta Descargas y arrastra el ícono de Domingo a la carpeta <b>Aplicaciones</b>.</div></li>
   <li><div>Abre Domingo desde Aplicaciones. Verás un aviso que dice que Apple no pudo verificar la app. Pulsa <b>Listo</b>.
    <div class="dialogo mac" aria-hidden="true"><b>No se abrió «Domingo»</b><p>Apple no pudo verificar que «Domingo» esté libre de software malicioso.</p><span>Listo</span></div></div></li>
   <li><div>Abre <b>Ajustes del Sistema</b>, entra a <b>Privacidad y seguridad</b>, baja hasta Seguridad y pulsa <b>Abrir igualmente</b>.
    <div class="dialogo mac" aria-hidden="true"><b>Seguridad</b><p>Se bloqueó el uso de «Domingo» porque no proviene de un desarrollador identificado.</p><span>Abrir igualmente</span></div></div></li>
   <li><div>Confirma con <b>Abrir igualmente</b> y la contraseña de tu Mac. Desde ahora Domingo abre normal.</div></li>
  </ol>
  <details class="extra"><summary>Si macOS dice que Domingo está dañado</summary><p style="margin:10px 0 0;color:var(--tin2)">Abre la app Terminal, pega esta línea y pulsa Enter. Después abre Domingo otra vez.</p>
   <div class="terminal"><code id="cmd">xattr -cr /Applications/Domingo.app</code><button type="button" id="copiar">Copiar</button></div></details></div>
  <div class="so-panel" data-so="win" hidden><ol class="pasitos">
   <li><div>Abre <b>Domingo-windows.exe</b> desde tu carpeta Descargas. Si el navegador dice que el archivo no se descarga con frecuencia, abre el menú del archivo y elige <b>Conservar</b>.</div></li>
   <li><div>Aparece una ventana azul que dice que Windows protegió tu PC. Pulsa <b>Más información</b>.
    <div class="dialogo win" aria-hidden="true"><b>Windows protegió su PC</b><p>SmartScreen de Microsoft Defender impidió el inicio de una aplicación no reconocida.</p><u>Más información</u><div class="bts"><span>Ejecutar de todas formas</span><span>No ejecutar</span></div></div></div></li>
   <li><div>Pulsa <b>Ejecutar de todas formas</b>. Ese botón aparece solo después de Más información.</div></li>
   <li><div>Sigue el instalador. Domingo queda en el menú Inicio y en tu escritorio.</div></li>
  </ol></div>
 </div>
</div></section>

<section class="paso banda hoja" id="escribe"><div class="w">
 <div><p class="num">Paso 3</p><h2>Escribe, y activa si te quedas</h2><p class="sub" style="margin-top:14px">Abre Domingo y empieza. Los días de prueba se ven en la barra de abajo.</p></div>
 <div><ol class="pasitos">
  <li><div>Cuando compres, la clave llega a tu correo.</div></li>
  <li><div>Abre <b>Configuración, Licencia</b> y pulsa <b>Activar con una clave</b>.</div></li>
  <li><div>Pega la clave y pulsa <b>Activar</b>. Necesitas internet solo en ese momento. Si la prueba termina antes, tus manuscritos siguen ahí para leer y exportar.</div></li>
 </ol>
 <div class="fichas"><div><b>Dos computadoras</b><span>Tu clave funciona en dos equipos tuyos, Mac o Windows.</span></div><div><b>Cambiar de equipo</b><span>En el anterior, ve a Configuración, Licencia y libera ese dispositivo.</span></div><div><b>Sin internet</b><span>Después de activar, Domingo funciona sin conexión.</span></div></div></div>
</div></section>

<section class="paso" id="actualizar"><div class="w">
 <div><p class="num">¿Ya tenías Domingo?</p><h2>Actualizar a la 4.0</h2></div>
 <div><p class="aviso-p">La 4.0 es gratis para quien ya tiene licencia.</p><ol class="pasitos">
  <li><div>La app te avisa que hay una versión nueva, o pulsa <b>Buscar actualizaciones</b> en Configuración, Licencia.</div></li>
  <li><div>Descarga el instalador de arriba e instálalo encima del anterior. No hace falta desinstalar nada.</div></li>
  <li><div>Tu licencia, tus manuscritos y tus ajustes siguen como estaban.</div></li>
 </ol></div>
</div></section>
</main>
<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Listo. Ahora, a escribir.</h2><p>¿Algo no funcionó? Responde a tu correo de compra o escribe a contacto@domingo-app.com.mx.</p><div class="acc"><a class="btn p" href="@R@guia/bienvenida/">Tus primeros diez minutos</a><a class="btn g" href="@R@preguntas/">Preguntas</a></div></div></section>"""
JS_INST = """<script>(function(){
const bs=document.querySelectorAll('[data-so]:not(.so-panel)'),ps=document.querySelectorAll('.so-panel');
const ver=s=>{bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.so===s));ps.forEach(p=>p.hidden=p.dataset.so!==s)};
bs.forEach(b=>b.addEventListener('click',()=>ver(b.dataset.so)));
if(/Win/i.test(navigator.userAgent))ver('win');
const c=document.getElementById('copiar');if(c)c.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(document.getElementById('cmd').textContent);c.textContent='Copiado'}catch(e){c.textContent='Selecciónala y copia'}});
})();</script>"""
pagina('instalar/', 'Instala Domingo', 'Cómo descargar, instalar y activar Domingo en Mac y Windows, y cómo actualizar gratis a la 4.0.', instalar, og='precio', scripts=JS_INST)

# ---------------------------------------------------------------- PREGUNTAS
FAQ = [('Empezar', [
    ('¿Puedo probar Domingo antes de comprarlo?', 'Sí. Descarga la app y úsala 14 días con todas las herramientas, sin cuenta ni tarjeta. La prueba empieza sola la primera vez que abres Domingo.'),
    ('¿Qué pasa cuando terminan los 14 días?', 'Tus manuscritos siguen ahí: puedes abrirlos, leerlos y exportarlos cuando quieras. Para volver a escribir, compra tu licencia y pega la clave en la app. Todo lo que escribiste durante la prueba se queda contigo.'),
    ('¿Qué es Domingo Lite?', 'Una versión gratuita de Domingo que se usa en el navegador, sin instalar nada. Tiene el editor, el corcho, el mapa de relaciones, el taller de poema y a Misi, con un tope de 5,000 palabras. Lo que escribas lo guardas como archivo .mingo y lo abres después en la app completa.'),
    ('Mi Mac tiene macOS 11 o 12. ¿Puedo usar Domingo?', 'Sí, con Domingo Classic 3.1.3, la versión anterior, que está en la página de descarga junto a la 4.0. Domingo 4.0 pide macOS 13 o posterior. Tu licencia sirve en las dos, y tus archivos .mingo se abren en la 4.0 cuando actualices tu Mac.'),
    ('¿Hay versión para Linux, iPad o teléfono?', 'Por ahora Domingo es para macOS y Windows. Si te interesa otra plataforma, escríbeme: eso ayuda a decidir qué sigue.'),
    ('¿Qué son los estudios?', 'Diez maneras de escribir. Cada estudio cambia el color, la letra y la forma de las herramientas, pero tu manuscrito es el mismo. Se cambian en Configuración, cuando quieras. Si no sabes cuál, en Talleres hay un test de siete preguntas.')]),
    ('Tus textos', [
    ('¿Necesito internet para usar Domingo?', 'No. Domingo funciona sin conexión. Solo necesitas internet para descargarla y activar tu licencia.'),
    ('¿Puedo traer lo que ya escribí?', 'Sí. Puedes abrir un manuscrito de Word, PDF, texto, Markdown o Scrivener 2 y 3. Domingo propone capítulos, personajes, lugares, objetos y escenas, y tú revisas cada paso antes de crear nada.'),
    ('¿Dónde se guardan mis textos?', 'En tu computadora, en archivos .mingo que tú eliges dónde guardar. No hay nube ni cuenta. Domingo hace copias de seguridad automáticas al guardar y puedes recuperarlas por fecha.'),
    ('¿Mis archivos de versiones anteriores abren en la 4.0?', 'Sí. Los archivos .mingo de cualquier versión abren en la 4.0, y el diseño nuevo no cambia tus datos.')]),
    ('Licencia y pago', [
    ('¿Es una suscripción?', 'No. Pagas una vez y la licencia es tuya, sin fecha de caducidad.'),
    ('Si ya compré Domingo, ¿pago la 4.0?', 'No. Domingo 4.0 es gratis para quien ya tiene licencia. La app te avisa, o lo buscas en Configuración, Licencia; descarga la nueva versión e instálala encima. Tu licencia y tus archivos .mingo siguen como estaban.'),
    ('¿En cuántos equipos puedo usarla?', 'Tu licencia sirve para dos equipos, por ejemplo tu computadora de escritorio y tu laptop, aunque uno sea Mac y otro Windows. Para cambiar de computadora, en la anterior ve a Configuración, Licencia, y libera ese dispositivo.'),
    ('¿Y si no me gusta?', 'Tienes 14 días para pedir tu reembolso, sin preguntas. Escribe a contacto@domingo-app.com.mx.')]),
    ('Instalación', [
    ('Mi Mac dice que no puede comprobar la app. ¿Qué hago?', 'Domingo todavía no tiene firma de Apple, así que la primera vez macOS la detiene. Abre Ajustes del Sistema, entra a Privacidad y seguridad, baja hasta la sección Seguridad y pulsa «Abrir igualmente». Solo hay que hacerlo una vez. Los pasos con imágenes están en la guía de instalación.'),
    ('Windows muestra un aviso azul al instalar. ¿Es normal?', 'Sí. Es el filtro SmartScreen, que aparece con programas nuevos que aún no tienen firma. Pulsa «Más información» y después «Ejecutar de todas formas». Los pasos con imágenes están en la guía de instalación.')])]
faq = ''.join(f'<section class="faq"><h2>{g}</h2><div>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in L) + '</div></section>' for g, L in FAQ)
preguntas = f'''<main id="contenido"><section class="w cab"><h1>Lo que suelen preguntar</h1><p class="sub">Y si tu duda no está aquí, escríbeme. Respondo yo, no un sistema.</p></section>
<div class="w" style="padding-bottom:60px">{faq}</div>
<section class="banda hoja" id="contacto"><div class="w dos" style="align-items:center;margin-bottom:0"><h2>¿Dudas, ideas o un error que encontraste? Escríbeme.</h2>
<div><p class="sub">contacto@domingo-app.com.mx</p><div class="acc" style="margin-top:16px"><a class="btn p" href="mailto:contacto@domingo-app.com.mx">Escribir un correo</a><a class="btn s" href="https://www.instagram.com/domingo.app/" rel="noopener">@domingo.app</a></div></div></div></section></main>'''
pagina('preguntas/', 'Preguntas · Domingo', 'Preguntas frecuentes sobre Domingo: prueba, Lite, tus textos, licencia, pago e instalación.', preguntas)

# ---------------------------------------------------------------- HISTORIA
CREO = [('Las palabras las pones tú.', 'Domingo no escribe por ti. Te acompaña mientras escribes con tu propia voz.'),
        ('Escribir no es una tarea pendiente.', 'Nada de culpa ni de «deberías escribir más». Se celebra volver, no la racha.'),
        ('Perderse también es avanzar.', 'Los desvíos, los borradores tirados y las historias abandonadas son parte del camino.'),
        ('Tu vida ya es material.', 'Un nombre que escuchaste, un recuerdo, tu rincón. La escritura se hace también cuando se vive.'),
        ('Todo empieza como primer borrador.', 'Nadie empieza sabiendo. Lo imperfecto se enseña, no se esconde.'),
        ('Estructura y juego.', 'Lo sólido con lo fluido: un mapa, un idioma inventado o una tarde dibujando también cuentan.'),
        ('Descansar también cuenta.', 'Misi te invita a parar, Yoshi solo sale cuando te detienes, y el domingo es para escribir sin presión.'),
        ('Para escribir cualquier cosa.', 'Una novela de novecientas páginas, un poema, tus notas de clase o un diario. Nadie sobra.')]
creo = ''.join(f'<li><span class="n">{i}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(CREO, 1))
historia = f'''<main id="contenido">
<section class="w cab carta" style="padding-bottom:90px">
 <div><h1>Se llama como mi perro</h1><p class="sub" style="margin-top:20px">Domingo es un chihuahua que se sienta a mi lado cada vez que escribo. Es mi compañía más cercana y el editor en jefe de esta casa: no corrige comas, pero sabe cuándo es hora de levantarse a jugar.</p>
 <p class="voz" style="font-size:22px;color:var(--tin2);margin-top:24px">Quería un lugar para escribir con la calma de un domingo: sin prisa, sin ruido y con alguien que te acompañe.</p></div>
 <div class="fotos"><img src="@R@img/domingo-1.webp" alt="Domingo supervisando"><img src="@R@img/domingo-3.webp" alt="Domingo en primer borrador"><img src="@R@img/domingo-4.webp" alt="Domingo, el editor en jefe"></div>
</section>
<section class="banda hoja" id="emilio"><div class="w dos" style="align-items:start;margin-bottom:0">
 <h2>Hola, soy Emilio</h2>
 <div><p class="sub">Escribo desde hace más de veinte años. Soy psicoanalista y programo por gusto. Domingo nació de una necesidad concreta: juntar ideas dispersas y darles estructura, sin perder la calma ni el gusto por escribir.</p>
 <p class="sub">Así que la hice. Es una app de un escritor para otros escritores: sencilla y elegante, con espacio para el juego, y que respeta tu ritmo y tus metas. No hay una empresa detrás: hay una persona que escribe y que te responde si le escribes.</p><p class="firma">Emilio Saldaña</p></div>
</div></section>
<section class="banda" id="lo-que-creo"><div class="w">
 <div class="dos"><h2>Lo que creo sobre escribir</h2><blockquote class="sub voz" style="margin:0;border-left:2px solid var(--pel);padding-left:20px">Mi intención no era crear otro programa para ser más productivo. Quería un lugar seguro para desarrollar mi proceso creativo.</blockquote></div>
 <ol class="creo">{creo}</ol>
</div></section>
<section class="banda lam" id="convocatoria"><div class="w dos" style="align-items:start;margin-bottom:0">
 <div><h2>Escribe conmigo, dos semanas</h2><p class="sub" style="margin-top:16px">Busco cinco personas que escriban, lo que sea, para usar Domingo y contarme cómo les va. Tu experiencia va a dar forma a lo que sigue en la app.</p>
 <div class="acc" style="margin-top:24px"><a class="btn p" style="background:var(--pel);color:var(--lam)" href="https://www.instagram.com/domingo.app/" rel="noopener">Ver la convocatoria en Instagram</a></div></div>
 <ol class="reto-pasos" style="margin-bottom:0"><li><b style="color:var(--pel)">Postúlate</b><span style="color:#C9BFAE">en la publicación de Instagram.</span></li><li><b style="color:var(--pel)">Si quedas</b><span style="color:#C9BFAE">recibes tu licencia de Domingo gratis desde el inicio.</span></li><li><b style="color:var(--pel)">Dos semanas</b><span style="color:#C9BFAE">usas la app en lo que estés escribiendo.</span></li><li><b style="color:var(--pel)">Al final</b><span style="color:#C9BFAE">platicamos 30 minutos en una sesión virtual con el grupo.</span></li></ol>
</div></section>
</main>'''
pagina('historia/', 'Historia · Domingo', 'Domingo se llama como el chihuahua de Emilio Saldaña, escritor y psicoanalista de Monterrey. Lo que cree sobre escribir.', historia)

# ---------------------------------------------------------------- NOVEDADES 4.0
NOV = [('Diez estudios que cambian la forma', 'e-imprenta-escaleta', 'Escaleta de Imprenta', ['Cada estudio es una persona que escribe de cierta manera, con su color, su letra y sus materiales.', 'Las herramientas cambian de forma: el corcho es un estante en Acanthus, un río en Aurora y una matriz en Bauhaus.', 'Tu manuscrito es el mismo en los diez.']),
       ('Un test para encontrar el tuyo', 'w-estudio-test', 'El resultado del test de estudios', ['Siete preguntas sobre cómo escribes y el estudio que va contigo.', 'Una tabla para comparar los diez.', 'Un taller de tres minutos por estudio, sobre una obra de muestra.']),
       ('Un mapa del lugar que se dibuja solo', 'w-geografico', 'Mapa del lugar', ['Pintas tierra, agua, bosque y montaña, y el mapa se traza con la cartografía de tu estudio.', 'Treinta sellos ilustrados: naturaleza, lugares y momentos del relato.', 'Las rutas salen de tus escenas, y se exporta como lámina.']),
       ('Tus personajes en el tiempo de la historia', 'w-relaciones', 'Mapa de relaciones', ['Relaciones con tipo, fuerza, dirección y el capítulo en que cambian.', 'Familia con el año de la historia: edades al día y quien ya murió se atenúa.', 'Línea de tiempo con un carril por personaje y el orden de lectura.']),
       ('Una sola mesa para tu libro', 'w-carriles', 'Carriles', ['Corcho, Esquema y Carriles comparten lo que eliges.', 'Tramas y tensión en una sola vista, con los hilos que abres y cierras.', 'Fichas con punto de vista, lugar y color.']),
       ('Las marcas viven en el texto', 'w-correccion', 'Corrección', ['Corrección y estilo marcan sobre la palabra, con su nota al margen.', 'Lo mecánico se arregla en un clic.', 'Tus cifras se comparan con tu propia costumbre, nunca con una fórmula.']),
       ('Tu libro, listo para imprimir', 'w-compilar', 'Compilar', ['Compilar muestra páginas reales antes de exportar.', 'Talleres de escritura con su propia vista y un gato maestro con birrete.', 'Ir a llega a cualquier escena, vista o acción.']),
       ('Compañeros nuevos', 'w-salita', 'Salita', ['Domingo, Misi y Yoshi rehechos en pixel art a partir de los animales reales.', 'Una salita con un cuarto distinto en cada estudio.', 'Siguen caminando por la orilla de la pantalla, sin tapar tu texto.'])]
nov = ''.join(f'<section class="nov"><div class="tx"><h2>{t}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in L) + f'</ul></div>{win(img, alt)}</section>' for t, img, alt, L in NOV)
novedades = f'''<main id="contenido"><section class="w cab"><h1>Domingo 4.0</h1><p class="sub">Un estudio ordenado, habitado. Una casa nueva para toda la app, diez estudios que cambian la forma de las herramientas y funciones rehechas para que nada quede suelto.</p>
<div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar la 4.0</a><a class="btn s" href="@R@guia/">Ver el instructivo</a></div>
<div class="gratis-4"><div><b>Gratis si ya tienes Domingo</b><span>La 4.0 no se vuelve a pagar. Tu licencia, tus manuscritos y tus ajustes siguen como estaban.</span></div>
<ol><li>La app te avisa que hay una versión nueva, o búscala en Configuración, Licencia.</li><li>Descarga la 4.0 e instálala encima de la anterior.</li><li>Abre tus archivos. Abren igual, ya con la casa nueva.</li></ol></div></section>
<section class="w v41 v43" id="v43"><h2>Domingo 4.3, tu novela ya sabe quién sabe qué</h2><p class="fecha">Domingo 4.3.1, 31 de diciembre de 2026. Actualización gratis para Mac y Windows. Se instala encima.</p>
<p class="lead41">Domingo 4.3 guarda los secretos de tu historia, arma el atlas de tu mundo y deja tu libro listo para la imprenta.</p>
<div class="trailer"><video id="video-43" src="@R@video/trailer-4-3.mp4" poster="@R@video/trailer-4-3.webp" preload="none" playsinline width="1920" height="1080" aria-label="Tráiler de Domingo 4.3"></video><button class="play" type="button" aria-label="Ver el tráiler"><span></span><b>Ver el tráiler</b><i>2:22</i></button></div>
<ul><li><b>Diez libros, uno por estudio.</b> La letra, la apertura, el separador y la capital de cada estudio, con tus ilustraciones. En PDF, ePub y Word.</li><li><b>Antes de imprimir.</b> El libro en pliegos, con lo que falta cerrar marcado a lápiz. Y la portada abierta, con su lomo a la medida de Amazon KDP.</li><li><b>Lo que se escriben tus personajes.</b> Un chat, un correo, una carta, una nota, una noticia o un expediente con partes tachadas, dentro de la escena. Escribe una diagonal en un renglón vacío y elige.</li><li><b>Secretos.</b> Quién lo sabe, quién sospecha y quién está equivocado, capítulo por capítulo. Si alguien está en una escena donde se habla de algo que todavía no sabe, Domingo te lo dice al margen.</li><li><b>Un mundo que pregunta.</b> Doce plantillas de preguntas para tus lugares, objetos, oficios y criaturas, que se contestan con frases de tu libro.</li><li><b>Quien te lee, deja su marca.</b> Dónde se detuvo, dónde se enganchó y dónde se perdió. Lee en su navegador, sin instalar nada.</li><li><b>Tu sello y tu atlas.</b> Un sello que se traza con tus meses de escritura y puede ir en la última página. Y un atlas de tu mundo que se arma solo, sin adelantos para quien no ha terminado.</li><li><b>También.</b> Las palabras que más usas en Revisar, un taller nuevo para practicar, Don Quijote y La casa del faro con secretos y fichas, y escenas largas más rápidas.</li></ul>
<p class="nota43">Si usas dos computadoras, actualiza las dos. Un manuscrito con cartas, chats o ilustraciones se abre en la 4.1 solo para leer; en la 4.2 se abre completo y las cartas se ven como renglones comunes.</p></section>
<section class="w v41" id="v42"><h2>Domingo 4.2, tu estudio con todo y ruido</h2><p class="fecha">28 de diciembre de 2026. Una máquina de escribir para cada estudio, un cuarto que se oye y sinónimos que saben cómo estás hablando.</p>
<ul><li><b>Diez máquinas de escribir.</b> Cada estudio tiene la suya: Constante en Clásico, Remiendo en Wabi Sabi, Marejada en Bohemio, Desvelo en Aurora. Ninguna suena igual. Al llenar una hoja entra otra.</li><li><b>Un cuarto detrás de la hoja.</b> La biblioteca con chimenea, el jardín con lluvia, el muelle, el café, la noche abierta. Cada cuarto con su sonido y tú decides cuánto se oye.</li><li><b>La otra palabra.</b> Los sinónimos llegan en el género, el número y el tiempo de la palabra que tenías, y te dicen cuántas veces ya la usaste.</li><li><b>Una frase para enseñar.</b> Selecciona una línea y sale como imagen, con la letra y el papel de tu estudio.</li></ul></section>
<section class="w v41" id="v41"><h2>Domingo 4.1, el estudio que se va habitando</h2><p class="fecha">26 de diciembre de 2026. Actualización gratis para quien ya tiene Domingo. Se instala encima de la 4.0.</p>
<p class="lead41">Cada día que escribes 50 palabras en un estudio, el estudio gana algo. En Aurora llegan, una a una, las estrellas de diez constelaciones reales. En Imprenta se va componiendo la primera frase del Quijote, letra por letra. En Bauhaus crece un mosaico desde el centro. Los diez estudios tienen el suyo, y la cuenta viaja en tu archivo.</p>
<div class="tri41"><figure class="win"><img src="@R@img/d4/h-aurora.webp" alt="Inicio de Aurora con constelaciones" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Aurora, de noche</figcaption></figure><figure class="win"><img src="@R@img/d4/h-imprenta.webp" alt="Inicio de Imprenta con la frase del Quijote componiéndose" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Imprenta</figcaption></figure><figure class="win"><img src="@R@img/d4/h-bauhaus.webp" alt="Inicio de Bauhaus con el mosaico" width="1600" height="1000" loading="lazy" decoding="async"><figcaption>Bauhaus</figcaption></figure></div>
<ul><li><b>Un solo Inicio, el de tu estudio.</b> La app abre ahí, con lo último que escribiste detrás. El botón Estudio enseña los diez para compararlos.</li>
<li><b>Misi con diez disfraces.</b> Uno por cada estudio que completas, en todas sus poses y con cualquier pelaje.</li>
<li><b>La Salita, ordenada.</b> El cuarto, quién te acompaña y los muebles en un solo lugar. Cada compañero con su comida y su juguete.</li>
<li><b>Música de YouTube.</b> YouTube y YouTube Music con controles y la lista de canciones, también desde la barra.</li>
<li><b>Tu diario.</b> Varias emociones en una entrada y la luna en su fase exacta, a tu hora.</li>
<li><b>Más a la medida de cada estudio.</b> El instructivo, los talleres y Markdown toman el color y la letra del estudio.</li></ul></section>
<section class="w v402"><h2>Domingo 4.0.2</h2><p class="fecha">25 de diciembre de 2026. Corrección de errores y ajustes. Se instala encima de la 4.0.</p>
<ul><li><b>Guardar es más seguro.</b> Domingo nunca dice «Guardado» sin haberlo hecho, avisa si el archivo cambió fuera de la app y guarda una copia interna cada 15 segundos.</li>
<li><b>Mundo lee tu libro.</b> «Usar los nombres de mi libro» encuentra a tus personajes y lugares, con sus escenas, y hace las fichas de una vez.</li>
<li><b>Los diez estudios abiertos desde el inicio.</b> Si prefieres abrirlos uno a uno con tu constancia, se elige en Configuración, Apariencia.</li>
<li><b>Nombrar es aparecer.</b> Un personaje mencionado en una escena ya cuenta en Presencia, Arcos y la línea de tiempo.</li>
<li><b>Más claro al empezar.</b> Ir a sin escribir nada te ofrece ocho metas, cada taller termina en tu libro y Compilar sale en 15 × 23 cm por omisión.</li></ul></section>
<div class="w">{nov}</div></main>
<section class="cierre"><div class="w"><img src="@R@img/d4/logo-pelaje.png" alt="" width="96" height="60"><h2>Escribe como si fuera domingo</h2><p>Gratis para quien ya tiene licencia. Tus archivos de antes abren igual.</p><div class="acc"><a class="btn p" href="@R@precio/#descargas">Descargar</a></div></div></section>'''
pagina('novedades/', 'Lo nuevo en Domingo 4.0', 'Domingo 4.0: diez estudios, mapa del lugar, relaciones y familia en el tiempo de la historia, una sola mesa, corrección en el texto y compañeros nuevos.', novedades)

# ---------------------------------------------------------------- INSTRUCTIVO
exec(open(os.path.join(os.path.dirname(__file__), 'guia.py'), encoding='utf-8').read())

# ---------------------------------------------------------------- sitemap
hoy = '2026-12-31'
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITIO}{p}</loc><lastmod>{hoy}</lastmod></url>\n' for p in PAGS + ['lite/', 'instalar/'] if p != 'lite/' or True) + '</urlset>\n'
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITIO}{p}</loc><lastmod>{hoy}</lastmod></url>\n' for p in dict.fromkeys(PAGS + ['instalar/'])) + '</urlset>\n'
open(os.path.join(RAIZ, 'sitemap.xml'), 'w').write(sm)
print(len(PAGS), 'páginas')
