# Instructivo de Domingo en el sitio: una página por tema y un índice con búsqueda.
# Lee src/guia del repositorio de la app. Lo ejecuta build.py (usa pagina).
GI = json.load(open(f'{APP}/src/guia/index.json', encoding='utf8'))


def guia_html(t):
    t = re.sub(r'<!--dom-->[\s\S]*?<!--/dom-->', '', t)
    t = re.sub(r'\s*<!--app-->[\s\S]*?<!--/app-->', '', t)
    t = re.sub(r'<!--vp:[^>]*-->', '', t)
    t = re.sub(r'@@IMG:([\w-]+)@@', lambda m: '@R@img/guia/' + m.group(1) + '.webp', t)
    t = re.sub(r'<button[^>]*data-g="([^"]+)"[^>]*>(.*?)</button>', lambda m: '<a class="gref" href="@R@guia/' + m.group(1) + '/">' + m.group(2) + '</a>', t, flags=re.S)
    t = re.sub(r'<button[^>]*data-(?:act|ej)="[^"]*"[^>]*>(.*?)</button>', lambda m: '<span class="en-app">' + m.group(1) + '</span>', t, flags=re.S)
    t = t.replace('<img ', '<img loading="lazy" decoding="async" ')
    return t


TXT = {}
for g in GI:
    g['html'] = guia_html(open(f'{APP}/src/guia/{g["archivo"]}', encoding='utf8').read())
    TXT[g['id']] = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', g['html']))).strip()
GRUPOS = list(dict.fromkeys(g['grupo'] for g in GI))
slug = lambda s: re.sub(r'[^a-z]+', '-', s.lower().translate(str.maketrans('áéíóúñ', 'aeioun'))).strip('-')


def indice(actual=None):
    out = ''
    for gr in GRUPOS:
        out += f'<div class="gh">{gr}</div>'
        for g in GI:
            if g['grupo'] == gr:
                cur = ' aria-current="page"' if g['id'] == actual else ''
                t = esc((g['titulo'] + ' ' + g['resumen']).lower())
                out += f'<a href="@R@guia/{g["id"]}/" data-t="{t}"{cur}>{esc(g["titulo"])}</a>'
    return out


JS_GUIA = """<script>(function(){
const q=document.getElementById('gq'),d=document.querySelector('.guia-nav details');
if(d&&innerWidth<961)d.open=false;if(!q)return;const R=document.documentElement.dataset.raiz||'';
const quita=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
const L=[...document.querySelectorAll('.guia-nav .gindice a')];
q.addEventListener('input',()=>{const v=quita(q.value.trim());if(d)d.open=true;L.forEach(a=>{a.hidden=!!v&&!quita(a.dataset.t).includes(v)});
document.querySelectorAll('.guia-nav .gh').forEach(h=>{let e=h.nextElementSibling,vis=false;while(e&&e.tagName==='A'){if(!e.hidden)vis=true;e=e.nextElementSibling}h.hidden=!vis})});
q.addEventListener('keydown',e=>{if(e.key==='Enter'&&q.value.trim())location.href=R+'guia/?q='+encodeURIComponent(q.value.trim())});
const c=document.querySelector('.guia-nav [aria-current]');if(c&&innerWidth>960)c.scrollIntoView({block:'center'});
})();</script>"""


def nav_guia(actual=None):
    return ('<aside class="guia-nav"><input id="gq" class="guia-busca" type="search" placeholder="Buscar en el instructivo" aria-label="Buscar en el instructivo">'
            '<details open><summary>Índice del instructivo</summary><div class="gindice">' + indice(actual) + '</div></details></aside>')


for i, g in enumerate(GI):
    ant, sig = (GI[i - 1] if i else None), (GI[i + 1] if i < len(GI) - 1 else None)
    pag = '<nav class="guia-pag" aria-label="Páginas">'
    pag += f'<a href="@R@guia/{ant["id"]}/"><small>Anterior</small>{esc(ant["titulo"])}</a>' if ant else '<span></span>'
    pag += f'<a class="sig" href="@R@guia/{sig["id"]}/"><small>Siguiente</small>{esc(sig["titulo"])}</a>' if sig else ''
    pag += '</nav>'
    cuerpo = (f'<main id="contenido" class="w guia-lay">{nav_guia(g["id"])}<article class="gc"><div class="miga"><a href="@R@guia/">Instructivo</a> · '
              f'<a href="@R@guia/#{slug(g["grupo"])}">{g["grupo"]}</a></div>{g["html"]}{pag}</article></main>')
    pagina(f'guia/{g["id"]}/', f'{g["titulo"]} · Instructivo de Domingo', g['resumen'] + '. Instructivo de Domingo, el estudio de escritura.', cuerpo, og='guia', scripts=JS_GUIA)

grupos_html = ''
for gr in GRUPOS:
    grupos_html += f'<div class="guia-grupo" id="{slug(gr)}"><h2>{gr}</h2>' + ''.join(
        f'<a href="@R@guia/{g["id"]}/"><b>{esc(g["titulo"])}</b><span>{esc(g["resumen"])}</span></a>' for g in GI if g['grupo'] == gr) + '</div>'
datos = json.dumps([{'i': g['id'], 't': g['titulo'], 'r': g['resumen'], 'x': TXT[g['id']]} for g in GI], ensure_ascii=False).replace('</', '<\\/')
JS_IDX = """<script id="gdatos" type="application/json">""" + datos + """</script><script>(function(){
const D=JSON.parse(document.getElementById('gdatos').textContent),q=document.getElementById('gq2'),o=document.getElementById('gres'),R=document.documentElement.dataset.raiz||'';
const quita=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();const e=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function busca(){const v=quita(q.value.trim());if(!v){o.innerHTML='';return}const ps=v.split(/\\s+/);
const r=D.map(d=>{const t=quita(d.t+' '+d.r),x=quita(d.x);let s=0;for(const p of ps){if(t.includes(p))s+=5;else if(x.includes(p))s+=1;else return null}return[s,d]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,30);
o.innerHTML=r.length?r.map(([,d])=>`<a href="${R}guia/${d.i}/"><b>${e(d.t)}</b><span>${e(d.r)}</span></a>`).join(''):'<p class="chica">No encontré esa palabra en el instructivo.</p>'}
q.addEventListener('input',busca);const p=new URLSearchParams(location.search).get('q');if(p){q.value=p;busca()}})();</script>"""
idx = (f'<main id="contenido"><section class="w cab"><h1>Todo Domingo, explicado</h1><p class="sub">El mismo instructivo que viene en la app: {len(GI)} páginas con pasos e imágenes de la 4.0, una por herramienta y una por estudio.</p>'
       f'<div class="buscador"><input id="gq2" type="search" placeholder="Busca una herramienta o una palabra" aria-label="Buscar en el instructivo"></div><div id="gres" style="max-width:720px;margin-top:10px"></div></section>'
       f'<section class="w" style="padding-bottom:100px"><div class="guia-grupos">{grupos_html}</div></section></main>')
pagina('guia/', 'Instructivo de Domingo', f'El instructivo completo de Domingo: {len(GI)} páginas con pasos e imágenes de cada herramienta y cada estudio.', idx, og='guia', scripts=JS_IDX)
