import re, html, os
ROOT = '/home/claude/g27/site3'
t = open(f'{ROOT}/index.html').read()

P = '../'
style = re.search(r'<style>(.*?)</style>', t, re.S).group(1).replace('url(assets/', f'url({P}assets/')
header = re.search(r'<header class="navbar">.*?</header>', t, re.S).group(0)
footer = re.search(r'<footer.*?</footer>', t, re.S).group(0)
def fix(s):
    s = s.replace('href="about/index.html"', 'href="index.html"')
    s = s.replace('href="terms/index.html"', 'href="../terms/index.html"')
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
PLAY = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>'

PHOTOS = ['crowd', 'queue', 'ardhira', 'takashi', 'raco']

YEARS = [
('2006', '', 'AVID LIONGOREN, DREW EUROPEO, INKSURGE (JOIS TAI & ZOOREX), JOSHUA DAVIS, MK12 (JED CARTER), NICO PUERTOLLANO, TEAM MANILA (JOWEE ALVIAR & RAYMUND PUNZALAN)'),
('2007', '', 'ELECTROLYCHEE (BRU SIM & MARCUSHIRO NADA), GUADAKOMEDA (PAUL GUADALUPE), HUE VISUAL LAB (JULIAN OH), STEVE TIRONA, THE ASYLUM (CHRIS LEE), YOU WORK FOR THEM (MIKE YOUNG)'),
('2008', '', 'COLLISION THEORY (AJ DIMARUCOT & ARVIN NOGUERAS), PIXAR ANIMATION STUDIOS (KRISTOPHE VERGNE), ROBERT ALEJANDRO, THE ACID HOUSE (IVAN DESPI & PAULINE VICENCIO), TOKIDOKI (SIMONE LEGNO)'),
('2009', '', 'ADOBO MAGAZINE (ANGEL GUERRERO), BRAND NEW SCHOOL (LUDOVIC SCHORNO), EVERYWHEREWESHOOT! (RYAN VERGARA & GAROVS GARROVILLO), INDUSTRIAL LIGHT & MAGIC (CHRISTIAN ALZMANN), SPRINGBOARD (PANCHO ESGUERRA, MARK MENDOZA & GREG GARCIA), STEFAN SAGMEISTER'),
('2010', '', 'AVID LIONGOREN, CYNTHIA & ARNOLD ARRE, DANNY YOUNT, PHUNK STUDIO (JACKSON TAN & ALVIN TAN), TARA MCPHERSON, UNDERGROUND LOGIC (JOSE TICSAY)'),
('2011', '', '27+20 (NICO & KATWO PUERTOLLANO), DAN MATUTINA, LAUNDRY! (PJ RICHARDSON), MIKE FRIOLO, SEPH MAYOL, WETA DIGITAL (KEVIN SMITH)'),
('2012', '', 'CREATE.PH (CHRISTIAN SAN JOSE & ROB CHAM), DROGA5 (SUDEEP GOHIL), GMUNK (BRADLEY MUNKOWITZ), HYDRO74 (JOSHUA SMITH), JEROME AUSTRIA, JP CUISON, PSYOP (GERALD DING)'),
('2013', '', 'BENJA HARNEY, BUCK (RYAN HONEY), DEVILROBOTS (KOTO NISHIYAMA & SHIN KITAI), JESSICA WALSH, PIXOMONDO (BENJAMIN SEIDE), SIGNALNOISE (JAMES WHITE), SONY PICTURES ANIMATION (ARMAND SERRANO)'),
('2014', '', 'ASH THORP, DVEIN (TEO GUILLEM & CARLOS PARDO), ISABEL GATUSLAO, JESSICA HISCHE, SARA BLAKE, THE MILL (EUGENE GAURAN)'),
('2015', 'Start of the 2-day conference', '88 STOREY FILMS (SID MADERAZO), AJ DIMARUCOT, FANTASY INTERACTIVE (ANTON REPPONEN & IRENE PEREYRA), JOSHUA DAVIS, LEEROY NEW, MACHINEAST (ANDO & FIZAH RAHIM), NICK AUTOMATIC (NICOLO NIMOR), POMME CHAN, SEB LESTER, THE ASYLUM (CHRIS LEE), VASAVA (ENRIC GODES), WALT DISNEY ANIMATION (BENSON SHUM)'),
('2016', '', 'BLIND (MATTHEW ENCINA), GEMMA O’BRIEN, HARVEY TOLIBAO, IMAGINARY FORCES (TOSH KODAMA), PATRICK CABRAL, PIXAR (BENJAMIN SU), SI SCOTT, TIMOTHY GOODMAN, TOKIDOKI (SIMONE LEGNO), VALERIE CHUA, VAULT49 (LUKE CHOICE & RICHARD DE HOXAR)'),
('2017', '', 'ARTGERM (STANLEY LAU), AVID LIONGOREN, DARYL FERIL, GARY BASEMAN, GENESIS MOTION DESIGN (BENJAMIN ANG), INDUSTRIAL LIGHT & MAGIC (THANG LE), JOHN ED DE VERA, KERBY ROSANES, MR. BINGO, RARE VOLUME (JONATHAN KIM), RIZON PAREIN, STATE DESIGN (MARCEL ZIUL)'),
('2018', '', 'ABBEY SY, ADAM J. KURTZ, ALEX TROCHUT, CHRIS DO, EVAN DEHAVEN, GOLDEN WOLF (HENRY & THOMAS PURRINGTON), HUNGRY CASTLE (DANGER DAVE), LUMA PICTURES (ALEXANDRE CANCADO), MIDNIGHT SHERPA (MIGUEL LEE), SERIOUS STUDIO (LESTER CRUZ), STINK STUDIO (BEN HUGHES), WETA DIGITAL (KEVIN SMITH)'),
('2019', '', 'AARON DRAPLIN, AND A HALF DESIGN STUDIO (MICHAEL PARKER), BUFF MONSTER, CLAUS STUDIOS (JUSTIN HARDER), IVAN DIXON, LAUNDRY! (JAMES SWEIGERT), LAUREN HOM, MARVEL STUDIOS (ANTHONY FRANCISCO) MIDDLE BOOP (GORDON REID), RIAN GONZALES, SHANE GRIFFIN, YEO KAA'),
('2020', '', 'KIM JUNG-GI, FUTUREDELUXE (JAMES CALLAHAN), JAPPY AGONCILLO, METHOD STUDIOS (JON NOORLANDER), QUICCS MAIQUEZ, RAXENNE MANIQUIS, ROBERT ALEJANDRO, SAGMEISTER INC. (STEFAN SAGMEISTER), STEFAN KUNZ, VINCENT ASEO, WENDELL DALIT'),
('2021', '2-day online conference', 'AUSTIN KLEON, BECCA CLASON, BENJA HARNEY, BUCK (JENI WAMBERG), CHRIS DO, GMUNK (BRADLEY MUNKOWITZ), JOHNNY CUPCAKES (JOHNNY EARLE), REZONATE (NICO & KATWO PUERTOLLANO), YUKO SHIMIZU'),
('2022', '1-day online conference', 'ANNIE ATKINS, LUCASFILM (CHRISTIAN ALZMANN), PENTAGRAM (NATASHA JEN), PSYOP (ALEXEI BOCHENEK), ROSSDRAWS (ROSS TRAN), STRUTHLESS (CAMPBELL WALKER)'),
('2022', '1-day in-person conference', 'ARTGERM (STANLEY LAU), DISNEY ANIMATION (BENSON SHUM), JUNE DIGAN, RIOT POST (JAY SANTIAGO, SERJ BATO & DONDI FERNANDEZ), ROB CHAM, TINA TOULI'),
('2023', '', 'BEEPLE (MIKE WINKELMANN) , COOKIE STUDIO (THIAGO MAIA), MATTHEW ENCINA, SUPER BONFIRE (JASON KIRBY & KAISM LIM), JO MALINIS, BURTON RAST, PATRICK CABRAL, MITSUKO ONO, TERRITORY STUDIO (MARTI ROMANCES), DAN FAJARDO, MANIX ABRERA, SOLEIL IGNACIO'),
('2024', '', 'LAUREN TSAI, PIXAR ANIMATION STUDIOS (BENJAMIN SU), TIMOTHY GOODMAN, WETAFX (RYAN SERRANO), ART-ZOO (JACKSON TAN), RISA RODIL, FRIENDLY FOES (MARK MENDOZA), HAPPY GARAJE (JOHANNA & MARK DEUTSCH), JETHRO OLBA, THE ACID HOUSE (IVAN & PAULINE DESPI), RIOT INC. (JAY SANTIAGO), STUDIO DIALOGO (LIZA FLORES, ABI GOY & FRAN ALVAREZ)'),
('2025', '', 'TAKASHI MURAKAMI, JOSHUA DAVIS, ARDHIRA PUTRA, STATE (MARCEL ZIUL & LUCHO SUAREZ), RACO RUIZ, DANAÉ GOSSET, JOSUE IBAÑEZ, PLUS63 (DAN MATUTINA), CMYKa (MYKA ARNADO), PROUDHIVE CREATIVE (GERALD FELICIANO), ZIPENG ZHU'),
('2026', '', 'WADE & LETA (WADE JEFFREE & LETA SOBIERAJSKI), GELOY CONCEPCION, BOBBY PONTILLAS, SONY ANIMATION (WENDELL DALIT), ARDHIRA PUTRA, LEI MELENDRES, SNASK (FREDDIE ÖST), PUPPETEER STUDIOS (AURTHUR MERCADER), RICH TU, JILL ARTECHE, ZSAZSA ZATURNNAH (ROCKETSHEEP STUDIO), COMMUNICATION DESIGN ASSOCIATION OF THE PHILIPPINES (CDAP) PANEL'),
]

