# ======== Página de links (substitui o Linktree) ========
ICON = {
 'ig': '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 'tt': '<svg viewBox="0 0 24 24"><path d="M9 18a3 3 0 1 1 0-6"/><path d="M9 18V4h4a5 5 0 0 0 5 5"/></svg>',
 'sv': '<svg viewBox="0 0 24 24"><path d="M4 18c3 0 3-6 6-6s3 4 6 4 3-8 4-10"/><circle cx="4" cy="18" r="1.6" fill="currentColor" stroke="none"/><circle cx="20" cy="6" r="1.6" fill="currentColor" stroke="none"/></svg>',
 'em': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
}


def links_page():
    soc = (f'<a class="ic" href="{S["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{ICON["ig"]}</a>'
           f'<a class="ic tt" href="{S["tiktok"]}" target="_blank" rel="noopener" aria-label="TikTok"><img src="img/ic-tiktok.png" alt=""></a>'
           f'<a class="ic" href="mailto:{S["email"]}" aria-label="E-mail">{ICON["em"]}</a>'
           f'<a class="ic sv" href="{S["strava"]}" target="_blank" rel="noopener" aria-label="Strava"><img src="img/ic-strava.png" alt=""><img class="w" src="img/ic-strava-word.png" alt="Strava"></a>')
    DESC = {'Viggi': 'Óculos com lente polarizada UV400', 'Hound Running': 'Camisetas, regatas e shorts de corrida', 'Dobro': 'Suplementação esportiva à base de plantas', 'Correndo em Foco': 'Suas fotos de prova com desconto'}
    cup = ''
    for b in sorted(D['brands'], key=lambda b: ['Viggi', 'Hound Running', 'Dobro', 'Correndo em Foco'].index(b['name'])):
        sm = ' class="sm"' if len(b['code']) > 16 else ''
        cup += (f'<div class="lk-c"><a class="lk-row" href="{b["url"]}" target="_blank" rel="noopener">{logo(b["logo"])}<p class="lk-seg">{e(DESC.get(b["name"], b["segment"]))}</p></a>'
                f'<div class="lk-cb"><code{sm}>{e(b["code"])}</code><span>{e(b["off"])}</span><button class="copy" data-code="{e(b["code"])}">Copiar</button>'
                f'<a class="lk-go" href="{b["url"]}" target="_blank" rel="noopener" aria-label="Ir para a loja {e(b["name"])}">Loja ↗</a></div></div>')
    TEAM = {'Levitare': ('Pilates e fisioterapia', 'Fala que veio pelo FALA DELE, CORREDOR!: 5% OFF na fisio e na 1ª mensalidade de Pilates'),
            'Hope': ('Assessoria esportiva', 'Minha assessoria de corrida')}
    for t in D['team']:
        seg, txt = TEAM.get(t['name'], (t['segment'], ''))
        cup += f'<a class="lk-c lk-t" href="{t["url"]}" target="_blank" rel="noopener"><span class="lk-row">{logo(t["logo"])}<p class="lk-seg">{e(seg)}</p></span>{f"<small>{e(txt)}</small>" if t["name"]=="Levitare" else ""}<i>↗</i></a>'
    covers = {'Tiro': 'pl-tiro', 'Regenerativo': 'pl-regenerativo', 'Fartlek Rock': 'pl-fartlek-rock', 'Academia': 'pl-academia', 'Com a Amora': 'pl-amora'}
    pls = ''
    for i, p in enumerate(D['playlists']['training'] + D['playlists']['mine']):
        c = covers.get(p['name'])
        art = img(c, 'Capa da playlist ' + p['name']) if c else f'<div class="lk-cv c{i % 3}">{e(p["name"])}</div>'
        pls += f'<a class="lk-pl" href="https://open.spotify.com/playlist/{p["id"]}" target="_blank" rel="noopener">{art}<b>{e(p["name"])}</b></a>'
    eq = ''.join(f'<a class="lk-eq" href="{x["url"]}" target="_blank" rel="noopener"><span class="lk-eqi">{img(x["img"], x["brand"] + " " + x["model"])}</span><small>{e(x["brand"])}</small><b>{e(x["model"])}</b></a>' for x in D['shoes'] + D['electronics'])
    recent = [(x['url'], x['img'], 'Diário do 21', x['title']) for x in D['diaryEps']] + [(p['url'], p['img'], p['type'], p['title']) for p in sorted(D['posts'], key=lambda p: (p['date'][3:], p['date'][:2]), reverse=True)]
    ct = ''.join(f'<a class="lk-ct" href="{u}" target="_blank" rel="noopener">{img(im, t)}<span><small>{e(k)}</small>{e(t)}</span></a>' for u, im, k, t in recent[:6])
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Links · FALA DELE, CORREDOR!</title><meta name="description" content="Cupons, Strava, playlists e tudo do FALA DELE, CORREDOR! num lugar só.">
<meta property="og:title" content="Links · FALA DELE, CORREDOR!"><meta property="og:image" content="{S['url']}/img/links-hero.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="site.css"><link rel="stylesheet" href="links.css"></head>
<body class="lk-body"><main class="lk-wrap">
<header class="lk-hero">{img("links-hero", "Jorge comemorando durante uma prova", eager=True)}</header>
<div class="lk-id"><span class="mono">FDC</span><span class="word">Fala dele,<br><span>corredor!</span></span></div>
<p class="lk-bio">Jorge Henrique · Corredor amador · RJ · Do zero ao sonho dos 21K</p>
<nav class="lk-soc" aria-label="Redes">{soc}</nav>
<div class="lk-top"><a class="lk-site" href="index.html"><span>Conhecer o site completo</span><b>→</b></a><a class="lk-mk" href="marcas.html"><span>Mídia kit<small>para marcas</small></span><b>→</b></a></div>
<h2 class="lk-h">Parceiros e cupons</h2>{cup}
<h2 class="lk-h">Tênis e equipamentos</h2><div class="lk-hx"><button class="lk-ar p" data-rail="r-eq" data-dir="-1" aria-label="Anterior">←</button><div class="lk-rail" id="r-eq">{eq}</div><button class="lk-ar n" data-rail="r-eq" data-dir="1" aria-label="Próximo">→</button></div>
<h2 class="lk-h">Playlists no Spotify</h2><div class="lk-hx"><button class="lk-ar p" data-rail="r-pl" data-dir="-1" aria-label="Anterior">←</button><div class="lk-rail" id="r-pl">{pls}</div><button class="lk-ar n" data-rail="r-pl" data-dir="1" aria-label="Próximo">→</button></div>
<h2 class="lk-h">Últimos conteúdos</h2><div class="lk-hx"><button class="lk-ar p" data-rail="r-ct" data-dir="-1" aria-label="Anterior">←</button><div class="lk-rail" id="r-ct">{ct}</div><button class="lk-ar n" data-rail="r-ct" data-dir="1" aria-label="Próximo">→</button></div>
<p class="lk-foot">Posts com parceiros são publicidade.</p></main>
<script src="site.js" defer></script><script defer src="/_vercel/insights/script.js"></script></body></html>'''
