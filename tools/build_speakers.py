import re, html, os
from bios import BIOS
ROOT = '/home/claude/g27/site3'
SITE = ROOT
t = open(f'{ROOT}/index.html').read()

# --- speaker data from homepage cards ---
cards = re.findall(r'<li class="card[^"]*">(.*?)</li>', t, re.S)
SLUG = {'#speaker-ash-thorp':'ash-thorp','#speaker-chris-do':'chris-do','#speaker-diego-guevarra':'diego-guevara',
        '#speaker-foreal':'foreal','#speaker-gemma-obrien':'gemma-obrien','#speaker-gigil':'gigil',
        '#speaker-guillermo-flores-pacheco':'guillermo-flores-pacheco','#speaker-kapwa':'kapwa','#speaker-kiel-dm':'kiel-dm',
        '#speaker-mal':'mall','#speaker-rebel9':'rebel9','#speaker-sskait':'sskait',
        '#speaker-studio-heartbeat':'studio-heartbreak','#speaker-tokidoki':'tokidoki'}
sp = []
for c in cards:
    h = re.search(r'<h3><a href="([^"]+)">(.*?)<svg', c, re.S)
    if not h: continue
    m = re.match(r'speakers/([^/]+)/index\.html', h.group(1))
    if m: SLUG[h.group(1)] = m.group(1)
    if h.group(1) not in SLUG: continue
    name = h.group(2).strip()
    who = re.search(r'<span class="who">(.*?)</span>', c)
    role = re.search(r'<p>(.*?)</p>', c).group(1)
    ph = re.search(r'class="spot-photo"><img src="([^"]+)"', c)
    img = ph.group(1) if ph else re.search(r'<img src="([^"]+)"', c).group(1)
    works = re.findall(r'<img src="([^"]+)"', (re.search(r'<div class="mosaic">(.*?)</div>', c, re.S) or re.search('(?!)', '')).group(1)) if 'class="mosaic"' in c else []
    if works:
        folder = os.path.dirname(works[0])
        if 'temp-works' not in folder and os.path.isdir(os.path.join(SITE, folder)):
            for f in sorted(os.listdir(os.path.join(SITE, folder))):
                q = folder + '/' + f
                if q not in works and '-photo.' not in f and f.lower().endswith(('.jpg','.jpeg','.png','.gif','.webp')): works.append(q)
    wd = os.path.join(SITE, 'assets/speakers', SLUG[h.group(1)], 'works')
    if os.path.isdir(wd):
        works = ['assets/speakers/%s/works/%s' % (SLUG[h.group(1)], f) for f in sorted(os.listdir(wd)) if not f.startswith('.')]
    works = works[:8]
    parts = role.rsplit(' · ', 1)
    sp.append(dict(href=h.group(1), slug=SLUG[h.group(1)], name=name, who=who.group(1) if who else '',
                   field=parts[0], loc=parts[1] if len(parts) > 1 else '', img=img, photo=bool(ph), works=works))
assert len(sp) == 14, len(sp)

# --- shared pieces from homepage ---
style = re.search(r'<style>(.*?)</style>', t, re.S).group(1).replace('url(assets/', 'url(../../assets/')
header = re.search(r'<header class="navbar">.*?</header>', t, re.S).group(0)
footer = re.search(r'<footer.*?</footer>', t, re.S).group(0)
def fix(s):
    s = s.replace('href="about/index.html"', 'href="../../about/index.html"')
    s = s.replace('href="terms/index.html"', 'href="../../terms/index.html"')
    s = re.sub(r'href="#home"', 'href="../../index.html"', s)
    s = re.sub(r'href="#([^"]*)"', r'href="../../index.html#\1"', s)
    s = s.replace('src="assets/', 'src="../../assets/').replace('srcset="assets/', 'srcset="../../assets/')
    return s
header = fix(header).replace('<header class="navbar">', '<header class="navbar show">')
footer = fix(footer)
heads = re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>|<meta name="theme-color"[^>]*>|<meta property="og:(?:type|site_name|image(?::width|:height|:alt)?)"[^>]*>|<meta name="twitter:(?:card|image)"[^>]*>', t)
heads = '\n'.join(h.replace('href="assets/', 'href="../../assets/').replace('href="favicon.ico', 'href="../../favicon.ico') for h in heads)

