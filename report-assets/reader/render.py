"""Build the two offline reading views from the Markdown, using markdown-it-py."""
from pathlib import Path
from markdown_it import MarkdownIt
from bs4 import BeautifulSoup
import re
import zipfile
here=Path(__file__).resolve().parent
root=here.parents[1]
engine=MarkdownIt('commonmark').enable('table')
def render(source,replay=False):
    page=BeautifulSoup(engine.render(source.read_text()),'html.parser')
    for tag in page.find_all(['h2','h3']):
        tag['id']=re.sub(r'[^a-z0-9]+','-',tag.text.lower()).strip('-')
    for link in page.find_all('a'):
        ref=link['href']
        if ref.endswith('gallery.md') or ref.endswith('../report.md'):
            link['href']=ref[:-2]+'html'
    for img in page.find_all('img'):
        if img.parent.name!='a':img.wrap(page.new_tag('a',href=img['src']))
    if replay:
        last=page.find('h2',id='the-photograph')
        if last is None: raise ValueError('Missing photograph anchor')
        aside=page.find('h3',id='a-dozen-frames-inside-one-o')
        aside.insert_before(BeautifulSoup((here/'panel.html').read_text(),'html.parser'))
        player=page.find('h2',id='4-hearing-the-spaces-between-strokes')
        player.find_next('p').insert_after(page.new_tag('audio',controls='',preload='metadata',src='report-assets/a.wav'))
        links=[('1-what-the-camera-gave-me','Footage'),('3-turning-time-into-a-picture','Tracking'),('5-three-ways-to-find-a-tip-i-couldn-t-see','Depth'),('6-the-turn-that-made-letters-appear','Strokes'),('replay','Replay'),('the-photograph','The photograph'),('inside-the-working-directory','Code')]
        nav=page.new_tag('nav')
        for anchor,label in links:
            assert page.find(id=anchor),anchor
            a=page.new_tag('a',href='#'+anchor)
            a.string=label
            nav.append(a)
        page.h2.insert_before(nav)
    style=(here/'style.css').read_text()
    script='<script>'+ (here/'replay.js').read_text().replace('DATA_HERE',(here/'replay.json').read_text())+'</script>' if replay else ''
    head='Handwriting study' if replay else 'Handwriting study · contact sheets'
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page.h1.get_text()}</title><style>{style}</style></head><body><main id="top"><header>{head} <a href="{source.name}">Markdown source</a></header>
{page}<footer><a href="#top">Back to top ↑</a></footer></main>{script}</body></html>'''
    source.with_suffix('.html').write_text(h)
render(root/'report.md',True)
render(root/'report-assets/gallery.md')
with zipfile.ZipFile(root/'report-assets/experiments.zip','w',compression=zipfile.ZIP_DEFLATED) as archive:
    for p in sorted((root/'report-assets/experiments').iterdir()):
        if p.is_file() and p.suffix in ['.py','.txt','.md','.npy']:archive.write(p,'pen-experiments/'+p.name)
