#!/usr/bin/env python3
"""Gera o site estático da We Rec (versão cópia) na pasta site/.

Uso: python3 build.py
As imagens ainda apontam para o CDN da GoDaddy (provisório). Quando chegarem
as fotos originais, troque IMG_BASE por "/img/" e coloque os arquivos em site/img/.
"""
from pathlib import Path
from urllib.parse import quote
import html

OUT = Path(__file__).parent / "site"
IMG_BASE = "https://img1.wsimg.com/isteam/ip/589a1e5b-85e1-403a-ad89-d6f9074b5c59/"

# ---- Contato (preencher) -------------------------------------------------
WHATSAPP = "5511911805874"  # só números, com 55 + DDD
EMAIL = ""             # ex.: "contato@werec.com.br"
INSTAGRAM = "https://www.instagram.com/we.rec/"
YOUTUBE = "https://www.youtube.com/channel/UCTkXJdshVRmsmco6jXX0DkQ"
SITE_URL = "https://werec.com.br"
DESC = ("Nós contamos a história de seu produto ou serviço através de fotos e vídeos "
        "para redes sociais. Mais de 20 anos de experiência em marketing digital.")


def img(name, w=None):
    url = IMG_BASE + quote(name)
    return f"{url}/:/rs=w:{w}" if w else url


def e(s):
    return html.escape(s, quote=True)


LOGO = "Foto de Fabiana Deziderio (4).jpg"

NAV = [
    ("Home", "/", None),
    ("O que fazemos", None, [("Nossos serviços", "/nossos-servicos/"), ("Trabalhos", "/trabalhos/")]),
    ("Quem somos", None, [("Conheça", "/conheca/"), ("Vídeos", "/videos/")]),
    ("Vídeos", "/videos/", None),
    ("Fotos", None, [("Eventos", "/eventos/"), ("Imagens profissionais", "/imagens-profissionais/"),
                     ("Fotos para iFood", "/fotos-para-ifood/"),
                     ("Fotos para Mercado Livre", "/fotos-para-mercado-livre/")]),
]

ICON_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 3.1a6.7 6.7 0 1 0 0 13.4 6.7 6.7 0 0 0 0-13.4zm0 11a4.3 4.3 0 1 1 0-8.6 4.3 4.3 0 0 1 0 8.6zm6.9-11.3a1.6 1.6 0 1 1-3.2 0 1.6 1.6 0 0 1 3.2 0z"/></svg>'
ICON_YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.7 17.9L0 24l6.3-1.6A11.8 11.8 0 0 0 24 12c0-3.2-1.2-6.1-3.6-8.4z"/></svg>'


def nav_html(current):
    items = []
    for label, href, sub in NAV:
        if sub:
            cur_attr = ' aria-current="page"'
            links = "".join(f'<li><a href="{h}"{cur_attr if h == current else ""}>{e(l)}</a></li>' for l, h in sub)
            items.append(f'<li class="has-sub"><button type="button" aria-expanded="false">{e(label)}<span class="caret" aria-hidden="true"></span></button><ul class="sub">{links}</ul></li>')
        else:
            cur = ' aria-current="page"' if href == current else ""
            items.append(f'<li><a href="{href}"{cur}>{e(label)}</a></li>')
    return "".join(items)


def contact_links():
    out = []
    if WHATSAPP:
        out.append(f'<a class="btn" href="https://wa.me/{WHATSAPP}?text={quote("Olá! Vim pelo site da We Rec.")}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp</span></a>')
    if EMAIL:
        out.append(f'<a class="btn btn-ghost" href="mailto:{EMAIL}">{e(EMAIL)}</a>')
    out.append(f'<a class="btn btn-ghost" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}<span>@we.rec</span></a>')
    return "".join(out)


def page(path, title, body, current, description=DESC):
    full_title = "We Rec – Fotos e vídeos para redes sociais" if path == "/" else f"{title} | We Rec"
    wa_float = (f'<a class="wa-float" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="Fale pelo WhatsApp">{ICON_WA}</a>'
                if WHATSAPP else "")
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:image" content="{img('_MG_4796.jpg', 1200)}">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://img1.wsimg.com">
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600&family=Playfair+Display:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
  <a class="logo" href="/" aria-label="We Rec – página inicial"><img src="/img/logo-werec.png" alt="We Rec" width="150" height="138"></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav aria-label="Principal"><ul id="menu" class="menu">{nav_html(current)}</ul></nav>