STAR = '<svg viewBox="0 0 24 24"><path d="M12 0c.6 6.2 5.8 11.4 12 12-6.2.6-11.4 5.8-12 12-.6-6.2-5.8-11.4-12-12C6.2 11.4 11.4 6.2 12 0z"/></svg>'
CHEV = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
BACK = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
PIN = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'

EXTRA = '''
/* perf-bg */ .sp-hero > .bg{filter:none!important;mix-blend-mode:normal!important}
/* ---------- Speaker page ---------- */
body{background:var(--dark)}
.sp-hero{position:relative;isolation:isolate;overflow:hidden;padding:calc(var(--navh) + clamp(40px,6vw,90px)) var(--pad) clamp(50px,6vw,90px)}
.sp-hero > .bg{position:absolute;inset:0;z-index:-1;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.1) brightness(.12);mix-blend-mode:screen}
.sp-inner{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:230px minmax(0,1fr);gap:clamp(32px,5vw,70px);align-items:center}
.sp-photo{position:relative;width:min(100%,230px);aspect-ratio:1;margin:0 auto}
.sp-photo .ring{position:absolute;inset:0;-webkit-transform:translateZ(0);border-radius:50%;overflow:hidden;isolation:isolate;background:var(--dark);box-shadow:0 0 40px 10px rgba(15,8,35,.6)}
.sp-photo .ring img{width:100%;height:100%;object-fit:cover;border-radius:50%;-webkit-clip-path:circle(50% at 50% 50%);clip-path:circle(50% at 50% 50%);mix-blend-mode:screen;filter:grayscale(1) contrast(1.15);transition:filter .6s}
.sp-photo:hover .ring{background:#000}.sp-photo:hover .ring img{filter:none}
.sp-photo .spot-tris{position:absolute;inset:0;pointer-events:none;transition:transform .6s cubic-bezier(.3,1.3,.5,1)}
.sp-photo:hover .spot-tris{transform:rotate(45deg)}
.sp-photo .spot-tris i{width:7%;height:7%}
.sp-back{display:flex;width:max-content;align-items:center;gap:8px;color:var(--lav);text-decoration:none;font-weight:600;font-size:14px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:18px}
.sp-back:hover{color:var(--yellow)}
.sp-name{display:table;margin:0;font-family:"Bungee",sans-serif;font-weight:400;letter-spacing:0;padding:.08em 14px .12em;background:var(--yellow);color:var(--dark);font-size:clamp(26px,3vw,44px);line-height:1.05}
.sp-who{display:table;margin:0;padding:.3em 14px .34em;background:var(--dark);color:#fff;font-weight:600;font-size:13.5px;letter-spacing:.03em}
.sp-field{display:table;margin:0;padding:.35em 14px .4em;background:rgba(37,29,62,.9);color:#fff;font-size:clamp(14.5px,1.15vw,17px)}
.sp-loc{display:flex;align-items:center;gap:8px;margin:16px 0 0;color:var(--yellow);font-weight:600;letter-spacing:.04em;font-size:14px}
.sp-bio{margin-top:clamp(22px,2.6vw,34px);color:rgba(255,255,255,.84);font-size:15px;line-height:1.65;max-width:680px}
.sp-bio p{margin:0 0 14px}
.sp-tmp{display:inline-block;margin-bottom:10px;padding:3px 10px;border:1.5px dashed rgba(255,183,3,.7);border-radius:999px;color:var(--yellow);font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.sp-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.sp-links a{display:inline-flex;align-items:center;min-height:38px;padding:6px 16px;border:1.5px solid rgba(255,255,255,.28);border-radius:999px;color:#fff;text-decoration:none;font-weight:600;font-size:14px;transition:background-color .2s,color .2s,border-color .2s}
.sp-links a:hover{background:var(--yellow);border-color:var(--yellow);color:var(--dark)}
/* gallery marquee */
.sp-gallery{padding:clamp(30px,4vw,60px) 0;overflow:hidden;border-top:2px solid var(--yellow);border-bottom:2px solid var(--yellow);background:#1b1430}
.sp-gallery h2{text-align:center;font-size:clamp(22px,2.2vw,32px);margin:0 0 clamp(18px,2.4vw,30px);color:var(--yellow)}
.mq-scroll{overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;cursor:grab;overscroll-behavior-x:contain;touch-action:pan-x pan-y}
.mq-scroll::-webkit-scrollbar{display:none}
.mq-scroll.drag{cursor:grabbing}
.mq-scroll.drag img{pointer-events:none}
.marquee{display:flex;width:max-content;gap:14px}
.marquee img{-webkit-user-drag:none;user-select:none}
.marquee .tile{padding:0;background:#251D3E;height:clamp(200px,24vw,340px)}
.marquee .tile img{display:block;height:100%;width:auto;max-width:none}
.marquee + .marquee{margin-top:14px;animation-direction:reverse;animation-duration:70s}
@keyframes mq{to{transform:translateX(-50%)}}
.tile{position:relative;flex:none;height:clamp(170px,20vw,280px);border-radius:12px;overflow:hidden;display:flex;align-items:flex-end;padding:14px;background:var(--g);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.tile.sq{aspect-ratio:1}.tile.pt{aspect-ratio:4/5}.tile.ls{aspect-ratio:16/10}
.tile b{font-family:"Bungee",sans-serif;font-weight:400;font-size:clamp(16px,1.5vw,22px);color:#fff;text-shadow:0 2px 8px rgba(15,8,35,.5)}
.tile small{position:absolute;top:12px;left:14px;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.75)}
.tile svg{position:absolute;right:14px;top:12px;width:22px;fill:rgba(255,255,255,.85)}

/* event + other speakers */
.sp-event{padding:clamp(40px,5vw,70px) var(--pad);text-align:center}
.sp-event .kicker{color:var(--yellow)}
.sp-event h2{font-size:clamp(28px,3vw,44px);margin:8px 0 10px}
.sp-event p{margin:0 0 20px;color:rgba(255,255,255,.82)}
.sp-event .btn{border-radius:999px}
.sp-others{padding:0 var(--pad) clamp(50px,6vw,90px)}
.sp-others .inner{max-width:1180px;margin:0 auto}
.sp-others h2{font-size:clamp(22px,2.2vw,32px);margin:0 0 20px}
.sp-nav{display:flex;justify-content:space-between;gap:16px;margin-bottom:28px}
.sp-nav a{display:inline-flex;align-items:center;gap:8px;color:#fff;text-decoration:none;font-weight:600}
.sp-nav a span{color:var(--yellow);font-family:"Bungee",sans-serif;font-weight:400}
.sp-nav a:hover span{color:#fff}
.sp-grid{display:flex;flex-wrap:wrap;justify-content:flex-start;gap:10px 12px}
.sp-grid a{display:inline-flex;align-items:center;padding:10px 20px;border:2px solid var(--yellow);border-radius:999px;color:#fff;text-decoration:none;font-weight:700;font-size:14px;letter-spacing:.06em;text-transform:uppercase;line-height:1.2;transition:background-color .2s,color .2s,border-color .2s,transform .2s}
.sp-grid a:hover,.sp-grid a:focus-visible{background:var(--purple);border-color:var(--purple);color:#fff;transform:translateY(-2px)}
.sp-links a svg{opacity:.7}
@media (min-width:901px){.sp-inner{align-items:start}.sp-photo{position:sticky;top:calc(var(--navh) + 60px);margin-top:20px}}
.sp-team{display:grid;gap:14px;margin-top:22px}
.sp-member{padding:16px 18px;border-left:3px solid var(--yellow);background:rgba(255,255,255,.05)}
.sp-member h3{margin:0;font-family:"Bungee",sans-serif;font-weight:400;font-size:16px;color:#fff;letter-spacing:0}
.sp-member span{display:block;margin:2px 0 8px;color:var(--yellow);font-weight:700;font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.sp-member p{margin:0;font-size:14px;line-height:1.6;color:rgba(255,255,255,.78)}
.sp-grid a.cur{background:var(--yellow);border-color:var(--yellow);color:var(--dark)}
@media (max-width:900px){.sp-inner{grid-template-columns:1fr;text-align:left}.sp-photo{width:min(50%,180px);margin:0}}
@media (max-width:480px){.sp-grid a{padding:8px 14px;font-size:12px}.sp-nav{flex-direction:column}}
'''

