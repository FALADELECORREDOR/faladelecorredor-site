#!/usr/bin/env python3
"""Gera o site estático do FALA DELE CORREDOR em dist/.
Uso: python3 build.py            -> dist/ (produção, Vercel)
     python3 build.py --preview  -> preview/ (para prévia em artifact: sem scripts externos)
Conteúdo: data.json, strava.json e content/diario/*.md."""
import json, os, re, shutil, sys, html, datetime as dt
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
PREVIEW = '--preview' in sys.argv
OUT = os.path.join(ROOT, 'preview' if PREVIEW else 'dist')
D = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
STRAVA = json.load(open(os.path.join(ROOT, 'strava.json'), encoding='utf-8'))
S = D['site']
e = html.escape
MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']

NAV = [('index.html#strava', 'Strava'), ('index.html#provas', 'Provas'), ('index.html#marcos', 'Marcos'),
       ('index.html#parceiros', 'Parceiros'), ('index.html#equipamentos', 'Equipamentos'), ('index.html#playlist', 'Playlist'),
       ('index.html#conteudo', 'Conteúdo'), ('index.html#diario', 'Diário'), ('marcas.html', 'Para marcas')]


def img(name, alt, cls='', eager=False, sizes=''):
    return f'<img src="img/{name}.jpg" alt="{e(alt)}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} loading="{"eager" if eager else "lazy"}" decoding="async">'


