import pathlib,re
import os

import re as _re
def collapse(html):
    """Wrap each script box and its copy button in <details> unless it is already inside one."""
    pat=_re.compile(r'(<div class="script" id="([^"]+)">.*?</div>)\s*(<button class="copy" type="button" data-copy="\2">([^<]*)</button>)?',_re.S)
    out=[];pos=0
    for m in pat.finditer(html):
        before=html[:m.start()]
        if before.rfind('<details')>before.rfind('</details>'):
            continue
        label=(m.group(4) or 'Copy the message').replace('Copy','See',1)
        out.append(html[pos:m.start()])
        out.append('<details class="msg"><summary>'+label+'</summary>'+m.group(1)+(m.group(3) or '')+'</details>')
        pos=m.end()
    out.append(html[pos:]);return ''.join(out)
SRC=pathlib.Path(__file__).resolve().parent
OUT=pathlib.Path(os.environ.get('BB_OUT', SRC.parents[1]/'bergberg'))

FILES={'start':'index.html','venues':'venues.html','planners':'planners.html','seo':'seo.html','blog':'blog.html','instagram':'instagram.html','calendar':'calendar.html','pricing':'pricing.html','competitors':'competitors.html','clients':'clients.html'}
def slug(t):
    t=_re.sub(r'<[^>]+>','',t).replace('&amp;','and').lower()
    t=_re.sub(r'[’\'“”"]','',t)
    return _re.sub(r'[^a-z0-9]+','-',t).strip('-')

EXT=[('Google Business Profile','https://business.google.com/'),('Google Search Console','https://search.google.com/search-console'),('Bing Webmaster Tools','https://www.bing.com/webmasters'),('Bing Places','https://www.bingplaces.com/'),('Visit Golden','https://www.visitgolden.com/'),('The Knot','https://www.weddingpro.com/login'),('Zola','https://www.zola.com/account/login'),('WPJA','https://www.wpja.com/user/login'),('Squarespace','https://login.squarespace.com/'),('ShootProof','https://studio.shootproof.com/'),('Calendly','https://calendly.com/'),('WHCC','https://www.whcc.com/'),('Yelp','https://biz.yelp.com/'),('Gmail Drafts','https://mail.google.com/mail/u/0/#drafts')]
def extlink(seg):
    for name,url in EXT:
        seg=_re.sub(r'(?<![\w/>])'+_re.escape(name)+r'(?![\w<])',lambda m:'<a href="'+url+'">'+m.group(0)+'</a>',seg,count=1)
    return seg
TABRE=r'(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients)'
def linkmore(html,A,cur):
    """Second pass: link quoted section names and bare tab mentions to where they live."""
    where={}
    for f,ss in A.items():
        for x in ss: where.setdefault(x,[]).append(f)
    ALIAS={'its-been-a-while':'venues.html#the-its-been-a-while-email','getting-married-in-golden':'blog.html#more-post-ideas','for-the-couple-who-found-each-other-later':'blog.html#more-post-ideas'}
    def q(m):
        sl=slug(m.group(1))
        if sl in ALIAS:
            h=ALIAS[sl]; h='#'+h.split('#')[1] if h.startswith(cur) else h
            return '“<a href="'+h+'">'+m.group(1)+'</a>”'
        if sl in A[cur]: href='#'+sl
        elif len(where.get(sl,[]))==1: href=where[sl][0]+'#'+sl
        else: return m.group(0)
        return '“<a href="'+href+'">'+m.group(1)+'</a>”'
    def t(m):
        f=FILES[m.group(2).lower()]
        return m.group(1)+'<a href="'+f+'">'+m.group(2)+' '+m.group(3)+'</a>'
    out=[];pos=0
    pat=_re.compile(r'<a\b.*?</a>|<div class="script".*?</div>|<summary>.*?</summary>|<h[123][^>]*>.*?</h[123]>|<button.*?</button>|<[^>]+>',_re.S)
    for blk in pat.finditer(html):
        seg=html[pos:blk.start()]
        seg=_re.sub(r'“([^”<]{3,80})”',q,seg)
        seg=_re.sub(r'(^|[^>\w])'+TABRE+r' (tab|page)\b',t,seg)
        seg=_re.sub(r'\b([Ss]ee )([A-Z][A-Za-z&’ ]{3,40}?) (above|below)',lambda m:(m.group(1)+'<a href="#'+slug(m.group(2))+'">'+m.group(2)+'</a> '+m.group(3)) if slug(m.group(2)) in A[cur] else m.group(0),seg)
        seg=seg.replace('the Berg Berg blurb below','the <a href="#the-berg-berg-blurb">Berg Berg blurb</a> below') if 'the-berg-berg-blurb' in A[cur] else seg
        seg=extlink(seg)
        seg=seg.replace('Blog and Instagram tabs','<a href="blog.html">Blog</a> and <a href="instagram.html">Instagram</a> tabs')
        out.append(seg);out.append(blk.group(0));pos=blk.end()
    seg=html[pos:];seg=_re.sub(r'“([^”<]{3,80})”',q,seg);seg=_re.sub(r'(^|[^>\w])'+TABRE+r' (tab|page)\b',t,seg)
    out.append(seg)
    return ''.join(out)