GRADS = ['linear-gradient(135deg,#2E2160,#795DD4)','linear-gradient(135deg,#795DD4,#E2559A)','linear-gradient(160deg,#251D3E,#5A40B5 70%,#9A82E6)',
         'linear-gradient(135deg,#B83D86,#FFB703)','linear-gradient(135deg,#3B2A75,#2E2160 40%,#E2559A)','linear-gradient(200deg,#9A82E6,#251D3E)',
         'linear-gradient(135deg,#FFB703,#F27DB7 60%,#795DD4)','linear-gradient(135deg,#1b1430,#795DD4)']
SHAPES = ['sq','ls','pt','ls','sq','pt','ls','sq','ls','pt']
from PIL import Image as _I
def gallery(o):
    ws = o['works']; seq = list(ws)
    while len(seq) < 8: seq += ws
    out = []
    for q in seq:
        try: w, h = _I.open(os.path.join(SITE, q)).size
        except Exception: w, h = 600, 600
        alt = 'Temporary work placeholder' if 'temp-works' in q else f"Work by {html.unescape(o['name'])}"
        out.append(f'<div class="tile"><img src="../../{q}" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" decoding="async"></div>')
    return ''.join(out)
def row(offset):
    tiles = []
    for i in range(10):
        n = i + 1 + offset
        tiles.append(f'<div class="tile {SHAPES[(i+offset)%10]}" style="--g:{GRADS[(i+offset)%len(GRADS)]}"><small>Temporary image</small>{STAR}<b>Work {n:02d}</b></div>')
    return ''.join(tiles)

