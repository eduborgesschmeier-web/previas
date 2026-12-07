# Prévia de vitrine (catálogo) pra quem vende produto pelo WhatsApp/grupos.
# uso: python vitrine.py ../leads-brique-2026-12-08.json
# Cada lead precisa de: id, empresa, fone, tag, titulo, destaque, sub, pagamento[], produtos[], fotos_id[]
# As fotos saem da pasta de mídia do WhatsApp MCP, são reduzidas e gravadas em <slug>/fotos/.
import json, os, sys, glob, html, urllib.parse
from PIL import Image, ImageOps
import gerar

AQUI = os.path.dirname(os.path.abspath(__file__))
MIDIA = os.path.join(os.environ.get("LOCALAPPDATA", r"C:\Users\User\AppData\Local"), "WhatsApp MCP", "media")

PALETAS = [  # fundo escuro, cor de destaque, creme
    dict(e="#1d140e", c="#b5652b", l="#f6efe6", fd="'Playfair Display',Georgia,serif", gf="family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=DM+Sans:wght@400;500;600"),
    dict(e="#16211b", c="#2f7d55", l="#eef5ef", fd="Fraunces,Georgia,serif", gf="family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,500&family=DM+Sans:wght@400;500;600"),
    dict(e="#221416", c="#a8324a", l="#f8eef0", fd="'Cormorant Garamond',Georgia,serif", gf="family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=DM+Sans:wght@400;500;600"),
    dict(e="#1b1622", c="#7b4bb0", l="#f3eff8", fd="Fraunces,Georgia,serif", gf="family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,500&family=DM+Sans:wght@400;500;600"),
    dict(e="#24110d", c="#c0392b", l="#fbf0ec", fd="'Playfair Display',Georgia,serif", gf="family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=DM+Sans:wght@400;500;600"),
]
ZAP = gerar.icone("zap", "currentColor")

def foto(mid, destino):
    achou = glob.glob(os.path.join(MIDIA, "*", mid + ".jpg"))
    if not achou: raise SystemExit("foto não baixada: " + mid)
    im = ImageOps.exif_transpose(Image.open(achou[0])).convert("RGB")
    im.thumbnail((1000, 1000))
    im.save(destino, "JPEG", quality=80, optimize=True, progressive=True)

def wa(fone, texto):
    return "https://wa.me/" + fone + "?text=" + urllib.parse.quote(texto)

