# Modelo premium das prévias (substitui gerar.pagina). Usa NICHOS/IC/helpers de gerar.py.
import html, urllib.parse
import gerar
from gerar import NICHOS, NOTAS, icone, fone_bonito, nicho_de

DESTAQUE = {"mecanica": "boas mãos", "pet": "melhor amigo", "loja-pet": "quem entende",
            "catsitter": "bem cuidado", "estofaria": "cara de novo", "marcenaria": "seu espaço"}
VERBO = {"mecanica": "agendar a avaliação", "pet": "agendar um horário", "loja-pet": "fazer o pedido",
         "catsitter": "ver a disponibilidade", "estofaria": "pedir o orçamento", "marcenaria": "pedir o orçamento"}

def iniciais(nome):
    p = [w for w in nome.replace(".", " ").split() if w[:1].isalnum() and w.lower() not in ("de", "da", "do", "dos", "das", "e")]
    return (p[0][0] + (p[1][0] if len(p) > 1 else "")).upper()

def pagina(o):
    k = nicho_de(o["id"], o["ramo"]); n = NICHOS[k]; e = html.escape
    nome = o["empresa"].strip().rstrip(".")
    if nome.isupper(): nome = nome.title()
    nota, aval = (o.get("nota"), o.get("avaliacoes")) if o.get("nota") else NOTAS.get(o["id"], ("", 0))
    local = o.get("local", "Caxias do Sul"); cidade_uf = o.get("cidade_uf", "Caxias do Sul, RS")
    wa = "https://wa.me/" + o["fone"] + "?text=" + urllib.parse.quote(n["msg"])
    tit = e(n["titulo"]); d = DESTAQUE[k]
    tit = tit.replace(e(d), f"<em>{e(d)}</em>", 1)
    zap = icone("zap", "currentColor")
    estrelas = "★★★★★"
    servs = "".join(
        f'<article class="card rv" style="--d:{i*70}ms"><span class="num">{i+1:02d}</span>'
        f'<div class="ic">{icone(ic, "currentColor")}</div><h3>{e(t)}</h3><p>{e(ds)}</p></article>'
        for i, (ic, t, ds) in enumerate(n["servicos"]))
    marquee = "".join(f"<span>{e(t)}</span><i>✦</i>" for _, t, _ in n["servicos"]) * 2
    passos = "".join(f'<li class="rv" style="--d:{i*90}ms"><b>{i+1}</b><p>{e(p)}</p></li>' for i, p in enumerate(n["passos"]))
    fotos = "".join(f'<figure class="ft f{i} rv" style="--d:{i*60}ms"><div>{icone("camera", "currentColor")}<small>Foto {i+1}</small></div></figure>' for i in range(5))
    faq = [("Como eu peço " + ("um horário?" if k in ("pet", "catsitter") else "um orçamento?"),
            f"É só chamar no WhatsApp contando o que você precisa. A resposta vem por lá mesmo, sem cadastro e sem formulário."),
           ("Vocês atendem o meu bairro?", f"Atendemos {e(local)} e região. Manda o seu bairro no WhatsApp que a gente confirma na hora."),
           ("Quais as formas de pagamento?", "Consulta pelo WhatsApp as formas aceitas e as condições do momento."),
           ("Dá pra ver trabalhos que vocês já fizeram?", "Dá sim. Pede no WhatsApp que a gente manda fotos de trabalhos parecidos com o seu.")]
    faqs = "".join(f'<details class="rv"><summary>{q}<span>+</span></summary><p>{a}</p></details>' for q, a in faq)
    prova = (f'<div class="stat rv"><strong>{nota}</strong><span>nota no Google</span></div>'
             f'<div class="stat rv" style="--d:80ms"><strong>{aval}</strong><span>avaliações de clientes</span></div>') if nota else ""
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(nome)} · {e(local)}</title>
<meta name="description" content="{e(n['selo'])} em {e(local)}. {e(n['sub'])}">
<meta name="robots" content="noindex"><meta name="theme-color" content="{n['escuro']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--c:{n['cor']};--e:{n['escuro']};--l:{n['claro']};--ink:#16181c;--mu:#6b7078;--line:rgba(0,0,0,.08);--gold:#f2c35b;--r:22px;--ease:cubic-bezier(.16,1,.3,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{font:16px/1.65 Inter,system-ui,sans-serif;color:var(--ink);background:#fcfbf9;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
a{{color:inherit;text-decoration:none}}
.w{{max-width:1160px;margin:0 auto;padding:0 22px}}
.serif{{font-family:Fraunces,Georgia,serif;font-weight:600;letter-spacing:-.02em}}
.aviso{{background:#0b0b0c;color:#bdbdbd;font-size:12.5px;text-align:center;padding:7px 16px}}.aviso b{{color:#fff;font-weight:600}}
nav{{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--e) 82%,transparent);backdrop-filter:blur(14px) saturate(1.4);border-bottom:1px solid rgba(255,255,255,.08);color:#fff}}
nav .w{{display:flex;align-items:center;gap:22px;height:68px}}
.logo{{display:flex;align-items:center;gap:12px;font-weight:600;letter-spacing:-.01em;margin-right:auto}}
.mono{{width:38px;height:38px;border-radius:12px;display:grid;place-items:center;font:600 15px Fraunces,serif;color:#fff;background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 45%,#000));box-shadow:inset 0 1px 0 rgba(255,255,255,.25)}}
nav .lk{{font-size:14px;color:rgba(255,255,255,.72)}}nav .lk:hover{{color:#fff}}
.btn{{display:inline-flex;align-items:center;gap:10px;font-weight:600;font-size:15.5px;padding:15px 24px;border-radius:999px;background:var(--c);color:#fff;box-shadow:0 14px 34px -14px var(--c),inset 0 1px 0 rgba(255,255,255,.25);transition:transform .3s var(--ease),box-shadow .3s var(--ease)}}
.btn:hover{{transform:translateY(-2px);box-shadow:0 20px 40px -14px var(--c)}}
.btn svg{{width:20px;height:20px}}
.ghost{{display:inline-flex;align-items:center;gap:8px;padding:15px 22px;border-radius:999px;border:1px solid rgba(255,255,255,.22);color:#fff;font-weight:500}}
.ghost:hover{{background:rgba(255,255,255,.08)}}
nav .btn{{padding:10px 18px;font-size:14px}}
.hero{{position:relative;color:#fff;background:var(--e);overflow:hidden;padding:96px 0 110px;isolation:isolate}}
.blob{{position:absolute;border-radius:50%;filter:blur(70px);opacity:.55;z-index:-1;animation:flut 18s ease-in-out infinite alternate}}
.b1{{width:520px;height:520px;background:var(--c);top:-160px;right:-120px}}
.b2{{width:380px;height:380px;background:color-mix(in srgb,var(--c) 40%,#6c5ce7);bottom:-180px;left:-120px;animation-delay:-6s;opacity:.35}}
@keyframes flut{{to{{transform:translate(-40px,30px) scale(1.08)}}}}
.grao{{position:absolute;inset:0;z-index:-1;opacity:.08;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='3'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}
.hero .w{{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}}
.tag{{display:inline-flex;align-items:center;gap:10px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.7);margin-bottom:26px}}
.tag:before{{content:"";width:28px;height:1px;background:var(--c)}}
.hero h1{{font-size:clamp(40px,6.4vw,76px);line-height:1.02}}
.hero h1 em{{font-style:italic;font-weight:500;background:linear-gradient(100deg,#fff,color-mix(in srgb,var(--c) 70%,#fff));-webkit-background-clip:text;background-clip:text;color:transparent}}
.hero .sub{{font-size:clamp(17px,2vw,19.5px);color:rgba(255,255,255,.74);max-width:44ch;margin:24px 0 36px}}
.acoes{{display:flex;flex-wrap:wrap;gap:12px;align-items:center}}
.pill{{display:inline-flex;align-items:center;gap:10px;margin-top:34px;padding:10px 16px 10px 12px;border-radius:999px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);font-size:14px;color:rgba(255,255,255,.85)}}
.pill .st{{color:var(--gold);letter-spacing:2px}}
.fone{{position:relative;justify-self:center;width:min(340px,100%);border-radius:34px;padding:14px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.16);box-shadow:0 40px 80px -30px rgba(0,0,0,.6);transform:rotate(-3deg);animation:sobe 1.2s var(--ease) both .2s}}
@keyframes sobe{{from{{opacity:0;transform:translateY(40px) rotate(-3deg)}}}}
.tela{{border-radius:24px;background:#0b141a;overflow:hidden}}
.wtop{{display:flex;align-items:center;gap:10px;padding:14px;background:#1f2c33;color:#e9edef;font-size:14px}}
.wtop .mono{{width:32px;height:32px;border-radius:50%;font-size:12px}}
.wtop small{{display:block;color:#8696a0;font-size:12px}}
.chat{{padding:18px 14px 22px;display:grid;gap:10px;background:#0b141a radial-gradient(circle at 20% 10%,rgba(255,255,255,.03),transparent 40%)}}
.msg{{max-width:85%;padding:9px 12px;border-radius:12px;font-size:13.5px;line-height:1.45;color:#e9edef;opacity:0;animation:msg .6s var(--ease) forwards}}
.msg.eu{{justify-self:end;background:#005c4b;border-top-right-radius:4px;animation-delay:.9s}}
.msg.ele{{background:#202c33;border-top-left-radius:4px;animation-delay:1.8s}}
.msg.eu2{{justify-self:end;background:#005c4b;border-top-right-radius:4px;animation-delay:2.7s}}
.msg time{{display:block;text-align:right;font-size:10.5px;color:rgba(233,237,239,.55);margin-top:2px}}
@keyframes msg{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.selo-g{{position:absolute;left:-26px;bottom:34px;background:#fff;color:var(--ink);border-radius:16px;padding:12px 16px;box-shadow:0 20px 40px -18px rgba(0,0,0,.5);transform:rotate(3deg);font-size:13px;line-height:1.3}}
.selo-g b{{font:600 22px Fraunces,serif;display:block}}.selo-g span{{color:#e3a008}}
.marq{{background:var(--c);color:#fff;overflow:hidden;white-space:nowrap;padding:16px 0;font:500 18px Fraunces,serif}}
.marq div{{display:inline-flex;gap:28px;animation:corre 32s linear infinite}}.marq i{{font-style:normal;opacity:.6}}
@keyframes corre{{to{{transform:translateX(-50%)}}}}
section{{padding:110px 0}}
.cab{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px;margin-bottom:48px}}
.cab h2{{font-size:clamp(32px,4.6vw,52px);line-height:1.05;max-width:16ch}}
.cab p{{color:var(--mu);max-width:40ch}}
.eyebrow{{display:block;font:600 12.5px Inter;letter-spacing:.16em;text-transform:uppercase;color:var(--c);margin-bottom:14px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
.card{{position:relative;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:30px 28px 32px;overflow:hidden;transition:transform .45s var(--ease),box-shadow .45s var(--ease),border-color .3s}}
.card:after{{content:"";position:absolute;inset:auto -40% -60% auto;width:220px;height:220px;border-radius:50%;background:var(--c);opacity:0;filter:blur(60px);transition:opacity .5s}}
.card:hover{{transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(0,0,0,.25);border-color:color-mix(in srgb,var(--c) 40%,transparent)}}.card:hover:after{{opacity:.18}}
.num{{position:absolute;top:22px;right:24px;font:500 14px Fraunces,serif;color:#b9bcc2}}
.ic{{width:54px;height:54px;border-radius:16px;display:grid;place-items:center;color:var(--c);background:var(--l);margin-bottom:22px}}
.card h3{{font:600 21px Fraunces,serif;letter-spacing:-.01em;margin-bottom:6px}}.card p{{color:var(--mu);font-size:15px}}
.escuro{{background:var(--e);color:#fff}}
.escuro .cab p{{color:rgba(255,255,255,.65)}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}
.stat{{border:1px solid rgba(255,255,255,.12);border-radius:var(--r);padding:30px;background:rgba(255,255,255,.03)}}
.stat strong{{display:block;font:600 clamp(40px,5vw,58px)/1 Fraunces,serif;color:#fff;margin-bottom:10px}}
.stat span{{color:rgba(255,255,255,.62);font-size:14.5px}}
.passos{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:p}}
.passos li{{position:relative;padding:30px;border-radius:var(--r);background:#fff;border:1px solid var(--line)}}
.passos b{{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--e);color:#fff;font:600 18px Fraunces,serif;margin-bottom:18px;box-shadow:0 0 0 6px var(--l)}}
.passos p{{font-size:16.5px}}
.galeria{{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:220px 220px;gap:14px}}
.ft{{border-radius:var(--r);overflow:hidden;background:linear-gradient(135deg,var(--l),color-mix(in srgb,var(--c) 18%,#fff));display:grid;place-items:center;color:color-mix(in srgb,var(--c) 70%,#000)}}
.ft div{{display:grid;place-items:center;gap:6px;opacity:.75}}.ft small{{font-size:13px}}
.f0{{grid-row:span 2}}.f3{{grid-column:span 2}}.f4{{display:none}}
.faq{{display:grid;grid-template-columns:.8fr 1.2fr;gap:48px}}
details{{border-bottom:1px solid var(--line);padding:22px 0}}
summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;font:600 19px Fraunces,serif}}
summary::-webkit-details-marker{{display:none}}
summary span{{color:var(--c);font:400 26px Inter;line-height:1;transition:transform .3s}}details[open] summary span{{transform:rotate(45deg)}}
details p{{color:var(--mu);margin-top:10px;max-width:60ch}}
.final{{padding:0 0 110px}}
.box{{position:relative;overflow:hidden;border-radius:32px;padding:72px 48px;text-align:center;color:#fff;background:var(--e);isolation:isolate}}
.box .blob{{opacity:.5}}
.box h2{{font-size:clamp(34px,5vw,58px);line-height:1.05;max-width:18ch;margin:0 auto 18px}}
.box p{{color:rgba(255,255,255,.72);margin:0 auto 34px;max-width:44ch}}
footer{{border-top:1px solid var(--line);padding:30px 0 100px;font-size:14px;color:var(--mu)}}
footer .w{{display:flex;flex-wrap:wrap;gap:10px 28px;justify-content:space-between}}
.flut{{position:fixed;right:20px;bottom:20px;z-index:30;width:62px;height:62px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 14px 32px -10px rgba(0,0,0,.45)}}
.flut svg{{width:30px;height:30px}}
.flut:before{{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #25d366;animation:pulso 2.4s ease-out infinite}}
@keyframes pulso{{to{{transform:scale(1.6);opacity:0}}}}
.rv{{opacity:0;transform:translateY(26px);transition:opacity .9s var(--ease),transform .9s var(--ease);transition-delay:var(--d,0ms)}}.rv.on{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{*,*:before{{animation:none!important;transition:none!important}}.rv{{opacity:1;transform:none}}.msg{{opacity:1}}}}
@media(max-width:900px){{.hero .w,.faq{{grid-template-columns:1fr}}.grid,.passos{{grid-template-columns:1fr 1fr}}.stats{{grid-template-columns:1fr 1fr}}.fone{{margin-top:20px}}nav .lk{{display:none}}}}
@media(max-width:600px){{.hero{{padding:64px 0 80px}}.grid,.passos{{grid-template-columns:1fr}}section{{padding:80px 0}}.galeria{{grid-template-columns:1fr 1fr;grid-template-rows:180px 140px 140px}}.f0{{grid-row:auto;grid-column:span 2}}.f3{{grid-column:auto}}.f4{{display:grid}}.box{{padding:56px 24px}}.selo-g{{left:-6px}}nav .btn{{display:none}}}}
</style></head><body>
<div class="aviso">Prévia feita pela <b>Genesis Innovation</b> para {e(nome)}. Textos e fotos são de exemplo e a gente ajusta com vocês.</div>
<nav><div class="w"><a class="logo" href="#"><span class="mono">{iniciais(nome)}</span>{e(nome)}</a><a class="lk" href="#servicos">Serviços</a><a class="lk" href="#como">Como funciona</a><a class="lk" href="#duvidas">Dúvidas</a><a class="btn" href="{wa}">{zap} WhatsApp</a></div></nav>
<header class="hero"><span class="blob b1"></span><span class="blob b2"></span><span class="grao"></span><div class="w">
<div><span class="tag">{e(n['selo'])} · {e(local)}</span>
<h1 class="serif">{tit}</h1>
<p class="sub">{e(n['sub'])}</p>
<div class="acoes"><a class="btn" href="{wa}">{zap} Quero {e(VERBO[k])}</a><a class="ghost" href="#servicos">Ver serviços ↓</a></div>
{f'<div class="pill"><span class="st">{estrelas}</span>{nota} no Google · {aval} avaliações</div>' if nota else ''}</div>
<div class="fone"><div class="tela"><div class="wtop"><span class="mono">{iniciais(nome)}</span><div>{e(nome)}<small>online</small></div></div>
<div class="chat"><div class="msg eu">{e(n['msg'])}<time>09:41</time></div><div class="msg ele">Oi! Que bom que você chamou 😊 Me conta um pouquinho mais?<time>09:42</time></div><div class="msg eu2">Claro! Te mando agora<time>09:42</time></div></div></div>
{f'<div class="selo-g"><b>{nota} <span>★</span></b>{aval} avaliações</div>' if nota else ''}</div>
</div></header>
<div class="marq" aria-hidden="true"><div>{marquee}</div></div>
<main>
<section id="servicos"><div class="w">
<div class="cab rv"><div><span class="eyebrow">Serviços</span><h2 class="serif">Tudo o que você precisa, num lugar só.</h2></div><p>Os principais serviços de {e(nome)}. Chama no WhatsApp pra tirar dúvida ou {e(VERBO[k])}.</p></div>
<div class="grid">{servs}</div></div></section>
<section class="escuro"><div class="w">
<div class="cab rv"><div><span class="eyebrow">Confiança</span><h2 class="serif">Quem conhece, recomenda.</h2></div><p>A opinião de quem já foi atendido está no Google, aberta pra qualquer um ver.</p></div>
<div class="stats">{prova}<div class="stat rv" style="--d:160ms"><strong>WhatsApp</strong><span>atendimento direto, sem formulário</span></div><div class="stat rv" style="--d:240ms"><strong>{e(local.split(",")[0])}</strong><span>atendimento local</span></div></div></div></section>
<section id="como"><div class="w">
<div class="cab rv"><div><span class="eyebrow">Como funciona</span><h2 class="serif">Simples, do primeiro oi até o fim.</h2></div><p>Sem burocracia: tudo acontece numa conversa.</p></div>
<ol class="passos">{passos}</ol></div></section>
<section style="padding-top:0"><div class="w">
<div class="cab rv"><div><span class="eyebrow">Galeria</span><h2 class="serif">{e(n['galeria'])}.</h2></div><p>Aqui entram as fotos reais de vocês.</p></div>
<div class="galeria">{fotos}</div></div></section>
<section id="duvidas" style="padding-top:0"><div class="w faq">
<div class="rv"><span class="eyebrow">Dúvidas</span><h2 class="serif" style="font-size:clamp(32px,4.6vw,52px);line-height:1.05">Perguntas frequentes.</h2></div>
<div>{faqs}</div></div></section>
<div class="final"><div class="w"><div class="box rv"><span class="blob b1"></span><span class="grao"></span>
<h2 class="serif">Vamos conversar?</h2><p>Manda uma mensagem agora e a gente responde pelo WhatsApp.</p>
<a class="btn" href="{wa}">{zap} {fone_bonito(o['fone'])}</a></div></div></div>
</main>
<footer><div class="w"><span>© {e(nome)} · {e(cidade_uf)}</span><span>Prévia: Genesis Innovation</span></div></footer>
<a class="flut" href="{wa}" aria-label="Chamar no WhatsApp">{zap}</a>
<script>
(()=>{{const els=document.querySelectorAll('.rv');if(!('IntersectionObserver'in window)){{els.forEach(x=>x.classList.add('on'));return}}
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('on');io.unobserve(x.target)}}}}),{{threshold:.12}});els.forEach(x=>io.observe(x))}})();
</script>
</body></html>'''

gerar.pagina = pagina

if __name__ == "__main__":
    import sys
    for arq in sys.argv[1:]:
        gerar.main(arq)