MQJS = r'''<script id="mq-js">
(function(){
  var sc=document.querySelector('.mq-scroll'); if(!sc) return;
  var tr=sc.querySelector('.marquee'), DUR=55, pos=0, last=0, hover=false, held=false, resumeAt=0, setting=false;
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function half(){return tr.scrollWidth/2}
  function wrap(){var h=half(); if(h<=0) return; if(sc.scrollLeft>=h){setting=true;sc.scrollLeft-=h} else if(sc.scrollLeft<=0){setting=true;sc.scrollLeft+=h} pos=sc.scrollLeft}
  function paused(t){return reduce||hover||held||t<resumeAt}
  function tick(t){
    var dt=last?Math.min((t-last)/1000,.1):0; last=t;
    if(!paused(t)){ pos+=half()/DUR*dt; if(pos>=half()) pos-=half(); setting=true; sc.scrollLeft=pos; }
    requestAnimationFrame(tick);
  }
  sc.addEventListener('scroll',function(){ if(setting){setting=false;return} wrap(); resumeAt=performance.now()+2500; });
  sc.addEventListener('mouseenter',function(){hover=true});
  sc.addEventListener('mouseleave',function(){hover=false;resumeAt=performance.now()+600});
  sc.addEventListener('touchstart',function(){held=true},{passive:true});
  sc.addEventListener('touchend',function(){held=false;resumeAt=performance.now()+2500},{passive:true});
  /* mouse drag */
  var down=false,sx=0,sl=0,moved=0;
  sc.addEventListener('pointerdown',function(e){ if(e.pointerType!=='mouse'||e.button!==0) return; down=true; moved=0; sx=e.clientX; sl=sc.scrollLeft; });
  window.addEventListener('pointermove',function(e){ if(!down) return; var dx=e.clientX-sx; moved=Math.max(moved,Math.abs(dx)); if(moved>3) sc.classList.add('drag'); sc.scrollLeft=sl-dx; if(sc.scrollLeft>=half()||sc.scrollLeft<=0){ wrap(); sl=sc.scrollLeft+dx; } });
  window.addEventListener('pointerup',function(){ if(!down) return; down=false; sc.classList.remove('drag'); resumeAt=performance.now()+(hover?0:2500); });
  sc.addEventListener('dragstart',function(e){e.preventDefault()});
  /* vertical wheel stays page scroll; horizontal trackpad scroll works natively */
  var started=false; function start(){ if(started) return; started=true; setting=true; sc.scrollLeft=pos=1; requestAnimationFrame(tick); }
  if(document.readyState==='complete') start(); else addEventListener('load',start);
  setTimeout(function(){ if(!last) start(); },1500);
})();
</script>
'''
SCRIPT = '''<script>
(function(){
  var nav=document.querySelector('.navbar'),btn=document.querySelector('.menu-toggle');
  btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');});
  var nl=document.getElementById('nav-links'),pill=document.createElement('span');pill.className='nav-pill';pill.setAttribute('aria-hidden','true');nl.insertBefore(pill,nl.firstChild);
  var cur=null,moveTo=function(a){if(cur)cur.classList.remove('on');cur=a;if(!a){pill.style.opacity='0';return;}a.classList.add('on');var first=pill.style.opacity!=='1';if(first){pill.style.transition='none';}pill.style.width=a.offsetWidth+'px';pill.style.height=a.offsetHeight+'px';pill.style.transform='translate('+a.offsetLeft+'px,'+a.offsetTop+'px)';if(first){pill.offsetWidth;pill.style.transition='';}pill.style.opacity='1';};
  nl.querySelectorAll('a').forEach(function(a){a.addEventListener('mouseenter',function(){moveTo(a);});a.addEventListener('focus',function(){moveTo(a);});a.addEventListener('blur',function(){moveTo(null);});});
  nl.addEventListener('mouseleave',function(){moveTo(null);});
})();
</script>'''

