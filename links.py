# ======== Página de links (substitui o Linktree) ========
def links_page():
    def item(url, title, sub='', ext=True, cls=''):
        t = ' target="_blank" rel="noopener"' if ext else ''
        s = f'<small>{e(sub)}</small>' if sub else ''
        return f'<a class="lk {cls}" href="{url}"{t}><span><b>{e(title)}</b>{s}</span><i>→</i></a>'
    cup = ''
    for b in D['brands']:
        cup += (f'<div class="lk-c">{logo(b["logo"])}<div class="lk-ci"><b>{e(b["name"])}</b><small>{e(b["segment"])}</small></div>'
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
<header class="lk-hd"><div class="lk-av">{img("g-reserva", "Jorge correndo")}</div>
<p class="lk-name">FALA DELE,<br><span>CORREDOR!</span></p><p class="lk-bio">Amador pra amador · Rio de Janeiro<br>Do zero ao sonho dos 21K</p>
<div class="lk-soc"><a href="{S['instagram']}" target="_blank" rel="noopener">Instagram</a><a href="{S['tiktok']}" target="_blank" rel="noopener">TikTok</a><a href="{S['strava']}" target="_blank" rel="noopener">Strava</a></div></header>
<h2 class="lk-h">Meus cupons</h2>{cup}
{item(lev["url"], "Levitare · Pilates e fisio", "Fala que veio pelo FALA DELE, CORREDOR!: 5% na fisio e na 1ª mensalidade") if lev else ""}
<h2 class="lk-h">Treino</h2>
{item(S['strava'], "Me segue no Strava", "Todos os meus treinos")}
{item("index.html#playlist", "Minhas playlists de treino", "Longão, tiro, regenerativo e mais", ext=False)}
{item(hope["url"], "Minha assessoria: Hope", "Performance Run") if hope else ""}
<h2 class="lk-h">Conteúdo</h2>
{item("diario.html", "Diário do 21", "A volta da lesão até a Meia do Rio", ext=False)}
{item("marcas.html", "Para marcas: mídia kit", "Quer ser meu parceiro?", ext=False)}
<a class="lk-site" href="index.html"><span>Conhecer o site completo</span><i>→</i></a>
<p class="lk-foot">Posts com parceiros são publicidade.</p></main>
<script src="site.js" defer></script></body></html>'''
    return body
