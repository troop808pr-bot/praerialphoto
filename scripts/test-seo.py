"""Static QA of the generated DEV and PROD-candidate trees (never deploys)."""
from pathlib import Path
from html.parser import HTMLParser
import sys, xml.etree.ElementTree as ET
class Doc(HTMLParser):
    def __init__(self,s):
        super().__init__();self.robots=[];self.canonical=[];self.links=[];self.template=0;self.geo=False;self.feed(s)
    def handle_starttag(self,t,a):
        d=dict(a)
        if t=='template': self.template+=1
        if t=='meta' and d.get('name')=='robots':self.robots.append(d.get('content'))
        if t=='link' and d.get('rel')=='canonical':self.canonical.append(d.get('href'))
        if t=='a':self.links.append(d.get('href'))
        if not self.template and d.get('id')=='prap-preview':self.geo=True
    def handle_endtag(self,t):
        if t=='template':self.template-=1
for env, dir in zip(('dev','prod'),sys.argv[1:],strict=True):
    root=Path(dir)
    for page, canonical in [('index.html','https://praerialphoto.com/'),('geoviewer.html','https://praerialphoto.com/geoviewer.html')]:
        d=Doc((root/page).read_text())
        assert d.robots==[('index, follow' if env=='prod' else 'noindex, nofollow')]
        assert d.canonical==[canonical]
        assert d.geo==(page=='geoviewer.html')
        assert 'geoviewer.html' in d.links
        assert 'https://geoview.praerialphoto.com/' in d.links
        assert 'https://admin.praerialphoto.com/' in d.links
        print('PASS',env,page,'robots/canonical/static-content/links')
    assert 'Allow: /' in (root/'robots.txt').read_text()
    if env=='dev':
        assert not (root/'sitemap.xml').exists()
        assert 'X-Robots-Tag: noindex, nofollow' in (root/'_headers').read_text()
    else:
        loc=[e.text for e in ET.parse(root/'sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
        assert loc==['https://praerialphoto.com/','https://praerialphoto.com/geoviewer.html']
        assert 'Sitemap: https://praerialphoto.com/sitemap.xml' in (root/'robots.txt').read_text()
        assert not (root/'_headers').exists()
    print('PASS',env,'robots/sitemap/environment')