ARR = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M8 7h9v9"/></svg>'
def bio_html(slug):
    b = BIOS[slug]; e = html.escape
    out = '<div class="sp-bio">' + ''.join(f'<p>{e(x, quote=False)}</p>' for x in b['bio'])
    if b.get('team'):
        out += '<div class="sp-team">' + ''.join(f'<div class="sp-member"><h3>{e(n)}</h3><span>{e(r)}</span><p>{e(t, quote=False)}</p></div>' for n, r, t in b['team']) + '</div>'
    out += '</div>'
    out += '<div class="sp-links">' + ''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(l)} {ARR}</a>' for l, u in b['links']) + '</div>'
    return out

def page(i):
    s = sp[i]; prev = sp[i-1]; nxt = sp[(i+1) % len(sp)]
    E = lambda x: x  # already html-escaped from source
    img = '../../' + s['img']
    who = f'<p class="sp-who">{s["who"]}</p>' if s['who'] else ''
    grid = ''.join(f'<a href="../{o["slug"]}/index.html"{" class=\"cur\" aria-current=\"page\"" if o is s else ""}>{o["name"]}</a>' for o in sp)
    plain = html.unescape(re.sub('<[^>]+>', '', s['name']))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{plain} — Graphika Manila 2027</title>
{heads}
<meta name="description" content="{plain} at Graphika Manila 2027, March 20 &amp; 21, 2027, SMX Convention Center, Pasay.">
<style>{style}{EXTRA}</style>
</head>
<body>
{header}
<main>
<section class="sp-hero">
  <img class="bg" src="../../assets/hero/poster-2027-strip-dark.jpg" alt="" aria-hidden="true">
  <div class="sp-inner">
    <div class="sp-photo">
      <div class="ring"><img src="{img}" alt="Portrait of {plain}"></div>
      <span class="spot-tris" aria-hidden="true"><i class="tt">{STAR}</i><i class="tb">{STAR}</i><i class="tl">{STAR}</i><i class="tr">{STAR}</i></span>
    </div>
    <div class="sp-text">
      <a class="sp-back" href="../../index.html#speakers">{BACK} 2027 Speakers</a>
      <h1 class="sp-name">{s["name"]}</h1>
      {who}
      <p class="sp-field">{s["field"]}</p>
      <p class="sp-loc">{PIN} {s["loc"]}</p>
      {bio_html(s['slug'])}
      </div>
    </div>
  </div>
</section>
<section class="sp-gallery" aria-label="Selected works">
  <h2>Selected works</h2>
  <div class="mq-scroll"><div class="marquee">{gallery(s)}{gallery(s)}</div></div>
</section>
<section class="sp-event">
  <p class="kicker">2027 Event</p>
  <h2>March 20 &amp; 21, 2027</h2>
  <p>1PM to 8PM · SMX Convention Center, Mall of Asia Complex, Pasay</p>
  <a class="btn btn-purple" href="https://graphika.store">Buy tickets {CHEV}</a>
</section>
<section class="sp-others">
  <div class="inner">
    <div class="sp-nav"><a href="../{prev["slug"]}/index.html">{BACK} Previous: <span>{prev["name"]}</span></a><a href="../{nxt["slug"]}/index.html">Next: <span>{nxt["name"]}</span> {CHEV}</a></div>
    <h2>2027 Speakers</h2>
    <div class="sp-grid">{grid}</div>
  </div>
</section>
</main>
{footer}
{SCRIPT}
{MQJS}
</body>
</html>
'''

out = []
for i, s in enumerate(sp):
    d = f'{ROOT}/speakers/{s["slug"]}'
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w').write(page(i))
    out.append((s['href'], s['slug']))
print(out)
