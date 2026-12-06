# ======== Página de links (substitui o Linktree) ========
def links_page():
    def item(url, title, sub='', ext=True, cls=''):
        t = ' target="_blank" rel="noopener"' if ext else ''
        s = f'<small>{e(sub)}</small>' if sub else ''
        return f'<a class="lk {cls}" href="{url}"{t}><span><b>{e(title)}</b>{s}</span><i>→</i></a>'
    cup = ''
    DESC={'Viggi':'Óculos com lente polarizada UV400','Hound Running':'Camisetas, regatas e shorts de corrida','Dobro':'Suplementação esportiva à base de plantas'}
    for b in sorted(D['brands'], key=lambda b: ['Viggi','Hound Running','Dobro'].index(b['name'])):
        cup += (f'<div class="lk-c">{logo(b["logo"])}<div class="lk-ci"><b>{e(b["name"])}</b><small>{e(DESC.get(b["name"], b["segment"]))}</small></div>'
                f'<div class="lk-cb"><code{" class=sm" if len(b["code"])>16 else ""}>{e(b["code"])}</code><span>{e(b["off"])}</span><button class="copy" data-code="{e(b["code"])}">Copiar</button></div>'
                f'<a class="lk-go" href="{b["url"]}" target="_blank" rel="noopener">Comprar na {e(b["name"])} →</a></div>')
    lev = next((t for t in D['team'] if t['name'] == 'Levitare'), None)
    hope = next((t for t in D['team'] if t['name'] == 'Hope'), None)
    body = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Links · FALA DELE, CORREDOR!</title><meta name="description" content="Cupons, Strava, playlists e tudo do FALA DELE, CORREDOR! num lugar só.">
<meta property="og:title" content="Links · FALA DELE, CORREDOR!"><meta property="og:image" content="{S['url']}/img/hero-strip.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="site.css"><link rel="stylesheet" href="links.css"></head>
<body class="lk-body"><main class="lk-wrap">
<header class="lk-hd"><div class="lk-av">{img("links-avatar", "Jorge comemorando em prova")}</div>
<p class="lk-name">FALA DELE,<br><span>CORREDOR!</span></p><p class="lk-bio">Jorge Henrique · Corredor amador · RJ<br>Do zero ao sonho dos 21K</p>
<div class="lk-soc"><a href="{S['instagram']}" target="_blank" rel="noopener">Instagram</a><a href="{S['tiktok']}" target="_blank" rel="noopener">TikTok</a><a href="{S['strava']}" target="_blank" rel="noopener">Strava</a><a href="mailto:{S['email']}">E-mail</a></div></header>
<div class="lk-top"><a class="lk-site" href="index.html"><span>Conhecer o site completo</span><i>→</i></a><a class="lk-mk" href="marcas.html"><span>Mídia kit<small>para marcas</small></span><i>→</i></a></div>
<h2 class="lk-h">Parceiros e cupons</h2>{cup}
{item(lev["url"], "Levitare · Pilates e fisio", "Fala que veio pelo FALA DELE, CORREDOR!: 5% OFF na fisio e na 1ª mensalidade") if lev else ""}
{item(hope["url"], "Hope · Assessoria esportiva", "Minha assessoria de corrida") if hope else ""}
<h2 class="lk-h">Treino</h2>
{item(S['strava'], "Me segue no Strava", "Todos os meus treinos")}
{item("index.html#playlist", "Minhas playlists no Spotify", "Treino e fora do treino", ext=False)}
<p class="lk-foot">Posts com parceiros são publicidade.</p></main>
<script src="site.js" defer></script></body></html>'''
    return body