def pagina(o, slug):
    e = html.escape; P = PALETAS[o.get("paleta", 0) % len(PALETAS)]
    nome = o["empresa"]; local = o.get("local", "Rio Grande do Sul")
    tit = e(o["titulo"]).replace(e(o["destaque"]), f"<em>{e(o['destaque'])}</em>", 1)
    geral = wa(o["fone"], "Oi, vim pelo site e queria ver as peças disponíveis")
    cards = ""
    for i, p in enumerate(o["produtos"]):
        de = f'<s>{e(p["de"])}</s>' if p.get("de") else ""
        obs = f'<small>{e(p["obs"])}</small>' if p.get("obs") else ""
        cards += (f'<article class="prod rv" style="--d:{(i % 3) * 80}ms"><div class="img"><img src="fotos/{i+1}.jpg" alt="{e(p["nome"])}" loading="lazy"></div>'
                  f'<div class="info"><h3>{e(p["nome"])}</h3><p>{e(p["detalhe"])}</p>'
                  f'<div class="pr">{de}<b>{e(p["preco"])}</b>{obs}</div>'
                  f'<a class="quero" href="{wa(o["fone"], "Oi, vi no site e quero: " + p["nome"])}">{ZAP} Quero este</a></div></article>')
    selos = "".join(f'<li>{e(t)}</li>' for t in o["pagamento"])
    passos = (["Escolhe o modelo e a cor aqui no site", "Chama no WhatsApp e encomenda", "Recebe a sua peça feita à mão"] if o.get("encomenda")
              else ["Escolhe a peça aqui no site", "Toca em \"Quero este\" e fala no WhatsApp", "Combina o pagamento e o envio"])
    lis = "".join(f'<li class="rv" style="--d:{i*90}ms"><b>{i+1}</b><p>{e(t)}</p></li>' for i, t in enumerate(passos))
    n = len(o["produtos"])
    mosaico = "".join(f'<img class="m{i}" src="fotos/{i+1}.jpg" alt="">' for i in range(min(3, n)))
    ini = "".join(w[0] for w in nome.split() if w[0].isupper())[:2]
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(nome)}</title><meta name="robots" content="noindex"><meta name="theme-color" content="{P['e']}">
<meta name="description" content="{e(o['sub'])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{P['gf']}&display=swap" rel="stylesheet">
<style>
:root{{--e:{P['e']};--c:{P['c']};--l:{P['l']};--fd:{P['fd']};--ink:#1b1714;--mu:#6f6760;--line:rgba(0,0,0,.09);--ease:cubic-bezier(.16,1,.3,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{font:16px/1.6 'DM Sans',system-ui,sans-serif;color:var(--ink);background:var(--l);-webkit-font-smoothing:antialiased;overflow-x:hidden}}
a{{color:inherit;text-decoration:none}}img{{display:block;max-width:100%}}
.w{{max-width:1160px;margin:0 auto;padding:0 22px}}
.serif{{font-family:var(--fd);font-weight:600;letter-spacing:-.015em}}
.aviso{{background:#0b0b0c;color:#bdbdbd;font-size:12.5px;text-align:center;padding:7px 16px}}.aviso b{{color:#fff;font-weight:600}}
nav{{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--e) 88%,transparent);backdrop-filter:blur(14px);color:#fff;border-bottom:1px solid rgba(255,255,255,.08)}}
nav .w{{display:flex;align-items:center;gap:20px;height:66px}}
.logo{{display:flex;align-items:center;gap:12px;font-weight:600;margin-right:auto}}
.mono{{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font:600 15px var(--fd);background:var(--c);color:#fff}}
nav .lk{{font-size:14px;color:rgba(255,255,255,.72)}}
.btn{{display:inline-flex;align-items:center;gap:10px;font-weight:600;padding:15px 24px;border-radius:999px;background:var(--c);color:#fff;box-shadow:0 14px 30px -14px var(--c);transition:transform .3s var(--ease)}}
.btn:hover{{transform:translateY(-2px)}}.btn svg,.quero svg{{width:19px;height:19px}}
nav .btn{{padding:10px 18px;font-size:14px}}
.hero{{background:var(--e);color:#fff;padding:84px 0 96px;overflow:hidden;position:relative}}
.hero:before{{content:"";position:absolute;width:560px;height:560px;border-radius:50%;background:var(--c);filter:blur(110px);opacity:.35;top:-200px;right:-160px}}
.hero .w{{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center}}
.tag{{display:inline-flex;align-items:center;gap:10px;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.7);margin-bottom:24px}}
.tag:before{{content:"";width:28px;height:1px;background:var(--c)}}
h1{{font-size:clamp(38px,6vw,70px);line-height:1.04}}
h1 em{{font-style:italic;color:color-mix(in srgb,var(--c) 55%,#fff)}}
.sub{{font-size:clamp(17px,2vw,19px);color:rgba(255,255,255,.74);max-width:44ch;margin:22px 0 34px}}
.ghost{{display:inline-flex;padding:15px 22px;border-radius:999px;border:1px solid rgba(255,255,255,.25);font-weight:500;margin-left:10px}}
.mos{{display:grid;grid-template-columns:1.2fr 1fr;grid-template-rows:1fr 1fr;gap:12px;height:440px}}
.mos img{{width:100%;height:100%;object-fit:cover;border-radius:22px;box-shadow:0 30px 60px -30px rgba(0,0,0,.7);animation:sobe 1s var(--ease) both}}
.mos .m0{{grid-row:span 2}}.mos .m1{{animation-delay:.12s}}.mos .m2{{animation-delay:.24s}}
@keyframes sobe{{from{{opacity:0;transform:translateY(26px)}}}}
.faixa{{background:var(--c);color:#fff}}
.faixa ul{{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:10px 34px;padding:16px 0;font-weight:500}}
.faixa li:before{{content:"✓ ";opacity:.8}}
section{{padding:96px 0}}
.cab{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:18px;margin-bottom:42px}}
.cab h2{{font-size:clamp(32px,4.4vw,50px);line-height:1.05}}.cab p{{color:var(--mu);max-width:42ch}}
.eye{{display:block;font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--c);margin-bottom:12px}}
.grade{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.prod{{background:#fff;border-radius:22px;overflow:hidden;border:1px solid var(--line);display:flex;flex-direction:column;transition:transform .45s var(--ease),box-shadow .45s var(--ease)}}
.prod:hover{{transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(0,0,0,.3)}}
.img{{aspect-ratio:4/5;overflow:hidden;background:#eee}}.img img{{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}}
.prod:hover .img img{{transform:scale(1.05)}}
.info{{padding:22px 22px 24px;display:flex;flex-direction:column;gap:8px;flex:1}}
.info h3{{font:600 22px/1.2 var(--fd)}}.info p{{color:var(--mu);font-size:14.5px;flex:1}}
.pr{{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:6px 0 10px}}.pr b{{font:700 24px var(--fd);color:var(--e)}}
.pr s{{color:var(--mu);font-size:14px}}.pr small{{color:var(--c);font-weight:600;font-size:13px}}
.quero{{display:flex;justify-content:center;align-items:center;gap:8px;padding:13px;border-radius:14px;background:var(--l);color:var(--e);font-weight:600;transition:background .3s}}
.quero:hover{{background:var(--c);color:#fff}}
.claro{{background:#fff}}
.passos{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
.passos li{{padding:30px;border-radius:22px;background:var(--l);border:1px solid var(--line)}}
.passos b{{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--e);color:#fff;font:600 18px var(--fd);margin-bottom:16px}}
.passos p{{font-size:17px}}
.final{{background:var(--e);color:#fff;text-align:center;border-radius:30px;padding:72px 24px;position:relative;overflow:hidden}}
.final h2{{font-size:clamp(34px,5vw,56px)}}.final p{{color:rgba(255,255,255,.7);margin:12px auto 30px;max-width:40ch}}
footer{{padding:34px 0 96px;color:var(--mu);font-size:14px}}footer .w{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px}}
.flut{{position:fixed;right:18px;bottom:18px;z-index:30;width:60px;height:60px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 12px 30px -8px rgba(0,0,0,.45)}}.flut svg{{width:28px;height:28px}}
.rv{{opacity:0;transform:translateY(22px);transition:opacity .8s var(--ease) var(--d,0ms),transform .8s var(--ease) var(--d,0ms)}}.rv.on{{opacity:1;transform:none}}
@media(max-width:900px){{.hero .w{{grid-template-columns:1fr}}.mos{{height:340px}}.grade{{grid-template-columns:1fr 1fr}}.passos{{grid-template-columns:1fr}}}}
@media(max-width:560px){{.grade{{grid-template-columns:1fr}}nav .lk{{display:none}}.ghost{{display:none}}section{{padding:72px 0}}.hero{{padding:56px 0 70px}}.mos{{height:300px}}}}
</style></head><body>
<div class="aviso">Prévia feita pela <b>Genesis Innovation</b> para {e(nome)}, com as fotos e os preços que vocês já postam. A gente ajusta tudo com vocês.</div>
<nav><div class="w"><a class="logo" href="#"><span class="mono">{e(ini)}</span>{e(nome)}</a><a class="lk" href="#pecas">Peças</a><a class="lk" href="#como">Como comprar</a><a class="btn" href="{geral}">{ZAP} WhatsApp</a></div></nav>
<header class="hero"><div class="w">
<div><span class="tag">{e(o['tag'])} · {e(local)}</span>
<h1 class="serif">{tit}</h1><p class="sub">{e(o['sub'])}</p>
<a class="btn" href="#pecas">Ver as peças</a><a class="ghost" href="{geral}">Falar no WhatsApp</a></div>
<div class="mos">{mosaico}</div>
</div></header>
<div class="faixa"><ul>{selos}</ul></div>
<main>
<section id="pecas"><div class="w">
<div class="cab rv"><div><span class="eye">{'Modelos' if o.get('encomenda') else 'Disponíveis'}</span><h2 class="serif">{'Escolhe o seu modelo.' if o.get('encomenda') else 'Peças à venda.'}</h2></div><p>Toca em "Quero este" e a conversa já abre no WhatsApp com o nome da peça.</p></div>
<div class="grade">{cards}</div></div></section>
<section id="como" class="claro"><div class="w">
<div class="cab rv"><div><span class="eye">Como comprar</span><h2 class="serif">Simples, tudo pelo WhatsApp.</h2></div><p>Sem cadastro e sem formulário.</p></div>
<ol class="passos">{lis}</ol></div></section>
<section><div class="w"><div class="final rv">
<h2 class="serif">Gostou de alguma peça?</h2><p>Chama agora no WhatsApp e garante a sua.</p>
<a class="btn" href="{geral}">{ZAP} {gerar.fone_bonito(o['fone'])}</a></div></div></section>
</main>
<footer><div class="w"><span>© {e(nome)} · {e(local)}</span><span>Prévia: Genesis Innovation</span></div></footer>
<a class="flut" href="{geral}" aria-label="Chamar no WhatsApp">{ZAP}</a>
<script>(()=>{{const els=document.querySelectorAll('.rv');if(!('IntersectionObserver'in window)){{els.forEach(x=>x.classList.add('on'));return}}
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('on');io.unobserve(x.target)}}}}),{{threshold:.12}});els.forEach(x=>io.observe(x))}})()</script>
</body></html>'''

def main(arq):
    L = json.load(open(arq, encoding="utf-8"))
    slugs = json.load(open(os.path.join(AQUI, "slugs.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQUI, "slugs.json")) else {}
    for o in L:
        s = gerar.slug(o["empresa"])
        pasta = os.path.join(AQUI, s, "fotos"); os.makedirs(pasta, exist_ok=True)
        for i, mid in enumerate(o["fotos_id"]):
            foto(mid, os.path.join(pasta, f"{i+1}.jpg"))
        open(os.path.join(AQUI, s, "index.html"), "w", encoding="utf-8").write(pagina(o, s))
        slugs[o["id"]] = s
        print(o["id"], "https://eduborgesschmeier-web.github.io/previas/" + s + "/")
    json.dump(slugs, open(os.path.join(AQUI, "slugs.json"), "w", encoding="utf-8"), indent=1)

if __name__ == "__main__":
    main(sys.argv[1])
