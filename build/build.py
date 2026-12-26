"""Bouwt index.html, en/index.html en de/index.html uit één sjabloon.

Gebruik:  python3 build/build.py
Teksten staan per taal in build/content.py.

Proefversie met relatieve paden:
          python3 build/build.py --proef <map>
"""
import html
from urllib.parse import quote
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import CONTACT, LANGS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.joszegers.nl"
LETTERS = "ABCDEFGHI"


def typo(x):
    """Rechte apostrof binnen een woord wordt een echte: d'r -> d’r, regio's -> regio’s."""
    if isinstance(x, str):
        return x if x.startswith("http") else re.sub(r"(?<=\w)'(?=\w)", "’", x)
    if isinstance(x, dict):
        return {k: typo(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(typo(v) for v in x)
    return x


def img(name, widths, w, h, alt, sizes, eager=False):
    srcset = ", ".join(f"/img/{name}-{x}.webp {x}w" for x in widths)
    src = f"/img/{name}-{widths[0]}.webp"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" {load} alt="{html.escape(alt)}">')


FULL = "(max-width: 860px) 100vw, "
PHOTOS = {
    "fbw": ("fbw-dirigeren", [700, 1170], 1170, 1462, FULL + "34vw"),
    "kso": ("kso-applaus", [800, 1400], 1400, 1230, FULL + "34vw"),
    "repetitie": ("repetitie", [800, 1280], 1280, 854, FULL + "34vw"),
    "portret": ("portret", [800, 1280], 1280, 859, "(max-width: 860px) 150vw, 45vw"),
    "pixie": ("pixie-dust-studio", [700, 1280], 1280, 960, FULL + "34vw"),
    "podium": ("podium", [800, 1280], 1280, 854, FULL + "72vw"),
    "zw": ("portret-zw", [700, 1279], 1279, 1279, FULL + "26vw"),
}


def photo(key, alt, caption=None, cls=""):
    name, widths, w, h, sizes = PHOTOS[key]
    cap = f"\n              <figcaption>{caption}</figcaption>" if caption else ""
    c = f' class="{cls}"' if cls else ""
    return f"<figure{c}>\n              {img(name, widths, w, h, alt, sizes)}{cap}\n            </figure>"


def section(i, sid, title, body, cls=""):
    return f'''
    <section class="part{(' ' + cls) if cls else ''}" id="{sid}" aria-labelledby="h-{sid}">
      <header class="part__head">
        <span class="mark" aria-hidden="true">{LETTERS[i]}</span>
        <h2 id="h-{sid}">{title}</h2>
      </header>
      <div class="part__body">{body}
      </div>
    </section>'''


def paras(items, indent="          "):
    return "".join(f"\n{indent}<p>{p}</p>" for p in items)


def build(code, proef=False):
    t = typo(LANGS[code])
    path = t["path"]
    sec = t["sections"]  # list of (id, title)

    def item(name, meta, text, link=None, side="", cls=""):
        ext = ' rel="noopener"' if link and link[0].startswith("http") else ""
        more = f'\n              <p class="more"><a href="{link[0]}"{ext}>{link[1]}</a></p>' if link else ""
        c = " ".join(x for x in ["item", cls, "" if side else "is-plain"] if x)
        return f'''
          <li class="{c}">
            <div class="item__head">
              <h3>{name}</h3>
              <p class="meta">{meta}</p>
            </div>{side}
            <div class="item__text">{paras(text, "              ")}{more}
            </div>
          </li>'''

    # A: functies
    rows = []
    for e in t["positions"]:
        side = ""
        if e.get("photo"):
            side = "\n            " + photo(e["photo"], e["alt"], e.get("caption"))
        elif e.get("quote"):
            lines = "".join(f"<span>{q}</span> " for q in e["quote"]).strip()
            lang_attr = "" if code == "nl" else ' lang="nl"'
            side = f'''
            <figure class="motto">
              <blockquote{lang_attr}><p>{lines}</p></blockquote>
              <figcaption>{e["quote_note"]}</figcaption>
            </figure>'''
        rows.append(item(e["name"], e["role"], e["text"], e.get("link"), side, e.get("cls", "")))
    s_a = f'\n        <ul class="items">{"".join(rows)}\n        </ul>'

    # B: biografie
    b = t["bio"]
    facts = "".join(f"\n            <div><dt>{y}</dt><dd>{d}</dd></div>" for y, d in b["facts"])
    s_b = f'''
        <p class="lead">{b["lead"]}</p>
        {photo("portret", b["alt"])}
        <div class="bio__text">{paras(b["early"])}
          <h3>{b["munich_title"]}</h3>{paras(b["munich"])}
          <h3>{b["back_title"]}</h3>{paras(b["back"])}
        </div>
        <dl class="facts">{facts}
        </dl>'''

    # C: onderwijs
    o = t["teaching"]
    s_c = f'''
        <p class="lead">{o["lead"]}</p>
        <div class="pair">
          <div>{paras(o["text"], "            ")}
          </div>
          <div>
            <h3>{o["coach_title"]}</h3>
            <p>{o["coach"]}</p>
            <p class="more"><a href="#{sec[-1][0]}">{o["coach_link"]}</a></p>
          </div>
        </div>'''

    # D: Maestro
    m = t["maestro"]
    links = "".join(
        f'\n              <li><a href="{u}" rel="noopener" data-goatcounter-click="joszegers-klik-maestro"><span class="listen__name">{n}</span> <span class="listen__do">{d}</span></a></li>'
        for n, d, u in m["links"])
    s_d = f'''
        <p class="lead">{m["lead"]}</p>
        <div class="pair">
          <div>{paras(m["text"], "            ")}
          </div>
          <div class="listen">
            <p>{m["invite"]}</p>
            <ul>{links}
            </ul>
          </div>
        </div>'''

    # E: Musicalise
    u = t["musicalise"]
    screens = "".join(
        f'''
          <img src="/img/musicalise-{n}-360.webp" srcset="/img/musicalise-{n}-360.webp 360w, /img/musicalise-{n}-600.webp 600w" sizes="(max-width: 680px) 42vw, 15rem" width="600" height="1298" alt="{html.escape(a)}" loading="lazy" decoding="async">'''
        for n, a in zip(("vandaag", "leerpad", "junior"), u["alts"]))
    s_m = f'''
        <p class="lead">{u["lead"]}</p>
        <div class="screens">{screens}
        </div>
        <div class="pair">
          <div>
            <p>{u["what"]}</p>
          </div>
          <div>
            <p>{u["why"]}</p>
          </div>
        </div>
        <div class="go">
          <a class="button" href="https://www.musicalise.nl/" rel="noopener" data-goatcounter-click="joszegers-klik-musicalise">{u["button"]}</a>
          <p>{u["when"]}</p>
        </div>'''

    # F: projecten
    works = []
    for w in t["projects"]:
        side = ("\n            " + photo(w["photo"], w["alt"])) if w.get("photo") else ""
        works.append(item(w["name"], w["meta"], [w["text"]], w.get("link"), side, "is-land"))
    s_e = f'\n        <ul class="items">{"".join(works)}\n        </ul>'

    # G: samenspel
    g = t["together"]
    artists = "".join(f"\n            <li>{n}</li>" for n in sorted(g["artists"], key=lambda x: x.lower().replace("é", "e")))
    bands = "".join(f"\n            <li>{n}</li>" for n in g["bands"])
    s_f = f'''
        {photo("podium", g["alt"])}
        <div>
          <h3>{g["artists_title"]}</h3>
          <p class="meta">{g["artists_note"]}</p>
          <ul class="names names--run">{artists}
          </ul>
        </div>
        <div>
          <h3>{g["bands_title"]}</h3>
          <ul class="names">{bands}
          </ul>
        </div>'''

    # H: contact
    c = t["contact"]
    asks = "".join(
        f'\n            <li><a href="mailto:{CONTACT}?subject={quote(subj)}" data-goatcounter-click="joszegers-klik-contact">{label}</a></li>'
        for label, subj in c["options"])
    s_g = f'''
        <div>
          <p class="lead">{c["lead"]}</p>
          <ul class="ask">{asks}
          </ul>
          <a class="contact__mail" href="mailto:{CONTACT}" data-goatcounter-click="joszegers-klik-contact">{CONTACT}</a>
          <p><a href="https://www.linkedin.com/in/joszegers" rel="noopener">LinkedIn</a></p>
        </div>
        {photo("zw", c["alt"])}'''

    bodies = [s_a, s_b, s_c, s_d, s_m, s_e, s_f, s_g]
    classes = ["", "part--bio", "", "part--maestro", "part--musicalise", "", "part--names", "part--contact"]
    sections = "".join(section(i, sid, title, bodies[i], classes[i]) for i, (sid, title) in enumerate(sec))

    menu = "".join(f'\n        <li><a href="#{sid}"><span>{LETTERS[i]}</span>{title}</a></li>' for i, (sid, title) in enumerate(sec))
    strip = "".join(f'\n      <li><a href="#{sid}"><span>{LETTERS[i]}</span> <b>{title}</b></a></li>' for i, (sid, title) in enumerate(sec))

    langs = []
    for lc, label, href in [("nl", "Nederlands", "/"), ("en", "English", "/en/"), ("de", "Deutsch", "/de/")]:
        cur = ' aria-current="page"' if lc == code else f' hreflang="{lc}"'
        langs.append(f'\n        <li><a href="{href}" lang="{lc}"{cur} title="{label}">{lc.upper()}</a></li>')
    foot = "".join(f'\n      <li><a href="{href}" lang="{lc}" hreflang="{lc}">{label}</a></li>'
                   for lc, label, href in [("nl", "Nederlands", "/"), ("en", "English", "/en/"), ("de", "Deutsch", "/de/")] if lc != code)

    ld = {
        "@context": "https://schema.org", "@type": "Person", "name": "Jos Zegers",
        "jobTitle": t["job"], "url": SITE + path,
        "sameAs": ["https://www.linkedin.com/in/joszegers"],
        "worksFor": [
            {"@type": "MusicGroup", "name": "Fanfare Bereden Wapens"},
            {"@type": "CollegeOrUniversity", "name": "Conservatorium Maastricht"},
            {"@type": "MusicGroup", "name": "Kerkraads Symfonie Orkest"},
            {"@type": "MusicGroup", "name": "Philharmonie Sittard"},
        ],
    }

    page = f'''<!DOCTYPE html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["description"]}">
  <link rel="canonical" href="{SITE}{path}">
  <link rel="alternate" hreflang="nl" href="{SITE}/">
  <link rel="alternate" hreflang="en" href="{SITE}/en/">
  <link rel="alternate" hreflang="de" href="{SITE}/de/">
  <link rel="alternate" hreflang="x-default" href="{SITE}/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["description"]}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}/img/og.jpg">
  <meta property="og:locale" content="{t["locale"]}">
  <meta name="theme-color" content="#fafaf7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0e1828" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/fonts/bodoni-moda.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/source-sans-3.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/css/site.css">
  <script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip" href="#inhoud">{t["ui"]["skip"]}</a>

  <header class="bar">
    <a class="bar__name" href="{path}">Jos Zegers</a>
    <button class="menu-button" type="button" aria-expanded="false" aria-controls="menu">{t["ui"]["menu"]}</button>
    <nav class="nav" aria-label="{t["ui"]["nav"]}">
      <ol class="menu" id="menu">{menu}
      </ol>
    </nav>
    <div class="tools">
      <ul class="langs">{"".join(langs)}
      </ul>
      <button class="theme" type="button" aria-pressed="false" data-on="{t["ui"]["dark"]}" data-off="{t["ui"]["light"]}" data-night="{t["ui"]["night"]}" data-day="{t["ui"]["day"]}">
        <svg class="theme__moon" viewBox="0 0 16 16" aria-hidden="true"><path d="M10.9 1.6A6.6 6.6 0 1 0 14.4 11 5.4 5.4 0 0 1 10.9 1.6z" fill="currentColor"/></svg>
        <svg class="theme__sun" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="3.2" fill="currentColor"/><g stroke="currentColor" stroke-width="1.3" stroke-linecap="round"><path d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3.05 3.05l1.13 1.13M11.82 11.82l1.13 1.13M3.05 12.95l1.13-1.13M11.82 4.18l1.13-1.13"/></g></svg>
        <span class="theme__label">{t["ui"]["night"]}</span>
      </button>
    </div>
  </header>

  <main id="inhoud">
    <section class="opening" aria-label="{t["ui"]["intro"]}">
      <h1 class="opening__name"><span>Jos</span> <span>Zegers</span></h1>
      <p class="opening__lead">{t["lead"]}</p>
      <figure class="opening__photo">
        {img("dirigeren-kso", [800, 1600, 2400], 2400, 1600, t["hero_alt"], "100vw", eager=True)}
      </figure>
    </section>
{sections}
  </main>

  <footer class="foot">
    <p>© <span data-year>2026</span> Jos Zegers. {t["ui"]["count"]}</p>
    <ul>{foot}
    </ul>
  </footer>

  <nav class="strip" aria-label="{t["ui"]["strip"]}">
    <ol>{strip}
    </ol>
  </nav>

  <script src="/js/site.js" defer></script>
</body>
</html>
'''
    if proef:
        return page
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print("geschreven:", os.path.relpath(out, ROOT))


PROEF_SCRIPT = """  <script>
  /* Alleen in de proefversie: taal wisselen zonder de pagina te verlaten */
  (function () {
    var n = 0, root = document.documentElement;
    document.addEventListener("click", function (e) {
      var a = e.target.closest("a[href$='.html']");
      if (!a) return;
      e.preventDefault();
      fetch(a.getAttribute("href")).then(function (r) { return r.text(); }).then(function (t) {
        var d = new DOMParser().parseFromString(t, "text/html");
        d.querySelectorAll("script").forEach(function (x) { x.remove(); });
        root.lang = d.documentElement.lang;
        root.classList.remove("menu-open");
        document.body.innerHTML = d.body.innerHTML;
        var s = document.createElement("script");
        s.src = "js/site.js?" + (++n);
        document.body.appendChild(s);
        window.scrollTo(0, 0);
      });
    });
  })();
  </script>
"""


def proefversie(doel):
    """Losse proefversie: alle bestanden naast elkaar, zonder zoekmachinegegevens."""
    if os.path.isdir(doel):
        shutil.rmtree(doel)
    os.makedirs(doel)
    for d in ("css", "js", "img", "fonts"):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(doel, d))
    shutil.copy(os.path.join(ROOT, "favicon.svg"), doel)
    for code in LANGS:
        page = build(code, proef=True)
        page = re.sub(r'\n  <(link rel="(canonical|alternate)"|meta property)[^>]*>', "", page)
        page = re.sub(r'\n  <script type="application/ld\+json">.*?</script>', "", page)
        page = page.replace('href="/en/"', 'href="en.html"').replace('href="/de/"', 'href="de.html"').replace('href="/"', 'href="index.html"')
        page = re.sub(r'(?<=[" ])/(css|js|img|fonts|favicon)', r"\1", page)
        page = page.replace("</title>", '</title>\n  <meta name="claude:search" content="Proefversie van de website van dirigent Jos Zegers: grote naam in Bodoni, studieletters A tot en met G als menu, nachtmodus en een letterbalk op de telefoon. In Nederlands, Engels en Duits.">', 1)
        page = re.sub("<title>.*?</title>", "<title>joszegers.nl, ontwerp A (proefversie)</title>", page, count=1)
        page = page.replace("</body>", PROEF_SCRIPT + "</body>")
        name = "index.html" if code == "nl" else f"{code}.html"
        with open(os.path.join(doel, name), "w", encoding="utf-8") as f:
            f.write(page)
    print("proefversie:", doel)


def extras():
    urls = "".join(
        f"\n  <url><loc>{SITE}{LANGS[c]['path']}</loc>"
        + "".join(f'<xhtml:link rel="alternate" hreflang="{o}" href="{SITE}{LANGS[o]["path"]}"/>' for o in LANGS)
        + "</url>" for c in LANGS)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "\n</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("geschreven: sitemap.xml, robots.txt")


if __name__ == "__main__":
    if "--proef" in sys.argv:
        proefversie(sys.argv[sys.argv.index("--proef") + 1])
    else:
        for code in LANGS:
            build(code)
        extras()
