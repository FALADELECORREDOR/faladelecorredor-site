# ======== PROPOSTA VISUAL (dez/2026) ========
ROUTE = open(os.path.join(ROOT, 'static', 'route-nb15k.txt')).read()
RACES26 = [('Corrida Pacheco','5K',''),('Circuito das Estações · Inverno','5K','31/05'),('Corrida Venâncio','5K','14/06'),('Smart Fit Run','5K','21/06'),('Minions Run','5K','28/06'),('ASICS Golden Run','10K','12/07'),('Corrida BB','10K','19/07'),('Circuito dos Elementos','5K','26/07'),('All Running','5K','16/08'),('Maratona Fila SP','10K','23/08'),('Corrida Tamoio','4K','30/08'),('Meia da Reserva','5K','19/09'),('Meia da Reserva','10K','20/09'),('Prezunic','10K','27/09'),('NB 15K','15K','11/10'),('Bota pra Correr','5K','18/10'),('Hoka Speed Run','15K','08/11'),('Circuito das Estações · Verão','5K','06/12'),('Vera Cruz','15K','31/12')]
HIGHLIGHT = {'ASICS Golden Run': 'primeiro 10K, no meu aniversário', 'NB 15K': 'primeiro 15K', 'Meia da Reserva': 'desafio 5K + 10K'}


def h_rail(id_, inner, cls=''):
    return (f'<div class="hx"><button class="hx-b prev" data-rail="{id_}" data-dir="-1" aria-label="Anterior">&#8592;</button>'
            f'<div class="rail2 {cls}" id="{id_}">{inner}</div>'
            f'<button class="hx-b next" data-rail="{id_}" data-dir="1" aria-label="Próximo">&#8594;</button></div>')


def marquee(txt):
    t = ''.join(f'<span>{e(txt)}</span>' for _ in range(6))
    return f'<div class="mq" aria-hidden="true"><div class="mq-t">{t}</div></div>'


def v_strava():
    acts = ''
    for a in STRAVA[:6]:
        d = f'<span class="d">{e(a["dist"])}</span>' if a.get('dist') else ''
        acts += f'<a class="act2" href="https://www.strava.com/activities/{a["id"]}" target="_blank" rel="noopener"><span class="ty">{e(a["type"])} · {e(a["date"])}</span><b>{e(a["name"])}</b>{d}</a>'
    svg = (f'<svg viewBox="0 0 1000 360" role="img" aria-label="Percurso da NB 15K, desenhado a partir do Strava">'
           f'<path class="r-bg" d="{ROUTE}"/><path class="r-line" id="rt" d="{ROUTE}" pathLength="1"/>'
           f'<circle class="r-dot" r="9"><animateMotion dur="9s" repeatCount="indefinite"><mpath href="#rt"/></animateMotion></circle></svg>')
    return (f'<section class="v-strava" id="strava"><div class="wrap">'
            f'<div class="sec-hd"><div><p class="eyebrow">Meu Strava</p><h2 class="h2">Fala dos treinos dele</h2></div>{ext_a(S["strava"], "Me segue no Strava", "btn strava-btn")}</div>'
            f'<div class="route reveal">{svg}<div class="r-tag"><small>Percurso real</small><b>NB 15K · Aterro do Flamengo</b><span>meu primeiro 15K</span></div></div>'
            f'<p class="vs-sub">Corrida, musculação, pilates e caminhada com a Amora: tudo vai pro Strava.</p>'
            f'{h_rail("r-acts", acts, "acts")}</div></section>')


def v_provas():
    tk = ''
    for n, dist, dte in RACES26:
        done = dte != '31/12'
        hl = HIGHLIGHT.get(n)
        cls = 'tk' + (' hl' if hl else '') + ('' if done else ' nx')
        h = f'<span class="tk-h">{e(hl)}</span>' if hl else ''
        tk += f'<div class="{cls}"><span class="tk-d">{dist}</span><span class="tk-n">{e(n)}</span><span class="tk-dt">{dte or "2026"}</span>{h}<span class="tk-s">{"✓ feita" if done else "próxima"}</span></div>'
    return (f'<section class="v-provas" id="provas"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">19 provas em 2026</p><h2 class="h2">Meu ano em largadas</h2></div></div>'
            f'{h_rail("r-tk", tk, "tks")}'
            f'<div class="meta21 reveal"><div><p class="eyebrow">Próxima faixa</p><p class="m21">21K</p><p class="lead">Meia Maratona do Rio, maio de 2027. Inscrição feita.</p></div>'
            f'{img("insc21-card", "Card de inscrição na Meia Maratona do Rio", "m21-img")}</div></div></section>')


def v_marcos():
    cards = ''
    for m in D['milestones']:
        im = m['img'][0] if isinstance(m['img'], list) else m['img']
        ph = img(im, m['title']) if im else f'<div class="mk-empty">{e(m.get("badge", "21K"))}</div>'
        cards += f'<article class="mk{" nx" if m.get("next") else ""}"><div class="mk-ph">{ph}</div><span class="mk-w">{e(m["when"])}</span><h3>{e(m["title"])}</h3></article>'
    return (f'<section class="v-marcos" id="marcos"><div class="pin"><div class="pin-in">'
            f'<div class="mk-intro"><p class="eyebrow">De 120 kg à primeira meia</p><h2 class="h2">Marcos</h2><p class="muted">Continue rolando: a jornada anda para o lado →</p></div>'
            f'<div class="mk-track">{cards}</div></div></div></section>')


