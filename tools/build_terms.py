import re, html, os
ROOT = '/home/claude/g27/site3'
t = open(f'{ROOT}/index.html').read()

P = '../'
style = re.search(r'<style>(.*?)</style>', t, re.S).group(1).replace('url(assets/', f'url({P}assets/')
header = re.search(r'<header class="navbar">.*?</header>', t, re.S).group(0)
footer = re.search(r'<footer.*?</footer>', t, re.S).group(0)
def fix(s):
    s = s.replace('href="about/index.html"', 'href="../about/index.html"')
    s = s.replace('href="terms/index.html"', 'href="index.html"')
    s = re.sub(r'href="#home"', f'href="{P}index.html"', s)
    s = re.sub(r'href="#([^"]*)"', rf'href="{P}index.html#\1"', s)
    s = s.replace('src="assets/', f'src="{P}assets/').replace('srcset="assets/', f'srcset="{P}assets/')
    s = re.sub(r'href="(speakers/[^"]+)"', rf'href="{P}\1"', s)
    return s
header = fix(header).replace('<header class="navbar">', '<header class="navbar show">')
footer = fix(footer)
heads = re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>|<meta name="theme-color"[^>]*>|<meta property="og:(?:type|site_name|image(?::width|:height|:alt)?)"[^>]*>|<meta name="twitter:(?:card|image)"[^>]*>', t)
heads = '\n'.join(h.replace('href="assets/', f'href="{P}assets/').replace('href="favicon.ico', f'href="{P}favicon.ico') for h in heads)


CHEV = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
SECTIONS = [
 ('Speaker line-up', ['Graphika Manila reserves the right to cancel or replace any speaker without prior notice.']),
 ('Ticket policy', ['Tickets are non-refundable but are transferable.', 'If the original ticket buyer is unable to attend the event, the QR voucher may be transferred to another individual for use.']),
 ('Ticket usage', ['Each ticket grants access to a single individual for both days of the event.']),
 ('Event adjustments', ['In the event of unforeseen circumstances, such as a force majeure in Metro Manila or any unexpected situation, Graphika Manila reserves the right to make necessary adjustments to prioritize the safety and well-being of participants. These adjustments may include postponing the event or converting it into a virtual conference.']),
]
items = ''.join(f'<article class="tc-item reveal"><span class="tc-num">{i+1:02d}</span><div><h2>{html.escape(t)}</h2><ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in li) + '</ul></div></article>' for i,(t,li) in enumerate(SECTIONS))
EXTRA = """
body{background:var(--dark)}
.tc-hero{position:relative;overflow:hidden;isolation:isolate;background:var(--dark);padding:calc(var(--navh) + clamp(56px,7vw,110px)) var(--pad) clamp(44px,5vw,72px);border-bottom:2px solid var(--yellow)}
.tc-hero > .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1}
.tc-hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(37,29,62,.1),rgba(37,29,62,.7))}
.tc-hero .inner,.tc-body .inner{max-width:920px;margin:0 auto}
.tc-hero h1{margin:8px 0 14px;font-family:"Bungee",sans-serif;font-weight:400;font-size:clamp(36px,6vw,80px);line-height:.98;color:var(--yellow);text-shadow:0 6px 30px rgba(20,12,45,.6)}
.tc-hero p.tc-lead{margin:0;max-width:640px;font-size:clamp(16px,1.4vw,20px);font-weight:600;line-height:1.5;color:#fff}
.tc-body{background:var(--dark);padding:clamp(48px,6vw,96px) var(--pad)}
.tc-list{display:grid;gap:clamp(12px,1.6vw,18px)}
.tc-item{display:grid;grid-template-columns:auto 1fr;gap:clamp(16px,2.2vw,30px);align-items:start;padding:clamp(20px,2.4vw,32px);border:1px solid rgba(255,255,255,.12);border-radius:18px;background:rgba(255,255,255,.035)}
.tc-num{font-family:"Bungee",sans-serif;font-size:clamp(28px,3vw,44px);line-height:1;color:var(--purple-2,#9A82E6)}
.tc-item h2{margin:2px 0 10px;font-size:clamp(20px,1.9vw,28px);color:var(--yellow)}
.tc-item ul{margin:0;padding:0 0 0 1.1em;display:grid;gap:8px}
.tc-item li{font-size:clamp(15px,1.15vw,17px);line-height:1.65;color:rgba(255,255,255,.88)}
.tc-item li::marker{color:var(--yellow)}
.tc-note{margin:clamp(28px,3vw,40px) 0 0;color:rgba(255,255,255,.7);font-size:15px}
.tc-note a{color:var(--lav)}
@media (max-width:560px){.tc-item{grid-template-columns:1fr;gap:8px}}
"""
SCRIPT = '''<script>
(function(){
  var nav=document.querySelector('.navbar'),btn=document.querySelector('.menu-toggle');
  btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');});
  var nl=document.getElementById('nav-links'),pill=document.createElement('span');pill.className='nav-pill';pill.setAttribute('aria-hidden','true');nl.insertBefore(pill,nl.firstChild);
  var cur=null,moveTo=function(a){if(cur)cur.classList.remove('on');cur=a;if(!a){pill.style.opacity='0';return;}a.classList.add('on');var first=pill.style.opacity!=='1';if(first){pill.style.transition='none';}pill.style.width=a.offsetWidth+'px';pill.style.height=a.offsetHeight+'px';pill.style.transform='translate('+a.offsetLeft+'px,'+a.offsetTop+'px)';if(first){pill.offsetWidth;pill.style.transition='';}pill.style.opacity='1';};
  nl.querySelectorAll('a').forEach(function(a){a.addEventListener('mouseenter',function(){moveTo(a);});a.addEventListener('focus',function(){moveTo(a);});a.addEventListener('blur',function(){moveTo(null);});});
  nl.addEventListener('mouseleave',function(){moveTo(null);});
  var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12}):null;
  document.querySelectorAll('.reveal').forEach(function(el){io?io.observe(el):el.classList.add('in');});
})();
</script>'''

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Terms &amp; Conditions — Graphika Manila 2027</title>
{heads}
<meta name="description" content="Terms and conditions for Graphika Manila 2027 tickets: speaker line-up, ticket policy, ticket usage and event adjustments.">
<style>{style}{EXTRA}</style>
</head>
<body>
{header}
<main>
<section class="tc-hero" aria-label="Terms and conditions">
  <img class="bg" src="{P}assets/hero/poster-2027-strip-dark.jpg" width="2400" height="1320" alt="" aria-hidden="true">
  <div class="inner">
    <p class="kicker" style="color:var(--purple-2)">Graphika Manila 2027</p>
    <h1>Terms &amp; Conditions</h1>
    <p class="tc-lead">By purchasing a ticket to the conference, you agree to the following:</p>
  </div>
</section>
<section class="tc-body">
  <div class="inner">
    <div class="tc-list">{items}</div>
    <p class="tc-note">Questions? Email <a href="mailto:hello@graphikamanila.com">hello@graphikamanila.com</a> or see the <a href="{P}index.html#faq">FAQ</a>.</p>
  </div>
</section>
</main>
{footer}
{SCRIPT}
</body>
</html>
"""
os.makedirs(f'{ROOT}/terms', exist_ok=True)
open(f'{ROOT}/terms/index.html', 'w').write(page)
print('ok', len(page))
