"""Generador del sitio ALIUM (plantilla GRP-X para marcas de distribución).
Todo el texto va en pares (en, es). Ejecutar: python3 _src/build.py  -> escribe el sitio en la raíz."""
import json, pathlib, html, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = json.loads((ROOT/"_src/brand.json").read_text())
SITE = B["url"]

def T(en, es): return {"en": en, "es": es}
def tx(v, L): return v[L] if isinstance(v, dict) else v

PAGES = ["", "products", "gvl", "pea", "bcj", "accessories", "selection-guide", "distributors", "contact", "about", "privacy-notice", "thank-you"]
NAV = [("products", T("Products", "Productos")), ("selection-guide", T("Selection guide", "Guía de selección")),
       ("distributors", T("Distributors", "Distribuidores")), ("about", T("About", "Nosotros")), ("contact", T("Contact", "Contacto"))]

def href(slug, L): return ("/es/" if L == "es" else "/") + slug

ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

def head(L, slug, title, desc, og="og-alium-aluminum-overhead-crane.jpg"):
    url = SITE + href(slug, L)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{href(slug, l)}">' for l in ("en", "es"))
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "ALIUM", "legalName": "GrpX, LLC", "url": SITE + "/",
          "logo": SITE + "/img/logo-alium.png", "email": B["email"], "parentOrganization": {"@type": "Organization", "name": "GRP-X", "url": "https://grp-x.com/"},
          "address": {"@type": "PostalAddress", "streetAddress": B["street"], "addressLocality": "Albuquerque", "addressRegion": "NM", "postalCode": "87109", "addressCountry": "US"}}
    return f'''<!doctype html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">{alt}<link rel="alternate" hreflang="x-default" href="{SITE}{href(slug,'en')}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ALIUM"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/{og}"><meta property="og:locale" content="{'es_MX' if L=='es' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#0F2237">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/alium.css?v=5"><script type="application/ld+json">{json.dumps(ld)}</script></head><body>'''

def header(L, slug):
    def item(s, t):
        a = f'<a href="{href(s,L)}"{" aria-current=page" if s==slug or (s=="products" and slug in ("gvl","pea","bcj","accessories")) else ""}>{tx(t,L)}</a>'
        if s != "products": return a
        sub = "".join(f'<a href="{href(k,L)}"{" aria-current=page" if k==slug else ""}><b>{tx(n,L)}</b><span>{tx(d,L)}</span></a>' for k, _, n, d, *_ in LINES)
        sub += f'<a class="all" href="{href("products",L)}">{tx(T("All products →","Todos los productos →"),L)}</a>'
        return f'<div class="dd">{a}<div class="ddm">{sub}</div></div>'
    nav = "".join(item(s, t) for s, t in NAV)
    other = "en" if L == "es" else "es"
    lang = (f'<a href="{href(slug,"en")}" hreflang="en" lang="en">EN</a> <span aria-hidden="true">|</span> ES' if L == "es"
            else f'EN <span aria-hidden="true">|</span> <a href="{href(slug,"es")}" hreflang="es" lang="es">ES</a>')
    return f'''<header class="hd"><div class="w"><a class="logo" href="{href('',L)}"><img src="/img/logo-alium.png" alt="ALIUM workstation overhead cranes" width="164" height="38"></a>
<button class="mb" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M2 5h16M2 10h16M2 15h16" stroke="currentColor" stroke-width="2"/></svg></button>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav><span class="lang">{lang}</span>
<a class="btn btn-g" href="{href('contact',L)}">{tx(T('Get a quote','Cotizar'),L)}</a></div></header><main>'''

def footer(L):
    t = lambda en, es: es if L == "es" else en
    return f'''</main><section class="cta"><div class="w band"><div><h2>{t("Ready to quote your system?","¿Listo para cotizar tu sistema?")}</h2><p style="margin-top:6px">{t("Tell us capacity, rail length and hook height. An authorized distributor will help you.","Dinos capacidad, largo de riel y altura de gancho. Un distribuidor autorizado te atiende.")}</p></div>
<div class="btns" style="margin:0"><a class="btn btn-g" href="{href('contact',L)}">{t("Request a quote","Solicitar cotización")}</a><a class="btn btn-o" href="mailto:{B['email']}">{B['email']}</a></div></div></section>
<footer class="ft"><div class="w"><div class="cols">
<div><img src="/img/logo-alium.png" alt="ALIUM" width="150" height="35" style="height:35px;width:auto"><p style="margin-top:14px">{t("Aluminum workstation cranes. Sold exclusively through authorized distributors.","Grúas ligeras de aluminio. Venta exclusiva a través de distribuidores autorizados.")}</p><p style="margin-top:10px">{t("Warranty: 10 years on aluminum track and structure.","Garantía: 10 años en riel y estructura de aluminio.")}</p></div>
<div><h4>{t("Products","Productos")}</h4><a href="{href('gvl',L)}">{t("GVL overhead cranes","GVL grúas viajeras")}</a><a href="{href('pea',L)}">{t("PEA track profiles","PEA perfiles de riel")}</a><a href="{href('bcj',L)}">{t("BCJ jib cranes","BCJ grúas giratorias")}</a><a href="{href('accessories',L)}">{t("Accessories","Accesorios")}</a></div>
<div><h4>{t("Resources","Recursos")}</h4><a href="{href('selection-guide',L)}">{t("Selection guide","Guía de selección")}</a><a href="{href('distributors',L)}">{t("Become a distributor","Ser distribuidor")}</a><a href="{href('about',L)}">{t("About ALIUM","Sobre ALIUM")}</a></div>
<div><h4>{t("Contact","Contacto")}</h4><a href="mailto:{B['email']}">{B['email']}</a><p style="margin-top:6px">GrpX, LLC (d/b/a ALIUM)<br>{B['street']}<br>Albuquerque, NM 87109, USA</p></div>
</div><div class="bot"><span>© 2026 ALIUM · GrpX, LLC. {t("Specifications subject to change without notice.","Especificaciones sujetas a cambio sin previo aviso.")}</span><span><a href="{href('privacy-notice',L)}">{t("Privacy notice","Aviso de privacidad")}</a> · <a href="https://grp-x.com/">GRP-X</a></span></div></div></footer>
<script>(function(){{var b=document.querySelector('.mb'),h=document.querySelector('.hd');if(b)b.addEventListener('click',function(){{var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false')}})}})();</script>
</body></html>'''

def hero(L, k, h1, lead, img, btns, sub=False):
    b = "".join(f'<a class="btn {c}" href="{u}">{tx(lbl,L)}{ARROW if c=="btn-g" else ""}</a>' for lbl, u, c in btns)
    return f'''<section class="hero{' sub' if sub else ''}"><div class="sh"></div><div class="pw" aria-hidden="true"><img class="ph" src="/img/{img}" alt="" fetchpriority="high"><i class="pf"></i></div>
<div class="w"><div class="in"><p class="k">{tx(k,L)}</p><h1 style="margin-top:14px">{tx(h1,L)}</h1><p class="lead">{tx(lead,L)}</p>{f'<div class="btns">{b}</div>' if b else ''}</div></div></section>'''

def sec_head(L, k, h, lead=None):
    return f'<p class="k">{tx(k,L)}</p><h2>{tx(h,L)}</h2>' + (f'<p class="lead">{tx(lead,L)}</p>' if lead else "")