def v_parceiros():
    cards = ''.join(f'<article class="bp">{ext_a(b["url"], logo(b["logo"]), "b-logo")}<p class="muted">{e(b["segment"])}</p>{coupon(b)}{ext_a(b["url"], "Comprar", "btn sm")}</article>' for b in D['brands'])
    cards += ''.join(f'<article class="bp care">{ext_a(t["url"], logo(t["logo"]), "b-logo")}<p class="muted">{e(t["segment"])}</p>{ext_a(t["url"], "Conhecer", "btn ghost sm")}</article>' for t in D['team'])
    cards += '<a class="bp cta-p" href="marcas.html"><span>Para marcas</span><b>Quer ser meu parceiro?</b><i>→</i></a>'
    return (f'<section class="v-parc" id="parceiros"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">Parceiros e cupons</p><h2 class="h2">Se for comprar,<br>usa meu cupom</h2></div></div>'
            f'{h_rail("r-bp", cards, "bps")}<p class="muted" style="margin-top:14px;font-size:14px">Posts com parceiros são publicidade.</p></div></section>')


def v_equip():
    cards = ''
    for x in D['shoes'] + D['electronics']:
        km = f'<span class="km">{x["km"]} km</span>' if x.get('km') else ''
        cards += f'<a class="sh" href="{x["url"]}" target="_blank" rel="noopener"><div class="sh-ph">{img(x["img"], x["brand"] + " " + x["model"])}</div><span class="brandname">{e(x["brand"])}</span><b>{e(x["model"])}</b>{km}</a>'
    return (f'<section class="v-eq" id="equipamentos"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">Fala dos equipamentos dele</p><h2 class="h2">No pé e no pulso</h2></div></div>'
            f'{h_rail("r-sh", cards, "shs")}</div></section>')


def v_playlist():
    covers = {'Tiro': 'pl-tiro', 'Regenerativo': 'pl-regenerativo', 'Fartlek Rock': 'pl-fartlek-rock', 'Academia': 'pl-academia', 'Com a Amora': 'pl-amora'}
    cards = ''
    for i, p in enumerate(D['playlists']['training'] + D['playlists']['mine']):
        c = covers.get(p['name'])
        art = img(c, 'Capa da playlist ' + p['name']) if c else f'<div class="cv-txt c{i % 3}">{e(p["name"])}</div>'
        cards += f'<a class="vy" href="https://open.spotify.com/playlist/{p["id"]}" target="_blank" rel="noopener"><div class="vy-box"><div class="vy-disc"></div><div class="vy-cv">{art}</div></div><b>{e(p["name"])}</b><span>Ouvir no Spotify</span></a>'
    return (f'<section class="v-pl band-mar" id="playlist"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">Fala da playlist dele</p><h2 class="h2">O que toca no meu fone</h2></div></div>'
            f'{h_rail("r-vy", cards, "vys")}</div></section>')


def v_conteudo():
    tiles = D['posts'] + D['partnerPosts'][:2]
    col = lambda arr: ''.join(f'<a href="{p["url"]}" target="_blank" rel="noopener">{img(p["img"], p["title"])}</a>' for p in arr)
    a, b = tiles[::2], tiles[1::2]
    soc = (ext_a(S["instagram"], '<span class="sb ig"></span><b>Instagram</b><small>@faladelecorredor</small>', 'sc')
           + ext_a(S["tiktok"], '<span class="sb tt"></span><b>TikTok</b><small>@faladelecorredor</small>', 'sc'))
    return (f'<section class="v-ct" id="conteudo"><div class="wrap ct-grid">'
            f'<div class="ct-txt"><p class="eyebrow">Conteúdo</p><h2 class="h2">Me acompanha<br>nas redes</h2>'
            f'<p class="muted">Humor de corredor, dados de prova e o Diário do 21. Toda semana tem coisa nova.</p><div class="soc">{soc}</div></div>'
            f'<div class="phone reveal"><div class="ph-scr"><div class="ph-col up">{col(a)}{col(a)}</div><div class="ph-col down">{col(b)}{col(b)}</div></div></div></div></section>')


def v_diario():
    eps = ''.join(f'<a class="rl" href="{x["url"]}" target="_blank" rel="noopener">{img(x["img"], x["title"])}<span class="play">▶</span><span class="rl-t"><small>{e(x["date"])}</small>{e(x["title"])}</span></a>' for x in D['diaryEps'])
    arts = ''.join(f'<a class="rl" href="{p["slug"]}.html">{img(p["cover"], p["title"])}<span class="rl-t"><small>no site</small>{e(p["title"])}</span></a>' for p in POSTS if 'diario-do-21' in p['slug'])
    return (f'<section class="v-dr band-mar" id="diario"><div class="wrap"><div class="sec-hd"><div><p class="eyebrow">Diário do 21</p><h2 class="h2">A volta, episódio por episódio</h2></div>{ext_a(S["instagram"], "Ver no Instagram", "btn white sm")}</div>'
            f'{h_rail("r-rl", eps + arts, "rls")}</div></section>')


def home_v():
    body = (hero_mosaic() + marquee('FALA DELE, CORREDOR! · RUMO AOS 21K · AMADOR PRA AMADOR · ')
            + v_strava() + v_provas() + v_marcos() + v_parceiros() + v_equip() + v_playlist() + v_conteudo() + v_diario())
    return page('index.html', 'Início', 'Jorge Henrique, ex-120 kg e ex-fumante, rumo à primeira meia maratona. Corrida amador pra amador no Rio de Janeiro.', body, og='hero-strip')

