"""Revisión automática antes de publicar (plantilla GRP-X). Falla si encuentra algo que no debe salir en línea."""
import re, sys, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
BAD = [r"555-0", r"\+1 555", r"material-symbols", r"Vohoboo", r"VOHOBOO", r"justcranehoist", r"\bSH/DAI\b", r"\bA-1[0-9]{2}\b", r"\bA-2[0-9]{2}\b", r"\bV80\b",
       r"\b(ESB|EKB|ZSB|ETKAT|ETKA|ZTKA)\b", r"\bUS brand\b", r"American brand", r"\bASME\b", r"\bANSI\b", r"\bISO 9001\b", r"\bCE certified\b", r"exclusive territor", r"ALIUM LLC", r"[Ll]orem ipsum", r"\bTODO\b"]
errs = []
pages = sorted(p for p in ROOT.rglob("*.html") if "_src" not in p.parts and "node_modules" not in p.parts)
for p in pages:
    s = p.read_text(errors="ignore")
    for b in BAD:
        if re.search(b, s): errs.append(f"{p.relative_to(ROOT)}: texto prohibido «{b}»")
    if p.name != "404.html":
        for tag in ("<title>", 'name="description"', 'rel="canonical"'):
            if tag not in s: errs.append(f"{p.relative_to(ROOT)}: falta {tag}")
    if "/es/" in str(p) and 'lang="es"' not in s: errs.append(f"{p.relative_to(ROOT)}: página ES sin lang=es")
    for src in re.findall(r'src="/img/([^"]+)"', s):
        f = ROOT / "img" / src
        if not f.exists(): errs.append(f"{p.relative_to(ROOT)}: imagen no existe {src}"); continue
    for src in re.findall(r'class="ph" src="/img/([^"]+)"', s):
        w = Image.open(ROOT/"img"/src).width
        if w < 900: errs.append(f"{p.relative_to(ROOT)}: imagen de portada muy chica ({w}px) {src}")
    for h in re.findall(r'href="(/[^"#?]*)"', s):
        if h.startswith("//") or h.endswith((".png", ".ico", ".css", ".jpg")): continue
        cand = ROOT / (h.strip("/") or "index")
        if not (cand.with_suffix(".html").exists() or (cand / "index.html").exists() or cand.exists()): errs.append(f"{p.relative_to(ROOT)}: enlace roto {h}")
for f in (ROOT/"img").rglob("*"):
    if f.is_file() and f.stat().st_size > 450_000: errs.append(f"img/{f.name}: pesa {f.stat().st_size//1000} KB (máx 450)")
print("\n".join(sorted(set(errs))) or f"QA OK · {len(pages)} páginas")
sys.exit(1 if errs else 0)