def page(fname, title, desc, body, og='hero-desk'):
    pref = '' if fname == 'index.html' else 'index.html'
    navh = lambda h: (h[10:] if fname == 'index.html' and h.startswith('index.html#') else h)
    nav = ''.join(f'<a href="{navh(h)}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    promos = json.dumps(D['promobar'], ensure_ascii=False)
    first = D['promobar'][0]
    full_title = 'FALA DELE CORREDOR' if fname == 'index.html' else f'{title} · FALA DELE CORREDOR'
    ext = '' if PREVIEW else ('<script async src="https://www.tiktok.com/embed.js"></script><script async src="https://strava-embeds.com/embed.js"></script>' if fname == 'index.html' else '')
    footer_nav = ''.join(f'<a href="{navh(h)}">{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{S['url']}/img/{og}.jpg"><meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head><body>
<a class="sr" href="#main">Pular para o conteúdo</a>
<div class="promo" aria-live="polite"><p id="promo">{e(first['text'])} <a href="{pref}{first['link']}">{e(first['cta'])}</a></p></div>
<header class="hdr"><div class="wrap">
  <a class="logo" href="index.html" aria-label="FALA DELE CORREDOR, início"><span class="mono">FDC</span><span class="word">Fala dele<br><span>corredor</span></span></a>
  <nav class="nav" id="nav" aria-label="Principal">{nav}</nav>
  <a class="btn sm cta" href="marcas.html">Mídia kit</a>
  <button class="menu-btn" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</div></header>
<main id="main">{body}</main>
<footer class="ftr"><div class="wrap">
  <div><p class="big">Amador<br>pra amador.</p><p>Ex-120 kg, ex-fumante e rumo à primeira meia maratona. Rio de Janeiro.</p></div>
  <div><h4>Site</h4>{footer_nav}</div>
  <div><h4>Redes</h4><a href="{S['instagram']}" target="_blank" rel="noopener">Instagram</a><a href="{S['tiktok']}" target="_blank" rel="noopener">TikTok</a><a href="{S['strava']}" target="_blank" rel="noopener">Strava</a></div>
  <div><h4>Contato</h4><a href="mailto:{S['email']}">{S['email']}</a><a href="marcas.html">Quer ser meu parceiro?</a></div>
  <div class="bottom"><span>© 2026 FALA DELE CORREDOR · Jorge Henrique</span><span>Posts com parceiros são publicidade.</span></div>
</div></footer>
<script>window.PROMOS={promos};window.PREF="{pref}";</script>
<script src="site.js" defer></script>{ext}
</body></html>'''


def sec_hd(title, rail_id=None, link=None):
    right = ''
    if rail_id:
        right = f'<div class="arrows"><button data-rail="{rail_id}" data-dir="-1" aria-label="Anterior">&#8592;</button><button data-rail="{rail_id}" data-dir="1" aria-label="Próximo">&#8594;</button></div>'
    elif link:
        right = f'<a class="btn ghost sm" href="{link[0]}">{link[1]}</a>'
    return f'<div class="sec-hd"><h2 class="h3">{title}</h2>{right}</div>'


def post_card(p):
    return f'''<a class="card" href="{p['url']}" target="_blank" rel="noopener"><div class="ph">{img(p['img'], p['title'])}</div>
<div class="meta"><div class="kicker">{e(p['type'])} · {e(p['date'])}</div><div class="t">{e(p['title'])}</div>
<div class="big">{e(p['big'])}<small>{e(p['bigLabel'])}</small></div><div class="muted">{e(p['note'])}</div></div></a>'''


def partner_card(p):
    return f'''<a class="card" href="{p['url']}" target="_blank" rel="noopener"><div class="ph">{img(p['img'], p['title'])}</div>
<div class="meta"><div class="kicker">{e(p['brand'])} · {e(p['type'])}</div><div class="t">{e(p['title'])}</div><div class="muted">{e(p['note'])}</div></div></a>'''


def fmt_date(s):
    p = s.split('-')
    if len(p) == 2:
        return f'{MESES[int(p[1]) - 1]} {p[0]}'
    return f'{int(p[2]):02d} {MESES[int(p[1]) - 1]}'


# ---------- diário ----------
def load_posts():
    out = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'content', 'diario')), reverse=True):
        if not f.endswith('.md'):
            continue
        raw = open(os.path.join(ROOT, 'content', 'diario', f), encoding='utf-8').read()
        m = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S)
        meta = dict(l.split(': ', 1) for l in m.group(1).splitlines() if ': ' in l)
        n = f[11:-3]; meta['slug'] = n if n.startswith('diario') else 'diario-' + n
        meta['html'] = markdown.markdown(m.group(2))
        out.append(meta)
    return out


POSTS = load_posts()


def post_tile(p):
    d = dt.date.fromisoformat(p['date'])
    return f'''<a class="card post-card" href="{p['slug']}.html"><div class="ph">{img(p['cover'], p['title'])}</div>
<div class="meta"><div class="kicker">{d.day:02d} {MESES[d.month - 1]} {d.year}</div><div class="t">{e(p['title'])}</div><div class="muted">{e(p['excerpt'])}</div></div></a>'''


def coupon(b):
    until = f' data-until="{b["codeUntil"]}"' if b.get('codeUntil') else ''
    return f'<div class="coupon"{until}><code{" class=long" if len(b["code"])>16 else ""}>{e(b["code"])}</code><span class="off">{e(b["off"])}</span><button class="copy" data-code="{e(b["code"])}">Copiar</button></div>'


def promo_pills(b):
    return ''.join(f'<span class="promo-pill"{f" data-until={chr(34)}{p["until"]}{chr(34)}" if p["until"] else ""}>{e(p["text"])}{f"<i>até {fmt_date(p[chr(117)+chr(110)+chr(116)+chr(105)+chr(108)])}</i>" if p["until"] else ""}</span>' for p in b['promos'])


def ig_embed(url):
    return f'<blockquote class="instagram-media" data-instgrm-permalink="{url}" data-instgrm-version="14" style="margin:0;min-width:0;width:100%;max-width:540px"><a href="{url}" target="_blank" rel="noopener">Ver no Instagram</a></blockquote>'


# ---------- páginas ----------
def logo(name, cls='logo-mark'):
    return f'<img class="{cls}" src="logos/{name}.svg" alt="{e(name.capitalize())}" loading="lazy">'


def ext_a(url, inner, cls=''):
    return f'<a{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} href="{url}" target="_blank" rel="noopener">{inner}</a>'


def hero_mosaic():
    tiles = [('h-vibra', 'Jorge vibrando com o punho erguido em prova', 'big'), ('h-golden', 'Jorge na ASICS Golden Run, seu primeiro 10K', ''),
             ('h-chuva', 'Jorge correndo na chuva no pelotão', ''), ('h-hope', 'Jorge correndo na orla com a camisa da Hope', ''),
             ('h-rua', 'Jorge correndo em prova de rua', 'hide-m'), ('h-orla', 'Jorge correndo na orla do Rio', 'hide-m'),
             ('h-sorriso', 'Jorge sorrindo de óculos durante um treino', '')]
    cells = ''.join(f'<div class="mz {c}">{img(n, a, eager=(i < 3))}</div>' for i, (n, a, c) in enumerate(tiles))
    return f'''<section class="mosaic-wrap"><div class="mosaic">{cells}
  <div class="mz-copy"><p class="eyebrow">Ex-120 kg · ex-fumante · Rio de Janeiro</p>
  <h1 class="display">Amador pra amador.<br><em>Rumo aos 21K.</em></h1>
  <p class="lead">Sou o Jorge. Comecei a correr em maio de 2026 e conto a jornada inteira até a minha primeira meia maratona, em maio de 2027.</p>
  <div class="btns"><a class="btn white" href="#strava">Acompanhar a jornada</a><a class="btn ghost-w" href="marcas.html">Sou marca</a></div></div>
</div></section>'''


def strava_sec():
    acts = {a['id']: a for a in STRAVA if 'id' in a}
    cards = ''
    for aid in D['stravaEmbeds']:
        a = acts.get(aid, {})
        fb = f'<div class="act"><span class="ty">{e(a.get("type", "Treino"))}</span><span class="nm">{e(a.get("name", "Ver no Strava"))}</span><div class="st">{"".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in ((a.get("dist"), "distância"), (a.get("time"), "tempo"), (a.get("pace"), "pace")) if v)}</div><a class="btn ghost sm" href="https://www.strava.com/activities/{aid}" target="_blank" rel="noopener">Abrir no Strava</a></div>'
        cards += f'<div class="sv-slot"><div class="strava-embed-placeholder" data-embed-type="activity" data-embed-id="{aid}" data-style="standard" data-from-embed="false">{fb}</div></div>'
    return f'''<section class="wrap sec" id="strava"><div class="sec-hd"><div><p class="eyebrow">Strava</p><h2 class="h2">Cada treino, com foto</h2></div>
{ext_a(S["strava"], "Me segue no Strava", "btn strava-btn")}</div>
<p class="muted" style="margin:-8px 0 24px;max-width:60ch">Subo todo treino no Strava, inclusive os de recuperação. Me segue lá e manda um kudo.</p>
<div class="sv-grid">{cards}</div></section>'''


def provas_sec():
    races = ''.join(f'<div class="race" data-date="{r["date"]}"><div class="d">{fmt_date(r["date"])}<br><span class="muted" style="font-size:.6em">{r["date"][:4]}</span></div><div class="n">{e(r["name"])}<span class="tag {r["status"].replace(" ", "-")}">{e(r["status"])}</span><small>{e(r["result"])}</small></div><div class="dist">{r["distance"]}</div></div>' for r in D['races'])
    prs = ''.join(f'<div><b>{k}</b><span>{v}</span></div>' for k, v in D['prs'])
    return f'''<section class="wrap sec" id="provas"><div class="sec-hd"><div><p class="eyebrow">Plano de provas</p><h2 class="h2">Rumo aos 21K</h2></div></div>
<p class="muted" style="margin:-8px 0 24px;max-width:62ch">Três provas-alvo em 2027: a Meia do Rio em maio, a SP City em julho e os 30K da Roça em novembro. As outras são treino, e tudo anda junto com o joelho.</p>
<div class="races">{races}</div>
<h3 class="h3" style="margin:48px 0 16px">Recordes pessoais</h3><div class="prs">{prs}</div></section>'''


def marcos_sec():
    items = ''.join(f'<div class="ms{" next" if m.get("next") else ""}"><div><div class="w">{e(m["when"])}</div><h3>{e(m["title"])}</h3><p>{e(m["text"])}</p></div>{img(m["img"], m["title"]) if m["img"] else "<span></span>"}</div>' for m in D['milestones'])
    return f'''<section class="sec band-soft" id="marcos"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">De 120 kg à primeira meia</p><h2 class="h2">Marcos</h2></div></div>
<div class="tl">{items}</div></div></section>'''


def parceiros_sec():
    cards = ''.join(f'''<article class="brand2">{ext_a(b["url"], logo(b["logo"]), "b-logo")}
<p class="muted" style="margin:0">{e(b["segment"])}</p>{coupon(b)}{ext_a(b["url"], "Comprar na " + e(b["name"]), "btn")}</article>''' for b in D['brands'])
    care = ''
    for t in D['team']:
        perks = ''.join(f'<li>{e(p)}</li>' for p in t.get('perks', []))
        care += f'''<article class="brand2">{ext_a(t["url"], logo(t["logo"]), "b-logo")}<p class="muted" style="margin:0">{e(t["segment"])}</p>
<p style="margin:0">{e(t["text"])}</p>{f'<ul class="perks">{perks}</ul>' if perks else ''}{ext_a(t["url"], "Conhecer a " + e(t["name"]), "btn ghost")}</article>'''
    return f'''<section class="wrap sec" id="parceiros"><div class="sec-hd"><div><p class="eyebrow">Parceiros e cupons</p><h2 class="h2">Se for comprar,<br>usa meu cupom</h2></div></div>
<p class="muted" style="margin:-8px 0 24px;max-width:60ch">Marcas que eu uso de verdade. O cupom vale direto no site de cada uma, que abre numa nova aba.</p>
<div class="brand-grid2">{cards}</div>
<h3 class="h3" style="margin:56px 0 16px">Quem cuida de mim</h3><div class="brand-grid2 two">{care}</div>
<a class="tile partner-tile" href="marcas.html">{img("g-paodeacucar", "Jorge correndo em prova com o Pão de Açúcar ao fundo")}<div class="ov"><p>Para marcas</p><h2 class="h2">Quer ser<br>meu parceiro?</h2><span class="btn white">Ver mídia kit</span></div></a>
<p class="muted" style="margin-top:16px">Posts com parceiros são publicidade.</p></section>'''


def equip_sec():
    def card(s):
        km = f'<span class="km">{s["km"]} km rodados</span>' if s.get('km') else '<span class="km">novo na rotação</span>'
        ph = f'<div class="ph">{img(s["img"], s["brand"] + " " + s["model"])}</div>' if s.get('img') else f'<div class="ph ph-txt"><span>{e(s["brand"])}</span></div>'
        return f'''<a class="card eq" href="{s["url"]}" target="_blank" rel="noopener">{ph}<div class="meta"><div class="kicker">{e(s["brand"])} · {e(s["role"])}</div>
<div class="t">{e(s["model"])}</div>{km}{f'<div class="muted">{e(s["note"])}</div>' if s.get("note") else ""}</div></a>'''
    elec = ''
    if D.get('electronics'):
        elec = '<h3 class="h3" style="margin:40px 0 16px">Relógio e cinta</h3><div class="rail">' + ''.join(card(x) for x in D['electronics']) + '</div>'
    return f'''<section class="wrap sec" id="equipamentos"><div class="sec-hd"><div><p class="eyebrow">Fala dos tênis dele</p><h2 class="h2">Equipamentos</h2></div>
<div class="arrows"><button data-rail="r-eq" data-dir="-1" aria-label="Anterior">&#8592;</button><button data-rail="r-eq" data-dir="1" aria-label="Próximo">&#8594;</button></div></div>
<p class="muted" style="margin:-8px 0 24px;max-width:60ch">A minha rotação de tênis, com os quilômetros que cada um já rodou no Strava.</p>
<div class="rail" id="r-eq">{"".join(card(s) for s in D["shoes"])}</div>{elec}</section>'''


def playlist_sec():
    def emb(p, h=352):
        if PREVIEW:
            return f'<a class="pl-fb" href="https://open.spotify.com/playlist/{p["id"]}" target="_blank" rel="noopener"><b>{e(p["name"])}</b><span>Ouvir no Spotify</span></a>'
        return f'<iframe title="Playlist {e(p["name"])} no Spotify" src="https://open.spotify.com/embed/playlist/{p["id"]}?utm_source=generator&theme=0" width="100%" height="{h}" frameborder="0" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>'
    tr = ''.join(f'<div class="pl"><p class="eyebrow">{e(p["name"])}</p><p class="muted" style="margin:0 0 12px">{e(p["desc"])}</p>{emb(p)}</div>' for p in D['playlists']['training'])
    mine = ''.join(f'<div class="pl">{emb(p, 152)}</div>' for p in D['playlists']['mine'])
    return f'''<section class="sec band-soft" id="playlist"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">Fala da playlist dele</p><h2 class="h2">O que toca no meu fone</h2></div></div>
<div class="pl-grid">{tr}</div><h3 class="h3" style="margin:40px 0 16px">Fora do treino</h3><div class="pl-grid two">{mine}</div></div></section>'''


def conteudo_sec():
    ig = ''.join(f'''<a class="ig-tile" href="{p["url"]}" target="_blank" rel="noopener">{img(p["img"], p["title"])}<span class="ig-ov">{f"<b>{e(p[chr(98)+chr(105)+chr(103)])}</b>{e(p[chr(98)+chr(105)+chr(103)+chr(76)+chr(97)+chr(98)+chr(101)+chr(108)])}" if p.get("big") else "<b>"+e(p.get("brand",""))+"</b>"+e(p["title"])}</span></a>''' for p in D['posts'] + D['partnerPosts'][:2])
    tiktok = f'<blockquote class="tiktok-embed" cite="{S["tiktok"]}" data-unique-id="faladelecorredor" data-embed-type="creator" style="max-width:780px;min-width:288px;margin:0"><section><a target="_blank" rel="noopener" href="{S["tiktok"]}">@faladelecorredor no TikTok</a></section></blockquote>'
    return f'''<section class="wrap sec" id="conteudo"><div class="sec-hd"><div><p class="eyebrow">Instagram e TikTok</p><h2 class="h2">Conteúdo</h2></div>
{ext_a(S["instagram"], "Seguir no Instagram", "btn ghost sm")}</div>
<div class="ig-grid">{ig}</div>
<div class="sec-hd" style="margin-top:56px"><h3 class="h3">TikTok</h3>{ext_a(S["tiktok"], "Seguir no TikTok", "btn ghost sm")}</div>{tiktok}</section>'''


def diario_sec():
    ep = [p for p in POSTS if 'ep01' in p['slug']][0]
    return f'''<section class="band" id="diario"><div class="wrap"><p class="eyebrow" style="color:#bdbdbd">Diário do 21</p><h2 class="display">Corri 0 km<br>e treinei todo dia</h2><p style="max-width:52ch;margin:20px auto 28px;color:#cfcfcf">A recuperação da lesão, semana a semana, até a Meia do Rio.</p><a class="btn white" href="{ep['slug']}.html">Ler o episódio 1</a></div></section>
<section class="wrap sec"><div class="sec-hd"><h2 class="h3">Do diário</h2></div><div class="posts">{"".join(post_tile(p) for p in POSTS[:3])}</div></section>'''


def home():
    nums = ''.join(f'<div><b>{e(n["value"])}</b><span>{e(n["label"])}</span></div>' for n in D['numbers'])
    body = f'''{hero_mosaic()}
<section class="wrap"><div class="nums">{nums}</div></section>
{strava_sec()}{provas_sec()}{marcos_sec()}{parceiros_sec()}{equip_sec()}{playlist_sec()}{conteudo_sec()}{diario_sec()}'''
    return page('index.html', 'Início', 'Jorge Henrique, ex-120 kg e ex-fumante, rumo à primeira meia maratona. Corrida amador pra amador no Rio de Janeiro.', body, og='h-vibra')


def redirect(anchor):
    return f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/#{anchor}"><link rel="canonical" href="{S["url"]}/#{anchor}"><a href="/#{anchor}">Continuar</a>'



def marcas():
    ig, tt, au = D['instagram'], D['tiktok'], D['audience']
    def bars(rows):
        mx = max(v for _, v in rows)
        return '<div class="bars">' + ''.join(f'<div class="bar"><span>{e(k)}</span><span class="tr"><i style="width:{v / mx * 100:.0f}%"></i></span><b>{str(v).replace(".", ",")}%</b></div>' for k, v in rows) + '</div>'
    packs = ''.join(f'<div class="pack"><h3>{e(p["name"])}</h3><p style="margin:0">{e(p["body"])}</p><span class="for">Ideal para: {e(p["for"])}</span></div>' for p in D['packs'])
    body = f'''
<section class="phero"><div class="txt"><p class="eyebrow">Mídia kit · novembro de 2026</p><h1 class="display">Corre junto<br>com a gente</h1>
<p class="lead">Publicitário, pós-graduado em influência digital e corredor amador. Penso a peça com olhar de marca e entrego com cara de quem usa de verdade.</p>
<div class="btns" style="justify-content:flex-start"><a class="btn" href="#contato">Falar comigo</a><a class="btn ghost" href="#numeros">Ver números</a></div></div>
{img("prova-rua", "Jorge correndo em prova de rua com regata preta", eager=True)}</section>
<section class="wrap sec"><div class="nums">{''.join(f'<div><b>{e(n["value"])}</b><span>{e(n["label"])}</span></div>' for n in D["numbers"])}</div></section>
<section class="wrap sec" id="numeros" style="padding-top:0">{sec_hd("Números")}<div class="split">
  <div class="panel"><h3>Instagram</h3><p class="muted" style="margin:0">@faladelecorredor · {e(ig["period"])}</p><dl class="kv">
    <dt>Seguidores</dt><dd>{ig["followers"]}</dd><dt>Visualizações</dt><dd>{ig["views"]}</dd><dt>Visualizações de não seguidores</dt><dd>{ig["nonFollowers"]}</dd>
    <dt>Contas com interação</dt><dd>{ig["engaged"]}</dd><dt>Interações</dt><dd>{ig["interactions"]}</dd><dt>Novos seguidores</dt><dd>{ig["newFollowers"]}</dd></dl></div>
  <div class="panel"><h3>TikTok</h3><p class="muted" style="margin:0">@faladelecorredor · {e(tt["period"])}</p><dl class="kv">
    <dt>Visualizações de vídeo</dt><dd>{tt["views"]}</dd><dt>Crescimento das visualizações</dt><dd>{tt["growth"]}</dd><dt>Seguidores</dt><dd>{tt["followers"]}</dd><dt>Vídeo mais visto</dt><dd>{tt["best"]}</dd></dl></div>
</div></section>
<section class="wrap sec" style="padding-top:0">{sec_hd("Quem acompanha")}<div class="split">
  <div class="panel"><h3>Idade</h3>{bars(au["ages"])}</div>
  <div class="panel"><h3>Gênero e cidades</h3>{bars(au["gender"])}<div style="height:16px"></div>{bars(au["cities"])}</div>
</div></section>
<section class="wrap sec" style="padding-top:0">{sec_hd("Cases", "r-cases")}<div class="rail" id="r-cases">{"".join(post_card(p) for p in D["posts"])}</div></section>
<section class="wrap sec" style="padding-top:0">{sec_hd("Com parceiros", "r-part")}<div class="rail" id="r-part">{"".join(partner_card(p) for p in D["partnerPosts"])}</div>
<p class="muted" style="margin-top:20px">Hound Running: {e(D["brands"][0]["result"])}</p></section>
<section class="wrap sec" style="padding-top:0">{sec_hd("Como podemos trabalhar juntos")}<div class="packs">{packs}</div>
<p class="muted" style="margin-top:16px">Valores sob consulta. Cada proposta é montada para o objetivo da marca.</p></section>
<section class="band" id="contato"><div class="wrap"><p class="eyebrow" style="color:#bdbdbd">Contato</p><h2 class="display">Bora correr<br>juntos?</h2>
<div class="contact" style="margin-top:28px;color:var(--paper)"><span class="mail">{S["email"]}</span><button class="btn white copy-mail" data-code="{S["email"]}">Copiar e-mail</button></div></div></section>
'''
    return page('marcas.html', 'Para marcas', 'Mídia kit do FALA DELE CORREDOR: números, público, cases e formatos de parceria.', body, og='prova-rua')


def diario():
    body = f'''
<section class="wrap hero-copy" style="padding-block:56px 32px"><p class="eyebrow">Blog</p><h1 class="display">Diário</h1>
<p class="sub lead">O que não cabe num post: treinos, provas, recuperação e bastidores.</p></section>
<section class="wrap sec" style="padding-top:0"><div class="posts">{"".join(post_tile(p) for p in POSTS)}</div></section>'''
    return page('diario.html', 'Diário', 'Diário do FALA DELE CORREDOR: treinos, provas e recuperação.', body, og='grupo')


def artigo(p):
    d = dt.date.fromisoformat(p['date'])
    body = f'''<article class="wrap article"><a href="diario.html" class="muted" style="text-decoration:none">&#8592; Diário</a>
<p class="eyebrow" style="margin-top:24px">{d.day:02d} {MESES[d.month - 1]} {d.year}</p><h1 class="h2">{e(p["title"])}</h1>
{img(p["cover"], p["title"], "cover", True)}<div class="prose">{p["html"]}</div>
<p style="margin-top:40px"><a class="btn ghost" href="{S["instagram"]}" target="_blank" rel="noopener">Acompanhar no Instagram</a></p></article>'''
    return page(p['slug'] + '.html', p['title'], p['excerpt'], body, og=p['cover'])


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, 'static'), OUT)
    pages = {'index.html': home(), 'marcas.html': marcas(), 'diario.html': diario()}
    for old, anc in (('parceiros.html', 'parceiros'), ('provas.html', 'provas'), ('marcos.html', 'marcos'), ('conteudo.html', 'conteudo')):
        open(os.path.join(OUT, old), 'w', encoding='utf-8').write(redirect(anc))
    for p in POSTS:
        pages[p['slug'] + '.html'] = artigo(p)
    for name, content in pages.items():
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write(content)
    urls = ''.join(f'<url><loc>{S["url"]}/{"" if n == "index.html" else n[:-5]}</loc></url>' for n in pages)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {S["url"]}/sitemap.xml\n')
    print('ok', len(pages), 'páginas ->', OUT)


main()
