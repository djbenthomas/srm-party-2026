#!/usr/bin/env python3
"""Generate the SRM Party 2026 gallery page from the strips folder."""
import os, glob, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
strips = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "strips", "*.jpg")))
videos = sorted(glob.glob(os.path.join(ROOT, "media", "video", "*.mp4")))
vid_items = []
for v in videos:
    b = os.path.splitext(os.path.basename(v))[0]
    vid_items.append({"mp4": f"media/video/{b}.mp4", "poster": f"media/video/{b}.jpg"})

REVIEW_URL = "https://g.page/r/CcLgV_9vp3nnEBM/review"
EVENT = "SRM Party"
DATE_LINE = "December 10, 2026"

strip_figs = "\n".join(
    f'        <button class="tile" data-full="strips/{s}" aria-label="Open photo {i+1} of {len(strips)}">'
    f'<img src="strips-thumbs/{s}" alt="Photo booth strip {i+1}" loading="lazy" width="420" height="1300"></button>'
    for i, s in enumerate(strips)
)

video_cards = "\n".join(f'''        <figure class="vcard">
          <div class="vwrap" data-src="{v['mp4']}">
            <img src="{v['poster']}" alt="Video still" class="vposter">
            <button class="vplay" aria-label="Play video"><span></span></button>
          </div>
        </figure>''' for v in vid_items)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{EVENT} · {DATE_LINE} · Photo Booth Gallery</title>