OPEN={('calendar.html','Week by Week'),('index.html','This Week')}
def sections(f,html):
    """Add ids to h2/h3, and wrap each h2 section in a collapsed <details class="sec">."""
    html=_re.sub(r'<h3>(.*?)</h3>',lambda m:'<h3 id="'+slug(m.group(1))+'">'+m.group(1)+'</h3>',html)
    parts=_re.split(r'(<h2>.*?</h2>)',html)
    out=[parts[0]]
    for i in range(1,len(parts),2):
        t=_re.sub(r'</?h2>','',parts[i]); body=parts[i+1] if i+1<len(parts) else ''
        op=' open' if (f,t) in OPEN else ''
        out.append('<details class="sec" id="'+slug(t)+'"'+op+'><summary><h2>'+t+'</h2></summary><div class="secbody">'+body+'</div></details>\n')
    return ''.join(out)
def anchors():
    a={}
    for k,f in FILES.items():
        h=(SRC/f).read_text()
        a[f]={slug(x) for x in _re.findall(r'<h[23][^>]*>(.*?)</h[23]>',h)}
    return a
def linkrefs(html,A):
    """Turn “(SEO tab, “Broken Links”)” style references into links to that section."""
    def rep(m):
        tab,sec=m.group(1),m.group(2)
        f=FILES.get(tab.lower())
        if not f: return m.group(0)
        if sec and slug(sec) in A[f]:
            return '<a href="'+f+'#'+slug(sec)+'">'+m.group(0)+'</a>'
        return m.group(0)
    # skip text already inside a link or a script box
    out=[];pos=0
    for blk in _re.finditer(r'<a\b.*?</a>|<div class="script".*?</div>|<summary>.*?</summary>|<h[123][^>]*>.*?</h[123]>',html,_re.S):
        out.append(_re.sub(r'(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) tab, (?:“|")?([^”"),<]+)(?:”|")?',rep,html[pos:blk.start()]))
        out.append(blk.group(0));pos=blk.end()
    out.append(_re.sub(r'(Start|Venues|Planners|SEO|Blog|Instagram|Calendar|Pricing|Competitors|Clients) tab, (?:“|")?([^”"),<]+)(?:”|")?',rep,html[pos:]))
    return ''.join(out)
TABS=[('index.html','Start'),('calendar.html','Calendar'),('clients.html','Clients'),('blog.html','Blog'),('instagram.html','Instagram'),('venues.html','Venues'),('planners.html','Planners'),('seo.html','SEO'),('pricing.html','Pricing'),('competitors.html','Competitors')]
DESC={'index.html':'The Berg Berg Photography marketing plan: what to do first, and why.',
'venues.html':'Venues to visit, albums and brochures to bring, and how to get on preferred vendor lists.',
'planners.html':'Wedding planners Berg Berg Photography has worked with, and how to stay on their lists.',
'seo.html':'How Google and AI search find wedding photographers, and a free checklist to fix the site.',
'blog.html':'How to write a wedding blog post step by step, with a six-month blog calendar.',
'instagram.html':'Whether to post on Instagram, how it works now, collab posts, and a 12-week posting calendar.',
'calendar.html':'Week by week: where to go, who to email and what to post, December through May.',
'competitors.html':'What other foothills and Denver wedding photographers charge, and what it means for your prices.',
'pricing.html':'Pricing ideas: a Kevin-only package, a budget option that doesn’t cheapen the rest, and AI for culling.',
'clients.html':'Answering inquiries, delivering galleries, asking for reviews and selling albums.'}
HEAD='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico" sizes="any">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="bergberg.css?v={ver}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bb-head">
  <div class="bb-bar">
    <p class="bb-name"><a href="index.html">Berg Berg Photography Marketing Plan</a></p>
    <p class="bb-back"><a href="/focus/index.html">&larr; Back to Focus</a></p>
  </div>
  <nav class="tabs" aria-label="Plan sections">
{tabs}
  </nav>
</header>
<main id="main">
'''
FOOT='''</main>
<footer class="toolfoot">
<a href="/focus/index.html">&larr; Back to Focus</a>
<div style="margin-top:.4rem">Updated November 2026</div>
</footer>
<script src="scripts.js?v={ver}"></script>
<script src="carry.js?v={ver}"></script>
<script src="weeks.js?v={ver}"></script>
<script src="anchors.js?v={ver}"></script>
<script src="bergberg.js?v={ver}"></script>
</body>
</html>
'''
import time
VER=time.strftime('%Y%m%d%H%M')
A=anchors()
import json
(OUT/'anchors.js').write_text('window.BB_ANCHORS='+json.dumps({f:sorted(v) for f,v in A.items()})+';')
for f,name in TABS:
    body=(SRC/f).read_text()
    body=sections(f,linkmore(linkrefs(collapse(body),A),A,f))
    if f!='index.html':
        body=body.replace('</p>','</p>\n<p class="small hint">Tap a heading to open it. Open only the one you need.</p>',1)
    tabs='\n'.join(f'    <a href="{g}"'+(' aria-current="page"' if g==f else '')+f'>{n}</a>' for g,n in TABS)
    title=('Berg Berg Photography Marketing Plan' if f=='index.html' else f'{name} &middot; Berg Berg Photography Marketing Plan')
    (OUT/f).write_text(HEAD.format(title=title,desc=DESC[f],tabs=tabs,ver=VER)+body+FOOT.replace('{ver}',VER))
    print('built',f)