def names(s):
    parts = [p.strip() for p in s.replace(' , ', ', ').split(', ') if p.strip()]
    return ''.join(f'<li>{html.escape(p)}</li>' for p in parts)

POS=['12% 8%','78% 14%','30% 46%','88% 52%','8% 88%','62% 92%','45% 22%','22% 70%','70% 34%','95% 80%','50% 60%']
years_html = ''.join(
    f'<article class="ab-year reveal" style="--bp:{POS[i%len(POS)]}"><h3>{y}</h3>' + (f'<span class="ab-tag">{html.escape(tag)}</span>' if tag else '') + f'<ul>{names(n)}</ul></article>'
    for i,(y, tag, n) in enumerate(reversed(YEARS)))

slides = ''.join(f'<img class="ab-slide{" on" if i == 0 else ""}" src="{P}assets/about/about-{n}.webp" width="1600" height="1067" alt="" aria-hidden="true"{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}>' for i, n in enumerate(PHOTOS))

EXTRA = '''
/* perf-bg */ .ab-speakers > .bg{filter:none!important;mix-blend-mode:normal!important}
/* ---------- About page ---------- */
body{background:var(--dark)}
.ab-hero{position:relative;overflow:hidden;isolation:isolate;background:var(--purple);min-height:min(92vh,820px);display:flex;align-items:flex-end;padding:calc(var(--navh) + clamp(60px,8vw,120px)) var(--pad) clamp(56px,7vw,100px)}
.ab-slide{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;filter:grayscale(1) contrast(1.2) brightness(1.3);mix-blend-mode:multiply;opacity:0;transform:scale(1.06);transition:opacity 1.6s ease,transform 7s linear}
.ab-slide.on{opacity:1;transform:scale(1)}
.ab-hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(37,29,62,.15) 0%,rgba(37,29,62,.35) 45%,rgba(37,29,62,.92) 100%),linear-gradient(90deg,rgba(37,29,62,.6),rgba(37,29,62,0) 70%)}
.ab-hero .inner{max-width:1240px;margin:0 auto;width:100%}
.ab-hero h1{margin:8px 0 18px;font-family:"Bungee",sans-serif;font-weight:400;font-size:clamp(40px,7vw,96px);line-height:.95;color:var(--yellow);text-shadow:0 6px 30px rgba(20,12,45,.6)}
.ab-lead{max-width:760px;margin:0 0 18px;font-size:clamp(18px,1.7vw,24px);line-height:1.45;font-weight:600;color:#fff;text-shadow:0 2px 14px rgba(20,12,45,.6)}
.ab-hero p.ab-body{max-width:720px;margin:0 0 14px;font-size:clamp(15px,1.15vw,17px);line-height:1.65;color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(20,12,45,.6)}
.ab-hero .btn{margin-top:14px}
.ab-dots{position:absolute;right:var(--pad);bottom:clamp(24px,3vw,40px);display:flex;gap:8px;z-index:2}
.ab-dots button{width:10px;height:10px;border-radius:50%;border:0;padding:0;background:rgba(255,255,255,.4);cursor:pointer;transition:background .3s,transform .3s}
.ab-dots button.on{background:var(--yellow);transform:scale(1.25)}
.ab-stats{background:var(--dark);padding:clamp(48px,6vw,84px) var(--pad);border-bottom:1px solid rgba(255,255,255,.08)}
.ab-stats .inner{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,3vw,40px)}
.ab-stat{text-align:center;padding:clamp(18px,2vw,28px) 12px;border:2px solid rgba(255,183,3,.75);border-radius:18px;background:rgba(255,255,255,.03)}
.ab-stat b{display:block;font-family:"Bungee",sans-serif;font-weight:400;font-size:clamp(42px,5.6vw,80px);line-height:1;color:var(--yellow)}
.ab-stat span{display:block;margin-top:10px;font-size:clamp(12px,1vw,14px);font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.8)}
.ab-speakers{position:relative;isolation:isolate;overflow:hidden;padding:clamp(64px,8vw,120px) var(--pad)}
.ab-speakers > .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1;filter:grayscale(1) contrast(1.1) brightness(.12);mix-blend-mode:screen}
.ab-speakers .inner{max-width:1240px;margin:0 auto}
.ab-head{text-align:center;margin-bottom:clamp(28px,4vw,48px)}
.ab-head h2{margin:8px 0 0;font-size:clamp(30px,3.4vw,52px)}
.ab-years{display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(12px,1.6vw,20px)}
.ab-speakers{background:var(--dark)}
.ab-year{position:relative;overflow:hidden;isolation:isolate;background:#1f1836 url(../assets/about/poster-2027-twotone.jpg) var(--bp,50% 50%) / 260% auto no-repeat;border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:clamp(18px,2vw,26px)}
.ab-year::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(135deg,rgba(37,29,62,.55),rgba(37,29,62,.2))}
.ab-year h3{margin:0;font-family:"Bungee",sans-serif;font-weight:400;font-size:clamp(26px,2.4vw,34px);color:var(--yellow);line-height:1;text-shadow:0 2px 12px rgba(15,8,35,.8)}
.ab-tag{display:inline-block;margin-top:10px;padding:4px 12px;border-radius:999px;background:var(--purple);color:#fff;font-size:11.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase}
.ab-year ul{list-style:none;margin:12px 0 0;padding:0;font-size:13px;line-height:1.75;font-weight:600;letter-spacing:.03em;color:rgba(255,255,255,.9);text-shadow:0 1px 8px rgba(15,8,35,.95),0 0 2px rgba(15,8,35,.9)}
.ab-year li{display:inline}
.ab-year li:not(:last-child)::after{content:"·";color:var(--yellow);margin:0 .5em;font-weight:900}
.ab-video{background:var(--dark);padding:clamp(64px,8vw,120px) var(--pad)}
.ab-video .inner{max-width:1100px;margin:0 auto;text-align:center}
.ab-video h2{margin:8px 0 clamp(24px,3vw,36px);font-size:clamp(30px,3.4vw,52px)}
.ab-video .vid{max-width:960px;margin:0 auto}
.ab-vid{position:relative;display:block;aspect-ratio:16/9;border-radius:18px;overflow:hidden;isolation:isolate;background:var(--purple);border:2px solid var(--yellow);box-shadow:0 30px 60px rgba(0,0,0,.35)}
.ab-vid img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1;filter:grayscale(1) contrast(1.2) brightness(1.3);mix-blend-mode:multiply;transition:transform .6s ease}
.ab-vid:hover img{transform:scale(1.04)}
.ab-vid .play{position:absolute;left:50%;top:50%;width:clamp(68px,8vw,104px);aspect-ratio:1;border-radius:50%;background:var(--yellow);color:var(--dark);display:flex;align-items:center;justify-content:center;transform:translate(-50%,-50%);box-shadow:0 10px 30px rgba(0,0,0,.35);transition:transform .3s}
.ab-vid:hover .play{transform:translate(-50%,-50%) scale(1.08)}
.ab-vid .play svg{width:42%;margin-left:6%}
.ab-vid .cap{position:absolute;left:0;right:0;bottom:0;padding:16px 20px;background:linear-gradient(0deg,rgba(20,12,45,.85),transparent);color:#fff;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:13px;text-align:left}
@media (max-width:900px){.ab-years{grid-template-columns:1fr}}
@media (max-width:640px){.ab-stats .inner{grid-template-columns:1fr}.ab-hero{min-height:auto}}
@media (prefers-reduced-motion:reduce){.ab-slide{transition:opacity .4s;transform:none}}
'''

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
  var s=[].slice.call(document.querySelectorAll('.ab-slide')),dots=[].slice.call(document.querySelectorAll('.ab-dots button')),k=0,tm;
  var show=function(i){s[k].classList.remove('on');dots[k]&&dots[k].classList.remove('on');k=(i+s.length)%s.length;s[k].classList.add('on');dots[k]&&dots[k].classList.add('on');};
  var loop=function(){clearInterval(tm);tm=setInterval(function(){show(k+1);},5200);};
  dots.forEach(function(d,i){d.addEventListener('click',function(){show(i);loop();});});
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches) loop();
  var nums=[].slice.call(document.querySelectorAll('.ab-stat b[data-n]'));
  var count=function(el){var n=+el.dataset.n,suf=el.dataset.s||'',t0=null,d=1600;var f=function(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/d),e=1-Math.pow(1-p,3);el.textContent=Math.round(n*e)+suf+'+';if(p<1)requestAnimationFrame(f);};requestAnimationFrame(f);};
  if('IntersectionObserver' in window){var o2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){count(e.target);o2.unobserve(e.target);}});},{threshold:.5});nums.forEach(function(n){n.textContent='0'+(n.dataset.s||'')+'+';o2.observe(n);});}
})();
</script>'''

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>About Graphika — Graphika Manila 2027</title>
{heads}
<meta name="description" content="Since 2006, Graphika Manila has been Asia’s creative conference for design, animation and illustration, with over 50,000 attendees and 160+ speakers.">
<style>{style}{EXTRA}</style>
</head>
<body>
{header}
<main>
<section class="ab-hero" aria-label="About Graphika">
  {slides}
  <div class="inner">
    <p class="kicker" style="color:var(--yellow)">Since 2006</p>
    <h1>About Graphika</h1>
    <p class="ab-lead">Over the past two decades, Graphika has acted as an arena for unparalleled talent and boundless creativity, uniting the most visionary minds from Asia and beyond.</p>
    <p class="ab-body">On our stage, we see the leaps and bounds that creativity is making in the fields of design, animation, illustration, and beyond. We’re honored to showcase incredible work that excites, inspires, and challenges year after year.</p>
    <p class="ab-body">Graphika has emerged as the must-see event among design professionals and students and has attracted over 50,000 attendees throughout its existence.</p>
    <a class="btn btn-purple" href="https://graphika.store">Get tickets {CHEV}</a>
  </div>
  <div class="ab-dots" aria-label="Photo">{"".join(f'<button type="button" aria-label="Photo {i+1}"{" class=\"on\"" if i==0 else ""}></button>' for i in range(len(PHOTOS)))}</div>
</section>

<section class="ab-stats" aria-label="Graphika in numbers">
  <div class="inner">
    <div class="ab-stat reveal"><b data-n="50" data-s="K">50K+</b><span>Attendees throughout its existence</span></div>
    <div class="ab-stat reveal"><b data-n="20">20+</b><span>Jam-packed conferences</span></div>
    <div class="ab-stat reveal"><b data-n="175">175+</b><span>Speakers who showcased their talents on our stage</span></div>
  </div>
</section>

<section class="ab-speakers" id="past-speakers">
  <div class="inner">
    <div class="ab-head reveal">
      <p class="kicker" style="color:var(--purple-2)">2006 – 2026</p>
      <h2>Our Past Speakers</h2>
    </div>
    <div class="ab-years">{years_html}</div>
  </div>
</section>

<section class="ab-video">
  <div class="inner reveal">
    <p class="kicker" style="color:var(--purple-2)">A look back</p>
    <h2>The Graphika Manila 2026 Video Recap</h2>
    <figure class="vid"><a class="vid-card" href="https://www.facebook.com/reel/1214328047193324" target="_blank" rel="noopener" aria-label="Watch the Graphika Manila 2026 Video Recap on Facebook"><img src="{P}assets/about/recap-2026-stage-900.webp" srcset="{P}assets/about/recap-2026-stage-900.webp 900w, {P}assets/about/recap-2026-stage-1600.webp 1600w" sizes="(max-width:900px) 92vw, 640px" width="1600" height="1067" alt="A speaker walking across the Graphika Manila stage in front of a packed hall" loading="lazy" decoding="async"><span class="play"><svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg></span></a></figure>
  </div>
</section>
</main>
{footer}
{SCRIPT}
</body>
</html>
'''
os.makedirs(f'{ROOT}/about', exist_ok=True)
open(f'{ROOT}/about/index.html', 'w').write(page)
print('ok', len(page))