def table(L, cols, rows, note=None):
    th = "".join(f"<th>{tx(c,L)}</th>" for c in cols)
    tr = "".join("<tr>" + "".join(f"<td>{tx(c,L)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>' + (f'<p class="note">{tx(note,L)}</p>' if note else "")

def tcards(L, items, cls="g3"):
    out = []
    for it in items:
        tag, h, p = it[:3]; img = it[3] if len(it) > 3 else None
        im = f'<div class="ci"><img src="/img/cat/{img}.jpg" alt="{html.escape(tx(h,L))}" loading="lazy" width="800" height="600"></div>' if img else ""
        out.append(f'<div class="tc{" wi" if img else ""}">{im}<div class="cb">{f"<span class=tag>{tx(tag,L)}</span>" if tag else ""}<h3>{tx(h,L)}</h3><p>{tx(p,L)}</p></div></div>')
    return f'<div class="grid {cls}">' + "".join(out) + "</div>"

# ------------------------------------------------------------------ datos de producto (catálogo de proveedor, sin códigos de fábrica)
PROFILES = [("S", 250, 2.4, 105, 5.4, "233 / 209", "42 / 44"), ("M", 500, 2.7, 140, 7.7, "600 / 330", "85 / 67"),
            ("L", 750, 3.2, 180, 8.5, "1,206 / 432", "133 / 86"), ("XL", 1200, 3.2, 220, 10.2, "2,195 / 518", "197 / 104"),
            ("XXL", 2000, 4.0, 260, 16.5, "5,403 / 863", "400 / 173")]

def gallery(L, items, cls="g4"):
    return f'<div class="grid {cls} gal">' + "".join(f'<figure><div class="ci"><img src="/img/cat/{img}.jpg" alt="{html.escape(tx(cap,L))}" loading="lazy" width="800" height="600"></div><figcaption>{tx(cap,L)}</figcaption></figure>' for cap, img in items) + "</div>"

def profile_svg(sm=False):
    out = []
    for name, *_r in PROFILES:
        h = _r[2]; s = h * 0.62; w = 58 if h < 150 else 64 if h < 200 else 70
        out.append(f'''<figure><svg width="{w+8}" height="{s+8}" viewBox="0 0 {w+8} {s+8}" role="img" aria-label="PEA {name} profile, {h} mm high">
<rect x="4" y="4" width="{w}" height="{s}" rx="3" fill="#C9D1DB" stroke="#0F2237" stroke-width="2"/><rect x="12" y="12" width="{w-16}" height="{s*0.55}" rx="2" fill="#F3F6FA" stroke="#0F2237" stroke-width="1.5"/>
<path d="M{4+w*0.32} {s+4} v-{s*0.22} h{w*0.36} v{s*0.22}" fill="#F3F6FA" stroke="#0F2237" stroke-width="1.5"/></svg><figcaption>{name} · {h} mm</figcaption></figure>''')
    return f'<div class="prof{" sm" if sm else ""}">' + "".join(out) + "</div>"

LINES = [
 ("gvl", "01", T("GVL overhead cranes", "GVL grúas viajeras"), T("Single and double girder, monorail and curved track systems up to 2,000 kg.", "Monopuente, bipuente, monorriel y riel curvo hasta 2,000 kg."), "gvl-system.jpg", True),
 ("pea", "02", T("PEA track profiles", "PEA perfiles de riel"), T("Five anodized aluminum profiles, S to XXL, 250 to 2,000 kg.", "Cinco perfiles de aluminio anodizado, de S a XXL, de 250 a 2,000 kg."), "cat/pea-family.jpg", True),
 ("bcj", "03", T("BCJ jib cranes", "BCJ grúas giratorias"), T("Column and wall jib cranes from 80 to 500 kg, arms of 2 to 5 m.", "Grúas giratorias de columna y de muro de 80 a 500 kg, brazos de 2 a 5 m."), "bcj-jib.jpg", False),
 ("accessories", "04", T("Accessories", "Accesorios"), T("Trolleys, suspensions, stops, power supply, drives and mobile gantries.", "Carros, suspensiones, topes, alimentación eléctrica, motorización y pórticos móviles."), "acc-gantry.jpg", False),
]

def product_cards(L):
    out = []
    for slug, n, name, d, img, cover in LINES:
        im = f'<img src="/img/{img}" alt="{tx(name,L)}" loading="lazy"{" class=cv" if cover else ""}>'
        out.append(f'<a class="pc" href="{href(slug,L)}"><div class="im">{im}</div><div class="bd"><div class="n">{n}</div><h3>{tx(name,L)}</h3><p>{tx(d,L)}</p><span class="go">{tx(T("View line","Ver línea"),L)} →</span></div></a>')
    return '<div class="grid g4">' + "".join(out) + "</div>"

def selector(L):
    t = lambda en, es: es if L == "es" else en
    loads = [125, 250, 500, 750, 1000, 1200, 1500, 2000]
    spans = [1.5, 2.0, 2.4, 2.7, 3.0, 3.2, 3.6, 4.0, 5.0, 6.0]
    data = [[p[0], p[1], p[2], p[3], p[4]] for p in PROFILES]
    return f'''<div class="sel"><div class="f">
<div><label for="ld">{t("Load to lift","Carga a levantar")}</label><select id="ld">{"".join(f'<option value="{x}"{" selected" if x==500 else ""}>{x:,} kg</option>' for x in loads)}</select></div>
<div><label for="sp">{t("Distance between suspensions","Distancia entre suspensiones")}</label><select id="sp">{"".join(f'<option value="{x}"{" selected" if x==2.7 else ""}>{x} m</option>' for x in spans)}</select></div>
<p id="sm" style="font-weight:700;color:var(--navy);padding-bottom:10px" aria-live="polite"></p></div>
<div class="res" id="rs"></div>
<p class="note">{t("Guide values for one profile with rated load at the stated suspension distance. Longer distances need a stiffening beam; final selection is confirmed in your quote.","Valores de guía para un perfil con la carga nominal a la distancia de suspensión indicada. Distancias mayores requieren viga de rigidez; la selección final se confirma en tu cotización.")}</p></div>
<script>(function(){{var P={json.dumps(data)},L="{L}",ld=document.getElementById('ld'),sp=document.getElementById('sp'),rs=document.getElementById('rs'),sm=document.getElementById('sm');
function go(){{var l=+ld.value,s=+sp.value,ok=P.filter(function(p){{return p[1]>=l&&p[2]>=s}}),h='';
ok.forEach(function(p,i){{h+='<div class="r"><b>PEA '+p[0]+(i==0?(L=='es'?' · recomendado':' · recommended'):'')+'</b><span>'+p[1].toLocaleString()+' kg · '+(L=='es'?'hasta ':'up to ')+p[2]+' m · '+p[3]+' mm · '+p[4]+' kg/m</span></div>'}});
if(!ok.length){{var c=P.filter(function(p){{return p[1]>=l}});h='<div class="r x"><b>'+(L=='es'?'Con viga de rigidez':'With stiffening beam')+'</b><span>'+(c.length?(L=='es'?'Perfil '+c[0][0]+' o mayor reforzado con viga de rigidez. Te lo confirmamos en la cotización.':'Profile '+c[0][0]+' or larger, reinforced with a stiffening beam. We confirm it in your quote.'):(L=='es'?'Más de 2,000 kg: sistema especial, pide asesoría.':'Over 2,000 kg: special system, ask for advice.'))+'</span></div>'}}
if(l>500)h+='<div class="r x"><b>'+(L=='es'?'Dos carros':'Two trolleys')+'</b><span>'+(L=='es'?'Arriba de 500 kg el riel lleva dos carros (cuatro para cargas mayores en XXL).':'Above 500 kg the track uses two trolleys (four for higher loads on XXL).')+'</span></div>';
rs.innerHTML=h;sm.textContent=ok.length?(ok.length+(L=='es'?' perfiles cumplen':' profiles fit')):'';}}
ld.addEventListener('change',go);sp.addEventListener('change',go);go();}})();</script>'''

CONFIGS = [
 (T("Monorail","Monorriel"), T("Straight single track for linear handling between stations.","Riel sencillo recto para mover carga en línea entre estaciones."), "cfg-monorail"),
 (T("Curved track","Riel curvo"), T("Curves of 2,000 mm standard radius; minimum 1,000 mm (S), 1,500 mm (M) and 2,000 mm (L).","Curvas con radio estándar de 2,000 mm; mínimo 1,000 mm (S), 1,500 mm (M) y 2,000 mm (L)."), "cfg-curved"),
 (T("Double track","Doble riel"), T("Two parallel tracks for wide or long loads.","Dos rieles paralelos para cargas anchas o largas."), "cfg-double-track"),
 (T("Single girder crane","Grúa monopuente"), T("Bridge on two runways to cover a full rectangular area.","Puente sobre dos rieles de rodamiento para cubrir un área rectangular."), "cfg-single-girder"),
 (T("Single girder, elevated","Monopuente elevada"), T("Elevating module gains hook height where the building is low.","Módulo elevador que gana altura de gancho donde la nave es baja."), "cfg-single-girder-elevated"),
 (T("Telescopic single girder","Monopuente telescópica"), T("Extending bridge reaches beyond the runways to serve machines.","Puente extensible que sale de los rieles para alcanzar máquinas."), "cfg-telescopic"),
 (T("Double girder crane","Grúa bipuente"), T("Two bridge beams joined by connectors for heavier loads.","Dos vigas puente unidas con conectores para cargas mayores."), "cfg-double-girder"),
 (T("Double girder, elevated","Bipuente elevada"), T("Double girder with lifters for maximum hook height.","Bipuente con elevadores para máxima altura de gancho."), "cfg-double-girder-elevated"),
]
COMPONENTS = [
 (T("Track profile","Perfil de riel"), "PEA S–XXL"), (T("Suspensions","Suspensiones"), T("Rigid · flexible · short","Rígida · flexible · corta")),
 (T("I-beam adapter","Adaptador a viga I"), T("Flange 80–350 mm","Patín 80–350 mm")), (T("Trolleys","Carros"), "300–1,500 kg"),
 (T("Bridge connectors","Conectores de puente"), T("Single and double girder","Monopuente y bipuente")), (T("End stops and buffers","Topes y amortiguadores"), T("Rectangular · cylindrical · hydraulic","Rectangular · cilíndrico · hidráulico")),
 (T("Secondary safety","Seguridad secundaria"), T("Steel safety cables","Cables de seguridad de acero")), (T("Power supply","Alimentación eléctrica"), T("Festoon · energy chain · conductor rail","Festón · cadena portacables · electroducto")),
 (T("Travel drive","Motorización"), "0.37 kW · 10/20 m/min"), (T("Hoist","Polipasto"), T("Electric, manual or balancer","Eléctrico, manual o balanceador")),
]
APPS = [
 (T("Machining cells","Celdas de maquinado"), T("Load and unload CNC machines without a forklift.","Carga y descarga de máquinas CNC sin montacargas.")),
 (T("Assembly lines","Líneas de ensamble"), T("One operator moves parts station to station with little effort.","Un operador mueve piezas de estación en estación con poco esfuerzo.")),
 (T("Automotive and parts","Automotriz y autopartes"), T("Smooth, quiet travel for repetitive handling.","Desplazamiento suave y silencioso para manejo repetitivo.")),
 (T("Warehouses and packing","Almacenes y empaque"), T("Palletizing and order handling up to 2,000 kg.","Paletizado y manejo de pedidos hasta 2,000 kg.")),
 (T("Workshops and maintenance","Talleres y mantenimiento"), T("Mobile aluminum gantries for repairs and changeovers.","Pórticos móviles de aluminio para reparación y cambios de molde.")),
 (T("Clean rooms","Cuartos limpios"), T("Anodized aluminum, no paint to flake.","Aluminio anodizado, sin pintura que se desprenda.")),
]
FAQ = [
 (T("Does ALIUM sell direct to plants?","¿ALIUM vende directo a las plantas?"), T("No. ALIUM sells exclusively through authorized distributors. Send your request and we connect you with the distributor for your country.","No. ALIUM vende solo a través de distribuidores autorizados. Envía tu solicitud y te conectamos con el distribuidor de tu país.")),
 (T("What do I need for a quote?","¿Qué necesito para cotizar?"), T("Lifting capacity, rail length, main beam length, hook height and whether you need electric or pneumatic power. A simple sketch helps.","Capacidad de carga, largo del riel, largo de la viga principal, altura de gancho y si necesitas alimentación eléctrica o neumática. Un croquis ayuda.")),
 (T("Can it hang from my existing structure?","¿Se puede colgar de mi estructura actual?"), T("Yes. Suspensions clamp to steel beams with flanges from 50 to 310 mm, and the I-beam adapter covers 80 to 350 mm. A free-standing support structure is also available.","Sí. Las suspensiones se sujetan a vigas de acero con patín de 50 a 310 mm y el adaptador a viga I cubre de 80 a 350 mm. También hay estructura autoportante.")),
 (T("What is the maximum capacity?","¿Cuál es la capacidad máxima?"), T("Up to 2,000 kg with the XXL profile. Above 500 kg the track uses two trolleys.","Hasta 2,000 kg con el perfil XXL. Arriba de 500 kg el riel lleva dos carros.")),
 (T("What warranty does it have?","¿Qué garantía tiene?"), T("10 years on aluminum track and structure, under ALIUM warranty terms, with installation by an authorized distributor.","10 años en riel y estructura de aluminio, según los términos de garantía de ALIUM, con instalación por un distribuidor autorizado.")),
]

def faq(L): return '<div class="faq">' + "".join(f"<details><summary>{tx(q,L)}</summary><p>{tx(a,L)}</p></details>" for q, a in FAQ) + "</div>"

def comp_list(L): return '<div class="list">' + "".join(f"<div><b>{tx(a,L)}</b><span>{tx(b,L)}</span></div>" for a, b in COMPONENTS) + "</div>"

def dist_band(L):
    t = lambda en, es: es if L == "es" else en
    return f'''<section class="bg2"><div class="w band"><div><p class="k">{t("Distributors","Distribuidores")}</p><h2>{t("ALIUM is sold only through authorized distributors","ALIUM se vende solo a través de distribuidores autorizados")}</h2>
<p class="lead">{t("Find the distributor in your country, or join the program as an Authorized or Certified ALIUM Distributor.","Encuentra al distribuidor de tu país o únete al programa como Authorized o Certified ALIUM Distributor.")}</p></div>
<div class="btns" style="margin:0"><a class="btn btn-n" href="{href('contact',L)}">{t("Where to buy","Dónde comprar")}</a><a class="btn btn-on" href="{href('distributors',L)}">{t("Become a distributor","Ser distribuidor")}</a></div></div></section>'''

FORM_JS = """<script>(function(){document.querySelectorAll('form[data-alium-form]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button[type=submit]');if(b){b.disabled=true;b.style.opacity=.6}
var on=f.querySelector('[data-intent].on');var kind=on?on.getAttribute('data-intent'):(f.getAttribute('data-kind')||'client');var fd=new FormData(f);fd.append('access_key','ACCESS');
fd.append('subject',kind==='distributor'?'ALIUM — Distributor application':'ALIUM — Client inquiry');fd.append('from_name','ALIUM website');fd.append('brand','ALIUM');fd.append('intent',kind);fd.append('page',location.pathname);
fetch('https://api.web3forms.com/submit',{method:'POST',body:fd,headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(j){if(j&&j.success){location.href=TY}else{throw 0}}).catch(function(){if(b){b.disabled=false;b.style.opacity=1}var m=f.querySelector('.err');if(m)m.hidden=false})})});
window.aliumPick=function(k){document.querySelectorAll('[data-intent]').forEach(function(el){var o=el.getAttribute('data-intent')===k;el.classList.toggle('on',o);el.setAttribute('aria-pressed',o?'true':'false')})}})();</script>"""

COUNTRIES = ["Argentina","Bolivia","Brazil","Canada","Chile","Colombia","Costa Rica","Dominican Republic","Ecuador","El Salvador","Guatemala","Honduras","Mexico","Nicaragua","Panama","Paraguay","Peru","United States","Uruguay","Venezuela","Other"]

def form(L, kind=None):
    t = lambda en, es: es if L == "es" else en
    seg = "" if kind else f'<div class="seg" role="group"><button type="button" class="on" aria-pressed="true" data-intent="client" onclick="aliumPick(\'client\')">{t("Quote or information","Cotización o información")}</button><button type="button" aria-pressed="false" data-intent="distributor" onclick="aliumPick(\'distributor\')">{t("Distributor application","Solicitud de distribuidor")}</button></div>'
    f = lambda n, lab, typ="text", req=False, ph="": f'<div><label for="{n}">{lab}</label><input id="{n}" name="{n}" type="{typ}"{" required" if req else ""} placeholder="{ph}"></div>'
    return f'''<form class="fm" data-alium-form{f' data-kind="{kind}"' if kind else ''}>{seg}<div class="fg">
{f("name",t("Full name","Nombre completo"),req=True)}{f("company",t("Company","Empresa"),req=True)}
<div><label for="country">{t("Country","País")}</label><select id="country" name="country" required><option value="">{t("Select","Selecciona")}</option>{"".join(f"<option>{c}</option>" for c in COUNTRIES)}</select></div>
{f("email",t("Email","Correo"),"email",True)}{f("phone",t("Phone / WhatsApp","Teléfono / WhatsApp"),"tel")}
<div><label for="line">{t("Product line","Línea de producto")}</label><select id="line" name="line"><option value="">{t("Optional","Opcional")}</option><option>GVL</option><option>PEA</option><option>BCJ</option><option>{t("Accessories","Accesorios")}</option><option>{t("Not sure yet","Aún no sé")}</option></select></div>
{f("capacity",t("Capacity (kg)","Capacidad (kg)"))}{f("dimensions",t("Rail length / span / hook height","Largo de riel / claro / altura de gancho"))}</div>
<div style="margin-top:16px"><label for="message">{t("Message","Mensaje")}</label><textarea id="message" name="message"></textarea></div>
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<p class="err note" hidden style="color:#9B1C1C">{t("We could not send your message. Please write to","No pudimos enviar tu mensaje. Escríbenos a")} {B['email']}</p>
<button class="btn btn-g" type="submit" style="margin-top:20px">{t("Send","Enviar")}{ARROW}</button>
<p class="note">{t("By sending this form you accept our","Al enviar aceptas nuestro")} <a href="{href('privacy-notice',L)}">{t("privacy notice","aviso de privacidad")}</a>.</p></form>''' + FORM_JS.replace("ACCESS", B["web3forms"]).replace("TY", json.dumps(href("thank-you", L)))

# ------------------------------------------------------------------ páginas
def page(L, slug):
    t = lambda en, es: es if L == "es" else en
    if slug == "":
        title = t("ALIUM | Aluminum Workstation Cranes and Track Systems", "ALIUM | Grúas ligeras y rieles de aluminio")
        desc = t("Aluminum overhead cranes, track profiles and jib cranes from 80 to 2,000 kg. Sold through authorized distributors across the Americas.", "Grúas viajeras ligeras, perfiles de riel y grúas giratorias de aluminio de 80 a 2,000 kg. Venta a través de distribuidores autorizados en América.")
        body = hero(L, T("Workstation overhead cranes", "Grúas ligeras de aluminio"), T("Aluminum cranes that move with your process", "Grúas de aluminio que se mueven con tu proceso"),
                    T("Overhead cranes, track profiles and jib cranes from 80 to 2,000 kg. Light, quiet and installed on existing structures. Sold through authorized distributors across the Americas.", "Grúas viajeras, perfiles de riel y grúas giratorias de 80 a 2,000 kg. Ligeras, silenciosas y se instalan sobre estructuras existentes. Venta a través de distribuidores autorizados en América."),
                    "gvl-hero-bg.jpg", [(T("View products", "Ver productos"), href("products", L), "btn-g"), (T("How to choose your system", "Cómo elegir tu sistema"), href("selection-guide", L), "btn-o")])
        body += f'<section><div class="w">{sec_head(L, T("Catalog","Catálogo"), T("Four product lines","Cuatro líneas de producto"))}{product_cards(L)}</div></section>'
        body += f'<section class="bg2"><div class="w">{sec_head(L, T("Quick selector","Selector rápido"), T("Which track profile do you need?","¿Qué perfil de riel necesitas?"), T("Choose the load and the distance between suspension points. We show the profiles that fit.","Elige la carga y la distancia entre puntos de suspensión. Te mostramos los perfiles que cumplen."))}{selector(L)}</div></section>'
        body += f'''<section><div class="w split"><div>{sec_head(L, T("A complete system","Un sistema completo"), T("Every part from one supplier","Todas las piezas de un solo proveedor"), T("Each system is quoted complete: track, suspensions, trolleys, stops, power supply and hoist, so it arrives ready to install.","Cada sistema se cotiza completo: riel, suspensiones, carros, topes, alimentación y polipasto, para que llegue listo para instalar."))}{comp_list(L)}</div>
<img src="/img/support-structure.jpg" alt="{t('ALIUM overhead crane on a free-standing support structure','Grúa ALIUM sobre estructura autoportante')}" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover"></div></section>'''
        body += f'<section class="dark"><div class="w">{sec_head(L, T("Configurations","Configuraciones"), T("A layout for every workstation","Una configuración para cada estación"))}{tcards(L, [(None,a,b,c) for a,b,c in CONFIGS], "g4")}</div></section>'
        body += f'<section><div class="w">{sec_head(L, T("Applications","Aplicaciones"), T("Where ALIUM works","Dónde trabaja ALIUM"))}{tcards(L, [(None,a,b) for a,b in APPS])}</div></section>'
        body += dist_band(L)
        body += f'<section><div class="w">{sec_head(L, T("Frequently asked questions","Preguntas frecuentes"), T("What we are asked most","Lo que más nos preguntan"))}{faq(L)}</div></section>'
    elif slug == "products":
        title = t("Products | ALIUM aluminum crane systems", "Productos | Sistemas de grúas de aluminio ALIUM"); desc = t("GVL overhead cranes, PEA track profiles, BCJ jib cranes and accessories.", "Grúas GVL, perfiles PEA, grúas giratorias BCJ y accesorios.")
        body = hero(L, T("Products","Productos"), T("Four lines, one aluminum system","Cuatro líneas, un sistema de aluminio"), T("Every ALIUM line shares the same anodized aluminum track and components, so systems can grow and be reconfigured.","Todas las líneas ALIUM comparten el mismo riel de aluminio anodizado y componentes, así el sistema crece y se reconfigura."), "gvl-system.jpg", [], True)
        body += f'<section><div class="w">{product_cards(L)}</div></section><section class="bg2"><div class="w">{sec_head(L, T("Why aluminum","Por qué aluminio"), T("Light, rigid and quiet","Ligero, rígido y silencioso"))}' + tcards(L, [
            (None, T("Low dead weight","Peso propio bajo"), T("From 5.4 kg/m (S) to 16.5 kg/m (XXL): structures and suspensions carry less.","De 5.4 kg/m (S) a 16.5 kg/m (XXL): estructuras y suspensiones cargan menos.")),
            (None, T("Smooth, quiet travel","Desplazamiento suave y silencioso"), T("Low rolling resistance: one operator moves the load by hand.","Baja resistencia al rodamiento: un operador mueve la carga a mano.")),
            (None, T("Modular","Modular"), T("Reconfigure, extend or relocate the system as the plant changes.","Reconfigura, extiende o reubica el sistema cuando cambia la planta.")),
            (None, T("EN AW-6063 T6, anodized","EN AW-6063 T6 anodizado"), T("No paint to maintain or flake; suitable for clean areas.","Sin pintura que mantener o que se desprenda; apto para áreas limpias.")),
            (None, T("No civil works","Sin obra civil"), T("Hangs from existing steel structure or a free-standing frame.","Se cuelga de la estructura existente o de un marco autoportante.")),
            (None, T("10-year warranty","10 años de garantía"), T("On aluminum track and structure, with installation by an authorized distributor.","En riel y estructura de aluminio, con instalación por distribuidor autorizado."))]) + "</div></section>"
    elif slug == "gvl":
        title = t("GVL Aluminum Overhead Cranes | ALIUM", "GVL Grúas viajeras de aluminio | ALIUM"); desc = t("Single and double girder, monorail, curved and telescopic aluminum cranes up to 2,000 kg.", "Grúas de aluminio monopuente, bipuente, monorriel, curvas y telescópicas hasta 2,000 kg.")
        body = hero(L, T("GVL line","Línea GVL"), T("Aluminum overhead cranes","Grúas viajeras de aluminio"), T("Single and double girder bridges, monorails and curved tracks up to 2,000 kg, built on PEA profiles.","Puentes monopuente y bipuente, monorrieles y rieles curvos hasta 2,000 kg, sobre perfiles PEA."), "support-structure.jpg", [(T("Request a quote","Cotizar"), href("contact",L), "btn-g")], True)
        body += f'<section><div class="w">{sec_head(L, T("Configurations","Configuraciones"), T("Eight standard layouts","Ocho configuraciones estándar"))}{tcards(L, [(None,a,b,c) for a,b,c in CONFIGS], "g4")}</div></section>'
        body += f'''<section class="bg2"><div class="w">{sec_head(L, T("Trolleys","Carros"), T("Trolleys by load","Carros por carga"))}{gallery(L,[(T("Cast trolley · 300 kg","Carro fundido · 300 kg"),"trolley-cast"),(T("Forged trolley · 600 kg","Carro forjado · 600 kg"),"trolley-forged"),(T("Tandem trolley · 1,200 kg","Carro tándem · 1,200 kg"),"trolley-tandem"),(T("Curved track trolley · 500 kg","Carro para riel curvo · 500 kg"),"trolley-curved")])}{table(L, [T("Trolley","Carro"), T("Load","Carga"), T("Weight","Peso"), T("Use","Uso")], [
            [T("Cast aluminum trolley","Carro de aluminio fundido"),"300 kg","1.8 kg",T("Bridge to runway; hoist","Puente a riel; polipasto")],
            [T("Forged aluminum trolley","Carro de aluminio forjado"),"600 kg","1.8 kg",T("Bridge to runway; hoist","Puente a riel; polipasto")],
            [T("Tandem trolley","Carro tándem"),"1,200 kg","6.7–7.3 kg",T("Hoist and bridge, heavy loads","Polipasto y puente, cargas pesadas")],
            [T("Series trolley with flat beam","Carro en serie con viga plana"),"1,500 kg","6.6 kg",T("Heavy hoists","Polipastos pesados")],
            [T("Curved track trolley","Carro para riel curvo"),"500 kg","—",T("Curves from 1,000 mm radius","Curvas desde 1,000 mm de radio")]],
            T("Above 500 kg the track uses two trolleys; XXL systems over 1,000 kg use four.","Arriba de 500 kg el riel lleva dos carros; los sistemas XXL de más de 1,000 kg llevan cuatro."))}</div></section>'''
        body += f'''<section><div class="w split"><div>{sec_head(L, T("Travel drive","Motorización"), T("Electric bridge and trolley drive","Traslación eléctrica de puente y carro"))}<div class="list">
<div><b>{t("Power","Potencia")}</b><span>0.37 kW</span></div><div><b>{t("Voltage","Voltaje")}</b><span>220–690 V</span></div><div><b>{t("Travel speed","Velocidad")}</b><span>10 / 20 m/min, {t("variable","variable")}</span></div><div><b>{t("Maximum load","Carga máxima")}</b><span>2,000 kg</span></div><div><b>{t("Duty group","Grupo de trabajo")}</b><span>M5</span></div></div>
<h3 style="margin-top:34px">{t("Curved track","Riel curvo")}</h3>{table(L,[T("Profile","Perfil"),T("Standard radius","Radio estándar"),T("Minimum radius","Radio mínimo")],[["S","2,000 mm","1,000 mm"],["M","2,000 mm","1,500 mm"],["L","2,000 mm","2,000 mm"]])}<div class="ci" style="margin-top:20px;max-width:360px"><img src="/img/cat/curved-track.jpg" alt="{t('Curved aluminum track section','Tramo de riel curvo de aluminio')}" loading="lazy" width="800" height="600"></div></div>
<img src="/img/gvl-system.jpg" alt="{t('ALIUM single girder crane with electric hoist','Grúa monopuente ALIUM con polipasto eléctrico')}" loading="lazy" style="width:100%;aspect-ratio:1;object-fit:cover"></div></section>'''
        body += f'<section class="bg2"><div class="w">{sec_head(L, T("Double girder and lifters","Bipuente y elevadores"), T("More height, more capacity","Más altura, más capacidad"))}' + tcards(L, [
            (None, T("Double girder connector","Conector bipuente"), T("Fixes the distance between two bridge beams; adjustable from 105 to 260 mm profile heights.","Fija la distancia entre dos vigas puente; ajustable para perfiles de 105 a 260 mm."), "double-girder-connector"),
            (None, T("Double girder lifter","Elevador bipuente"), T("Raises both bridge beams to gain hook height; both lifters are equal size.","Eleva ambas vigas puente para ganar altura de gancho; los dos elevadores son iguales."), "double-girder-lifter"),
            (None, T("Single girder lifter","Elevador monopuente"), T("Raises the bridge where clearance is limited; the trolley bottom stays level with the runway.","Eleva el puente donde la altura es limitada; el fondo del carro queda al nivel del riel."), "single-girder-lifter")]) + "</div></section>"
    elif slug == "pea":
        title = t("PEA Aluminum Crane Track Profiles | ALIUM", "PEA Perfiles de riel de aluminio | ALIUM"); desc = t("PEA aluminum track profiles S, M, L, XL and XXL from 250 to 2,000 kg, EN AW-6063 T6 anodized.", "Perfiles de riel PEA S, M, L, XL y XXL de 250 a 2,000 kg, aluminio EN AW-6063 T6 anodizado.")
        body = hero(L, T("PEA line","Línea PEA"), T("Aluminum crane track profiles","Perfiles de riel de aluminio"), T("Five profiles from 250 to 2,000 kg in EN AW-6063 T6 anodized aluminum, plus stiffening beam and suspensions.","Cinco perfiles de 250 a 2,000 kg en aluminio EN AW-6063 T6 anodizado, con viga de rigidez y suspensiones."), "og-alium-aluminum-overhead-crane.jpg", [(T("Request a quote","Cotizar"), href("contact",L), "btn-g")], True)
        body += f'<section><div class="w">{sec_head(L, T("Profiles","Perfiles"), T("Five sizes, S to XXL","Cinco tamaños, de S a XXL"))}{gallery(L,[(f"PEA {k}",f"pea-{k.lower()}") for k in ["S","M","L","XL","XXL"]],"g5")}'
        body += table(L, [T("Profile","Perfil"), T("Max. load","Carga máx."), T("Max. span at rated load","Claro máx. a carga nominal"), T("Height","Altura"), T("Weight","Peso"), "Iy / Iz (cm⁴)", "Wy / Wz (cm³)"],
                      [[f"<b>PEA {p[0]}</b>", f"{p[1]:,} kg", f"{p[2]} m", f"{p[3]} mm", f"{p[4]} kg/m", p[5], p[6]] for p in PROFILES],
                      T("Material: EN AW-6063 T6 aluminum, anodized. Span is the distance between suspension points (deflection limit 1/500).","Material: aluminio EN AW-6063 T6 anodizado. El claro es la distancia entre puntos de suspensión (límite de flecha 1/500).")) + "</div></section>"
        body += f'''<section class="bg2"><div class="w">{sec_head(L, T("Stiffening beam","Viga de rigidez"), T("Longer spans with the same profile","Claros mayores con el mismo perfil"), T("A 4.0 kg/m stiffening beam bolted on top of M, L, XL or XXL profiles increases span and capacity and reduces deflection. It is not used as a main beam on its own.","Una viga de rigidez de 4.0 kg/m atornillada sobre perfiles M, L, XL o XXL aumenta claro y capacidad y reduce la flecha. No se usa sola como viga principal."))}
<div class="split" style="margin-top:28px;align-items:center"><div class="ci"><img src="/img/cat/pea-stiffening-beam.jpg" alt="{t('ALIUM stiffening beam profile','Perfil de viga de rigidez ALIUM')}" loading="lazy" width="800" height="600"></div><div>{table(L,[T("Profile + stiffening beam","Perfil + viga de rigidez"),"Iy / Iz (cm⁴)"],[["M","2,141 / 508"],["L","3,433 / 612"],["XL","5,210 / 695"],["XXL","9,353 / 1,031"]])}</div></div></div></section>'''
        body += f'''<section><div class="w">{sec_head(L, T("Suspensions","Suspensiones"), T("Hang it from your structure","Cuélgalo de tu estructura"))}{gallery(L,[(T("Rigid suspension","Suspensión rígida"),"susp-rigid"),(T("Flexible suspension","Suspensión flexible"),"susp-flexible"),(T("Short rigid suspension","Suspensión rígida corta"),"susp-short"),(T("I-beam adapter","Adaptador a viga I"),"ibeam-adapter")])}
{table(L,[T("Suspension","Suspensión"),T("Capacity","Capacidad"),T("Beam flange width","Ancho de patín"),T("Height adjustment","Ajuste de altura")],[
[T("Rigid suspension","Suspensión rígida"),"2,000 kg","50–150 · 150–250 · 250–310 mm","85–255 mm"],
[T("Flexible suspension (±40 mm swing)","Suspensión flexible (oscila ±40 mm)"),"2,000 kg","50–150 · 150–250 · 250–310 mm","85–255 mm"],
[T("Short rigid suspension (up to 8° incline)","Suspensión rígida corta (hasta 8° de inclinación)"),"1,000–2,000 kg","50–150 · 150–250 · 250–305 mm","27 mm"],
[T("I-beam adapter (90–180°)","Adaptador a viga I (90–180°)"),"10,000 kg","80–350 mm","—"]],
T("Special mountings are made on request for structures that do not match the standard brackets.","Se fabrican soportes especiales bajo pedido para estructuras que no coinciden con los estándar."))}
<h3 style="margin-top:36px">{t("Installation tolerances","Tolerancias de instalación")}</h3>{table(L,[T("Item","Concepto"),T("Tolerance","Tolerancia")],[[T("Parallelism between runways","Paralelismo entre rieles"),"± 2 mm"],[T("Height difference between runways","Diferencia de altura entre rieles"),"± 2 mm"],[T("Vertical deviation along the track","Desviación vertical a lo largo del riel"),T("Track length / 1,600 (6 m track: ≤ 3.75 mm)","Largo del riel / 1,600 (riel de 6 m: ≤ 3.75 mm)")],[T("Suspension to track end","Suspensión al extremo del riel"),"≥ 200 mm"]])}</div></section>'''
    elif slug == "bcj":
        title = t("BCJ Aluminum Jib Cranes | ALIUM", "BCJ Grúas giratorias de aluminio | ALIUM"); desc = t("Column and wall aluminum jib cranes from 80 to 500 kg, tool tracks and vertical lift arms.", "Grúas giratorias de aluminio de columna y de muro de 80 a 500 kg, rieles para herramienta y brazos de elevación.")
        body = hero(L, T("BCJ line","Línea BCJ"), T("Aluminum jib cranes","Grúas giratorias de aluminio"), T("Column and wall jib cranes from 80 to 500 kg with aluminum arms of 2 to 5 m, for workstations and machines.","Grúas giratorias de columna y de muro de 80 a 500 kg con brazos de aluminio de 2 a 5 m, para estaciones y máquinas."), "bcj-hero-bg.jpg", [(T("Request a quote","Cotizar"), href("contact",L), "btn-g")], True)
        body += f'''<section><div class="w split"><div>{sec_head(L, T("Jib cranes","Grúas giratorias"), T("Column and wall mounted","De columna y de muro"))}
{table(L,[T("Type","Tipo"),T("Capacity","Capacidad"),T("Arm length","Largo de brazo"),T("Rotation","Giro")],[[T("Column jib crane","Grúa de columna"),"80 · 125 · 250 · 500 kg","2,000–5,000 mm","270°"],[T("Wall jib crane","Grúa de muro"),"80 · 125 · 250 · 500 kg","2,000–5,000 mm","180°"]],
T("Height under arm and hoist height (420 or 560 mm) are made to order. Electrical equipment (power supply and buttons) is integrated in the column.","La altura bajo el brazo y la altura del polipasto (420 o 560 mm) se hacen a la medida. El equipo eléctrico (alimentación y botonera) va integrado en la columna."))}</div>
<img src="/img/bcj-jib.jpg" alt="{t('ALIUM column jib crane','Grúa giratoria de columna ALIUM')}" loading="lazy" style="width:100%;max-height:520px;object-fit:contain;background:var(--bg2)"></div></section>'''
        body += f'''<section class="bg2"><div class="w">{sec_head(L, T("Light handling","Manejo ligero"), T("Tool tracks and lift arms","Rieles para herramienta y brazos de elevación"))}{tcards(L,[
(None,T("Tool track 40 · 60 · 80","Riel para herramienta 40 · 60 · 80"),T("Compact profiles (moment of inertia 9.6, 28.5 and 59.5 cm⁴) for balancers and tools over assembly lines.","Perfiles compactos (momento de inercia 9.6, 28.5 y 59.5 cm⁴) para balanceadores y herramientas sobre líneas de ensamble."), "tool-track"),
(None,T("Telescopic vertical lift","Elevador vertical telescópico"),T("Up to 250 kg, 400 N·m bending moment and 600 N·m torque; electric or manual.","Hasta 250 kg, momento flector de 400 N·m y par de 600 N·m; eléctrico o manual."), "telescopic-lift"),
(None,T("Mobile aluminum gantry","Pórtico móvil de aluminio"),T("Wheeled gantry for workshops, maintenance and mold changes.","Pórtico con ruedas para talleres, mantenimiento y cambio de moldes."))])}</div></section>'''
        body += f'<section><div class="w"><div class="grid g3"><img src="/img/gallery-jib-workstation.jpg" alt="{t("Jib crane at a packing workstation","Grúa giratoria en estación de empaque")}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover"><img src="/img/gallery-jib-cnc-cell.jpg" alt="{t("Jib crane serving a CNC machine","Grúa giratoria sirviendo una máquina CNC")}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover"><img src="/img/gallery-jib-machine-shop.jpg" alt="{t("Jib crane in a machine shop","Grúa giratoria en taller de maquinado")}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover"></div></div></section>'
    elif slug == "accessories":
        title = t("Accessories for Aluminum Crane Systems | ALIUM", "Accesorios para sistemas de grúas de aluminio | ALIUM"); desc = t("Trolleys, stops, hydraulic buffers, safety cables, power supply, drives and gantries for ALIUM systems.", "Carros, topes, amortiguadores hidráulicos, cables de seguridad, alimentación, motorización y pórticos para sistemas ALIUM.")
        body = hero(L, T("Accessories","Accesorios"), T("Everything that completes the system","Todo lo que completa el sistema"), T("Stops, safety, power supply, drives and lifting points designed for PEA profiles.","Topes, seguridad, alimentación eléctrica, motorización y puntos de izaje diseñados para perfiles PEA."), "acc-gantry.jpg", [(T("Request a quote","Cotizar"), href("contact",L), "btn-g")], True)
        groups = [
            (T("Stops and safety","Topes y seguridad"), [
                (None, T("Rectangular stop","Tope rectangular"), T("Adjustable with screws; positions the load anywhere on the track.","Ajustable con tornillos; posiciona la carga en cualquier punto del riel."), "stop-rectangular"),
                (None, T("End cylindrical stop","Tope cilíndrico de extremo"), T("Mandatory at each track end; prevents trolleys from leaving the track.","Obligatorio en cada extremo; evita que los carros salgan del riel."), "stop-end"),
                (None, T("Hydraulic buffer and end stop","Amortiguador y tope hidráulico"), T("Absorbs impact at track ends and positions loads smoothly.","Absorbe el impacto en los extremos y posiciona la carga con suavidad."), "hydraulic-buffer"),
                (None, T("Secondary safety cables","Cables de seguridad secundaria"), T("Steel cables (up to Ø6 mm) between track, structure and hoist to prevent falls.","Cables de acero (hasta Ø6 mm) entre riel, estructura y polipasto para evitar caídas."), "safety-cable"),
                (None, T("Lifting piece","Pieza de izaje"), T("Fixed lifting point up to 600 kg; also connects jib arms.","Punto de izaje fijo hasta 600 kg; también conecta brazos giratorios."), "lifting-piece"),
                (None, T("Expansion beam balancer","Balanceador de viga extensible"), T("Returns telescopic bridges automatically to position.","Regresa automáticamente los puentes telescópicos a su posición."), "beam-balancer")]),
            (T("Power supply","Alimentación eléctrica"), [
                (None, T("Festoon cable trolleys","Carros portacables (festón)"), T("Plastic cable pulleys, end and head cable clamps and flat cable sliders for every profile.","Poleas portacables, abrazaderas de inicio y final y deslizadores planos para todos los perfiles."), "festoon"),
                (None, T("Energy chain","Cadena portacables"), T("For long travels with several cables or hoses.","Para recorridos largos con varios cables o mangueras."), "energy-chain"),
                (None, T("Air supply","Alimentación neumática"), T("Hose, wire and brackets for pneumatic hoists and tools.","Manguera, cable y soportes para polipastos y herramientas neumáticas."), "air-supply"),
                (None, T("Enclosed conductor rail","Electroducto encapsulado"), T("Tubular sliding contact line mounted on the profile. Supplied with VOLT-X systems.","Línea de contacto deslizante montada en el perfil. Se suministra con sistemas VOLT-X."), "conductor-rail"),
                (None, T("Electric travel drive","Motorización eléctrica"), T("0.37 kW, 220–690 V, 10/20 m/min variable, up to 2,000 kg, duty M5.","0.37 kW, 220–690 V, 10/20 m/min variable, hasta 2,000 kg, grupo M5."), "travel-drive"),
                (None, T("Special mountings","Soportes especiales"), T("Brackets made to order for non-standard structures.","Soportes a la medida para estructuras no estándar."), "special-mounting")])]
        body += "".join(f'<section class="{"bg2" if i else ""}"><div class="w">{sec_head(L, T("Accessories","Accesorios"), g)}{tcards(L, items)}</div></section>' for i, (g, items) in enumerate(groups))
        body += f'<section><div class="w band"><div><h2>VOLT-X</h2><p class="lead">{t("Electrification for overhead cranes from our sister brand.","Electrificación para grúas de nuestra marca hermana.")}</p></div><a class="btn btn-on" href="https://voltx.grp-x.com{"/es/" if L=="es" else "/"}">voltx.grp-x.com →</a></div></section>'
    elif slug == "selection-guide":
        title = t("Selection Guide | ALIUM aluminum cranes", "Guía de selección | Grúas de aluminio ALIUM"); desc = t("Choose the right ALIUM track profile by load and span, and see what we need to quote your system.", "Elige el perfil ALIUM correcto por carga y claro, y qué necesitamos para cotizar tu sistema.")
        body = hero(L, T("Selection guide","Guía de selección"), T("How to choose your system","Cómo elegir tu sistema"), T("Three steps: choose the profile, choose the configuration and send us your data.","Tres pasos: elige el perfil, elige la configuración y envíanos tus datos."), "gallery-jib-machine-shop.jpg", [], True)
        body += f'<section class="bg2"><div class="w">{sec_head(L, T("Step 1","Paso 1"), T("Choose the track profile","Elige el perfil de riel"))}{selector(L)}</div></section>'
        body += f'<section><div class="w">{sec_head(L, T("Step 2","Paso 2"), T("Choose the configuration","Elige la configuración"))}{tcards(L, [(None,a,b,c) for a,b,c in CONFIGS], "g4")}</div></section>'
        body += f'''<section class="bg2"><div class="w split"><div>{sec_head(L, T("Step 3","Paso 3"), T("Send us your data","Envíanos tus datos"))}<div class="list">
<div><b>{t("Lifting capacity","Capacidad de carga")}</b><span>kg</span></div><div><b>{t("Runway (rail) length","Largo de riel de rodamiento")}</b><span>m</span></div><div><b>{t("Main beam (bridge) length","Largo de viga principal (puente)")}</b><span>m</span></div><div><b>{t("Hook height","Altura de gancho")}</b><span>m</span></div><div><b>{t("Power","Alimentación")}</b><span>{t("Electric or pneumatic","Eléctrica o neumática")}</span></div><div><b>{t("Structure","Estructura")}</b><span>{t("Existing beams or free-standing","Vigas existentes o autoportante")}</span></div></div>
<div class="btns"><a class="btn btn-n" href="{href('contact',L)}">{t("Request a quote","Solicitar cotización")}</a></div></div><img src="/img/og-alium-aluminum-overhead-crane.jpg" alt="{t('ALIUM crane over a production line','Grúa ALIUM sobre línea de producción')}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover"></div></section>'''
    elif slug == "distributors":
        title = t("Become an ALIUM Distributor", "Sé distribuidor ALIUM"); desc = t("Join the ALIUM distributor program: Authorized and Certified levels, quotes on request, EXW delivery with an authorized logistics operator.", "Únete al programa de distribuidores ALIUM: niveles Authorized y Certified, cotización sobre pedido, entrega EXW con operador logístico autorizado.")
        body = hero(L, T("Distributor program","Programa de distribuidores"), T("Distribute ALIUM in your country","Distribuye ALIUM en tu país"), T("For companies that sell, install or service lifting equipment. Two levels, quotes on request and full technical support.","Para empresas que venden, instalan o dan servicio a equipo de izaje. Dos niveles, cotización sobre pedido y soporte técnico completo."), "distributors-hero-bg.jpg", [(T("Apply now","Aplicar"), "#apply", "btn-g")], True)
        body += f'<section><div class="w">{sec_head(L, T("Levels","Niveles"), T("Two distributor levels","Dos niveles de distribuidor"))}' + table(L, [T("Condition","Condición"), "Authorized ALIUM Distributor", "Certified ALIUM Distributor"], [
            [T("How you get there","Cómo se obtiene"), T("Signing the distributor agreement","Al firmar el contrato de distribución"), T("Consistent purchases, decided by ALIUM","Compras constantes, lo decide ALIUM")],
            [T("Payment","Pago"), T("100% in advance","100% anticipado"), T("50% with order · 50% before shipment","50% con el pedido · 50% antes del embarque")],
            [T("Co-branded ALIUM page","Página ALIUM con su nombre"), "✓", "✓"],
            [T("Technical support and catalog","Soporte técnico y catálogo"), "✓", "✓"]]) + "</div></section>"
        body += f'<section class="bg2"><div class="w">{sec_head(L, T("How it works","Cómo funciona"), T("Simple and transparent","Simple y transparente"))}' + tcards(L, [
            (None, T("Quotes on request","Cotización sobre pedido"), T("Each order is quoted in USD with your project data.","Cada pedido se cotiza en USD con los datos de tu proyecto.")),
            (None, T("EXW delivery","Entrega EXW"), T("Our authorized logistics operator delivers to your plant; you contract it directly.","Nuestro operador logístico autorizado entrega en tu planta; lo contratas directo.")),
            (None, T("Your resale price","Tu precio de reventa"), T("You set your own resale price. The agreement is non-exclusive.","Tú fijas tu precio de reventa. El contrato no es exclusivo.")),
            (None, T("Warranty backing","Respaldo de garantía"), T("10 years on aluminum track and structure for your customers.","10 años en riel y estructura de aluminio para tus clientes.")),
            (None, T("Training","Capacitación"), T("Product and installation training for your technical team.","Capacitación de producto e instalación para tu equipo técnico.")),
            (None, T("Leads in your territory","Prospectos en tu territorio"), T("End-user requests from your country are routed to you.","Las solicitudes de usuarios finales de tu país se te canalizan."))]) + "</div></section>"
        body += f'<section id="apply"><div class="w split" style="align-items:start"><div>{sec_head(L, T("Apply","Aplicar"), T("Distributor application","Solicitud de distribuidor"), T("We review every application and answer within two business days.","Revisamos cada solicitud y respondemos en dos días hábiles."))}</div>{form(L, "distributor")}</div></section>'
    elif slug == "contact":
        title = t("Contact and Quotes | ALIUM", "Contacto y cotizaciones | ALIUM"); desc = t("Request a quote for ALIUM aluminum cranes or apply as a distributor.", "Solicita cotización de grúas de aluminio ALIUM o aplica como distribuidor.")
        body = hero(L, T("Contact","Contacto"), T("Request a quote","Solicita una cotización"), T("Tell us what you need to lift and where. We connect you with the authorized distributor for your country.","Dinos qué necesitas levantar y dónde. Te conectamos con el distribuidor autorizado de tu país."), "gallery-jib-workstation.jpg", [], True)
        body += f'''<section><div class="w split" style="align-items:start"><div>{sec_head(L, T("Write to us","Escríbenos"), T("We answer within two business days","Respondemos en dos días hábiles"))}<div class="list">
<div><b>{t("Email","Correo")}</b><span><a href="mailto:{B['email']}">{B['email']}</a></span></div><div><b>{t("Address","Dirección")}</b><span>{B['street']}<br>Albuquerque, NM 87109, USA</span></div><div><b>{t("Coverage","Cobertura")}</b><span>{t("Latin America and North America","Latinoamérica y Norteamérica")}</span></div></div></div>{form(L)}</div></section>'''
    elif slug == "about":
        title = t("About ALIUM", "Sobre ALIUM"); desc = t("ALIUM is a GRP-X brand of aluminum workstation cranes, sold through authorized distributors across the Americas.", "ALIUM es una marca de GRP-X de grúas ligeras de aluminio, vendida a través de distribuidores autorizados en América.")
        body = hero(L, T("About","Nosotros"), T("A specialist in aluminum lifting","Especialistas en izaje de aluminio"), T("ALIUM is a brand of GrpX, LLC, part of the GRP-X group of industrial brands, based in Albuquerque, New Mexico.","ALIUM es una marca de GrpX, LLC, parte del grupo GRP-X de marcas industriales, con sede en Albuquerque, Nuevo México."), "gallery-jib-cnc-cell.jpg", [], True)
        body += f'<section><div class="w">{sec_head(L, T("What we do","Qué hacemos"), T("One focus: light, modular lifting","Un enfoque: izaje ligero y modular"))}' + tcards(L, [
            (None, T("Our products","Nuestros productos"), T("Overhead cranes, track profiles, jib cranes and accessories, designed and built to ALIUM specifications.","Grúas viajeras, perfiles de riel, grúas giratorias y accesorios, diseñados y fabricados bajo especificación ALIUM.")),
            (None, T("How we sell","Cómo vendemos"), T("Only through authorized distributors who install and service locally.","Solo a través de distribuidores autorizados que instalan y dan servicio localmente.")),
            (None, T("Our commitment","Nuestro compromiso"), T("10-year warranty on aluminum track and structure, technical support and spare parts.","Garantía de 10 años en riel y estructura de aluminio, soporte técnico y refacciones."))]) + "</div></section>"
        body += f'<section class="bg2"><div class="w band"><div><p class="k">GRP-X</p><h2>{t("Part of the GRP-X group","Parte del grupo GRP-X")}</h2><p class="lead">{t("Specialized industrial brands for lifting and material handling.","Marcas industriales especializadas en izaje y manejo de materiales.")}</p></div><a class="btn btn-on" href="https://grp-x.com/">grp-x.com →</a></div></section>'
    elif slug == "privacy-notice":
        title = t("Privacy Notice | ALIUM", "Aviso de privacidad | ALIUM"); desc = t("How ALIUM handles personal data sent through this website.", "Cómo ALIUM trata los datos personales enviados por este sitio.")
        P = [(T("Data controller","Responsable"), T(f"This website is operated by GrpX, LLC (d/b/a ALIUM), {B['street']}, Albuquerque, NM 87109, USA. Contact: {B['email']}.", f"Este sitio es operado por GrpX, LLC (d/b/a ALIUM), {B['street']}, Albuquerque, NM 87109, EUA. Contacto: {B['email']}.")),
             (T("Data we collect","Datos que recabamos"), T("Name, company, country, email, phone and the content of your message, sent voluntarily through our forms.","Nombre, empresa, país, correo, teléfono y el contenido de tu mensaje, enviados voluntariamente por nuestros formularios.")),
             (T("Purpose","Finalidad"), T("To answer requests, route client inquiries to the authorized distributor for your territory and evaluate distributor applications.","Responder solicitudes, canalizar consultas al distribuidor autorizado de tu territorio y evaluar solicitudes de distribución.")),
             (T("Sharing","Transferencias"), T("Client inquiries may be shared with the authorized ALIUM distributor for your territory. We do not sell personal data.","Las consultas pueden compartirse con el distribuidor autorizado ALIUM de tu territorio. No vendemos datos personales.")),
             (T("Retention","Conservación"), T("We keep data only as long as needed for these purposes and legal obligations.","Conservamos los datos solo el tiempo necesario para estos fines y obligaciones legales.")),
             (T("Your rights","Tus derechos"), T(f"You may request access, correction or deletion of your data by writing to {B['email']}.", f"Puedes solicitar acceso, corrección o eliminación de tus datos escribiendo a {B['email']}."))]
        body = f'<section><div class="w prose"><p class="k">{t("Legal","Legal")}</p><h1 style="font-size:40px;margin-top:8px">{t("Privacy notice","Aviso de privacidad")}</h1><p class="note">{t("Last updated: December 2026","Última actualización: diciembre de 2026")}</p>' + "".join(f"<h2>{i+1}. {tx(h,L)}</h2><p>{tx(p,L)}</p>" for i, (h, p) in enumerate(P)) + "</div></section>"
    elif slug == "thank-you":
        title = t("Thank you | ALIUM", "Gracias | ALIUM"); desc = t("We received your message.", "Recibimos tu mensaje.")
        body = f'<section style="padding:110px 0"><div class="w"><p class="k">{t("Message received","Mensaje recibido")}</p><h1 style="margin-top:10px">{t("Thank you","Gracias")}</h1><p class="lead">{t("We received your message and will answer within two business days.","Recibimos tu mensaje y te responderemos en dos días hábiles.")}</p><div class="btns"><a class="btn btn-n" href="{href("",L)}">{t("Back to home","Volver al inicio")}</a></div></div></section>'
    robots = '<meta name="robots" content="noindex">' if slug == "thank-you" else ""
    return head(L, slug, title, desc).replace("</head>", robots + "</head>") + header(L, slug) + body + footer(L)

def main():
    (ROOT/"alium.css").write_text((ROOT/"_src/site.css").read_text())
    for L in ("en", "es"):
        for s in PAGES:
            out = ROOT/("es" if L == "es" else "")/((s or "index") + ".html")
            out.parent.mkdir(exist_ok=True); out.write_text(page(L, s), encoding="utf-8")
    nf = page("en", "thank-you").replace("Thank you | ALIUM", "Page not found | ALIUM")
    nf = nf.replace(">Message received<", ">404<").replace(">Thank you<", ">Page not found<").replace("We received your message and will answer within two business days.", "The page you are looking for does not exist or was moved.")
    (ROOT/"404.html").write_text(nf, encoding="utf-8")
    urls = "".join(f'<url><loc>{SITE}{href(s,"en")}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}{href(s,"en")}"/><xhtml:link rel="alternate" hreflang="es" href="{SITE}{href(s,"es")}"/></url><url><loc>{SITE}{href(s,"es")}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}{href(s,"en")}"/><xhtml:link rel="alternate" hreflang="es" href="{SITE}{href(s,"es")}"/></url>' for s in PAGES if s != "thank-you")
    (ROOT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    print("ok", len(PAGES) * 2 + 1, "pages")

if __name__ == "__main__":
    main()
