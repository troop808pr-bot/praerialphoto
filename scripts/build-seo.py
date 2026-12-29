"""Generate a static, environment-specific website for PRAP. Default is DEV."""
import argparse, html, pathlib, re, shutil
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = 'https://praerialphoto.com'
PAGES = ('/', '/geoviewer.html')
VERSION = '0.2.13'
def once(s, old, new):
    if s.count(old) != 1: raise ValueError(f'Expected exactly one occurrence: {old[:90]}')
    return s.replace(old, new, 1)
def meta(s, geo, prod):
    canonical = BASE + PAGES[geo]
    s = once(s, '<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="' + ('index, follow' if prod else 'noindex, nofollow') + '">\n    <link rel="canonical" href="' + canonical + '">\n    <meta property="og:url" content="' + canonical + '">')
    if geo:
        title = 'Drone Mapping &amp; Photogrammetry | PR Aerial GeoViewer'
        description = 'Explore Puerto Rico aerial mapping, orthomosaics, 3D photogrammetry, 360° photography and construction progress with the public PR Aerial GeoViewer.'
        s = re.sub(r'<title>.*?</title>', '<title>'+title+'</title>', s, count=1)
        for name in ('description','og:description','twitter:description'):
            s = re.sub(r'(<meta (?:name|property)="'+name+r'" content=")[^"]*(">)', lambda m:m[1]+html.escape(description)+m[2],s,count=1)
        for name in ('og:title','twitter:title'):
            s = re.sub(r'(<meta (?:name|property)="'+name+r'" content=")[^"]*(">)', lambda m:m[1]+title+m[2],s,count=1)
    s=s.replace('DEV · v0.2.9', ('PROD' if prod else 'DEV')+' · v'+VERSION)
    if not prod:
        s=s.replace('</p>\n    </footer>', '</p>\n        <p class="mt-2">DEV · v'+VERSION+'</p>\n    </footer>', 1)
    if prod:
        s=s.replace('<span data-en="DEV · illustrative preview" data-es="DEV · vista ilustrativa">DEV · illustrative preview</span>','')
        s=s.replace('Puerto Rico Aerial Photography · DEV\':originalTitle','Puerto Rico Aerial Photography\':originalTitle')
    return s
def generate(root, prod):
    # The landing page keeps its existing hash router and lazy loading. Link
    # href is a real crawlable URL; ordinary clicks retain the existing SPA behavior.
    source=(ROOT/'index.html').read_text()
    source=source.replace('href="#geoviewer" data-i18n="navGeoViewer"', 'href="geoviewer.html" data-i18n="navGeoViewer"')
    source=once(source,"window.addEventListener('hashchange',route);", """document.querySelectorAll('[data-i18n="navGeoViewer"]').forEach(a=>a.addEventListener('click',e=>{
                if(e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
                e.preventDefault();location.hash='#geoviewer';
            }));
            window.addEventListener('hashchange',route);""")
    root.mkdir(parents=True,exist_ok=True)
    for name in (['assets','Hero_2.mp4','mi-reel.mp4','mi-reel_2.mp4','mi-reel_3.mp4'] if prod else ['assets']):
        src=ROOT/name; dest=root/name
        if src.is_dir(): shutil.copytree(src,dest,dirs_exist_ok=True)
        else: shutil.copy2(src,dest)
    (root/'index.html').write_text(meta(source,False,prod))
    # Static initial GeoViewer markup is visible without JavaScript. The same
    # existing JS initializes it once; home navigation remains in the same shell.
    template=re.search(r'<template id="prap-geo-template">([\s\S]*?)</template>',source)
    if not template: raise ValueError('GeoViewer template missing')
    geo=once(source,'<main id="prap-geo-host" hidden></main>','<main id="prap-geo-host">'+template[1]+'</main>')
    geo=once(geo,'<main id="prap-home">','<main id="prap-home" hidden inert>')
    geo=once(geo,' poster="assets/hero-poster-v0211.webp"','')
    geo=once(geo,"if(location.hash==='#geoviewer'||location.hash.startsWith('#prap-'))","if(!location.hash||location.hash==='#geoviewer'||location.hash.startsWith('#prap-'))")
    geo=once(geo,"const isGeo=hash==='#geoviewer'||hash.startsWith('#prap-');","const isGeo=!hash||hash==='#geoviewer'||hash.startsWith('#prap-');")
    geo=once(geo,'host.replaceChildren(template.content.cloneNode(true));','if(!host.querySelector("#prap-preview"))host.replaceChildren(template.content.cloneNode(true));')
    # Home anchor links on a direct GeoViewer landing go to the canonical home.
    geo=re.sub(r'href="#(home|portfolio|about|store|contact)"',r'href="./#\1"',geo)
    (root/'geoviewer.html').write_text(meta(geo,True,prod))
    if prod:
        (root/'CNAME').write_text('praerialphoto.com\n')
        (root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
        (root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+BASE+p+'</loc></url>\n' for p in PAGES)+'</urlset>\n')
    else:
        # Let crawlers read the noindex directive; no sitemap is advertised on DEV.
        (root/'robots.txt').write_text('User-agent: *\nAllow: /\n')
        headers='/*\n  X-Robots-Tag: noindex, nofollow\n'
        for asset in sorted((root/'assets').glob('*-v021[123].*')):
            headers+=f'/assets/{asset.name}\n  Cache-Control: public, max-age=31536000, immutable\n'
        (root/'_headers').write_text(headers)
        (root/'404.html').write_text('<!doctype html><html lang="en"><meta name="robots" content="noindex"><title>Not found</title><h1>Not found</h1></html>')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--env',choices=['dev','prod'],default='dev');p.add_argument('--out',required=True)
    a=p.parse_args(); dest=pathlib.Path(a.out).resolve()
    if dest == ROOT or ROOT.is_relative_to(dest) or dest.exists() and any(dest.iterdir()):p.error('Use a new or empty output directory')
    generate(dest,a.env=='prod')