</header>
<main id="conteudo">
{body}
</main>
<footer class="site-footer">
  <p class="eyebrow">Siga-nos</p>
  <div class="social">
    <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a>
    <a href="{YOUTUBE}" target="_blank" rel="noopener" aria-label="YouTube">{ICON_YT}</a>
  </div>
  <p class="copy">© 2026 We Rec – todos os direitos reservados.</p>
</footer>
{wa_float}
<div class="lightbox" hidden><button class="lb-close" type="button" aria-label="Fechar">×</button><button class="lb-prev" type="button" aria-label="Anterior">‹</button><img alt=""><button class="lb-next" type="button" aria-label="Próxima">›</button></div>
<script src="/assets/main.js" defer></script>
</body>
</html>
"""
    target = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc, encoding="utf-8")


def gallery(names, alt):
    items = "".join(
        f'<a class="g-item" href="{img(n, 1600)}" data-full="{img(n, 1600)}"><img src="{img(n, 600)}" alt="{e(alt)}" loading="lazy" decoding="async"></a>'
        for n in names)
    return f'<div class="gallery">{items}</div>'


def section(title, inner, cls="", eyebrow=None):
    eb = f'<p class="eyebrow">{e(eyebrow)}</p>' if eyebrow else ""
    h = f'<h2>{e(title)}</h2>' if title else ""
    return f'<section class="section {cls}"><div class="wrap">{eb}{h}{inner}</div></section>'


def contact_section():
    return section("Fale com a gente!", f'<p class="lead">Se você tem dúvida ou interesse em fotos e vídeos para redes sociais, é só chamar!</p><div class="actions">{contact_links()}</div>', "alt center", "Contato")


def yt(video_id, title):
    return (f'<button class="yt" type="button" data-id="{video_id}" aria-label="Assistir: {e(title)}" '
            f'style="background-image:url(https://i.ytimg.com/vi/{video_id}/hqdefault.jpg)"><span class="play" aria-hidden="true"></span></button>')


# ---- Dados -------------------------------------------------------------------
PROFISSIONAIS_HOME = "_MG_7150.jpg _MG_4884.jpg _MG_4159.jpg _MG_6569.jpg _MG_7405.jpg _MG_4489.jpg _MG_7329.jpg _MG_4527.jpg _MG_0325corrigita.jpg _MG_0121.JPG _MG_6138.jpg _MG_2941.jpg _MG_2830.jpg _MG_9111.jpg _MG_4223.jpg _MG_7667.jpg _MG_9650.jpg _MG_9204.jpg _MG_2912.jpg _MG_7154a.jpg _MG_2293.jpg _MG_9349.jpg _MG_6117.jpg _MG_7084.jpg _MG_7263.jpg _MG_4724.jpg _MG_2885.jpg".split()
PRODUTOS_HOME = ["_MG_5561.jpg", "_MG_4970.jpg", "_MG_9588.jpg", "_MG_3152.jpg", "_MG_9438.JPG", "_MG_4435.jpg",
                 "02_ZZ_15_09_2020_pingouin.jpg", "Universo mix.jpg", "Acerola.jpg", "_MG_9116.jpg", "_MG_9094.JPG",
                 "Tomie 3380 c 1604.jpg", "_MG_7513.jpg", "Maracuja close.jpg", "_MG_9560.jpg", "Framboesa close.jpg",
                 "_MG_2887.jpg", "_MG_9110.JPG", "_MG_0889.JPG", "APROVADA2.jpg", "_MG_0019.jpg", "_MG_9555-0001.jpg",
                 "_MG_5218.jpg", "_MG_0008.jpg", "_MG_9441.JPG", "Sex on the beach com grenadine de frutas verme.jpg",
                 "_MG_0005.jpg"]
SUB_HOME = ["G0121478 copiar.jpg", "DSC01888 copy.jpg", "IMG_0468.jpg",
            "21122342_1468330266538188_3059611596049553635_.jpg", "IMG_4431.jpg", "IMG_0463.jpg", "IMG_6183.jpg",
            "IMG_6280-2.jpg", "DSC01297 copy.jpg", "IMG_0393.jpg", "G0141544 copiar.jpg",
            "21083343_1468330609871487_4841020723522448020_.jpg", "IMG_0424.jpg", "IMG_4025.jpg", "IMG_4011.jpg",
            "IMG_3972.jpg"]
CLIENTES = ["Hasbro_4c_no_R.png", "professional-association-of-diving-instructors.png", "chint.png",
            "301366805_470485545091745_7784845043870510549_.jpg", "blob-d582e78.png", "blob-b3613d2.png",
            "cc8cdd5dfd7c8745905c09dd0ea9f98c95801e29.png", "logo.png", "Captura de tela 2023-11-06 160010.png",
            "LOGO 2022 B.webp", "Imagem6.webp", "Branco.png", "unnamed.png", "logo-boxit_site.png", "Logo.png",
            "GFA2.png", "logo pingouin.png", "logo_univida.png", "EnterpriseAD_Marca02 copiar.png",
            "logo-sidearea.webp", "Triangulo PNG.png", "hammer-logo.png",
            "Tel&Com_NovaMarca_Opcional_Positivo_RGB_Colori.png", "LOGO ADRENALINA MERGULHO-1.png",
            "Logo meire transparente.png"]
LOGOS_BRANCOS = {"Branco.png"}
DEPOIMENTOS = [
    ("@sociedadedeadvogadas", "Trabalhar com a Werec é uma experiência verdadeiramente humana e excepcional! A empresa se destaca ao compreender profundamente as necessidades exclusivas de cada cliente. Com uma abordagem que valoriza o toque humano, a Werec une criatividade ilimitada, uma equipe altamente qualificada e análises de dados inteligentes para entregar resultados que ressoam com as pessoas. Além disso, cultivam relacionamentos de longo prazo, tornando-os a escolha ideal para uma publicidade genuinamente conectada com o público."),
    ("@priscilaagapito", "Equipe afinada, eficiente e assertiva. Com eles, missão dada é missão cumprida. As fotos mais bonitas que eu já tive na vida, momentos preciosos registrados, na velocidade da luz como a gente gosta. Poder compartilhar em tempo real, as fotos profissionais é um diferencial espetacular. Porém, muito mais que fotos, eles te prestam uma assessoria completa e multidisciplinar para redes sociais, vídeos institucionais e muito mais. Sou muito fã... e agora, viciada."),
    ("@boxitbrasil", "Sabemos que no mercado é difícil encontrar empresas e profissionais que entendem o que buscamos e transformam este entendimento em conteúdo de forma objetiva e ao mesmo tempo de forma cativante. Os profissionais da We Rec fazem este trabalho de forma única, além de serem extremamente sérios e preocupados em entregar o trabalho com muita qualidade e com pontualidade."),
    ("@claudia_frihauf", "Adoro o trabalho deles. São criativos, engraçados e o principal: fazem com amor."),
    ("@meirepinheiroo", "Trabalhar com o pessoal da We Rec é a certeza de receber a melhor imagem e a mais criativa e atualizada postagem. É muito confortável entregar a nossa imagem pessoal e profissional para pessoas comprometidas e antenadas com tudo de novo que está acontecendo no mercado. Linguagem moderna e fotos incríveis. Isso é o que mais me fascina. Sou fã incondicional."),
]
VIDEO_BASE = IMG_BASE + "video/"
VIDEOS = [
    ("🌊✨ Uma aventura nas profundezas do paraíso!Ho.mp4", "019f14e3-633b-4ebc-9602-b1203b8a40c3"),
    ("Quem já esteve em Veneza se surpreende-bbea30e.mp4", "1068fbcb-3fac-4053-b05e-d0e184d4df07"),
    ("Design sem nome (31).mp4", "5c401ca5-c623-48e3-bfea-826090e1d636"),
    ("Mergulhar no C-53 foi como viajar no tempo! Um.mp4", "2ea2d835-d21d-484b-b768-0d2e5eed3f15"),
    ("Design sem nome (33).mp4", "fb177b98-5f52-47e2-960b-2c5c8a4b1b03"),
    ("Design sem nome (27).mp4", "f9bd6d4a-6a26-46c3-8348-668f3bf37aa1"),
    ("Design sem nome (21).mp4", "44afe93f-69f6-4e88-b298-53fecbd06bae"),
    ("Design sem nome (34).mp4", "89c14a60-bab9-491b-948c-af4b4a5096dd"),
    ("Receita de aspargos La Vie Gourmet com bacon T.mp4", "c3fa0748-5aef-4560-bd99-5f8d8395869a"),
    ("Ideias nascem do desejo de irmos mais fundo. E.mp4", "7becfee7-466b-47a2-a725-956a2a2d63e2"),
    ("👀 Manual Completo no Youtube Isso mesmo Cress.mp4", "e1c67dad-d3c5-4f1b-9265-74b552d206bb"),
    ("Cópia de Sem nome (9).mp4", "188e0996-b013-48c3-a485-bf55fb47b2e7"),
    ("O Naufrágio do Pinguino, um graneleiro panamen.mp4", "d4911bdc-14db-41fc-a633-9ec4bb527b32"),
    ("Sem palavras!!!#polvo #mergulho #scuba #vidama.mp4", "e7ec8891-866e-4f43-8006-77fc0853d6df"),
]
GALERIAS = {
    "/eventos/": ("Eventos", "Registramos seu evento em fotos e vídeos e entregamos parte do material enquanto tudo acontece.",
                  "_MG_5310.jpg _MG_2879.jpg _MG_5711.jpg _MG_5393.jpg _MG_5585.jpg _MG_5364.jpg _MG_5861.jpg".split()),
    "/imagens-profissionais/": ("Imagens profissionais", "Retratos e fotos para a presença online de profissionais e empresas.",
                                "_MG_4505.jpg _MG_9776.jpg _MG_7667-cc0bf67.jpg _MG_7171.jpg _MG_7214.jpg _MG_4662.jpg _MG_9733.jpg _MG_4148.jpg _MG_9794.jpg _MG_4260.jpg _MG_7144.jpg _MG_7148.jpg _MG_6608.jpg".split()),
    "/fotos-para-ifood/": ("Fotos para iFood", "Fotos de pratos que dão vontade de pedir.",
                           "_MG_3149.jpg _MG_5217.jpg _MG_3125.jpg _MG_3132.jpg _MG_3205.jpg _MG_3182.jpg _MG_5582.jpg _MG_3185.jpg _MG_3258.jpg _MG_5533.jpg _MG_3230.jpg _MG_3163.jpg _MG_5591.jpg _MG_3242.jpg _MG_3281.jpg".split()),
    "/fotos-para-mercado-livre/": ("Fotos para Mercado Livre", "Fotos de produto prontas para marketplaces.",
                                   ["conjunto 01 d.jpg", "Colher 02.jpg", "_MG_8159.jpg", "Cogumelo 06.jpg", "_MG_8168.jpg",
                                    "Kit cubo 01.jpg", "Cogumelo 01.jpg", "Escorredor de arroz 03.jpg", "_MG_8157.jpg",
                                    "conjunto 01 a.jpg", "Kit cubo 02.jpg", "Escorredor de arroz 01.jpg", "Cogumelo 04.jpg",
                                    "Kit cubo 03.jpg", "conjunto 01 b.jpg", "Escorredor de arroz 02.jpg"]),
}


def build():
    # Home --------------------------------------------------------------
    hero = f'''<section class="hero"><div class="hero-img"><img src="{img('_MG_4796.jpg', 1400)}" alt="Profissional sorrindo em frente ao notebook" fetchpriority="high"></div>
<div class="hero-text"><p class="eyebrow">Você precisa?</p><h1>Tudo o que é importante pra você em fotos e vídeos para redes sociais</h1><p class="tag">A We Rec faz!</p></div></section>'''
    sobre = section(None, f'''<div class="cards">
<article class="card"><img src="{img('Sobremesa de Frutas vermelhas (6).jpg', 800)}" alt="Sobremesa de frutas vermelhas" loading="lazy"><h3>Criamos conteúdo em texto e imagem</h3><p>O que você quer contar para o seu cliente? A We Rec está pronta para lhe ajudar a criar os melhores conteúdos através de consultoria de marketing digital.</p></article>
<article class="card"><img src="{img('Emy_ensaio01_ (97) (2).jpg', 800)}" alt="Ensaio fotográfico" loading="lazy"><h3>Tudo com o seu jeito</h3><p>A We Rec acredita na autenticidade. Por isso, nosso trabalho é buscar a essência de cada um através de fotos e vídeos para redes sociais.</p></article>
</div>''', "", "Sobre nós")
    insta = section("Instagram", f'<p class="lead">Acompanhe os bastidores e os trabalhos mais recentes.</p><div class="actions"><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}<span>Seguir @we.rec</span></a></div>', "alt center")
    dep = "".join(f'<figure class="quote"><blockquote>{e(t)}</blockquote><figcaption>{e(a)}</figcaption></figure>' for a, t in DEPOIMENTOS)
    logos = "".join(f'<li{" class=dark" if n in LOGOS_BRANCOS else ""}><img src="{img(n, 300)}" alt="Logo de cliente" loading="lazy"></li>' for n in CLIENTES)
    home = (hero + sobre + insta
            + section("Fotos para profissionais", gallery(PROFISSIONAIS_HOME, "Foto para profissionais"))
            + section("Fotos de produtos e serviços", gallery(PRODUTOS_HOME, "Foto de produto"), "alt")
            + section("Fotos subaquáticas", gallery(SUB_HOME, "Foto subaquática"))
            + section("Portfólio em vídeo", f'<div class="video-wrap">{yt("MQI0w9ML82Y", "Portfólio em vídeo We Rec")}</div>', "alt center")
            + section("O que nossos clientes falam", f'<div class="quotes">{dep}</div>')
            + section("Clientes", f'<ul class="logos">{logos}</ul>', "alt center")
            + contact_section())
    page("/", "Home", home, "/")

    # Serviços ------------------------------------------------------------
    passos = ["Em conjunto com o cliente, descobrimos os diferenciais que podem ser trabalhados nas plataformas digitais.",
              "Unimos tendências do marketing digital com a experiência de mais de 25 anos em comunicação online.",
              "Entendemos as expectativas dos clientes e as traduzimos através de conteúdo.",
              "Produzimos fotos e vídeos de alta qualidade, mas sempre com olhos para a verdade dos produtos e serviços. Sabemos que o público online quer autenticidade.",
              "Criamos um cronograma de postagens de acordo com a necessidade de cada cliente.",
              "Fazemos acompanhamentos das métricas para entender os aprendizados e para aprimorar a comunicação."]
    mais = [("Divulgação de eventos", "Registramos seu evento através de fotos e vídeos e fazemos parte das entregas enquanto está tudo rolando para que seja possível ter conteúdo para as redes sociais.", "WhatsApp Image 2021-09-29 at 18.26.03.jpeg"),
            ("Banco de imagens", "Criamos banco de imagens de produtos, serviços e profissionais para que seja possível trabalhar as redes sociais e plataformas de venda com conteúdo de qualidade.", "_MG_3152.jpg"),
            ("Produção / edição de vídeo", "Produzimos e editamos vídeos para produtos, serviços e profissionais. Seja no formato vertical ou horizontal, versões longas ou curtas.", "blob-cba3531.png"),
            ("Banco de foto e vídeo debaixo d'água", "Somos mergulhadores e contamos com um banco de imagens em foto e vídeo sub, além da possibilidade de registros de cenas subaquáticas.", "DSC01888 copy.jpg"),
            ("Curso Adobe Premiere para vídeo sub", "Rhodnei Pedroso ensina como editar vídeos de mergulho nesse software cheio de recursos.", None),
            ("Treinamento de equipe para uso das redes", "Conte com a gente para deixar a sua equipe preparada para usar as redes sociais.", None)]
    steps = "".join(f"<li>{e(p)}</li>" for p in passos)
    cards = "".join(
        f'<article class="card">{f"<img src={chr(34)}{img(i, 800)}{chr(34)} alt={chr(34)}{e(t)}{chr(34)} loading={chr(34)}lazy{chr(34)}>" if i else ""}<h3>{e(t)}</h3><p>{e(d)}</p></article>'
        for t, d, i in mais)
    serv = (f'<section class="page-head"><div class="wrap"><p class="eyebrow">Conteúdo digital</p><h1>Ajudamos você na criação de conteúdo para as redes sociais</h1><p class="lead">Criamos conteúdo para produtos, serviços e para a construção de presença online de pessoas e empresas.</p></div></section>'
            + section("Como trabalhamos", f'<ol class="steps">{steps}</ol><p class="lead">Sabemos como é importante empreendedores encontrarem empresas parceiras, que conheçam as dores de desenvolvimento de negócios e expectativas de maiores faturamentos, e estamos aqui para ajudá-lo da melhor forma.</p>')
            + section("O que mais fazemos", f'<div class="cards three">{cards}</div>', "alt")
            + contact_section())
    page("/nossos-servicos/", "Nossos serviços", serv, "/nossos-servicos/",
         "Criação de conteúdo, fotos e vídeos para redes sociais, eventos, banco de imagens e treinamento de equipes.")

    # Trabalhos -------------------------------------------------------------
    trab = (f'<section class="page-head"><div class="wrap"><h1>Trabalhos</h1><p class="lead">Nossos trabalhos mais recentes estão no Instagram.</p><div class="actions"><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}<span>Ver no Instagram</span></a></div></div></section>'
            + section("Alguns projetos", gallery(PRODUTOS_HOME[:8] + PROFISSIONAIS_HOME[:8], "Trabalho We Rec"), "alt")
            + contact_section())
    page("/trabalhos/", "Trabalhos", trab, "/trabalhos/")

    # Conheça -----------------------------------------------------------------
    conheca = (f'''<section class="page-head"><div class="wrap"><p class="eyebrow">Quem somos</p><h1>Conheça a We Rec</h1></div></section>
<section class="section"><div class="wrap duo"><img src="{img('_MG_2619.JPG', 1200)}" alt="Fabiana Deziderio e Rhodnei Pedroso" loading="lazy">
<div><h2>Fabiana Deziderio</h2><p>Formada em publicidade e propaganda, Fabiana trabalha com comunicação há mais de 25 anos e pegou o início da internet no Brasil. Criou diversos projetos de site e conteúdos online como o primeiro vlog materno brasileiro do YouTube – Conversa de Mãe – parceiro do site bebe.com. Autora do livro "A nem tão gloriosa vida de Glória", Fabi passou por diferentes áreas da comunicação como e-commerce, negócios, assessoria de imprensa e marketing direto.</p>
<h2>Rhodnei Pedroso</h2><p>Rhodnei é formado em fotografia e conta com mais de 15 anos de experiência. Premiado dentro e fora do Brasil, o profissional registrou imagens e vídeos que ganharam o mundo e que são veiculados nos Estados Unidos, Itália, Japão, México, China, entre outros. Tem fotos publicadas na Vogue e na National Geographic e prêmios de imagem subaquática.</p></div></div></section>'''
               + contact_section())
    page("/conheca/", "Conheça", conheca, "/conheca/",
         "Fabiana Deziderio e Rhodnei Pedroso: mais de 25 anos em comunicação e fotografia premiada.")

    # Vídeos --------------------------------------------------------------------
    vids = "".join(
        f'<div class="v-item"><video controls preload="none" playsinline poster="{IMG_BASE}thumbnails/thumbnail-{t}.png" src="{VIDEO_BASE}{quote(f)}"></video></div>'
        for f, t in VIDEOS)
    videos = (f'<section class="page-head"><div class="wrap"><h1>Vídeos</h1></div></section>'
              + section(None, f'<div class="video-wrap">{yt("MQI0w9ML82Y", "Portfólio em vídeo We Rec")}</div><div class="videos">{vids}</div>')
              + contact_section())
    page("/videos/", "Vídeos", videos, "/videos/")

    # Galerias -------------------------------------------------------------------
    for path, (title, intro, names) in GALERIAS.items():
        body = (f'<section class="page-head"><div class="wrap"><p class="eyebrow">Fotos</p><h1>{e(title)}</h1><p class="lead">{e(intro)}</p></div></section>'
                + section(None, gallery(names, title)) + contact_section())
        page(path, title, body, path)

    # Extras --------------------------------------------------------------------
    page("/404/", "Página não encontrada",
         section("Página não encontrada", '<p class="lead">O endereço mudou ou não existe.</p><div class="actions"><a class="btn" href="/">Voltar para a home</a></div>', "center"), "")
    (OUT / "404.html").write_text((OUT / "404" / "index.html").read_text(encoding="utf-8"), encoding="utf-8")
    (OUT / "404" / "index.html").unlink()
    (OUT / "404").rmdir()
    urls = ["/", "/nossos-servicos/", "/trabalhos/", "/conheca/", "/videos/", *GALERIAS]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    # Redireciona os endereços antigos da GoDaddy (com acento) para os novos.
    (OUT / "_redirects").write_text(
        "/home / 301\n/nossos-servi%C3%A7os /nossos-servicos/ 301\n/conhe%C3%A7a /conheca/ 301\n"
        "/v%C3%ADdeos /videos/ 301\n", encoding="utf-8")


if __name__ == "__main__":
    build()
    print("Site gerado em", OUT)
