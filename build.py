#!/usr/bin/env python3
"""Construiește site-ul static în public/ din src/. Rulare: python3 build.py"""
import datetime
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
OUT = ROOT / "public"
BASE = "https://www.teodorneagu.ro"

# Până la lansare, paginile le cer motoarelor de căutare să nu le indexeze.
# La lansare: PRELAUNCH = False, apoi se rulează din nou build.py.
PRELAUNCH = True


def read(rel):
    return (SRC / rel).read_text(encoding="utf-8")


HEAD = read("partials/head.html")
HEADER = read("partials/header.html")
FOOTER = read("partials/footer.html")
NEWSLETTER = read("partials/newsletter.html")


def parse(text):
    """Antetul paginii (cheie: valoare), apoi o linie ---, apoi conținutul."""
    meta_block, body = text.split("\n---\n", 1)
    meta = {}
    for line in meta_block.strip().splitlines():
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    return meta, body


def attr(value):
    return value.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC / "static", OUT)
    urls = []
    for page in sorted((SRC / "pages").glob("*.html")):
        meta, body = parse(page.read_text(encoding="utf-8"))
        canonical = BASE + meta["path"]
        noindex = PRELAUNCH or meta.get("robots") == "noindex"
        head = (
            HEAD.replace("{{title}}", attr(meta["title"]))
            .replace("{{description}}", attr(meta["description"]))
            .replace("{{canonical}}", canonical)
            .replace("{{robots}}", '<meta name="robots" content="noindex">\n' if noindex else "")
        )
        header = HEADER.replace("{{newsletter}}", meta.get("newsletter", "#newsletter"))
        if "current" in meta:
            header = header.replace(f'href="{meta["current"]}"', f'href="{meta["current"]}" aria-current="page"', 1)
        if "section" in meta:
            header = header.replace(f'<a href="{meta["section"]}">', f'<a class="is-section" href="{meta["section"]}">', 1)
        body = body.replace("<!-- include:newsletter -->", NEWSLETTER)
        (OUT / meta["file"]).write_text(head + header + body + FOOTER, encoding="utf-8")
        if meta.get("sitemap", "yes") != "no":
            urls.append(canonical)

    today = datetime.date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines += [f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    lines.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(urls)} pagini în sitemap; site generat în {OUT.name}/")


if __name__ == "__main__":
    build()