<meta name="description" content="{EVENT}, {DATE_LINE}. Thirty-three photo booth strips and three films from the night. Photo booth by AS·U·LIKE·IT Entertainment.">
<meta property="og:title" content="{EVENT} · Photo Booth Gallery">
<meta property="og:description" content="{DATE_LINE} — thirty-three strips and three films from the night.">
<meta property="og:type" content="website">
<meta property="og:image" content="strips/{strips[0]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c0c0e">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300&family=Jost:wght@200;300;400;500&display=swap" rel="stylesheet">
<style>
:root{{
  --ink:#0c0c0e; --ink-2:#131316; --ink-3:#1a1a1f;
  --ivory:#f2ece1; --ivory-dim:#a9a29a;
  --brass:#c2a06a; --brass-soft:rgba(194,160,106,.28);
  --serif:'Cormorant Garamond',Georgia,serif;
  --sans:'Jost',system-ui,-apple-system,sans-serif;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{background:var(--ink);color:var(--ivory);font-family:var(--sans);font-weight:300;line-height:1.7;overflow-x:hidden;-webkit-font-smoothing:antialiased}}
img{{display:block;max-width:100%}}
a{{color:inherit}}

.rule{{display:flex;align-items:center;justify-content:center;gap:14px;color:var(--brass);margin:0 auto}}
.rule i{{display:block;width:64px;height:1px;background:linear-gradient(90deg,transparent,var(--brass),transparent)}}
.rule b{{display:block;width:6px;height:6px;border:1px solid var(--brass);transform:rotate(45deg)}}

/* hero */
.hero{{position:relative;min-height:100svh;display:grid;place-items:center;text-align:center;padding:110px 22px 80px;isolation:isolate;overflow:hidden}}
.hero .bg{{position:absolute;inset:0;z-index:-2;background:url('media/img/hero-1.jpg') center 30%/cover no-repeat;filter:saturate(.82) contrast(1.04)}}
.hero::after{{content:"";position:absolute;inset:0;z-index:-1;background:
  radial-gradient(ellipse at 50% 42%,rgba(12,12,14,.28),rgba(12,12,14,.86) 62%,#0c0c0e 92%),
  linear-gradient(180deg,rgba(12,12,14,.72) 0%,rgba(12,12,14,.18) 38%,#0c0c0e 96%)}}
.hero .inner{{max-width:820px}}
.kicker{{font-size:.72rem;letter-spacing:.42em;text-transform:uppercase;color:var(--brass);margin-bottom:26px}}
h1{{font-family:var(--serif);font-weight:300;font-size:clamp(3rem,11vw,7.2rem);line-height:.94;letter-spacing:-.015em}}
h1 em{{font-style:italic;color:var(--brass)}}
.dateline{{margin-top:22px;font-size:.8rem;letter-spacing:.3em;text-transform:uppercase;color:var(--ivory-dim)}}
.hero .rule{{margin-top:34px}}
.scroll{{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);font-size:.62rem;letter-spacing:.3em;text-transform:uppercase;color:var(--ivory-dim);opacity:.75}}

/* section shell */
section{{padding:clamp(64px,9vw,120px) 22px}}
.wrap{{max-width:1180px;margin:0 auto}}
.sechead{{text-align:center;margin-bottom:clamp(38px,5vw,62px)}}
.sechead h2{{font-family:var(--serif);font-weight:300;font-size:clamp(2rem,5.2vw,3.4rem);line-height:1.08}}
.sechead h2 em{{font-style:italic;color:var(--brass)}}
.sechead p{{margin-top:16px;color:var(--ivory-dim);font-size:.95rem;max-width:52ch;margin-inline:auto}}
.sechead .rule{{margin-top:26px}}

/* videos */
.films{{background:linear-gradient(180deg,#0c0c0e,#101013 40%,#0c0c0e)}}
.vgrid{{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(12px,2vw,26px);align-items:start}}
.vcard{{margin:0}}
.vwrap{{position:relative;aspect-ratio:9/16;background:#000;border:1px solid rgba(194,160,106,.18);overflow:hidden;cursor:pointer}}
.vwrap::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.06),rgba(0,0,0,.34));transition:opacity .4s;pointer-events:none}}
.vwrap.playing::after{{opacity:0}}
.vposter{{width:100%;height:100%;object-fit:cover;transition:transform .7s ease,filter .7s ease;filter:saturate(.9)}}
.vwrap:hover .vposter{{transform:scale(1.03);filter:saturate(1.02)}}
.vwrap video{{position:absolute;inset:0;z-index:1;width:100%;height:100%;object-fit:cover;background:#000}}
.vwrap.playing .vposter{{visibility:hidden}}
.vclose{{position:absolute;right:10px;top:10px;z-index:5;width:38px;height:38px;border-radius:50%;border:1px solid rgba(242,236,225,.38);background:rgba(12,12,14,.66);color:var(--ivory);cursor:pointer;font-size:.9rem;line-height:1;display:none;place-items:center;backdrop-filter:blur(4px)}}
.vwrap.playing .vclose{{display:grid}}
.vclose:hover{{background:rgba(194,160,106,.32);border-color:var(--brass)}}
.vplay{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:74px;height:74px;border-radius:50%;border:1px solid rgba(242,236,225,.55);background:rgba(12,12,14,.3);backdrop-filter:blur(4px);cursor:pointer;transition:transform .35s ease,border-color .35s,background .35s;z-index:2}}
.vplay span{{position:absolute;left:50%;top:50%;transform:translate(-38%,-50%);width:0;height:0;border-left:16px solid var(--ivory);border-top:10px solid transparent;border-bottom:10px solid transparent}}
.vplay:hover{{transform:translate(-50%,-50%) scale(1.08);border-color:var(--brass);background:rgba(194,160,106,.18)}}
.vwrap.playing .vplay{{display:none}}
.vwrap video::-webkit-media-controls-download-button{{display:none!important}}
.vwrap video::-webkit-media-controls-enclosure{{border-radius:0}}
.vnote{{text-align:center;color:var(--ivory-dim);font-size:.76rem;letter-spacing:.12em;margin-top:26px}}

/* gallery */
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(178px,1fr));gap:clamp(10px,1.5vw,20px)}}
.tile{{padding:0;border:0;background:#141418;cursor:zoom-in;overflow:hidden;position:relative;border-radius:2px;transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s}}
.tile img{{width:100%;height:auto;aspect-ratio:569/1760;object-fit:cover;transition:transform .55s ease,filter .45s ease;filter:saturate(.95)}}
.tile:hover{{transform:translateY(-4px);box-shadow:0 18px 44px -18px rgba(0,0,0,.9)}}
.tile:hover img{{filter:saturate(1.04) brightness(1.03)}}

/* review + share */
.cta{{background:radial-gradient(ellipse at 50% 0%,rgba(194,160,106,.1),transparent 62%),#0a0a0c;border-top:1px solid rgba(194,160,106,.14);border-bottom:1px solid rgba(194,160,106,.14)}}
.ctacard{{max-width:760px;margin:0 auto;text-align:center}}
.ctacard h2{{font-family:var(--serif);font-weight:300;font-size:clamp(1.9rem,4.6vw,3rem);line-height:1.1}}
.ctacard h2 em{{font-style:italic;color:var(--brass)}}
.ctacard p{{color:var(--ivory-dim);margin-top:18px;font-size:.98rem}}
.btns{{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-top:36px}}
.btn{{display:inline-flex;align-items:center;gap:11px;padding:16px 30px;border:1px solid var(--brass);color:var(--ivory);text-decoration:none;font-size:.76rem;letter-spacing:.22em;text-transform:uppercase;background:transparent;cursor:pointer;transition:background .35s,color .35s,transform .35s}}
.btn:hover{{background:var(--brass);color:#0c0c0e;transform:translateY(-2px)}}
.btn.ghost{{border-color:rgba(242,236,225,.3)}}
.btn.ghost:hover{{border-color:var(--brass);background:rgba(194,160,106,.14);color:var(--ivory)}}
.btn svg{{width:15px;height:15px;fill:currentColor}}

footer{{padding:52px 22px 60px;text-align:center;color:var(--ivory-dim);font-size:.76rem;letter-spacing:.16em}}
footer .brand{{font-family:var(--serif);font-size:1.1rem;letter-spacing:.22em;color:var(--ivory);text-transform:uppercase;margin-bottom:10px}}
footer a{{color:var(--brass);text-decoration:none}}

/* lightbox */
.lb{{position:fixed;inset:0;z-index:100;background:rgba(6,6,8,.97);display:none;align-items:center;justify-content:center;padding:clamp(12px,3vw,44px);backdrop-filter:blur(6px)}}
.lb.open{{display:flex}}
.lb img{{max-width:100%;max-height:100%;object-fit:contain;box-shadow:0 30px 90px -30px #000}}
.lb button{{position:absolute;background:rgba(12,12,14,.55);border:1px solid rgba(242,236,225,.22);color:var(--ivory);width:52px;height:52px;border-radius:50%;cursor:pointer;font-size:1.3rem;line-height:1;display:grid;place-items:center;transition:background .3s,border-color .3s}}
.lb button:hover{{background:rgba(194,160,106,.24);border-color:var(--brass)}}
.lb .prev{{left:clamp(10px,2.5vw,34px);top:50%;transform:translateY(-50%)}}
.lb .next{{right:clamp(10px,2.5vw,34px);top:50%;transform:translateY(-50%)}}
.lb .close{{right:clamp(10px,2.5vw,34px);top:clamp(10px,2.5vw,28px);width:44px;height:44px;font-size:1rem}}
.lb .count{{position:absolute;bottom:20px;left:50%;transform:translateX(-50%);font-size:.7rem;letter-spacing:.28em;color:var(--ivory-dim)}}
.lb img{{-webkit-user-drag:none;user-select:none}}

.toast{{position:fixed;left:50%;bottom:34px;transform:translate(-50%,26px);background:var(--brass);color:#0c0c0e;padding:13px 26px;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;opacity:0;pointer-events:none;transition:opacity .35s,transform .35s;z-index:200}}
.toast.show{{opacity:1;transform:translate(-50%,0)}}

@media(max-width:720px){{
  .vgrid{{grid-template-columns:1fr;max-width:420px;margin:0 auto}}
  .grid{{grid-template-columns:repeat(auto-fill,minmax(142px,1fr))}}
  .btns .btn{{width:100%;justify-content:center}}
}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important;animation:none!important}}}}
</style>
</head>
<body>

<header class="hero">
  <div class="bg"></div>
  <div class="inner">
    <p class="kicker">AS·U·LIKE·IT Entertainment</p>
    <h1>{EVENT.split(' ')[0]} <em>{' '.join(EVENT.split(' ')[1:]) or ''}</em></h1>
    <p class="dateline">{DATE_LINE} · Photo Booth</p>
    <div class="rule"><i></i><b></b><i></i></div>
  </div>
  <p class="scroll">Scroll</p>
</header>

<section class="gallery">
  <div class="wrap">
    <div class="sechead">
      <h2>Thirty-Three <em>Strips</em></h2>
      <p>Every strip from the evening. Tap any one to see it full size.</p>
      <div class="rule"><i></i><b></b><i></i></div>
    </div>
    <div class="grid" id="grid">
{strip_figs}
    </div>
  </div>
</section>

<section class="films">
  <div class="wrap">
    <div class="sechead">
      <h2>The Night, <em>in Motion</em></h2>
      <p>Three short films from the booth — tap to play, ✕ to stop.</p>
      <div class="rule"><i></i><b></b><i></i></div>
    </div>
    <div class="vgrid">
{video_cards}
    </div>
    <p class="vnote">Photographs are yours to keep — the films are here to watch.</p>
  </div>
</section>

<section class="cta">
  <div class="wrap">
    <div class="ctacard">
      <h2>A moment of <em>your time?</em></h2>
      <p>If the booth made the night a little better, a short review helps more than you'd think — and if you know someone planning a wedding, a party or a company night, pass this along.</p>
      <div class="btns">
        <a class="btn" href="{REVIEW_URL}" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l2.9 6.3 6.9.8-5 4.8 1.3 6.8L12 17.6 5.9 20.7 7.2 13.9 2.2 9.1l6.9-.8z"/></svg>
          Leave a review
        </a>
        <button class="btn ghost" id="shareBtn" type="button">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 16.1a3 3 0 0 0-2 .8l-7.1-4.2a3 3 0 0 0 0-1.4L16 7.1a3 3 0 1 0-.9-2.1v.3L8 9.4a3 3 0 1 0 0 5.2l7.1 4.2v.2a3 3 0 1 0 2.9-2.9z"/></svg>
          Share this gallery
        </button>
      </div>
    </div>
  </div>
</section>

<footer>
  <p class="brand">AS·U·LIKE·IT</p>
  <p>DJ &amp; Photo Booth · Greater Nashville · <a href="https://as-ulikeit.com" target="_blank" rel="noopener">as-ulikeit.com</a></p>
</footer>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="close" id="lbClose" aria-label="Close">✕</button>
  <button class="prev" id="lbPrev" aria-label="Previous">‹</button>
  <img id="lbImg" alt="">
  <button class="next" id="lbNext" aria-label="Next">›</button>
  <p class="count" id="lbCount"></p>
</div>
<div class="toast" id="toast">Link copied</div>

<script>
(function(){{
  "use strict";
  var tiles = Array.prototype.slice.call(document.querySelectorAll('.tile'));
  var lb = document.getElementById('lb');
  var lbImg = document.getElementById('lbImg');
  var lbCount = document.getElementById('lbCount');
  var idx = 0;

  function show(i){{
    idx = (i + tiles.length) % tiles.length;
    lbImg.src = tiles[idx].dataset.full;
    lbCount.textContent = (idx + 1) + ' / ' + tiles.length;
    if(!lb.classList.contains('open')) lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  }}
  function close(){{
    lb.classList.remove('open');
    document.body.style.overflow = '';
    lbImg.src = '';
  }}
  tiles.forEach(function(t, i){{ t.addEventListener('click', function(){{ show(i); }}); }});
  document.getElementById('lbClose').addEventListener('click', close);
  document.getElementById('lbPrev').addEventListener('click', function(e){{ e.stopPropagation(); show(idx - 1); }});
  document.getElementById('lbNext').addEventListener('click', function(e){{ e.stopPropagation(); show(idx + 1); }});
  lb.addEventListener('click', function(e){{ if(e.target === lb) close(); }});
  document.addEventListener('keydown', function(e){{
    if(!lb.classList.contains('open')) return;
    if(e.key === 'Escape') close();
    if(e.key === 'ArrowLeft') show(idx - 1);
    if(e.key === 'ArrowRight') show(idx + 1);
  }});
  var tx = 0;
  lb.addEventListener('touchstart', function(e){{ tx = e.changedTouches[0].clientX; }}, {{passive:true}});
  lb.addEventListener('touchend', function(e){{
    var dx = e.changedTouches[0].clientX - tx;
    if(Math.abs(dx) > 55) show(idx + (dx < 0 ? 1 : -1));
  }}, {{passive:true}});

  /* video: click to play, visible controls, and a real stop button */
  Array.prototype.forEach.call(document.querySelectorAll('.vwrap'), function(w){{
    var v = null;
    function stop(e){{
      if(e){{ e.preventDefault(); e.stopPropagation(); }}
      if(v){{ v.pause(); v.removeAttribute('src'); v.load(); v.remove(); v = null; }}
      var x = w.querySelector('.vclose');
      if(x) x.remove();
      w.classList.remove('playing');
    }}
    function play(e){{
      if(e){{ e.stopPropagation(); }}
      if(v) return;
      v = document.createElement('video');
      v.src = w.dataset.src;
      v.controls = true;
      v.playsInline = true;
      v.setAttribute('controlsList', 'nodownload noplaybackrate');
      v.setAttribute('disablePictureInPicture', '');
      v.setAttribute('preload', 'auto');
      v.addEventListener('contextmenu', function(ev){{ ev.preventDefault(); }});
      v.addEventListener('click', function(ev){{ ev.stopPropagation(); }});
      v.addEventListener('ended', function(){{ stop(); }});
      w.appendChild(v);
      var x = document.createElement('button');
      x.type = 'button';
      x.className = 'vclose';
      x.setAttribute('aria-label', 'Stop video');
      x.textContent = '✕';
      x.addEventListener('click', stop);
      w.appendChild(x);
      w.classList.add('playing');
      v.play();
    }}
    w.addEventListener('click', play);
  }});

  /* share */
  var toast = document.getElementById('toast');
  function flash(msg){{
    toast.textContent = msg;
    toast.classList.add('show');
    setTimeout(function(){{ toast.classList.remove('show'); }}, 2200);
  }}
  document.getElementById('shareBtn').addEventListener('click', function(){{
    var data = {{ title: '{EVENT} · {DATE_LINE}', text: 'Photo booth strips from the {EVENT}', url: location.href }};
    if(navigator.share){{
      navigator.share(data).catch(function(){{}});
    }} else if(navigator.clipboard){{
      navigator.clipboard.writeText(location.href).then(function(){{ flash('Link copied'); }}, function(){{ flash('Copy the address bar link'); }});
    }} else {{
      flash('Copy the address bar link');
    }}
  }});
}})();
</script>
</body>
</html>
'''

with open(os.path.join(ROOT, "index.html"), "w") as f:
    f.write(page)
print("wrote index.html", len(page), "bytes;", len(strips), "strips,", len(vid_items), "videos")
