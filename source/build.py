import json, re
G = json.load(open('/home/claude/proto/assets/glyphs.json'))

def glyph(name, cls='', w=None, h=None, extra=''):
    g = G[name]
    inner = g['svg']
    # strip ids so duplicates don't collide
    inner = re.sub(r' id="[^"]*"', '', inner)
    if 'stroke=' in inner and 'fill=' not in inner: inner = inner.replace('<path ', '<path fill="none" ')
    w = w or g['w']; h = h or g['h']
    if name.startswith('btn-'): w, h = w * 16 / 14, h * 16 / 14   # button labels drawn at 14, shown at 16
    return f'<svg class="g {cls}" viewBox="{g["vb"]}" width="{w:.2f}" height="{h:.2f}" {extra} aria-hidden="true">{inner}</svg>'

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Predator">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#ffffff">
<script>if (/[?&]placed=1\b/.test(location.search)) document.documentElement.classList.add("boot-placed"); else document.documentElement.classList.add("landing");
window.PP_MULTI = (function(){ var m = location.search.match(/[?&]bag=([13])\b/), v = "1"; if (document.documentElement.classList.contains("v2")) return !!m && m[1] === "3";   /* v2 has no picker: one item unless the address asks for ?bag=3 (the three-item data stays for a fuller journey later) */ try { if (m) sessionStorage.setItem("pp-bag", m[1]); v = sessionStorage.getItem("pp-bag") || "1"; } catch (e) { if (m) v = m[1]; } return v === "3"; })();
window.PP_SHEET = { key: "e", ease: "cubic-bezier(0.4, 0.7, 0, 1)", ms: 620 };   // the sheet's one curve: Aaron's pick (E)</script>
<title>Predator Precision · prototype</title>
<meta property="og:title" content="Predator Precision · prototype">
<meta property="og:site_name" content="AA/ Lab">
<meta property="og:type" content="website">
<meta property="og:url" content="https://lab.aaronjackson.studio/predator-precision/">
<meta property="og:image" content="https://lab.aaronjackson.studio/predator-precision/og.jpg">
<meta property="og:image:width" content="1248">
<meta property="og:image:height" content="1664">
<meta property="og:image:alt" content="Predator Precision x-ray, top view">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://lab.aaronjackson.studio/predator-precision/og.jpg">
<meta name="claude:search" content="Interactive mobile prototype of a sneaker product page and checkout flow for a football boot. Tap Get it now to open a size sheet, add to bag, pay with Apple Pay and see an order placed screen. Tilt the phone or drag to rotate the boot. Monospaced black and white e-commerce UI concept.">
<style>
:root{
  --u: calc(100vw / 402);
  /* type sizes are absolute pixels, never scaled: A 16 bold, B 12 regular, C 12 (glyph art was drawn at 14, 10 and 13) */
  --kA: calc(var(--u) * 15 / 10); --kB: calc(var(--u) * 12 / 10); --kC: calc(var(--u) * 12 / 13);   /* the desktop preview is a scaled picture of a phone */
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
  /* motion kit */
  --ease-fade: cubic-bezier(0.45, 0, 0.2, 1);    /* opacity: eases in, settles softly, never snaps */
  --ease-move: cubic-bezier(0.25, 0.9, 0.3, 1);  /* position: gentle start, long soft landing */
  --dur-sheet: .62s;
  --dur-fade: .5s;
  --dur-move: .72s;
  --dur-scrim: .8s;
  --ease-sheet: cubic-bezier(0.4, 0.7, 0, 1);  /* the sheet's one curve (E) */
  --ease-inout: cubic-bezier(0.65, 0, 0.35, 1);
  --ink:#000; --paper:#fff; --sheet:#EFEFEF; --chip:#fff; --btn2:#FCFCFC;
  --sab: env(safe-area-inset-bottom, 0px);
  --barh: calc(var(--u)*101 + var(--sab));
  --stop: calc(var(--u)*188);
  --hdr: 0px;
  --dotgap: calc(var(--u)*36);
}
@media (min-aspect-ratio: 402/874) and (min-width: 521px){ :root{ --u: calc(100dvh / 874); } }
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
html,body{height:100%;background:#111;overflow:hidden;overscroll-behavior:none;touch-action:manipulation}
body{display:flex;align-items:center;justify-content:center}
.phone{position:relative;isolation:isolate;width:calc(var(--u)*402);height:100dvh;max-height:calc(var(--u)*874 + var(--sab));background:var(--paper);overflow:hidden;overflow:clip}   /* clip: nothing (focus, keyboard, scrollIntoView) can scroll the screen itself */
@media (min-aspect-ratio: 402/874) and (min-width: 521px){ .phone{height:calc(var(--u)*874)} }
/* ---------- desktop: the prototype sits in an iPhone drawn in code (no product photography), with a QR code to open it on a phone ---------- */
.deskqr{display:none}
.device{display:none}
@media (min-aspect-ratio: 402/874) and (min-width: 521px){
  :root{ --u: calc((100dvh - 96px) / 902); }                          /* 874 screen + 14 bezel top and bottom, 48 clear above and below */
  html,body,html.boot-placed,html.boot-placed body{background:#000!important}
  /* the drawn Dynamic Island sits over the screen here: the order page starts 40 below it, the same 40 as between its text and photo */
  html .phone .ostack{padding-top:calc(var(--u)*87 + var(--hdr))}   /* black on every page, the order page too */
  /* the device: one dark shape behind the screen; the screen stays square and a rounded window covers its corners in the
     same dark, so there is a single curved edge with nothing under it to bleed through */
  .device{display:block;position:fixed;left:50%;top:50%;width:calc(var(--u)*428.4);height:calc(var(--u)*900.4);margin:calc(var(--u)*-450.2) 0 0 calc(var(--u)*-214.2);
    border-radius:calc(var(--u)*69.2);background:#050505;box-shadow:inset 0 0 0 calc(var(--u)*1.3) #3c3c40, 0 calc(var(--u)*40) calc(var(--u)*100) rgba(0,0,0,.6);z-index:0;pointer-events:none}
  .phone{z-index:1}
  .phone::before{content:"";position:absolute;inset:0;border-radius:calc(var(--u)*56);box-shadow:0 0 0 calc(var(--u)*40) #050505;z-index:10000;pointer-events:none}
  .phone::after{content:"";position:absolute;left:50%;top:calc(var(--u)*11);width:calc(var(--u)*124);height:calc(var(--u)*36);margin-left:calc(var(--u)*-62);border-radius:999px;background:#000;z-index:10000;pointer-events:none}
  body::before,body::after{content:"";position:fixed;top:50%;width:calc(var(--u)*4);border-radius:calc(var(--u)*2);background:linear-gradient(90deg,#3a3a3d,#1c1c1e)}
  body::before{left:calc(50% + var(--u)*215);height:calc(var(--u)*104);margin-top:calc(var(--u)*-230)}                                   /* side button */
  body::after{left:calc(50% - var(--u)*219);height:calc(var(--u)*64);margin-top:calc(var(--u)*-250);box-shadow:0 calc(var(--u)*80) 0 #2a2a2d}  /* volume */
}
@media (min-aspect-ratio: 402/874) and (min-width: 900px){
  /* View on phone: a quiet button; the code only appears when asked for */
  .deskqr{display:flex;flex-direction:column;align-items:center;gap:12px;position:fixed;right:48px;bottom:48px}
  .deskqr .lab{appearance:none;border:0;background:none;padding:8px 0;cursor:pointer;display:flex}
  .deskqr .lab .g{color:rgba(255,255,255,.5);transition:color .2s cubic-bezier(.45,0,.2,1)}
  .deskqr .lab:hover .g,.deskqr.open .lab .g{color:#fff}
  .deskqr .qrpop{box-sizing:border-box;padding:6px;border-radius:8px;background:#fff;opacity:0;visibility:hidden;transform:translateY(8px);
    transition:opacity .5s cubic-bezier(.45,0,.2,1),transform .72s cubic-bezier(.25,.9,.3,1),visibility 0s linear .5s}
  .deskqr.open .qrpop{opacity:1;visibility:visible;transform:none;transition:opacity .5s cubic-bezier(.45,0,.2,1),transform .72s cubic-bezier(.25,.9,.3,1),visibility 0s}
  .deskqr .qr{width:100%;aspect-ratio:1}
  .deskqr .qr svg{display:block;width:100%;height:100%}
}
@media (max-width: 520px){
  :root{ --kA: calc(15px / 10); --kB: calc(12px / 10); --kC: calc(12px / 13); }   /* on a real phone, type is absolute: 15 and 12, Regular */
  /* real phone browser: no fake status bar, 48 tall bar, image area fills what is left */
  :root{ --barh: calc(var(--u)*58.4 + var(--sab)); --stop: calc(var(--u)*156); --hdr: calc(var(--u)*-32); --dotgap: calc(var(--u)*24); }
  html,body{background:#fff}
  /* during checkout the page behind the prototype matches the sheet, so the strip iOS reveals above the keyboard is dark */
  html.ck-dark,html.ck-dark body{background:#0f0f0f}
  .phone{width:100vw;height:100dvh;max-height:none}
  .phone .panel .lab-get{top:auto;bottom:calc(var(--u)*24 + var(--sab))}
  /* Safari 26 tints its toolbar from the topmost fixed element at the bottom edge (its own background-color).
     The prototype fills the screen on phones, so fixing these changes nothing visually. */
  .phone .panel,.phone .order,.phone .payscrim{position:fixed}
  /* 16 under the buttons on phones; the 40 in Figma was home-indicator clearance */
  html .phone.is-open .panel{height:calc(var(--u)*258.6 + var(--sab))}
  html .phone.is-open.is-sizing .panel{height:calc(var(--u)*613.68 + var(--sab))}
  html .bag{padding-bottom:calc(var(--u)*16)}
  html .ostack{padding-bottom:calc(var(--u)*16 + var(--sab))}
  /* Apple Pay on phones: the sheet starts just under the browser top, the cue sits by the side button */
  html .phone{--apTop:calc(var(--u)*64)}
  html .cue{top:calc(var(--u)*209)}
}
.u{position:absolute}
.g{display:block;color:var(--ink);overflow:visible}


/* chrome */
.back{left:calc(var(--u)*16);top:calc(var(--u)*48 + var(--hdr));width:calc(var(--u)*32);height:calc(var(--u)*32);border-radius:50%;background:rgba(0,0,0,.03);display:grid;place-items:center;transition:opacity .4s var(--ease-out)}
.back .g{width:calc(var(--u)*6.4);height:calc(var(--u)*10.4);margin-left:calc(var(--u)*-1)}
.heart{left:calc(var(--u)*330);top:calc(var(--u)*59 + var(--hdr));width:calc(var(--u)*18);height:calc(var(--u)*15);display:grid;place-items:center}
.heart .g{width:100%;height:100%}
.cart{left:calc(var(--u)*368);top:calc(var(--u)*58 + var(--hdr));width:calc(var(--u)*18);height:calc(var(--u)*15)}
.cart .shell{position:absolute;left:0;top:0;width:calc(var(--u)*18);height:calc(var(--u)*15)}
.cart .shell .g,.heart .g{width:100%;height:100%}
.cart .count{position:absolute;left:0;top:0;translate:0 calc(var(--u)*1.65);width:100%;height:calc(var(--u)*9.7);display:grid;place-items:center;transform-origin:50% 60%}
.cart .count .g{width:calc(6.84 * var(--kC));height:calc(9.7 * var(--kC));position:absolute;left:50%;top:0;transform:translateX(-50%);transition:opacity .22s var(--ease-out), transform .36s var(--ease-out)}
.cart .count .n1{opacity:0;transform:translate(-50%,40%)}
.cart.one .count .n0{opacity:0;transform:translate(-50%,-40%)}
.cart.one .count .n1{opacity:1;transform:translateX(-50%)}
.cart.bump .count{animation:bump .5s var(--ease-out)}
@keyframes bump{0%{transform:scale(1)}30%{transform:scale(1.35)}100%{transform:scale(1)}}

/* product */
.title{left:calc(var(--u)*16);top:calc(var(--u)*105 + var(--hdr))}
.tl{display:flex;flex-direction:column;gap:calc(1.6 * var(--kA))}   /* 92% leading at 15 */
.price{left:calc(var(--u)*16);top:calc(var(--u)*149 + var(--hdr));opacity:.5}
.stage{left:-1px;top:var(--stop);width:calc(100% + 2px);height:calc(100% - var(--stop) - var(--barh) + 4px);overflow:hidden;background:#fff;touch-action:none;cursor:grab}
.stage:active{cursor:grabbing}
.slide{position:absolute;left:0;top:0;width:100%;height:100%;overflow:hidden;will-change:transform;backface-visibility:hidden}
.par{position:absolute;top:0;bottom:0;left:-36%;right:-36%;will-change:transform}
.boot{position:absolute;inset:0}
.boot video,.boot canvas,.boot .bposter{position:absolute;left:calc(var(--u)*(-6.55 + 402*0.36));top:calc(var(--u)*-35.4);width:calc(var(--u)*422.6);height:calc(var(--u)*563.5);display:block;object-fit:cover;pointer-events:none;background:#fff}
/* the video's edges feather into the page, so no colour difference between video and page can ever draw a line
   (the boot spans 21-79% across and 7-92% down, clear of the feather) */
.boot video,.boot canvas,.boot .bposter{-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 94%,transparent 100%),linear-gradient(to right,transparent 0,#000 8%,#000 92%,transparent 100%);-webkit-mask-composite:source-in;mask-image:linear-gradient(to bottom,transparent 0,#000 5%,#000 94%,transparent 100%),linear-gradient(to right,transparent 0,#000 8%,#000 92%,transparent 100%);mask-composite:intersect}
.shot{position:absolute;left:50%;top:auto;bottom:0;width:calc(100% / 1.72 + 1px);height:min(100%, calc(var(--u)*502.95 + 4px));object-position:50% 50%;margin-left:calc(-100% / 3.44 - .5px);object-fit:cover;display:block;-webkit-user-drag:none;user-select:none;pointer-events:none}
.ph{position:absolute;inset:0;display:grid;place-items:center}
.ph i{position:absolute;inset:0;background:radial-gradient(60% 45% at 50% 46%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%)}
.ph span{position:relative;font:500 calc(var(--u)*11)/1 ui-monospace, "SF Mono", Menlo, monospace;letter-spacing:.14em;color:rgba(0,0,0,.35);text-transform:uppercase}
.ph b{position:absolute;left:50%;top:50%;width:calc(var(--u)*150);height:calc(var(--u)*150);margin:calc(var(--u)*-75) 0 0 calc(var(--u)*-75);border:1px solid rgba(0,0,0,.08);border-radius:50%}
.dots{left:calc(var(--u)*153);top:calc(var(--u)*713);width:calc(var(--u)*96);height:calc(var(--u)*24);border-radius:calc(var(--u)*6);background:rgba(0,0,0,.1);display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*5);padding:0 calc(var(--u)*10);pointer-events:none}
.dots i{flex:none;width:calc(var(--u)*4);height:calc(var(--u)*4);border-radius:50%;background:rgba(0,0,0,.2);transition:background .25s var(--ease-out)}
.dots i.on{background:#fff}
.dots{transition:background-color .35s var(--ease-out),-webkit-backdrop-filter .35s,backdrop-filter .35s}
.dots.photo{background:rgba(0,0,0,.22);-webkit-backdrop-filter:blur(12px) saturate(1.4);backdrop-filter:blur(12px) saturate(1.4)}
.dots.photo i{background:rgba(255,255,255,.4)}
.dots.photo i.on{background:#fff}
/* pagination: every slide gets a dot; the active one is a pill that hands over to the next as you swipe */
.dots{left:calc(var(--u)*165);width:calc(var(--u)*46);display:block!important;padding:0!important}
/* the grid button sits 2 to the right of the dots (Figma H01 · Product-gallery concept 1a / 1b) */
.gbtn{appearance:none;border:0;padding:0;cursor:pointer;left:calc(var(--u)*213);width:calc(var(--u)*24);height:calc(var(--u)*24);border-radius:calc(var(--u)*6);
  background:rgba(0,0,0,.1);color:#b7b7b7;display:grid;place-items:center;top:auto;bottom:calc(var(--barh) + var(--dotgap));
  transition:background-color .35s var(--ease-out),color .3s var(--ease-fade),-webkit-backdrop-filter .35s,backdrop-filter .35s;-webkit-tap-highlight-color:transparent}
.gbtn svg{width:calc(var(--u)*24);height:calc(var(--u)*24);display:block}
.gbtn.photo{background:rgba(0,0,0,.22);-webkit-backdrop-filter:blur(12px) saturate(1.4);backdrop-filter:blur(12px) saturate(1.4)}
.gbtn.on{color:#fff}
html.landing .gbtn{opacity:0!important}
html.land-go .gbtn{transition:none!important}
/* all twelve, 3 by 4: each cell 83 by 104 (radius 12), rows 26 apart, columns spread to the edges */
.ggrid > :first-child{background:#fff}
.ggrid > :first-child:has(video) > img{visibility:hidden}
.ggrid{left:calc(var(--u)*16);top:calc(var(--stop) + var(--u)*3);width:calc(var(--u)*370);height:calc(var(--u)*494);display:grid;
  grid-template-columns:repeat(3,calc(var(--u)*83.5));grid-auto-rows:calc(var(--u)*104);row-gap:calc(var(--u)*26);justify-content:space-between;visibility:hidden;pointer-events:none}
.phone.is-grid .ggrid{visibility:visible;pointer-events:auto}
.stage.gq .slide{visibility:hidden!important}
.ggrid .gc{position:relative;border-radius:calc(var(--u)*12);overflow:hidden;background:#fff;cursor:pointer;opacity:0;-webkit-tap-highlight-color:transparent}
.ggrid .gc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
.ggrid .gc.bot img{object-position:50% 100%}
.ggrid .gc.dim::after{content:"";position:absolute;inset:0;background:rgba(0,0,0,.18);pointer-events:none}
.gclone{position:absolute;overflow:hidden;pointer-events:none;transform:translateZ(0)}
.gclone .ov{position:absolute;inset:0;background:rgba(0,0,0,.18)}
.dots{top:auto!important;bottom:calc(var(--barh) + var(--dotgap));cursor:pointer;overflow:hidden}
.dots i{position:absolute;left:0;top:calc(50% - var(--u)*2.5);width:calc(var(--u)*5);height:calc(var(--u)*5);border-radius:calc(var(--u)*2.5);transition:none!important}


/* bag view: the sheet as checkout */
.phone.is-bagview .panel .inner{visibility:hidden}
/* carrying the title and chip into the bag: the sheet's copies ride the growing top edge, the bag's wait unseen in the same spot */
.phone.bag-carry.is-bagview .panel .inner{visibility:visible}
.phone.bag-carry.is-bagview .panel .inner > .sizer{visibility:hidden}
.phone.bag-carry .panel .inner > .price{opacity:0!important;transition:opacity .22s var(--ease-fade)!important}
.phone.bag-carry .panel .inner .btns{visibility:hidden}
.lab.snapnow{transition:none!important}
.phone.bag-carry .bbtns #bagpay,.phone.bag-carry .bbtns #more{transition:none!important}
.phone.bag-carry .bag > #lines{transform:none!important}
.phone.bag-carry .bag #lines .line:first-child .szchip{opacity:0!important}
.phone.bag-carry .bag > .bag-title{opacity:0!important;transform:none!important;transition:none!important}
.phone.carry-swap .bag > .bag-title,.phone.carry-swap .bag > #lines{transition:none!important}
.chip .cp-pre,.chip .cp-val{display:flex;align-items:center;flex:none}
.chip{overflow:hidden}
.bag{position:absolute;left:0;right:0;bottom:var(--sab);padding:calc(var(--u)*32) calc(var(--u)*16 + 1px) calc(var(--u)*40);display:flex;flex-direction:column;opacity:0;pointer-events:none;transition:opacity .3s var(--ease-out)}
.phone.is-bagview .bag{opacity:1;transition:none}
.phone.is-bagview.is-open .bag{pointer-events:auto}
/* same build as the Get it now sheet: each part rises and fades in, top to bottom */
.bag > :not(.bbtns){opacity:0;transform:translateY(calc(var(--u)*10));transition:opacity var(--dur-fade) var(--ease-fade),transform var(--dur-move) var(--ease-move)}
.phone.is-open .bag > :not(.bbtns){opacity:1;transform:none}
.phone.is-open .bag > .bag-title{transition-delay:.14s}
.phone.is-open .bag > #lines{transition-delay:.17s}
.picker.nog #genhead,.picker.nog #gtog{display:none}
.phone.is-open .bag > #addsize,.phone.is-open .bag > #picker{transition-delay:.19s}
.phone.is-open .bag > .rule,.phone.is-open .bag > .total,.phone.is-open .bag > #methods{transition-delay:.2s}
.phone.is-open .bag > #addsize{opacity:.5}
.phone.is-open .bag > #addsize.on{opacity:1}
.bag .g{color:#fff;display:block}
.lbl{box-sizing:border-box;height:calc(var(--u)*27.04);padding-top:calc(var(--u)*.96);display:flex;align-items:flex-start;flex:none}
.lbl .g{color:rgba(255,255,255,.5)}
.lbl.note{height:calc(var(--u)*13.8);padding-top:calc(var(--u)*1.2);margin-top:calc(var(--u)*4);margin-bottom:calc(var(--u)*32)}
#baghead .g{color:#fff}
.bag-title{margin-top:calc(var(--u)*16.96);margin-bottom:calc(var(--u)*16.7)}
.bag-title .g{display:block}
/* the full bag: the boot's title and size pill step right to make room for its picture, which sits where the title was */
.bag-title{position:relative}
.bthumb{position:absolute;top:0;left:calc(var(--u)*-68);border-radius:calc(var(--u)*8);background:#fff;overflow:hidden;opacity:0;transform:scale(.9);transform-origin:0 0;pointer-events:none}
.bthumb img{width:100%;height:100%;object-fit:cover;display:block}
.phone.bag-full .bag-title{left:calc(var(--u)*68)}
.phone.bag-full .bthumb{opacity:1;transform:none}
#lines .szchip{position:relative}
.phone.bag-full #lines .szchip{left:calc(var(--u)*68)}
/* the product just added: no picture, its name large above it (the sheet's title lands here); other items are picture rows */
#lines{margin-bottom:calc(var(--u)*16)}
#lines .line{display:flex;align-items:center;justify-content:space-between;gap:0;height:calc(var(--u)*32);margin:0 0 calc(var(--u)*8)}   /* Your bag at full opacity */
.line{display:flex;align-items:flex-start;gap:calc(var(--u)*12);margin-bottom:calc(var(--u)*16)}   /* every product: picture left, then name and price, then size and quantity */
.line .th,.bthumb{flex:none;width:calc(var(--u)*56);height:calc(var(--u)*56);border-radius:calc(var(--u)*8);background:#fff;display:grid;place-items:center;overflow:hidden}
.line .th img{width:100%;height:100%;object-fit:cover}
.line .th svg{width:70%;height:70%}
.line .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:calc(var(--u)*16.7)}
.line .nm{display:flex;justify-content:space-between;align-items:flex-start;gap:calc(var(--u)*12)}
.line .nm .g{display:block}
.line .nmt{display:flex;flex-direction:column;gap:calc(var(--u)*4)}
.bag > #addsize{margin-left:calc(var(--u)*60)}   /* lines up with the product's text: it belongs to that product */
.line .nm .pr{flex:none}
.line .ctl{display:flex;justify-content:space-between;align-items:center;height:calc(var(--u)*32)}
.bag > #addsize{display:none!important}
.lbl#baghead{justify-content:space-between;align-items:center;padding-top:0}
.bagpill{position:relative;height:calc(var(--u)*24);min-width:calc(var(--u)*24);padding:0 calc(var(--u)*10);border-radius:999px;background:rgba(255,255,255,.08);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.bagpill > *{grid-area:1/1;display:flex;align-items:center;transition:opacity .3s var(--ease-fade),transform .45s var(--ease-move)}
.bagpill .ch svg{width:calc(var(--u)*12);height:calc(var(--u)*12);color:#fff}
.bagpill .ch{opacity:0;transform:translateY(calc(var(--u)*-4))}
.bagpill.full{padding:0}
.bagpill.full .pl{opacity:0;transform:translateY(calc(var(--u)*4))}
.bagpill.full .ch{opacity:1;transform:none}
.others .line{margin:0;padding:calc(var(--u)*16) 0;border-top:1px solid rgba(255,255,255,.1)}
.others .line:last-child{padding-bottom:calc(var(--u)*24)}
.bfill{flex:none}
.others .olbl{box-sizing:border-box;height:calc(var(--u)*27.04);padding-top:calc(var(--u)*.96);margin-bottom:calc(var(--u)*16)}
.others .olbl .g{color:rgba(255,255,255,.5)}
#oprule{margin-bottom:calc(var(--u)*20)}
.szchip{height:calc(var(--u)*31);padding:0 calc(var(--u)*16);border-radius:999px;background:rgba(255,255,255,.05);display:flex;align-items:center;cursor:pointer;transition:background .2s var(--ease-out)}
.szchip.editing{background:#fff}.szchip.editing .g{color:#000}
.step{display:flex;align-items:center;gap:calc(var(--u)*6)}
.step i{width:calc(var(--u)*32);height:calc(var(--u)*32);border-radius:calc(var(--u)*6);background:rgba(255,255,255,.05);display:grid;place-items:center;cursor:pointer;transition:transform .2s var(--ease-out),background .2s}
.step i:active{transform:scale(.92);background:rgba(255,255,255,.12)}
.step i svg{width:calc(var(--u)*12);height:calc(var(--u)*12);color:#fff;overflow:visible}
.step .n{min-width:calc(var(--u)*26);display:grid;place-items:center}
.addsize{height:calc(var(--u)*31);display:flex;align-items:center;align-self:flex-start;cursor:pointer;opacity:.5;margin-top:calc(var(--u)*-2.48);margin-bottom:calc(var(--u)*22.02)}
.addsize.on{opacity:1}
.drawer{overflow:hidden;max-height:0}   /* lands at once: morphBag moves it, welded to the sheet */
.picker .pk-in{padding-top:0}
.prule{display:block;height:calc(var(--u)*1);background:rgba(255,255,255,.1);margin-bottom:calc(var(--u)*12)}   /* hairline, then 12 to the Gender text box */
.phone.sz-show .sizer > .prule{opacity:1;transition:opacity .4s var(--ease-fade) .08s}
.gtog{position:relative;height:calc(var(--u)*44);border-radius:calc(var(--u)*12);background:rgba(255,255,255,.1);padding:calc(var(--u)*2);display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--u)*4);margin-bottom:calc(var(--u)*24)}
.gtog .thumb{position:absolute;left:calc(var(--u)*2);top:calc(var(--u)*2);bottom:calc(var(--u)*2);width:calc(50% - var(--u)*4);border-radius:calc(var(--u)*10);background:#fff;transition:transform .5s var(--ease-move)}
.gtog.w .thumb{transform:translateX(calc(100% + var(--u)*4))}
.gopt{position:relative;display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.gopt .g{color:#fff;transition:color .35s var(--ease-fade)}
.gtog:not(.w) .gopt[data-g=M] .g,.gtog.w .gopt[data-g=W] .g{color:#0e0e0e}
.picker .head{box-sizing:border-box;height:calc(var(--u)*23.04);padding-top:calc(var(--u)*.96);display:flex;align-items:flex-start;opacity:.5}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:calc(var(--u)*8);padding-bottom:calc(var(--u)*32)}
.cell{height:calc(var(--u)*43);border-radius:calc(var(--u)*8);background:rgba(255,255,255,.05);display:grid;place-items:center;cursor:pointer;transition:background .2s var(--ease-out)}
.cell:active{background:rgba(255,255,255,.12)}
.cell.sel{background:#fff}.cell.sel .g{color:#000}
.rule{height:calc(var(--u)*1);background:rgba(255,255,255,.1);margin-bottom:calc(var(--u)*12)}   /* hairline above subtotal, 12 to its text box */
.total{display:flex;justify-content:space-between;align-items:center;height:calc(var(--u)*13.8);margin-bottom:0}   /* hugs the text box (15 × 92%) */
.total .l .g{color:rgba(255,255,255,.5)}
.methods .m,.m.ghost{height:calc(var(--u)*52);border-radius:calc(var(--u)*12);background:rgba(255,255,255,.05);display:flex;align-items:center;padding:0 calc(var(--u)*18);margin-bottom:calc(var(--u)*8);cursor:pointer}
.methods .m:active{background:rgba(255,255,255,.12)}
.methods .pad{height:calc(var(--u)*16)}
.bbtns{display:flex;flex-direction:column-reverse;position:relative;z-index:2}
.bag .ghost{z-index:1}
.bbtns #bagpay{margin-bottom:calc(var(--u)*8);transition:margin var(--dur-sheet) var(--ease-sheet),opacity var(--dur-fade) var(--ease-fade),transform var(--dur-move) var(--ease-move)}
.bbtns #more{transition:flex-basis var(--dur-sheet) var(--ease-sheet),opacity .3s var(--ease-fade),transform var(--dur-move) var(--ease-move)}
.phone.methods-open .bbtns #more{flex-basis:0!important;opacity:0!important;pointer-events:none}
.phone.methods-open .bbtns #bagpay{margin-bottom:0}
.bbtns .btn{flex:0 0 calc(var(--u)*48)}
.pay .amt{position:absolute;left:calc(var(--u)*18);top:calc(var(--u)*332);font-family:ui-rounded,"SF Pro Rounded","SF Compact Rounded",-apple-system,system-ui,sans-serif;font-weight:500;font-size:calc(var(--u)*30);line-height:calc(var(--u)*36);letter-spacing:calc(var(--u)*0.73);color:#333;mix-blend-mode:multiply;font-variant-numeric:tabular-nums}



/* ---------- Apple Pay sheet (iOS 26 layout, from Aaron's device screenshot) ---------- */
.phone{--apTop:calc(var(--u)*118)}
.phone .pay{top:var(--apTop);bottom:calc(var(--u)*8 + var(--sab));height:auto;z-index:20}
.pay .ap-body{position:absolute;inset:0;border-radius:calc(var(--u)*46);background:linear-gradient(180deg,rgba(250,250,253,.66),rgba(242,242,247,.58));-webkit-backdrop-filter:blur(28px) saturate(1.9) brightness(1.08);backdrop-filter:blur(28px) saturate(1.9) brightness(1.08);box-shadow:0 calc(var(--u)*10) calc(var(--u)*50) rgba(0,0,0,.28),inset 0 0 0 .5px rgba(255,255,255,.9),inset 0 1px 1px rgba(255,255,255,.95)}
.pay .ap{position:absolute;inset:0;font-family:-apple-system,"SF Pro Text","SF Pro",system-ui,"Helvetica Neue",sans-serif;color:#000;-webkit-font-smoothing:antialiased;border-radius:calc(var(--u)*46);overflow:hidden}
.pay .ap-head{position:absolute;left:0;right:0;top:0;height:calc(var(--u)*70);z-index:3;pointer-events:none}
.pay .ap-head > *{pointer-events:auto}
.pay .ap-head::before{content:"";position:absolute;left:0;right:0;top:0;height:calc(var(--u)*92);-webkit-backdrop-filter:blur(18px) saturate(1.7);backdrop-filter:blur(18px) saturate(1.7);background:linear-gradient(180deg,rgba(240,240,245,.94) 0%,rgba(240,240,245,.82) 55%,rgba(240,240,245,0) 100%);-webkit-mask:linear-gradient(180deg,#000 62%,transparent 100%);mask:linear-gradient(180deg,#000 62%,transparent 100%);opacity:0;transition:opacity .2s var(--ease-out)}
.pay.scrolled .ap-head::before{opacity:1}
.pay .ap-logo{position:absolute;left:calc(50% - var(--u)*29);top:calc(var(--u)*22);width:calc(var(--u)*58);height:calc(var(--u)*30)}
.pay .ap-close{position:absolute;left:calc(var(--u)*15);top:calc(var(--u)*14);width:calc(var(--u)*42);height:calc(var(--u)*42);border-radius:50%;background:rgba(255,255,255,.82);-webkit-backdrop-filter:blur(12px) saturate(1.6);backdrop-filter:blur(12px) saturate(1.6);box-shadow:0 calc(var(--u)*2) calc(var(--u)*10) rgba(0,0,0,.1),inset 0 0 0 .5px rgba(0,0,0,.06),inset 0 1px 1px #fff;display:grid;place-items:center;cursor:pointer;transition:transform .2s var(--ease-out)}
.pay .ap-close:active{transform:scale(.92)}
.pay .ap-x{width:calc(var(--u)*30);height:calc(var(--u)*30);color:#000}
.pay .ap-scroll{position:absolute;inset:0;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;touch-action:pan-y;scrollbar-width:none;padding:calc(var(--u)*80) calc(var(--u)*16) calc(var(--u)*96);display:flex;flex-direction:column;align-items:center}
.pay .ap-scroll::-webkit-scrollbar{display:none}
.pay .ap-merchant{font-size:calc(var(--u)*17);line-height:calc(var(--u)*22);color:rgba(60,60,67,.6);letter-spacing:-.024em}
.pay .ap-amt{margin-top:calc(var(--u)*1);font-size:calc(var(--u)*34);line-height:calc(var(--u)*41);font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.pay .ap-cardart{position:relative;flex:none;margin-top:calc(var(--u)*16);width:calc(var(--u)*191);height:calc(var(--u)*120);border-radius:calc(var(--u)*10);background:url(card-art.webp) center/cover;box-shadow:0 calc(var(--u)*10) calc(var(--u)*24) rgba(190,120,170,.28),0 calc(var(--u)*2) calc(var(--u)*6) rgba(0,0,0,.08),inset 0 0 0 .5px rgba(255,255,255,.5);color:rgba(255,255,255,.92)}
.pay .ap-cardlogo{position:absolute;left:calc(var(--u)*13);top:calc(var(--u)*11);width:calc(var(--u)*13);height:calc(var(--u)*16);filter:drop-shadow(0 0 .5px rgba(0,0,0,.12))}
.pay .ap-mc{position:absolute;right:calc(var(--u)*11);bottom:calc(var(--u)*12);width:calc(var(--u)*30);height:calc(var(--u)*19)}
.pay .ap-pill{margin-top:calc(var(--u)*16);height:calc(var(--u)*24);padding:0 calc(var(--u)*14);border-radius:999px;background:rgba(118,118,128,.12);display:flex;align-items:center;font-size:calc(var(--u)*15);font-weight:590;letter-spacing:-.012em;color:rgba(60,60,67,.78);cursor:pointer}
.pay .ap-card{flex:none;align-self:stretch;margin-top:calc(var(--u)*12);background:#fff;border-radius:calc(var(--u)*26);padding:calc(var(--u)*14) calc(var(--u)*18) calc(var(--u)*14) calc(var(--u)*21);display:flex;align-items:flex-start;gap:calc(var(--u)*15)}
.pay .ap-pill + .ap-card{margin-top:calc(var(--u)*22)}
.pay .ap-ico{width:calc(var(--u)*36);height:calc(var(--u)*36);border-radius:50%;flex:none;display:grid;place-items:center;overflow:hidden}
.pay .ap-ico svg{width:100%;height:100%}
.pay .ap-green{background:linear-gradient(180deg,#41c463,#2e9a49)}
.pay .ap-blue{background:linear-gradient(180deg,#4b9be0,#2a6eb2)}
.pay .ap-brown{background:linear-gradient(180deg,#a98266,#8a634a)}
.pay .ap-gray{background:linear-gradient(180deg,#a1a1a6,#7c7c80)}
.pay .ap-text{flex:1;min-width:0;display:flex;flex-direction:column}
.pay .ap-t17{font-size:calc(var(--u)*17);line-height:calc(var(--u)*22);letter-spacing:-.024em}
.pay .ap-t15{font-size:calc(var(--u)*15);line-height:calc(var(--u)*20);letter-spacing:-.012em}
.pay .ap-sec{color:rgba(60,60,67,.6)}
.pay .apchev{flex:none;width:calc(var(--u)*12);height:calc(var(--u)*18);color:rgba(60,60,67,.45);align-self:center}
.pay .ap-foot{position:absolute;left:0;right:0;bottom:0;height:calc(var(--u)*84);z-index:3}
.pay .ap-blur{position:absolute;inset:0;-webkit-backdrop-filter:blur(18px) saturate(1.7);backdrop-filter:blur(18px) saturate(1.7);background:linear-gradient(180deg,rgba(244,245,252,0) 0%,rgba(244,245,252,.8) 38%,rgba(246,247,253,.92) 100%);-webkit-mask:linear-gradient(180deg,transparent 0,#000 34%);mask:linear-gradient(180deg,transparent 0,#000 34%)}
.pay .ap-confirm{position:absolute;left:0;right:0;bottom:calc(var(--u)*22);height:calc(var(--u)*28);display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*7);font-size:calc(var(--u)*17);letter-spacing:-.024em;cursor:pointer}
.pay .ap-cicon{width:calc(var(--u)*26);height:calc(var(--u)*24)}
.pay .done{z-index:4;background:rgba(246,246,250,.6);-webkit-backdrop-filter:blur(28px) saturate(1.9) brightness(1.08);backdrop-filter:blur(28px) saturate(1.9) brightness(1.08);border-radius:calc(var(--u)*46)}
/* paid: the order page is built under the dim while Done shows; the sheet then leaves and uncovers it */
.phone.pay-reveal .payscrim{z-index:15;position:absolute!important}
/* Safari colours its bars from the fixed layers at the screen edges: once the white page is in place under Done,
   it is the only fixed layer left, so the status bar and toolbar come up white */
.phone.pay-reveal .panel,.phone.pay-reveal .ck{display:none!important}
.phone.pay-reveal .order{z-index:14;opacity:1;visibility:visible;transition:none}
.phone.pay-reveal:not(.is-placed) .ostack{opacity:0}
.phone.pay-reveal .pay{opacity:1!important;transition:transform .56s var(--ease-sheet),top .56s var(--ease-sheet),visibility 0s!important}   /* the sheet slides away; it never just vanishes */
/* scrim */
.scrim{inset:0;background:rgba(0,0,0,.5);-webkit-backdrop-filter:blur(0px);backdrop-filter:blur(0px);opacity:0;pointer-events:none;transition:opacity .6s var(--ease-fade),-webkit-backdrop-filter .6s var(--ease-fade),backdrop-filter .6s var(--ease-fade)}

/* panel: the Get it now bar that becomes the sheet */
.panel{left:-1px;bottom:0;width:calc(100% + 2px);height:var(--barh);background:#000;border-radius:0;overflow:hidden;overflow:clip;transition:height var(--dur-sheet) var(--ease-sheet),background-color .5s var(--ease-fade),border-radius .5s var(--ease-fade),transform .5s var(--ease-out),filter .5s var(--ease-out),opacity .5s var(--ease-out);will-change:height,transform;cursor:pointer}
/* the label is pinned to the bottom of the bar, where it rests, so the collapsing sheet never carries it: it only fades */
.panel .lab-get{position:absolute;left:0;right:0;bottom:calc(var(--u)*45.6 + var(--sab));display:flex;justify-content:center;transition:opacity .3s var(--ease-out) .24s}
.panel .lab-get .g{color:#fff}
.panel .inner{position:absolute;inset:0;pointer-events:none}
.panel .inner > *{opacity:0;transform:translateY(calc(var(--u)*10));transition:opacity var(--dur-fade) var(--ease-fade),transform var(--dur-move) var(--ease-move)}
.panel .title{top:calc(var(--u)*33.2);left:calc(var(--u)*16 + 1px)}
.panel .title .g,.panel .price .g{color:#fff}
.panel .price{top:calc(var(--u)*75.6 + (var(--u)*31 - 7.6 * var(--kA)) / 2);left:auto;right:calc(var(--u)*16 + 1px)}
.chip{left:calc(var(--u)*16 + 1px);right:auto;top:calc(var(--u)*75.6);height:calc(var(--u)*31);padding:0 calc(var(--u)*16);border-radius:999px;background:rgba(255,255,255,.05);display:flex;align-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.chip .g{color:#fff;transition:color .2s var(--ease-out)}
.chip{transition:opacity var(--dur-fade) var(--ease-fade),transform var(--dur-move) var(--ease-move),background-color .2s var(--ease-out)!important}
.phone.is-sizing .panel .chip{background:#fff}
.phone.is-sizing .panel .chip .g{color:#0e0e0e}
/* size picker inside the Get it now sheet */
.sizer{left:calc(var(--u)*16 + 1px);top:calc(var(--u)*138.6);width:calc(var(--u)*370)}
.sizer .head{box-sizing:border-box;height:calc(var(--u)*23.04);padding-top:calc(var(--u)*.96);display:flex;align-items:flex-start}
.sizer .head .g{color:#fff}
.sizer > *{opacity:0}
.phone.sz-show .sizer > .head{opacity:.5}
.phone.sz-show .sizer > .gtog,.phone.sz-show .sizer > .grid4,.phone.sz-show .sizer .cell{opacity:1}
.sizer .grid4{padding-bottom:0}
.sizer .cell .g{color:#fff;display:block}
.sizer .cell.sel .g{color:#0e0e0e}
.phone.is-open .panel .inner > .sizer{opacity:1;transform:none;pointer-events:none}
.sizer .cell{transition:background-color .2s var(--ease-out)}
.phone.sz-show .sizer{pointer-events:auto!important}
.btns{transition:top var(--dur-sheet) var(--ease-sheet)!important}
.phone.is-sizing .btns{top:calc(var(--u)*493.68)}
.phone.is-open.is-sizing .panel{height:calc(var(--u)*637.68 + var(--sab))}
/* closing the size picker: the sheet settles down instead of dropping (eases in gently, long soft landing) */
.phone.sz-closing .panel{transition-duration:.66s;transition-timing-function:cubic-bezier(0.4, 0, 0.12, 1)}
.phone.sz-closing .btns{transition:top .66s cubic-bezier(0.4, 0, 0.12, 1)!important}   /* the buttons ride the same curve, so they stay put on screen */
.btns{left:calc(var(--u)*16 + 1px);top:calc(var(--u)*138.6);width:calc(var(--u)*370);height:calc(var(--u)*104);display:flex;flex-direction:column;gap:calc(var(--u)*8);opacity:1!important;transform:none!important}
.btn{flex:0 0 calc(var(--u)*48);height:calc(var(--u)*48);border-radius:calc(var(--u)*12);display:grid;place-items:center;position:relative;overflow:hidden;cursor:pointer;opacity:0;transform:translateY(calc(var(--u)*12));transition:opacity var(--dur-fade) var(--ease-fade),transform var(--dur-move) var(--ease-move)}
.btn:active{transform:scale(.97)!important}
.btn.sec{background:rgba(255,255,255,.05)}
.btn.sec .g{color:#fff}
.btn.pri{background:#fcfcfc}
.btn.pri .g{color:#0e0e0e;width:calc(var(--u)*72);height:calc(var(--u)*10)}
.btn .lab{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*10);transition:opacity .3s var(--ease-fade),transform .45s var(--ease-move)}
.btn .lab.hide{opacity:0;transform:translateY(calc(var(--u)*5));pointer-events:none}
.lab-keep .g{color:#fff}
/* switching the open sheet into the checkout view */
.phone.bag-swap .panel .inner > *:not(.title):not(.chip){opacity:0!important;transform:translateY(calc(var(--u)*-6))!important;transition:opacity .28s var(--ease-fade),transform .4s var(--ease-move)!important}
.phone.bag-swap .panel .btns .btn{opacity:0!important;transition:opacity .28s var(--ease-fade)!important}
.phone.bag-enter .bag > *,.phone.bag-enter .bbtns .btn{opacity:0!important;transform:translateY(calc(var(--u)*14))!important;transition:none!important}
.phone.bag-enter .bbtns .btn{transform:translateY(calc(var(--u)*22))!important}
.panel,.pay{touch-action:none}
.check{width:calc(var(--u)*11.4);height:calc(var(--u)*8.9);transform:scale(.55);transform-origin:50% 60%;transition:transform .55s cubic-bezier(.34,1.56,.64,1) .04s}
.check path{stroke-dasharray:14;stroke-dashoffset:14;transition:stroke-dashoffset .42s var(--ease-out) .06s}
.lab-added:not(.hide) .check{transform:scale(1)}
.lab-added:not(.hide) .check path{stroke-dashoffset:0}
.check.done{transform:none!important}.check.done path{stroke-dashoffset:0!important;transition:none!important}
#more .lab .g{color:#fff}
#more .lab,#more .lab.hide{transform:none!important;transition:opacity .2s var(--ease-fade)}
#more .lab:not(.hide){transition-delay:.14s}   /* out, then in: the words change, nothing moves */

/* states */
.phone.is-open .scrim{opacity:1;pointer-events:auto;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);transition:opacity var(--dur-scrim) var(--ease-fade),-webkit-backdrop-filter 1.1s var(--ease-fade),backdrop-filter 1.1s var(--ease-fade)}
.phone.is-open .panel{background:#0f0f0f;height:calc(var(--u)*282.6 + var(--sab));border-radius:calc(var(--u)*24) calc(var(--u)*24) 0 0;cursor:default}
.phone.is-open .panel .lab-get{opacity:0;transition:opacity .14s var(--ease-out)}
.panel .lab-co{opacity:0}
.panel .lab-co .g{color:#fff}
.panel .lab-co .g{color:#fff}
.phone.has-bag .panel .lab-gin{opacity:0}
.phone.has-bag:not(.is-open) .panel .lab-co{opacity:1}
.phone.is-open .panel .inner{pointer-events:auto}
.phone.is-open .panel .inner > *{opacity:1;transform:none}
.phone.is-open .panel .inner > .price{opacity:.5}
.phone.is-open .panel .title{transition-delay:.16s}
.phone.is-open .panel .chip{transition:opacity var(--dur-fade) var(--ease-fade) .24s,transform var(--dur-move) var(--ease-move) .24s,background-color .2s var(--ease-out)!important}
.phone.is-open .panel .price{transition-delay:.26s}
.phone.is-open .btn{opacity:1;transform:none}
.phone.is-open .btn.sec{transition-delay:.3s}
.phone.is-open .btn.pri{transition-delay:.24s}
.payscrim{left:-1px;right:-1px;top:0;bottom:-1px;background:rgba(0,0,0,.4);opacity:0;pointer-events:none;transition:opacity .7s var(--ease-fade)}
.phone.is-pay .payscrim,.phone.pay-out .payscrim{opacity:1;pointer-events:auto}
.pay{left:calc(var(--u)*8);bottom:calc(var(--u)*8 + var(--sab));width:calc(var(--u)*386);height:calc(var(--u)*460);transform:translateY(calc(100% + var(--u)*30));transition:transform .56s var(--ease-sheet);will-change:transform;}
.pay .x{position:absolute;right:calc(var(--u)*8);top:calc(var(--u)*6);width:calc(var(--u)*56);height:calc(var(--u)*56);cursor:pointer}
.pay .side{position:absolute;left:0;right:0;bottom:0;height:calc(var(--u)*96);cursor:pointer}
.pay .done{position:absolute;inset:0;background:#fff;display:grid;place-items:center;align-content:center;gap:calc(var(--u)*14);opacity:0;pointer-events:none;transition:opacity .3s var(--ease-out)}
.pay .ring{width:calc(var(--u)*64);height:calc(var(--u)*64);border-radius:50%;border:calc(var(--u)*3) solid #0a84ff;display:grid;place-items:center;transform:scale(.6);transition:transform .5s cubic-bezier(.34,1.56,.64,1)}
.pay .ring .check{width:calc(var(--u)*26);height:calc(var(--u)*20);color:#0a84ff}
.pay .ring .check path{stroke-dashoffset:14;transition:stroke-dashoffset .4s var(--ease-out) .2s}
.pay .done em{font:600 calc(var(--u)*17)/1 -apple-system, system-ui, sans-serif;font-style:normal;color:#000;letter-spacing:-.01em}
.phone.is-pay .pay{transform:translateY(0)}
.pay{visibility:hidden;transition:transform .56s var(--ease-sheet),visibility 0s linear .6s}
.phone.is-pay .pay,.phone.is-paid .pay{visibility:visible;transition:transform .56s var(--ease-sheet),visibility 0s}   /* never seen below checkout, even when iOS scrolls the page for the keyboard */
.pay .done{display:none}
/* paid, as iOS does it: the sheet shrinks to the amount and the card, the footer reads Processing Payment, then Done */
.phone .pay{transition:transform .56s var(--ease-sheet),top .56s var(--ease-sheet),visibility 0s linear .6s}
.phone.is-pay .pay,.phone.is-paid .pay{transition:transform .56s var(--ease-sheet),top .56s var(--ease-sheet),visibility 0s}
.phone.is-paid{--apTop:calc(100% - var(--u)*380 - var(--sab))}
.pay .ap-pill,.pay .ap-card,.pay .ap-confirm,.pay .ap-close{transition:opacity .24s var(--ease-fade)}
.phone.is-paid .pay .ap-pill,.phone.is-paid .pay .ap-card,.phone.is-paid .pay .ap-confirm,.phone.is-paid .pay .ap-close{opacity:0;pointer-events:none}
.pay .ap-status{position:absolute;z-index:5;left:0;right:0;bottom:calc(var(--u)*22);height:calc(var(--u)*28);pointer-events:none}
.pay .ap-status > span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*8);font-size:calc(var(--u)*17);letter-spacing:-.024em;opacity:0;transition:opacity .24s var(--ease-fade)}
.pay .st-proc{color:rgba(60,60,67,.6)}
.pay .st-proc i{width:calc(var(--u)*16);height:calc(var(--u)*16);border-radius:50%;border:calc(var(--u)*2) solid rgba(60,60,67,.18);border-top-color:rgba(60,60,67,.6);animation:apspin .8s linear infinite}
@keyframes apspin{to{transform:rotate(360deg)}}
.pay .st-done svg{width:calc(var(--u)*15);height:calc(var(--u)*12)}
.phone.is-paid .pay .st-proc{opacity:1;transition-delay:.18s}
.phone.pay-done .pay .st-proc{opacity:0;transition-delay:0s}
.phone.pay-done .pay .st-done{opacity:1}
.cue{z-index:30;left:calc(var(--u)*262);top:calc(var(--u)*266);width:calc(var(--u)*121);height:calc(var(--u)*106.67);pointer-events:none;opacity:0;transform:translateX(calc(var(--u)*10));transition:opacity .4s var(--ease-out),transform .5s var(--ease-out)}
.cue em{position:absolute;left:0;width:calc(var(--u)*107);top:50%;transform:translateY(-50%);font-family:"SF Pro", -apple-system, system-ui, sans-serif;font-size:calc(var(--u)*18);font-style:normal;font-weight:400;line-height:calc(var(--u)*21);color:rgba(60,60,67,.5);text-shadow:0 0 calc(var(--u)*6) #fff,0 0 calc(var(--u)*14) #fff,0 0 calc(var(--u)*22) rgba(255,255,255,.9);text-align:right;letter-spacing:0;white-space:nowrap}
.cue i{position:absolute;left:calc(var(--u)*116);top:0;width:calc(var(--u)*5);height:100%;border-radius:999px;background:rgba(60,60,67,.32);box-shadow:0 0 calc(var(--u)*8) rgba(255,255,255,.9);animation:cue 1.6s ease-in-out infinite}
@keyframes cue{0%,100%{opacity:.55}50%{opacity:1}}
.phone.is-pay .cue{opacity:1;transform:none;transition-delay:.35s}
.phone.is-paid .cue{opacity:0;transition-delay:0s}

/* order placed */
/* landing: nothing shows until the asset is ready; the video stays invisible until its first real frame is on screen,
   with the poster (that same frame) under it, so iOS's black video layer is never seen */
html.land-go .back,html.land-go .heart,html.land-go .cart,html.land-go .title,html.land-go .price,html.land-go .dots{transition:none!important}
html.landing .boot,html.landing .title,html.landing .price,html.landing .back,html.landing .heart,html.landing .cart,html.landing .dots,html.landing .panel{opacity:0!important}
.boot video{opacity:0;transition:opacity .2s linear}
.boot video.on{opacity:1}
/* the order placed page is its own page load, so iOS sets its status bar and toolbar from a page that is white
   from the first frame; the two loads crossfade */
/* the reload always happens on plain white: the page fades to white first, so white swaps for white and nothing can flash */
.phone.to-white .order{opacity:1;visibility:visible;transition:opacity .5s var(--ease-fade),visibility 0s}
.phone.to-white .ostack,.phone.to-white .odsheet,.phone.to-white .odscrim{visibility:hidden}
html.boot-placed,html.boot-placed body{background:#fff}
html.boot-placed .phone > :not(.order){display:none!important}
html.boot-placed .order{opacity:1!important;visibility:visible!important;transition:none!important}
html.boot-placed:not(.placed-go) .ostack{opacity:0}   /* plain white until the entrance starts */
/* ---------- order placed (Figma H05): white page, check, four lines, the boot coming toward you ---------- */
.order{inset:0;background:#fff;color:#000;opacity:0;visibility:hidden;transition:opacity .6s var(--ease-fade),visibility 0s linear .6s;overflow:hidden}
.phone.is-placed .order{opacity:1;visibility:visible;transition:opacity .6s var(--ease-fade),visibility 0s}
/* once the white page is up, the layers under it leave the page entirely: iOS tints the status bar and toolbar from
   whatever fixed layer touches each edge, even a faded one, so only the white page may be there */
.phone.placed-clean .scrim,.phone.placed-clean .panel,.phone.placed-clean .payscrim,.phone.placed-clean .pay,.phone.placed-clean .cue,.phone.placed-clean .ck{display:none!important}
.order .g{color:#000}
.ostack{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding:calc(var(--u)*54 + var(--hdr)) calc(var(--u)*16) calc(var(--u)*40 + var(--sab));box-sizing:border-box}
.oring2{width:calc(var(--u)*32);height:calc(var(--u)*32);border-radius:50%;box-shadow:inset 0 0 0 1.5px #000;display:grid;place-items:center;flex:none;color:#000}
.oring2 svg{width:calc(var(--u)*14);height:calc(var(--u)*14);overflow:visible}
.oring2 path{stroke-dasharray:14;stroke-dashoffset:14}
.phone.is-placed .oring2 path{stroke-dashoffset:0;transition:stroke-dashoffset .42s cubic-bezier(.65,0,.35,1) .42s}
.otxt{margin-top:calc(var(--u)*16);display:flex;flex-direction:column;align-items:center;flex:none}
.otxt .ln{display:flex;justify-content:center;align-items:center;height:calc(9.2 * var(--kA))}
/* the check, the four lines and the photo are one plane: they tilt, swing and land together */
.oplane{width:100%;flex:1 1 auto;min-height:0;display:flex;flex-direction:column;align-items:center;transform-origin:50% 100%;will-change:transform,opacity}
.ohero{margin-top:calc(var(--u)*40);width:100%;flex:1 1 auto;min-height:0;border-radius:calc(var(--u)*12);overflow:hidden;background:#ececec}
.ohero-in{width:100%;height:100%;will-change:transform}
.ohero img{width:100%;height:100%;object-fit:cover;display:block}
.obtns{margin-top:calc(var(--u)*8);width:100%;display:flex;flex-direction:column;gap:calc(var(--u)*8);flex:none}
.okeep,.odetb{height:calc(var(--u)*48);border-radius:calc(var(--u)*12);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .2s var(--ease-out)}
.okeep{background:#0f0f0f}.okeep .g{color:#fff}
.odetb{background:rgba(15,15,15,.1)}.odetb .g{color:#000}
.okeep:active,.odetb:active{transform:scale(.97)}
/* order details: the summary as a dark sheet over the white page */
.odscrim{position:absolute;inset:0;background:rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .6s var(--ease-fade)}
.order.det .odscrim{opacity:1;pointer-events:auto}
.odsheet{position:absolute;left:0;right:0;bottom:0;background:#0f0f0f;color:#fff;border-radius:calc(var(--u)*24) calc(var(--u)*24) 0 0;padding:calc(var(--u)*32) calc(var(--u)*16) calc(var(--u)*40 + var(--sab));transform:translateY(100%);transition:transform var(--dur-sheet) var(--ease-sheet);display:flex;flex-direction:column;gap:calc(var(--u)*32)}
.order.det .odsheet{transform:none}
.odsheet .g{color:#fff}
.ocontent{display:flex;flex-direction:column;gap:calc(var(--u)*8)}
.ocard{background:rgba(255,255,255,.05);border-radius:calc(var(--u)*12)}
.ln{display:block;height:calc(var(--u)*12.88)}
.ln .g{display:block;position:relative;top:calc(var(--u)*1.9)}
.otxt .ln .g{top:0}
.dim{opacity:.5}
.orow{display:flex;justify-content:space-between;align-items:flex-start}
.orule{height:1px;background:rgba(255,255,255,.1)}
.oitem{padding:calc(var(--u)*12) calc(var(--u)*16) calc(var(--u)*12) calc(var(--u)*12);display:flex;align-items:center;gap:calc(var(--u)*16)}
.othumb{width:calc(var(--u)*68);height:calc(var(--u)*68);border-radius:calc(var(--u)*6);background:#fff;overflow:hidden;flex:none}
.othumb img{width:100%;height:100%;display:block}
.otext{display:flex;flex-direction:column;gap:calc(var(--u)*8)}
.oname .g{display:block;color:#fff}
.osum{padding:calc(var(--u)*16);display:flex;flex-direction:column;gap:calc(var(--u)*12)}
.odclose{height:calc(var(--u)*48);border-radius:calc(var(--u)*12);background:rgba(255,255,255,.05);display:grid;place-items:center;cursor:pointer}
.phone.is-placed .scrim,.phone.is-placed .panel,.phone.is-placed .pay,.phone.is-placed .cue,.phone.is-placed .payscrim,.phone.is-placed .ck{pointer-events:none!important}
/* ---------- checkout: the cart sheet grows into the page ---------- */
.phone.is-checkout .panel{border-radius:0!important;background:#0f0f0f!important;cursor:default}
.phone.is-checkout .bag{opacity:0!important;pointer-events:none!important;transition:opacity .28s var(--ease-fade)!important}
.ck{inset:0;visibility:hidden;opacity:0;pointer-events:none;color:#fff;transition:opacity .16s var(--ease-fade),visibility 0s linear .5s}
.phone.is-checkout .ck{visibility:visible;opacity:1;pointer-events:auto;transition:visibility 0s,opacity 0s}
.phone.ck-return .bag{transition:opacity .3s var(--ease-fade) .14s!important}   /* back from checkout: the page clears first, then the bag returns */
.ck .g{color:#fff}
.ck .dim .g,.ck .g.dim{color:rgba(255,255,255,.5)}
.ck .rise{opacity:0;transform:translateY(calc(var(--u)*10));transition:opacity .3s var(--ease-fade),transform .4s var(--ease-move)}
.phone.is-checkout .ck .rise{opacity:1;transform:none;transition:opacity var(--dur-fade) var(--ease-fade) var(--d),transform var(--dur-move) var(--ease-move) var(--d)}
.ck-top{position:absolute;left:0;right:0;top:0;height:calc(var(--u)*96 + var(--hdr));z-index:2;pointer-events:none;background:linear-gradient(#0f0f0f 70%,rgba(15,15,15,0))}
.ck-back{position:absolute;left:calc(var(--u)*16);top:calc(var(--u)*48 + var(--hdr));width:calc(var(--u)*36);height:calc(var(--u)*36);border-radius:50%;background:rgba(255,255,255,.08);display:grid;place-items:center;cursor:pointer;z-index:3}
.ck-back svg{width:calc(var(--u)*14);height:calc(var(--u)*14)}
.ck-title{position:absolute;left:0;right:0;top:calc(var(--u)*61 + var(--hdr));display:flex;justify-content:center;z-index:3;pointer-events:none}
.ck-scroll{position:absolute;left:0;right:0;top:0;bottom:0;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;padding:calc(var(--u)*104 + var(--hdr)) calc(var(--u)*16) calc(var(--u)*128 + var(--sab))}
.ck-scroll::-webkit-scrollbar{display:none}
.ck-sec{margin-top:calc(var(--u)*28);display:flex;flex-direction:column;gap:calc(var(--u)*8)}
.ck-sec:first-child{margin-top:0}
.ck-h{height:calc(var(--u)*10);margin-bottom:calc(var(--u)*6)}
.ck-sum{background:rgba(255,255,255,.05);border-radius:calc(var(--u)*12);padding:calc(var(--u)*12);display:flex;flex-direction:column;gap:calc(var(--u)*12)}
.ck-item{display:flex;align-items:center;gap:calc(var(--u)*14)}
.ck-item .othumb{width:calc(var(--u)*56);height:calc(var(--u)*56)}
.othumb.oart{display:flex;align-items:center;justify-content:center}
.othumb.oart svg{width:62%;height:62%}
.ck-item .otext{gap:calc(var(--u)*7)}
.ck-row{display:flex;justify-content:space-between;align-items:center}
.ck-pair{display:flex;gap:calc(var(--u)*8)}
.ck-pair > *{flex:1;min-width:0}
.fld{display:block;width:100%;height:calc(var(--u)*52);border-radius:calc(var(--u)*12);background:rgba(255,255,255,.05);border:1px solid transparent;color:#fff;padding:0 calc(var(--u)*16);font:400 max(16px,calc(var(--u)*16))/1 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Arial,sans-serif;letter-spacing:-.01em;outline:none;-webkit-appearance:none;appearance:none;caret-color:#fff;transition:border-color .3s var(--ease-fade),background-color .3s var(--ease-fade)}
.fld::placeholder{color:rgba(255,255,255,.35)}
.fld:focus{border-color:rgba(255,255,255,.4);background:rgba(255,255,255,.07)}
.fld.bad{border-color:#ff5a4f}
.fld:-webkit-autofill{-webkit-text-fill-color:#fff;-webkit-box-shadow:0 0 0 100px #1e1e1e inset;caret-color:#fff}
.opt{height:calc(var(--u)*60);border-radius:calc(var(--u)*12);background:rgba(255,255,255,.05);border:1px solid transparent;display:flex;align-items:center;justify-content:space-between;padding:0 calc(var(--u)*16);cursor:pointer;transition:border-color .3s var(--ease-fade),background-color .3s var(--ease-fade)}
.opt .l{display:flex;flex-direction:column;gap:calc(var(--u)*7)}
.opt .r{display:flex;align-items:center;gap:calc(var(--u)*14)}
.opt .dot{width:calc(var(--u)*18);height:calc(var(--u)*18);border-radius:50%;border:1.5px solid rgba(255,255,255,.3);display:grid;place-items:center;transition:border-color .3s var(--ease-fade)}
.opt .dot::after{content:"";width:calc(var(--u)*8);height:calc(var(--u)*8);border-radius:50%;background:#fff;transform:scale(0);transition:transform .35s var(--ease-move)}
.opt.on{border-color:rgba(255,255,255,.4);background:rgba(255,255,255,.07)}
.opt.on .dot{border-color:#fff}
.opt.on .dot::after{transform:scale(1)}
.segs{display:grid;grid-template-columns:repeat(4,1fr);gap:calc(var(--u)*6)}
.seg{height:calc(var(--u)*40);border-radius:calc(var(--u)*10);background:rgba(255,255,255,.05);display:grid;place-items:center;cursor:pointer;transition:background-color .3s var(--ease-fade)}
.seg .g{transition:color .3s var(--ease-fade)}
.seg.on{background:#fcfcfc}
.seg.on .g{color:#0e0e0e}
.paybox{display:grid}
.paybox > *{grid-area:1/1;transition:opacity .35s var(--ease-fade),transform .45s var(--ease-move)}
.paybox > .off{opacity:0;transform:translateY(calc(var(--u)*6));pointer-events:none;visibility:hidden}
.paycard{display:flex;flex-direction:column;gap:calc(var(--u)*8)}
.handoff{background:rgba(255,255,255,.05);border-radius:calc(var(--u)*12);padding:calc(var(--u)*16);display:flex;flex-direction:column;gap:calc(var(--u)*8);align-self:start}
.tot{display:flex;flex-direction:column;gap:calc(var(--u)*12);padding-top:calc(var(--u)*4)}
.ck-rule{height:1px;background:rgba(255,255,255,.1)}
.ck-foot{position:absolute;left:0;right:0;bottom:0;padding:calc(var(--u)*28) calc(var(--u)*16) calc(var(--u)*16 + var(--sab));background:linear-gradient(rgba(15,15,15,0),#0f0f0f 32%);z-index:2}
.ck-place{height:calc(var(--u)*48);border-radius:calc(var(--u)*12);background:#fcfcfc;display:grid;place-items:center;cursor:pointer;position:relative;overflow:hidden}
.ck-place:active{transform:scale(.98)}
.ck-place .g{color:#0e0e0e}
.ck-place .lab{grid-area:1/1;display:flex;align-items:center;justify-content:center;transition:opacity .3s var(--ease-fade),transform .45s var(--ease-move)}
.ck-place .lab.hide{opacity:0;transform:translateY(calc(var(--u)*5))}
.ck-place .spin{width:calc(var(--u)*16);height:calc(var(--u)*16);border-radius:50%;border:2px solid rgba(0,0,0,.15);border-top-color:#0e0e0e;margin-right:calc(var(--u)*10);animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.phone.is-placed .ck{opacity:0;transition:opacity .4s var(--ease-fade) .5s}

.phone.is-placed .scrim,.phone.is-placed .panel,.phone.is-placed .pay,.phone.is-placed .cue{transition-delay:.5s;opacity:0}
.phone.is-placed.is-leaving .panel{opacity:1}
.phone.snap *,.phone.snap *::before,.phone.snap *::after{transition:none!important}


.bag{padding-top:calc(var(--u)*(32 - 16*var(--fit,0)))}
.bag .gtog{margin-bottom:calc(var(--u)*(24 - 12*var(--fit,0)))}
.bag .grid4{gap:calc(var(--u)*(8 - 4*var(--fit,0)));padding-bottom:calc(var(--u)*(32 - 16*var(--fit,0)))}
.bag .cell{height:calc(var(--u)*(43 - 7*var(--fit,0)))}
.devpick{position:absolute;z-index:30;left:50%;top:calc(var(--u)*48 + var(--hdr));transform:translateX(-50%);height:calc(var(--u)*32);display:flex;align-items:center;gap:2px;padding:0 3px 0 10px;border-radius:999px;background:rgba(255,255,255,.72);-webkit-backdrop-filter:blur(16px) saturate(1.8);backdrop-filter:blur(16px) saturate(1.8);box-shadow:0 0 0 .5px rgba(0,0,0,.08);font:600 12px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;color:rgba(0,0,0,.45);transition:opacity .3s ease;-webkit-tap-highlight-color:transparent;white-space:nowrap}
.devpick span{margin-right:6px}
.devpick button{all:unset;cursor:pointer;height:calc(var(--u)*26);padding:0 10px;border-radius:999px;display:grid;place-items:center;color:rgba(0,0,0,.55);transition:background .2s ease,color .2s ease}
.devpick button.on{background:#000;color:#fff}
.phone.is-open .devpick,.phone.is-pay .devpick,html.boot-placed .devpick{opacity:0;pointer-events:none}
.phone.is-open .bag > #others{transition-delay:.2s}
</style>
</head>
<body>
<div class="device" aria-hidden="true"></div>
<div class="phone" id="phone">
  <div class="devpick" id="devpick" role="radiogroup" aria-label="Bag contents"><span>Bag</span><button type="button" data-v="1">1 item</button><button type="button" data-v="3">3 items</button></div>

  <!-- product -->
  <div class="u back" id="back">__BACK__</div>
  <div class="u heart">__HEART__</div>
  <div class="u cart" id="cart"><div class="shell">__CART__</div><div class="count">__BAG0__N__BAG1__N</div></div>
  <div class="u title">__TITLE__</div>
  <div class="u price">__PRICE__</div>
  <div class="u stage" id="stage">
    <div class="slide"><div class="par"><div class="boot" id="boot"><img class="bposter" id="bposter" src="poster.jpg" alt="" decoding="async" fetchpriority="high"><video id="loop" autoplay muted loop playsinline preload="auto" disablepictureinpicture aria-label="Predator Precision David Beckham"><source src="boot-loop-hevc.mp4" type='video/mp4; codecs="hvc1"'><source src="boot-loop-h264.mp4" type="video/mp4"></video></div></div></div>
    <div class="slide"><div class="par"><picture><source media="(min-aspect-ratio: 52/100)" srcset="g12-c.webp"><img class="shot" style="object-position:22% 50%" src="g12.webp" alt="David Beckham celebrating" decoding="async" draggable="false"></picture></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g01.webp" alt="Shoebox engraved with England vs Greece, Manchester, 06.10.2001" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g05.webp" alt="Predator Precision soleplate" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g03.webp" alt="Predator Precision in low light" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g08.webp" alt="Goal net from below" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g10.webp" alt="The boots on dark ground" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g06.webp" alt="England, Manchester, 06.10 embossed lettering" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g07.webp" alt="Predator Precision heel close-up" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g11-v2.webp" alt="Predator Precision x-ray, mirrored" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g04.webp" alt="David Beckham mid-strike" decoding="async" draggable="false"></div></div>
    <div class="slide"><div class="par"><img class="shot" src="g09.webp" alt="Predator Precision heel" decoding="async" draggable="false"></div></div>
  </div>
  <div class="u ggrid" id="ggrid" aria-hidden="true"></div>
  <div class="u dots" id="dots"></div>
  <button type="button" class="u gbtn" id="gbtn" aria-label="Show all photos" aria-pressed="false"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M10.5 12.5C11.0523 12.5 11.5 12.9477 11.5 13.5V15.5C11.5 16.0523 11.0523 16.5 10.5 16.5H8.5C7.94772 16.5 7.5 16.0523 7.5 15.5V13.5C7.5 12.9477 7.94772 12.5 8.5 12.5H10.5ZM15.5 12.5C16.0523 12.5 16.5 12.9477 16.5 13.5V15.5C16.5 16.0523 16.0523 16.5 15.5 16.5H13.5C12.9477 16.5 12.5 16.0523 12.5 15.5V13.5C12.5 12.9477 12.9477 12.5 13.5 12.5H15.5ZM10.5 7.5C11.0523 7.5 11.5 7.94772 11.5 8.5V10.5C11.5 11.0523 11.0523 11.5 10.5 11.5H8.5C7.94772 11.5 7.5 11.0523 7.5 10.5V8.5C7.5 7.94772 7.94772 7.5 8.5 7.5H10.5ZM15.5 7.5C16.0523 7.5 16.5 7.94772 16.5 8.5V10.5C16.5 11.0523 16.0523 11.5 15.5 11.5H13.5C12.9477 11.5 12.5 11.0523 12.5 10.5V8.5C12.5 7.94772 12.9477 7.5 13.5 7.5H15.5Z" fill="currentColor"/></svg></button>


  <!-- scrim + morphing panel -->
  <div class="u scrim" id="scrim"></div>
  <div id="barprobe" style="position:absolute;left:0;bottom:0;width:0;height:var(--barh);visibility:hidden;pointer-events:none"></div>
  <div class="u panel" id="panel">
    <div class="lab-get lab-gin" id="get">__GET__</div>
    <div class="lab-get lab-co">__CHECKOUT__</div>
    <div class="inner">
      <div class="u title">__TITLE__</div>
      <div class="u price">__PRICE__</div>
      <div class="u chip" id="chip" role="button" aria-label="Change size">__CHIP__</div>
      <div class="u sizer" id="sizer"><i class="prule"></i><div class="head" id="szgenhead"></div><div class="gtog" id="szgtog" role="radiogroup" aria-label="Gender"><i class="thumb"></i><div class="gopt" data-g="M" role="radio"></div><div class="gopt" data-g="W" role="radio"></div></div><div class="head" id="szhead"></div><div class="grid4" id="szgrid"></div></div>
      <div class="u btns">
        <div class="btn pri" id="applepay">__APPLEPAY2__</div>
        <div class="btn sec" id="add">
          <div class="lab lab-add">__ADD__</div>
          <div class="lab lab-added hide"><svg class="g check" viewBox="19 477 11.4 8.9" aria-hidden="true"><path d="M20 481.707L23 484.707L29 478.207" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke="currentColor" fill="none"/></svg><span class="t-wrap">__ADDED__</span></div>
          <div class="lab lab-keep hide">__KEEP__</div>
        </div>
      </div>
    </div>
    <div class="bag" id="bag">
      <div class="lbl" id="baghead"></div>
      <div class="bag-title">__TITLE__</div>
      <div id="lines"></div>
      <div class="addsize" id="addsize"></div>
      <div class="drawer picker" id="picker"><div class="pk-in"><i class="prule"></i><div class="head" id="genhead"></div><div class="gtog" id="gtog" role="radiogroup" aria-label="Gender"><i class="thumb"></i><div class="gopt" data-g="M" role="radio"></div><div class="gopt" data-g="W" role="radio"></div></div><div class="head" id="pickhead"></div><div class="grid4" id="grid"></div></div></div>
      <div class="drawer others" id="others"></div>
      <div class="bfill" id="bfill"></div>
      <div class="rule"></div>
      <div class="total"><span class="l" id="totL"></span><span class="r" id="totR"></span></div>
      <div class="lbl note" id="totnote"></div>
      <div class="drawer methods" id="methods"></div>
      <div class="bbtns"><div class="btn sec" id="more"></div><div class="btn pri" id="bagpay">__APPLEPAY2__</div></div>
    </div>
  </div>

  <!-- apple pay -->
  <div class="u payscrim" id="payscrim"></div>
  <div class="u cue"><em>Double Click<br>to Pay</em><i></i></div>
  <div class="u pay" id="pay" role="dialog" aria-label="Apple Pay">
    <div class="ap-body"></div>
    <div class="ap">
      <div class="ap-head">
        <div class="ap-close" id="payx" role="button" aria-label="Cancel"><svg class="ap-x" viewBox="0 0 30 30" fill="currentColor" aria-hidden="true"><g transform="translate(7.203 7.758)"><path d="M 0.30788353085517883 15.29296875 C 0.16725853085517883 15.16015625 0.07350852340459824 15.00390625 0.026633523404598236 14.82421875 C -0.012428976595401764 14.63671875 -0.008522726595401764 14.453125 0.038352273404598236 14.2734375 C 0.08522727340459824 14.09375 0.17507103085517883 13.9375 0.30788353085517883 13.8046875 L 6.3196024894714355 7.79296875 L 0.30788353085517883 1.79296875 C 0.17507103085517883 1.66015625 0.08522727340459824 1.50390625 0.038352273404598236 1.32421875 C -0.008522726595401764 1.14453125 -0.012428976595401764 0.96484375 0.026633523404598236 0.78515625 C 0.07350852340459824 0.59765625 0.16725853085517883 0.4375 0.30788353085517883 0.3046875 C 0.44069603085517883 0.171875 0.5969460010528564 0.08203125 0.7766335010528564 0.03515625 C 0.9563210010528564 -0.01171875 1.1360085010528564 -0.01171875 1.3156960010528564 0.03515625 C 1.5031960010528564 0.08203125 1.6633522510528564 0.171875 1.7961647510528564 0.3046875 L 7.7961649894714355 6.31640625 L 13.807883262634277 0.3046875 C 13.940695762634277 0.171875 14.096945762634277 0.08203125 14.276633262634277 0.03515625 C 14.456320762634277 -0.01171875 14.636008262634277 -0.01171875 14.815695762634277 0.03515625 C 14.995383262634277 0.08203125 15.151633262634277 0.171875 15.284445762634277 0.3046875 C 15.425070762634277 0.4375 15.514914512634277 0.59765625 15.553977012634277 0.78515625 C 15.600852012634277 0.96484375 15.600852012634277 1.14453125 15.553977012634277 1.32421875 C 15.514914512634277 1.50390625 15.425070762634277 1.66015625 15.284445762634277 1.79296875 L 9.284445762634277 7.79296875 L 15.284445762634277 13.8046875 C 15.425070762634277 13.9375 15.514914512634277 14.09375 15.553977012634277 14.2734375 C 15.600852012634277 14.453125 15.600852012634277 14.63671875 15.553977012634277 14.82421875 C 15.514914512634277 15.00390625 15.425070762634277 15.16015625 15.284445762634277 15.29296875 C 15.151633262634277 15.42578125 14.995383262634277 15.515625 14.815695762634277 15.5625 C 14.636008262634277 15.609375 14.456320762634277 15.609375 14.276633262634277 15.5625 C 14.096945762634277 15.515625 13.940695762634277 15.42578125 13.807883262634277 15.29296875 L 7.7961649894714355 9.28125 L 1.7961647510528564 15.29296875 C 1.6633522510528564 15.42578125 1.5031960010528564 15.515625 1.3156960010528564 15.5625 C 1.1360085010528564 15.609375 0.9563210010528564 15.609375 0.7766335010528564 15.5625 C 0.5969460010528564 15.515625 0.44069603085517883 15.42578125 0.30788353085517883 15.29296875 Z"/></g></svg></div>
        <svg class="ap-logo" viewBox="0 0 58 30" fill="currentColor" aria-hidden="true"><g transform="translate(1.156 5.201)"><path d="M 11.1572265625 4.57763671875 C 11.33626301586628 4.57763671875 11.64143881201744 4.60611979290843 12.07275390625 4.6630859375 C 12.50406900048256 4.72005208209157 12.97607421875 4.8828125 13.48876953125 5.1513671875 C 14.009602844715118 5.411783844232559 14.48160806298256 5.84716796875 14.90478515625 6.45751953125 C 14.88037109375 6.48193359375 14.76236979663372 6.57145182788372 14.55078125 6.72607421875 C 14.33919270336628 6.87255859375 14.10319009423256 7.09228515625 13.8427734375 7.38525390625 C 13.58235678076744 7.670084625482559 13.3544921875 8.03629556298256 13.1591796875 8.48388671875 C 12.9638671875 8.92333984375 12.8662109375 9.4482421875 12.8662109375 10.05859375 C 12.8662109375 10.758463561534882 12.98828125 11.3525390625 13.232421875 11.8408203125 C 13.48470053076744 12.3291015625 13.77360025048256 12.72379556298256 14.09912109375 13.02490234375 C 14.43277993798256 13.31787109375 14.72574868798256 13.53352864086628 14.97802734375 13.671875 C 15.23844400048256 13.81022135913372 15.376790365204215 13.883463541977108 15.39306640625 13.8916015625 C 15.384928385727108 13.92415364459157 15.27913410961628 14.213053405284882 15.07568359375 14.75830078125 C 14.88037109375 15.303548157215118 14.55485025048256 15.909830749034882 14.09912109375 16.5771484375 C 13.70035806298256 17.15494793653488 13.26904296875 17.68798828125 12.80517578125 18.17626953125 C 12.34944662451744 18.66455078125 11.800130188465118 18.90869140625 11.1572265625 18.90869140625 C 10.72591146826744 18.90869140625 10.37190756201744 18.84765625 10.09521484375 18.7255859375 C 9.81852212548256 18.59537760913372 9.53369140625 18.46923828125 9.24072265625 18.34716796875 C 8.94775390625 18.21695964038372 8.55305990576744 18.15185546875 8.056640625 18.15185546875 C 7.576497405767441 18.15185546875 7.173665374517441 18.21695964038372 6.84814453125 18.34716796875 C 6.53076171875 18.47737629711628 6.2255859375 18.60758464038372 5.9326171875 18.73779296875 C 5.647786468267441 18.86800129711628 5.31005859375 18.93310546875 4.91943359375 18.93310546875 C 4.325358092784882 18.93310546875 3.804524749517441 18.69710287451744 3.35693359375 18.22509765625 C 2.909342437982559 17.75309243798256 2.449544280767441 17.1875 1.9775390625 16.5283203125 C 1.4322916865348816 15.7470703125 0.96435546875 14.794921875 0.57373046875 13.671875 C 0.1912434995174408 12.540690064430237 0 11.4013671875 0 10.25390625 C 0 9.025065064430237 0.23193359375 7.99560546875 0.69580078125 7.16552734375 C 1.15966796875 6.327311217784882 1.7537434697151184 5.696614593267441 2.47802734375 5.2734375 C 3.21044921875 4.842122405767441 3.96728515625 4.62646484375 4.74853515625 4.62646484375 C 5.16357421875 4.62646484375 5.55419921875 4.69563801586628 5.92041015625 4.833984375 C 6.28662109375 4.96419270336628 6.62841796875 5.09847004711628 6.94580078125 5.23681640625 C 7.271321624517441 5.37516276538372 7.564290374517441 5.4443359375 7.82470703125 5.4443359375 C 8.07698568701744 5.4443359375 8.36995443701744 5.37109375 8.70361328125 5.224609375 C 9.03727212548256 5.078125 9.41162109375 4.93570964038372 9.82666015625 4.79736328125 C 10.24169921875 4.65087890625 10.68522134423256 4.57763671875 11.1572265625 4.57763671875 Z M 10.48583984375 3.02734375 C 10.16845703125 3.409830719232559 9.76969400048256 3.731282562017441 9.28955078125 3.99169921875 C 8.80940756201744 4.243977874517441 8.35367837548256 4.3701171875 7.92236328125 4.3701171875 C 7.83284505456686 4.3701171875 7.74739583581686 4.361979166045785 7.666015625 4.345703125 C 7.6578776044771075 4.3212890625 7.6497395830228925 4.27652994543314 7.6416015625 4.21142578125 C 7.6334635419771075 4.14632161706686 7.62939453125 4.0771484375 7.62939453125 4.00390625 C 7.62939453125 3.515625 7.73518879711628 3.043619781732559 7.94677734375 2.587890625 C 8.15836589038372 2.1240234375 8.3984375 1.7415364682674408 8.6669921875 1.4404296875 C 9.0087890625 1.0335286557674408 9.440104186534882 0.69580078125 9.9609375 0.42724609375 C 10.481770813465118 0.15869140625 10.97819009423256 0.01627604104578495 11.4501953125 0 C 11.474609375 0.1057942733168602 11.48681640625 0.23193359375 11.48681640625 0.37841796875 C 11.48681640625 0.86669921875 11.39322917163372 1.3427734375 11.2060546875 1.806640625 C 11.01888020336628 2.262369781732559 10.77880859375 2.669270843267441 10.48583984375 3.02734375 Z"/><path d="M 19.32373046875 12.78076171875 L 19.32373046875 10.48583984375 L 23.86474609375 10.48583984375 C 25.052897095680237 10.48583984375 25.97249346971512 10.1806640625 26.62353515625 9.5703125 C 27.28271484375 8.951822936534882 27.6123046875 8.097330689430237 27.6123046875 7.0068359375 L 27.6123046875 6.982421875 C 27.6123046875 5.875651001930237 27.28271484375 5.01708984375 26.62353515625 4.40673828125 C 25.97249346971512 3.79638671875 25.052897095680237 3.4912109375 23.86474609375 3.4912109375 L 19.32373046875 3.4912109375 L 19.32373046875 1.18408203125 L 24.560546875 1.18408203125 C 25.716145873069763 1.18408203125 26.72932940721512 1.42822265625 27.60009765625 1.91650390625 C 28.47900390625 2.396647125482559 29.16666665673256 3.0721028447151184 29.6630859375 3.94287109375 C 30.15950521826744 4.805501282215118 30.40771484375 5.810546875 30.40771484375 6.9580078125 L 30.40771484375 6.982421875 C 30.40771484375 8.1298828125 30.15950521826744 9.14306640625 29.6630859375 10.02197265625 C 29.16666665673256 10.892740905284882 28.47900390625 11.572265625 27.60009765625 12.060546875 C 26.72932940721512 12.54069009423256 25.716145873069763 12.78076171875 24.560546875 12.78076171875 L 19.32373046875 12.78076171875 Z M 17.9443359375 18.798828125 L 17.9443359375 1.18408203125 L 20.69091796875 1.18408203125 L 20.69091796875 18.798828125 L 17.9443359375 18.798828125 Z"/><path d="M 35.4736328125 19.03076171875 C 34.62727862596512 19.03076171875 33.87858074903488 18.86800131201744 33.2275390625 18.54248046875 C 32.58463543653488 18.21695962548256 32.080078125 17.76123046875 31.7138671875 17.17529296875 C 31.35579428076744 16.58935546875 31.1767578125 15.909830749034882 31.1767578125 15.13671875 L 31.1767578125 15.1123046875 C 31.1767578125 14.363606750965118 31.36393228173256 13.716634094715118 31.73828125 13.17138671875 C 32.11263021826744 12.618001282215118 32.65787762403488 12.18668618798256 33.3740234375 11.87744140625 C 34.09016925096512 11.56005859375 34.95686852931976 11.36881510168314 35.97412109375 11.3037109375 L 40.83251953125 11.02294921875 L 40.83251953125 12.87841796875 L 36.328125 13.1591796875 C 35.5224609375 13.2080078125 34.90397134423256 13.39925131201744 34.47265625 13.73291015625 C 34.04947915673256 14.05843099951744 33.837890625 14.497884094715118 33.837890625 15.05126953125 L 33.837890625 15.0634765625 C 33.837890625 15.633138000965118 34.05354818701744 16.08479818701744 34.48486328125 16.41845703125 C 34.91617837548256 16.74397787451744 35.48583984375 16.90673828125 36.19384765625 16.90673828125 C 36.82047528028488 16.90673828125 37.3779296875 16.78059896826744 37.8662109375 16.5283203125 C 38.36263021826744 16.26790365576744 38.75325521826744 15.91796875 39.0380859375 15.478515625 C 39.3310546875 15.03092446923256 39.4775390625 14.530436217784882 39.4775390625 13.97705078125 L 39.4775390625 10.107421875 C 39.4775390625 9.3994140625 39.25374349951744 8.84602865576744 38.80615234375 8.447265625 C 38.36669921875 8.04036459326744 37.73193359375 7.8369140625 36.90185546875 7.8369140625 C 36.15315753221512 7.8369140625 35.546875 7.99560546875 35.0830078125 8.31298828125 C 34.619140625 8.63037109375 34.33024088293314 9.04541015625 34.21630859375 9.55810546875 L 34.19189453125 9.65576171875 L 31.689453125 9.65576171875 L 31.70166015625 9.521484375 C 31.77490234375 8.780924499034882 32.02718099951744 8.121744811534882 32.45849609375 7.5439453125 C 32.89794921875 6.9580078125 33.50016278028488 6.498209625482559 34.26513671875 6.16455078125 C 35.03011065721512 5.82275390625 35.9375 5.65185546875 36.9873046875 5.65185546875 C 38.04524743556976 5.65185546875 38.95670574903488 5.826822906732559 39.7216796875 6.1767578125 C 40.48665362596512 6.526692718267441 41.07666015625 7.023111999034882 41.49169921875 7.666015625 C 41.91487631201744 8.30078125 42.12646484375 9.053548157215118 42.12646484375 9.92431640625 L 42.12646484375 18.798828125 L 39.4775390625 18.798828125 L 39.4775390625 16.796875 L 39.404296875 16.796875 C 39.15201821923256 17.25260415673256 38.82649740576744 17.64729818701744 38.427734375 17.98095703125 C 38.037109375 18.31461587548256 37.58951824903488 18.57503254711628 37.0849609375 18.76220703125 C 36.58854165673256 18.94124348461628 36.05143231153488 19.03076171875 35.4736328125 19.03076171875 Z"/><path d="M 46.2646484375 23.13232421875 C 46.02864582836628 23.13232421875 45.78857421875 23.1201171875 45.54443359375 23.095703125 C 45.30029296875 23.079427083954215 45.09684245288372 23.05501301959157 44.93408203125 23.0224609375 L 44.93408203125 20.95947265625 C 45.03987630456686 20.975748697295785 45.166015625 20.992024740204215 45.3125 21.00830078125 C 45.46712239086628 21.024576822295785 45.6298828125 21.03271484375 45.80078125 21.03271484375 C 46.42740887403488 21.03271484375 46.923828125 20.91878254711628 47.2900390625 20.69091796875 C 47.66438803076744 20.47119140625 47.95735676586628 20.05208331346512 48.1689453125 19.43359375 L 48.388671875 18.81103515625 L 43.68896484375 5.908203125 L 46.5576171875 5.908203125 L 50.01220703125 17.05322265625 L 49.49951171875 16.36962890625 L 50.1953125 16.36962890625 L 49.69482421875 17.05322265625 L 53.1494140625 5.908203125 L 55.9326171875 5.908203125 L 51.13525390625 19.37255859375 C 50.80973306298256 20.28401690721512 50.43131509423256 21.01643878221512 50 21.56982421875 C 49.56868490576744 22.12320965528488 49.05192059278488 22.52197265625 48.44970703125 22.76611328125 C 47.84749346971512 23.01025390625 47.119140625 23.13232421875 46.2646484375 23.13232421875 Z"/></g></svg>
      </div>
      <div class="ap-scroll" id="apscroll">
        <div class="ap-merchant">Pay adidas</div>
        <div class="ap-amt" id="amt">$290.00</div>
        <div class="ap-cardart"><svg class="ap-cardlogo" viewBox="0 0 15.4 18.93" fill="currentColor" aria-hidden="true"><path d="M 11.1572265625 4.57763671875 C 11.33626301586628 4.57763671875 11.64143881201744 4.60611979290843 12.07275390625 4.6630859375 C 12.50406900048256 4.72005208209157 12.97607421875 4.8828125 13.48876953125 5.1513671875 C 14.009602844715118 5.411783844232559 14.48160806298256 5.84716796875 14.90478515625 6.45751953125 C 14.88037109375 6.48193359375 14.76236979663372 6.57145182788372 14.55078125 6.72607421875 C 14.33919270336628 6.87255859375 14.10319009423256 7.09228515625 13.8427734375 7.38525390625 C 13.58235678076744 7.670084625482559 13.3544921875 8.03629556298256 13.1591796875 8.48388671875 C 12.9638671875 8.92333984375 12.8662109375 9.4482421875 12.8662109375 10.05859375 C 12.8662109375 10.758463561534882 12.98828125 11.3525390625 13.232421875 11.8408203125 C 13.48470053076744 12.3291015625 13.77360025048256 12.72379556298256 14.09912109375 13.02490234375 C 14.43277993798256 13.31787109375 14.72574868798256 13.53352864086628 14.97802734375 13.671875 C 15.23844400048256 13.81022135913372 15.376790365204215 13.883463541977108 15.39306640625 13.8916015625 C 15.384928385727108 13.92415364459157 15.27913410961628 14.213053405284882 15.07568359375 14.75830078125 C 14.88037109375 15.303548157215118 14.55485025048256 15.909830749034882 14.09912109375 16.5771484375 C 13.70035806298256 17.15494793653488 13.26904296875 17.68798828125 12.80517578125 18.17626953125 C 12.34944662451744 18.66455078125 11.800130188465118 18.90869140625 11.1572265625 18.90869140625 C 10.72591146826744 18.90869140625 10.37190756201744 18.84765625 10.09521484375 18.7255859375 C 9.81852212548256 18.59537760913372 9.53369140625 18.46923828125 9.24072265625 18.34716796875 C 8.94775390625 18.21695964038372 8.55305990576744 18.15185546875 8.056640625 18.15185546875 C 7.576497405767441 18.15185546875 7.173665374517441 18.21695964038372 6.84814453125 18.34716796875 C 6.53076171875 18.47737629711628 6.2255859375 18.60758464038372 5.9326171875 18.73779296875 C 5.647786468267441 18.86800129711628 5.31005859375 18.93310546875 4.91943359375 18.93310546875 C 4.325358092784882 18.93310546875 3.804524749517441 18.69710287451744 3.35693359375 18.22509765625 C 2.909342437982559 17.75309243798256 2.449544280767441 17.1875 1.9775390625 16.5283203125 C 1.4322916865348816 15.7470703125 0.96435546875 14.794921875 0.57373046875 13.671875 C 0.1912434995174408 12.540690064430237 0 11.4013671875 0 10.25390625 C 0 9.025065064430237 0.23193359375 7.99560546875 0.69580078125 7.16552734375 C 1.15966796875 6.327311217784882 1.7537434697151184 5.696614593267441 2.47802734375 5.2734375 C 3.21044921875 4.842122405767441 3.96728515625 4.62646484375 4.74853515625 4.62646484375 C 5.16357421875 4.62646484375 5.55419921875 4.69563801586628 5.92041015625 4.833984375 C 6.28662109375 4.96419270336628 6.62841796875 5.09847004711628 6.94580078125 5.23681640625 C 7.271321624517441 5.37516276538372 7.564290374517441 5.4443359375 7.82470703125 5.4443359375 C 8.07698568701744 5.4443359375 8.36995443701744 5.37109375 8.70361328125 5.224609375 C 9.03727212548256 5.078125 9.41162109375 4.93570964038372 9.82666015625 4.79736328125 C 10.24169921875 4.65087890625 10.68522134423256 4.57763671875 11.1572265625 4.57763671875 Z M 10.48583984375 3.02734375 C 10.16845703125 3.409830719232559 9.76969400048256 3.731282562017441 9.28955078125 3.99169921875 C 8.80940756201744 4.243977874517441 8.35367837548256 4.3701171875 7.92236328125 4.3701171875 C 7.83284505456686 4.3701171875 7.74739583581686 4.361979166045785 7.666015625 4.345703125 C 7.6578776044771075 4.3212890625 7.6497395830228925 4.27652994543314 7.6416015625 4.21142578125 C 7.6334635419771075 4.14632161706686 7.62939453125 4.0771484375 7.62939453125 4.00390625 C 7.62939453125 3.515625 7.73518879711628 3.043619781732559 7.94677734375 2.587890625 C 8.15836589038372 2.1240234375 8.3984375 1.7415364682674408 8.6669921875 1.4404296875 C 9.0087890625 1.0335286557674408 9.440104186534882 0.69580078125 9.9609375 0.42724609375 C 10.481770813465118 0.15869140625 10.97819009423256 0.01627604104578495 11.4501953125 0 C 11.474609375 0.1057942733168602 11.48681640625 0.23193359375 11.48681640625 0.37841796875 C 11.48681640625 0.86669921875 11.39322917163372 1.3427734375 11.2060546875 1.806640625 C 11.01888020336628 2.262369781732559 10.77880859375 2.669270843267441 10.48583984375 3.02734375 Z"/></svg><svg class="ap-mc" viewBox="0 0 34 21" fill="none" aria-hidden="true"><circle cx="11.5" cy="10.5" r="9.2" stroke="currentColor" stroke-width="1.1"/><circle cx="22.5" cy="10.5" r="9.2" stroke="currentColor" stroke-width="1.1"/></svg></div>
        <div class="ap-pill" role="button">Other Cards &amp; Pay Later Options</div>
        <div class="ap-card"><div class="ap-ico ap-green"><svg viewBox="0 0 36 36" aria-hidden="true"><rect x="8.5" y="11.5" width="19" height="13.5" rx="2.6" fill="#fff"/><rect x="8.5" y="14.6" width="19" height="2.6" fill="#2e9a49"/><rect x="11" y="20" width="4.5" height="2" rx="1" fill="#2e9a49"/></svg></div><div class="ap-text"><div class="ap-t15 ap-sec">Apple Card</div><div class="ap-t17" id="amt2">Pay $290.00</div></div></div>
        <div class="ap-card"><div class="ap-ico ap-blue"><svg viewBox="0 0 36 36" aria-hidden="true"><path d="M18 8.6 28.4 17.2h-2.7v9.6h-5.4v-5.6h-4.6v5.6h-5.4v-9.6H7.6Z" fill="#fff"/><path d="M24.6 9.6h2.2v4.8l-2.2-1.8Z" fill="#fff"/></svg></div><div class="ap-text"><div class="ap-t15 ap-sec">Ship to</div><div class="ap-t17">Aaron Jackson</div><div class="ap-t17">1234 W Bannock St</div><div class="ap-t17">Boise ID 83702</div><div class="ap-t17">United States</div></div><svg class="apchev" viewBox="0 0 12 18" fill="currentColor" aria-hidden="true"><g transform="translate(3.445 2.135)"><path d="M 7.66845703125 6.5771484375 C 7.66845703125 6.7236328125 7.63916015625 6.86279296875 7.58056640625 6.99462890625 C 7.52685546875 7.12158203125 7.43896484375 7.24365234375 7.31689453125 7.36083984375 L 1.6845703125 12.8759765625 C 1.494140625 13.0615234375 1.26220703125 13.154296875 0.98876953125 13.154296875 C 0.81298828125 13.154296875 0.6494140625 13.1103515625 0.498046875 13.0224609375 C 0.3466796875 12.9345703125 0.224609375 12.8173828125 0.1318359375 12.6708984375 C 0.0439453125 12.5244140625 0 12.3583984375 0 12.1728515625 C 0 11.904296875 0.1025390625 11.6650390625 0.3076171875 11.455078125 L 5.32470703125 6.5771484375 L 0.3076171875 1.69921875 C 0.1025390625 1.494140625 0 1.2548828125 0 0.9814453125 C 0 0.80078125 0.0439453125 0.63720703125 0.1318359375 0.49072265625 C 0.224609375 0.33935546875 0.3466796875 0.2197265625 0.498046875 0.1318359375 C 0.6494140625 0.0439453125 0.81298828125 0 0.98876953125 0 C 1.26220703125 0 1.494140625 0.0927734375 1.6845703125 0.2783203125 L 7.31689453125 5.79345703125 C 7.43408203125 5.91064453125 7.52197265625 6.03271484375 7.58056640625 6.15966796875 C 7.63916015625 6.28662109375 7.66845703125 6.42578125 7.66845703125 6.5771484375 Z"/></g></svg></div>
        <div class="ap-card"><div class="ap-ico ap-brown"><svg viewBox="0 0 36 36" aria-hidden="true"><path d="M18 8.5 27.6 13v10.6L18 28.2l-9.6-4.6V13Z" fill="#fff"/><path d="M8.6 13.1 18 17.6l9.4-4.5M18 17.6v10.4" fill="none" stroke="#8a634a" stroke-width="1.3" stroke-linejoin="round"/><path d="m12.9 10.9 9.5 4.6v3.8" fill="none" stroke="#8a634a" stroke-width="1.3" stroke-linejoin="round"/></svg></div><div class="ap-text"><div class="ap-t15 ap-sec">Arriving</div><div class="ap-t17" id="aparrive">December 18</div><div class="ap-t15 ap-sec">Standard Delivery</div><div class="ap-t15 ap-sec">Free</div></div><svg class="apchev" viewBox="0 0 12 18" fill="currentColor" aria-hidden="true"><g transform="translate(3.445 2.135)"><path d="M 7.66845703125 6.5771484375 C 7.66845703125 6.7236328125 7.63916015625 6.86279296875 7.58056640625 6.99462890625 C 7.52685546875 7.12158203125 7.43896484375 7.24365234375 7.31689453125 7.36083984375 L 1.6845703125 12.8759765625 C 1.494140625 13.0615234375 1.26220703125 13.154296875 0.98876953125 13.154296875 C 0.81298828125 13.154296875 0.6494140625 13.1103515625 0.498046875 13.0224609375 C 0.3466796875 12.9345703125 0.224609375 12.8173828125 0.1318359375 12.6708984375 C 0.0439453125 12.5244140625 0 12.3583984375 0 12.1728515625 C 0 11.904296875 0.1025390625 11.6650390625 0.3076171875 11.455078125 L 5.32470703125 6.5771484375 L 0.3076171875 1.69921875 C 0.1025390625 1.494140625 0 1.2548828125 0 0.9814453125 C 0 0.80078125 0.0439453125 0.63720703125 0.1318359375 0.49072265625 C 0.224609375 0.33935546875 0.3466796875 0.2197265625 0.498046875 0.1318359375 C 0.6494140625 0.0439453125 0.81298828125 0 0.98876953125 0 C 1.26220703125 0 1.494140625 0.0927734375 1.6845703125 0.2783203125 L 7.31689453125 5.79345703125 C 7.43408203125 5.91064453125 7.52197265625 6.03271484375 7.58056640625 6.15966796875 C 7.63916015625 6.28662109375 7.66845703125 6.42578125 7.66845703125 6.5771484375 Z"/></g></svg></div>
        <div class="ap-card"><div class="ap-ico ap-gray"><svg class="ap-glyph" viewBox="0 0 36 36" fill="#fff" aria-hidden="true"><g transform="translate(11.008 10.544)"><path d="M 1.41943359375 14.9248046875 C 0.9767252504825592 14.9248046875 0.6280924379825592 14.8251953125 0.37353515625 14.6259765625 C 0.12451171875 14.43229167163372 0 14.16389974951744 0 13.82080078125 C 0 13.284016907215118 0.1604817807674408 12.722330749034882 0.4814453125 12.1357421875 C 0.8024088442325592 11.543619811534882 1.2672526240348816 10.990234375 1.8759765625 10.4755859375 C 2.4847005009651184 9.955403625965118 3.2179362177848816 9.53483071923256 4.07568359375 9.2138671875 C 4.93896484375 8.88736978173256 5.907389283180237 8.72412109375 6.98095703125 8.72412109375 C 8.06005859375 8.72412109375 9.028483092784882 8.88736978173256 9.88623046875 9.2138671875 C 10.74951171875 9.53483071923256 11.482747375965118 9.955403625965118 12.0859375 10.4755859375 C 12.694661438465118 10.990234375 13.15950521826744 11.543619811534882 13.48046875 12.1357421875 C 13.80696615576744 12.722330749034882 13.97021484375 13.284016907215118 13.97021484375 13.82080078125 C 13.97021484375 14.16389974951744 13.84293618798256 14.43229167163372 13.58837890625 14.6259765625 C 13.33935546875 14.8251953125 12.99348959326744 14.9248046875 12.55078125 14.9248046875 L 1.41943359375 14.9248046875 Z M 6.9892578125 7.23828125 C 6.397135436534882 7.23828125 5.849283874034882 7.077799469232559 5.345703125 6.7568359375 C 4.842122375965118 6.430338531732559 4.435384124517441 5.9931640625 4.12548828125 5.4453125 C 3.821126312017441 4.891927063465118 3.6689453125 4.272135436534882 3.6689453125 3.5859375 C 3.6689453125 2.9108073115348816 3.821126312017441 2.3020833134651184 4.12548828125 1.759765625 C 4.435384124517441 1.2174479365348816 4.842122375965118 0.78857421875 5.345703125 0.47314453125 C 5.849283874034882 0.15771484375 6.397135436534882 0 6.9892578125 0 C 7.581380188465118 0 8.129231750965118 0.1549479067325592 8.6328125 0.46484375 C 9.136393249034882 0.7747395932674408 9.54036459326744 1.2008463740348816 9.8447265625 1.7431640625 C 10.15462240576744 2.2799479365348816 10.3095703125 2.888671875 10.3095703125 3.5693359375 C 10.3095703125 4.261067688465118 10.15462240576744 4.883626282215118 9.8447265625 5.43701171875 C 9.54036459326744 5.990397155284882 9.136393249034882 6.430338531732559 8.6328125 6.7568359375 C 8.129231750965118 7.077799469232559 7.581380188465118 7.23828125 6.9892578125 7.23828125 Z"/></g></svg></div><div class="ap-text"><div class="ap-t15 ap-sec">Contact</div><div class="ap-t17">hello@aaronjackson.studio</div><div class="ap-t17">(408) 123-45678</div></div><svg class="apchev" viewBox="0 0 12 18" fill="currentColor" aria-hidden="true"><g transform="translate(3.445 2.135)"><path d="M 7.66845703125 6.5771484375 C 7.66845703125 6.7236328125 7.63916015625 6.86279296875 7.58056640625 6.99462890625 C 7.52685546875 7.12158203125 7.43896484375 7.24365234375 7.31689453125 7.36083984375 L 1.6845703125 12.8759765625 C 1.494140625 13.0615234375 1.26220703125 13.154296875 0.98876953125 13.154296875 C 0.81298828125 13.154296875 0.6494140625 13.1103515625 0.498046875 13.0224609375 C 0.3466796875 12.9345703125 0.224609375 12.8173828125 0.1318359375 12.6708984375 C 0.0439453125 12.5244140625 0 12.3583984375 0 12.1728515625 C 0 11.904296875 0.1025390625 11.6650390625 0.3076171875 11.455078125 L 5.32470703125 6.5771484375 L 0.3076171875 1.69921875 C 0.1025390625 1.494140625 0 1.2548828125 0 0.9814453125 C 0 0.80078125 0.0439453125 0.63720703125 0.1318359375 0.49072265625 C 0.224609375 0.33935546875 0.3466796875 0.2197265625 0.498046875 0.1318359375 C 0.6494140625 0.0439453125 0.81298828125 0 0.98876953125 0 C 1.26220703125 0 1.494140625 0.0927734375 1.6845703125 0.2783203125 L 7.31689453125 5.79345703125 C 7.43408203125 5.91064453125 7.52197265625 6.03271484375 7.58056640625 6.15966796875 C 7.63916015625 6.28662109375 7.66845703125 6.42578125 7.66845703125 6.5771484375 Z"/></g></svg></div>
      </div>
      <div class="ap-foot"><div class="ap-blur"></div><div class="ap-confirm" id="confirm" role="button" aria-label="Confirm with Side Button"><svg class="ap-cicon" viewBox="0 0 26 24" fill="none" aria-hidden="true"><rect x="1.4" y="1.4" width="10.2" height="21.2" rx="2.4" stroke="#0a84ff" stroke-width="1.7"/><rect x="12.3" y="6.6" width="1.7" height="5.4" rx=".85" fill="#0a84ff"/><path d="M25 9.3h-7.6m3-3.1-3.1 3.1 3.1 3.1" stroke="#0a84ff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Confirm with Side Button</span></div></div>
      <div class="ap-status"><span class="st-proc"><i></i>Processing Payment</span><span class="st-done"><svg viewBox="19 477 11.4 8.9" aria-hidden="true"><path d="M20 481.707L23 484.707L29 478.207" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke="currentColor" fill="none"/></svg>Done</span></div>
      <div class="done"><div class="ring"><svg class="g check" viewBox="19 477 11.4 8.9" aria-hidden="true"><path d="M20 481.707L23 484.707L29 478.207" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke="currentColor" fill="none"/></svg></div><em>Done</em></div>
    </div>
  </div>

  <!-- checkout -->
  <div class="u ck" id="ck" role="dialog" aria-label="Checkout">
    <div class="ck-top"></div>
    <div class="ck-back" id="ckback" role="button" aria-label="Back to bag"><svg viewBox="0 0 14 14" fill="none"><path d="M9 2 4 7l5 5" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    <div class="ck-title" id="cktitle"></div>
    <form class="ck-scroll" id="ckscroll" autocomplete="on" onsubmit="return false">
      <div class="ck-sec rise" style="--d:.30s"><div class="ck-sum" id="cksum"></div></div>
      <div class="ck-sec rise" style="--d:.34s"><div class="ck-h" data-t="Contact"></div>
        <input class="fld" id="f-email" name="email" type="email" inputmode="email" autocomplete="email" placeholder="Email" required>
      </div>
      <div class="ck-sec rise" style="--d:.38s"><div class="ck-h" data-t="Ship to"></div>
        <input class="fld" id="f-name" name="name" autocomplete="shipping name" placeholder="Full name" required>
        <input class="fld" id="f-addr" name="address" autocomplete="shipping address-line1" placeholder="Address" required>
        <input class="fld" id="f-addr2" name="address2" autocomplete="shipping address-line2" placeholder="Apartment, suite (optional)">
        <div class="ck-pair"><input class="fld" id="f-city" name="city" autocomplete="shipping address-level2" placeholder="City" required>
          <input class="fld" id="f-state" name="state" autocomplete="shipping address-level1" placeholder="State" required style="flex:.55">
          <input class="fld" id="f-zip" name="zip" autocomplete="shipping postal-code" inputmode="numeric" placeholder="ZIP" required style="flex:.75"></div>
      </div>
      <div class="ck-sec rise" style="--d:.42s"><div class="ck-h" data-t="Delivery"></div>
        <div class="opt on" data-ship="std"><div class="l" id="o-std"></div><div class="r"><span id="o-std-p"></span><i class="dot"></i></div></div>
        <div class="opt" data-ship="exp"><div class="l" id="o-exp"></div><div class="r"><span id="o-exp-p"></span><i class="dot"></i></div></div>
      </div>
      <div class="ck-sec rise" style="--d:.46s"><div class="ck-h" data-t="Payment"></div>
        <div class="segs" id="segs"></div>
        <div class="paybox">
          <div class="paycard" id="paycard">
            <input class="fld" id="f-cc" name="cardnumber" autocomplete="cc-number" inputmode="numeric" placeholder="Card number" required>
            <div class="ck-pair"><input class="fld" id="f-exp" name="cc-exp" autocomplete="cc-exp" inputmode="numeric" placeholder="MM / YY" required>
              <input class="fld" id="f-cvc" name="cvc" autocomplete="cc-csc" inputmode="numeric" placeholder="CVC" required></div>
          </div>
          <div class="handoff off" id="handoff"></div>
        </div>
      </div>
      <div class="ck-sec rise" style="--d:.50s"><div class="tot" id="cktot"></div></div>
    </form>
    <div class="ck-foot rise" style="--d:.42s"><div class="ck-place" id="ckplace" role="button"><div class="lab" id="cklab"></div><div class="lab hide" id="ckwait"><i class="spin"></i></div></div></div>
  </div>

  <!-- order placed -->
  <div class="u order" id="order">
    <div class="ostack" id="ostack">
      <div class="oplane" id="oplane">
      <div class="oring2" id="oring"><svg viewBox="0 0 14 14"><path d="M2.5 7.4 L5.6 10.2 L11.5 4.2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" pathLength="14"/></svg></div>
      <div class="otxt" id="otxt"></div>
      <div class="ohero" id="ohero"><div class="ohero-in" id="oheroIn"><img src="order-hero.webp" alt="Predator Precision David Beckham on its silver box" decoding="async" draggable="false"></div></div>
      </div>
      <div class="obtns"><div class="okeep" id="keep2"></div><div class="odetb" id="odetb"></div></div>
    </div>
    <div class="odscrim" id="odscrim"></div>
    <div class="odsheet" id="odsheet"><div class="ocontent" id="ocontent"></div><div class="odclose" id="odclose"></div></div>
  </div>
</div>

<aside class="deskqr" id="deskqr" aria-label="View on phone"><div class="qrpop" id="qrpop"><div class="qr"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 33 33" shape-rendering="crispEdges"><path d="M0 0h1v1h-1zM1 0h1v1h-1zM2 0h1v1h-1zM3 0h1v1h-1zM4 0h1v1h-1zM5 0h1v1h-1zM6 0h1v1h-1zM12 0h1v1h-1zM16 0h1v1h-1zM19 0h1v1h-1zM20 0h1v1h-1zM21 0h1v1h-1zM23 0h1v1h-1zM26 0h1v1h-1zM27 0h1v1h-1zM28 0h1v1h-1zM29 0h1v1h-1zM30 0h1v1h-1zM31 0h1v1h-1zM32 0h1v1h-1zM0 1h1v1h-1zM6 1h1v1h-1zM12 1h1v1h-1zM15 1h1v1h-1zM18 1h1v1h-1zM20 1h1v1h-1zM26 1h1v1h-1zM32 1h1v1h-1zM0 2h1v1h-1zM2 2h1v1h-1zM3 2h1v1h-1zM4 2h1v1h-1zM6 2h1v1h-1zM8 2h1v1h-1zM11 2h1v1h-1zM14 2h1v1h-1zM15 2h1v1h-1zM16 2h1v1h-1zM19 2h1v1h-1zM21 2h1v1h-1zM22 2h1v1h-1zM24 2h1v1h-1zM26 2h1v1h-1zM28 2h1v1h-1zM29 2h1v1h-1zM30 2h1v1h-1zM32 2h1v1h-1zM0 3h1v1h-1zM2 3h1v1h-1zM3 3h1v1h-1zM4 3h1v1h-1zM6 3h1v1h-1zM8 3h1v1h-1zM10 3h1v1h-1zM15 3h1v1h-1zM18 3h1v1h-1zM19 3h1v1h-1zM22 3h1v1h-1zM24 3h1v1h-1zM26 3h1v1h-1zM28 3h1v1h-1zM29 3h1v1h-1zM30 3h1v1h-1zM32 3h1v1h-1zM0 4h1v1h-1zM2 4h1v1h-1zM3 4h1v1h-1zM4 4h1v1h-1zM6 4h1v1h-1zM8 4h1v1h-1zM9 4h1v1h-1zM12 4h1v1h-1zM13 4h1v1h-1zM14 4h1v1h-1zM15 4h1v1h-1zM16 4h1v1h-1zM20 4h1v1h-1zM21 4h1v1h-1zM23 4h1v1h-1zM26 4h1v1h-1zM28 4h1v1h-1zM29 4h1v1h-1zM30 4h1v1h-1zM32 4h1v1h-1zM0 5h1v1h-1zM6 5h1v1h-1zM8 5h1v1h-1zM9 5h1v1h-1zM10 5h1v1h-1zM11 5h1v1h-1zM12 5h1v1h-1zM17 5h1v1h-1zM18 5h1v1h-1zM19 5h1v1h-1zM21 5h1v1h-1zM26 5h1v1h-1zM32 5h1v1h-1zM0 6h1v1h-1zM1 6h1v1h-1zM2 6h1v1h-1zM3 6h1v1h-1zM4 6h1v1h-1zM5 6h1v1h-1zM6 6h1v1h-1zM8 6h1v1h-1zM10 6h1v1h-1zM12 6h1v1h-1zM14 6h1v1h-1zM16 6h1v1h-1zM18 6h1v1h-1zM20 6h1v1h-1zM22 6h1v1h-1zM24 6h1v1h-1zM26 6h1v1h-1zM27 6h1v1h-1zM28 6h1v1h-1zM29 6h1v1h-1zM30 6h1v1h-1zM31 6h1v1h-1zM32 6h1v1h-1zM8 7h1v1h-1zM10 7h1v1h-1zM11 7h1v1h-1zM14 7h1v1h-1zM16 7h1v1h-1zM19 7h1v1h-1zM20 7h1v1h-1zM21 7h1v1h-1zM22 7h1v1h-1zM0 8h1v1h-1zM2 8h1v1h-1zM3 8h1v1h-1zM4 8h1v1h-1zM5 8h1v1h-1zM6 8h1v1h-1zM9 8h1v1h-1zM11 8h1v1h-1zM12 8h1v1h-1zM13 8h1v1h-1zM14 8h1v1h-1zM17 8h1v1h-1zM19 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM27 8h1v1h-1zM28 8h1v1h-1zM29 8h1v1h-1zM30 8h1v1h-1zM0 9h1v1h-1zM2 9h1v1h-1zM3 9h1v1h-1zM7 9h1v1h-1zM8 9h1v1h-1zM10 9h1v1h-1zM11 9h1v1h-1zM13 9h1v1h-1zM16 9h1v1h-1zM17 9h1v1h-1zM18 9h1v1h-1zM19 9h1v1h-1zM20 9h1v1h-1zM22 9h1v1h-1zM23 9h1v1h-1zM26 9h1v1h-1zM27 9h1v1h-1zM29 9h1v1h-1zM30 9h1v1h-1zM31 9h1v1h-1zM32 9h1v1h-1zM0 10h1v1h-1zM4 10h1v1h-1zM6 10h1v1h-1zM9 10h1v1h-1zM11 10h1v1h-1zM12 10h1v1h-1zM13 10h1v1h-1zM14 10h1v1h-1zM15 10h1v1h-1zM16 10h1v1h-1zM17 10h1v1h-1zM20 10h1v1h-1zM21 10h1v1h-1zM24 10h1v1h-1zM25 10h1v1h-1zM26 10h1v1h-1zM28 10h1v1h-1zM30 10h1v1h-1zM31 10h1v1h-1zM0 11h1v1h-1zM5 11h1v1h-1zM7 11h1v1h-1zM8 11h1v1h-1zM11 11h1v1h-1zM12 11h1v1h-1zM13 11h1v1h-1zM15 11h1v1h-1zM16 11h1v1h-1zM17 11h1v1h-1zM18 11h1v1h-1zM19 11h1v1h-1zM21 11h1v1h-1zM22 11h1v1h-1zM23 11h1v1h-1zM25 11h1v1h-1zM26 11h1v1h-1zM28 11h1v1h-1zM29 11h1v1h-1zM30 11h1v1h-1zM3 12h1v1h-1zM4 12h1v1h-1zM5 12h1v1h-1zM6 12h1v1h-1zM8 12h1v1h-1zM9 12h1v1h-1zM12 12h1v1h-1zM14 12h1v1h-1zM15 12h1v1h-1zM16 12h1v1h-1zM22 12h1v1h-1zM23 12h1v1h-1zM24 12h1v1h-1zM25 12h1v1h-1zM27 12h1v1h-1zM28 12h1v1h-1zM29 12h1v1h-1zM2 13h1v1h-1zM11 13h1v1h-1zM12 13h1v1h-1zM15 13h1v1h-1zM17 13h1v1h-1zM18 13h1v1h-1zM21 13h1v1h-1zM22 13h1v1h-1zM23 13h1v1h-1zM25 13h1v1h-1zM26 13h1v1h-1zM30 13h1v1h-1zM31 13h1v1h-1zM32 13h1v1h-1zM1 14h1v1h-1zM2 14h1v1h-1zM4 14h1v1h-1zM6 14h1v1h-1zM7 14h1v1h-1zM8 14h1v1h-1zM10 14h1v1h-1zM11 14h1v1h-1zM14 14h1v1h-1zM15 14h1v1h-1zM16 14h1v1h-1zM17 14h1v1h-1zM20 14h1v1h-1zM24 14h1v1h-1zM25 14h1v1h-1zM26 14h1v1h-1zM27 14h1v1h-1zM31 14h1v1h-1zM0 15h1v1h-1zM1 15h1v1h-1zM3 15h1v1h-1zM11 15h1v1h-1zM13 15h1v1h-1zM15 15h1v1h-1zM19 15h1v1h-1zM20 15h1v1h-1zM21 15h1v1h-1zM23 15h1v1h-1zM24 15h1v1h-1zM25 15h1v1h-1zM26 15h1v1h-1zM29 15h1v1h-1zM30 15h1v1h-1zM0 16h1v1h-1zM2 16h1v1h-1zM4 16h1v1h-1zM6 16h1v1h-1zM7 16h1v1h-1zM8 16h1v1h-1zM9 16h1v1h-1zM13 16h1v1h-1zM14 16h1v1h-1zM15 16h1v1h-1zM16 16h1v1h-1zM17 16h1v1h-1zM19 16h1v1h-1zM22 16h1v1h-1zM24 16h1v1h-1zM25 16h1v1h-1zM27 16h1v1h-1zM28 16h1v1h-1zM32 16h1v1h-1zM0 17h1v1h-1zM1 17h1v1h-1zM2 17h1v1h-1zM7 17h1v1h-1zM9 17h1v1h-1zM10 17h1v1h-1zM11 17h1v1h-1zM12 17h1v1h-1zM14 17h1v1h-1zM16 17h1v1h-1zM18 17h1v1h-1zM19 17h1v1h-1zM20 17h1v1h-1zM21 17h1v1h-1zM23 17h1v1h-1zM24 17h1v1h-1zM26 17h1v1h-1zM27 17h1v1h-1zM29 17h1v1h-1zM30 17h1v1h-1zM31 17h1v1h-1zM32 17h1v1h-1zM0 18h1v1h-1zM2 18h1v1h-1zM5 18h1v1h-1zM6 18h1v1h-1zM11 18h1v1h-1zM12 18h1v1h-1zM13 18h1v1h-1zM14 18h1v1h-1zM15 18h1v1h-1zM18 18h1v1h-1zM20 18h1v1h-1zM24 18h1v1h-1zM27 18h1v1h-1zM28 18h1v1h-1zM30 18h1v1h-1zM31 18h1v1h-1zM0 19h1v1h-1zM7 19h1v1h-1zM9 19h1v1h-1zM10 19h1v1h-1zM13 19h1v1h-1zM15 19h1v1h-1zM16 19h1v1h-1zM21 19h1v1h-1zM22 19h1v1h-1zM23 19h1v1h-1zM24 19h1v1h-1zM26 19h1v1h-1zM27 19h1v1h-1zM28 19h1v1h-1zM29 19h1v1h-1zM30 19h1v1h-1zM31 19h1v1h-1zM32 19h1v1h-1zM0 20h1v1h-1zM2 20h1v1h-1zM5 20h1v1h-1zM6 20h1v1h-1zM7 20h1v1h-1zM10 20h1v1h-1zM11 20h1v1h-1zM12 20h1v1h-1zM14 20h1v1h-1zM15 20h1v1h-1zM18 20h1v1h-1zM22 20h1v1h-1zM28 20h1v1h-1zM29 20h1v1h-1zM31 20h1v1h-1zM32 20h1v1h-1zM0 21h1v1h-1zM1 21h1v1h-1zM2 21h1v1h-1zM3 21h1v1h-1zM4 21h1v1h-1zM5 21h1v1h-1zM8 21h1v1h-1zM9 21h1v1h-1zM10 21h1v1h-1zM12 21h1v1h-1zM13 21h1v1h-1zM15 21h1v1h-1zM16 21h1v1h-1zM17 21h1v1h-1zM19 21h1v1h-1zM23 21h1v1h-1zM26 21h1v1h-1zM29 21h1v1h-1zM30 21h1v1h-1zM32 21h1v1h-1zM0 22h1v1h-1zM2 22h1v1h-1zM4 22h1v1h-1zM6 22h1v1h-1zM13 22h1v1h-1zM17 22h1v1h-1zM22 22h1v1h-1zM24 22h1v1h-1zM25 22h1v1h-1zM26 22h1v1h-1zM29 22h1v1h-1zM30 22h1v1h-1zM31 22h1v1h-1zM0 23h1v1h-1zM4 23h1v1h-1zM8 23h1v1h-1zM10 23h1v1h-1zM12 23h1v1h-1zM16 23h1v1h-1zM18 23h1v1h-1zM19 23h1v1h-1zM20 23h1v1h-1zM21 23h1v1h-1zM22 23h1v1h-1zM24 23h1v1h-1zM27 23h1v1h-1zM29 23h1v1h-1zM30 23h1v1h-1zM31 23h1v1h-1zM32 23h1v1h-1zM0 24h1v1h-1zM2 24h1v1h-1zM6 24h1v1h-1zM7 24h1v1h-1zM8 24h1v1h-1zM9 24h1v1h-1zM12 24h1v1h-1zM13 24h1v1h-1zM16 24h1v1h-1zM17 24h1v1h-1zM18 24h1v1h-1zM19 24h1v1h-1zM22 24h1v1h-1zM24 24h1v1h-1zM25 24h1v1h-1zM26 24h1v1h-1zM27 24h1v1h-1zM28 24h1v1h-1zM8 25h1v1h-1zM9 25h1v1h-1zM13 25h1v1h-1zM14 25h1v1h-1zM16 25h1v1h-1zM17 25h1v1h-1zM18 25h1v1h-1zM19 25h1v1h-1zM20 25h1v1h-1zM24 25h1v1h-1zM28 25h1v1h-1zM30 25h1v1h-1zM32 25h1v1h-1zM0 26h1v1h-1zM1 26h1v1h-1zM2 26h1v1h-1zM3 26h1v1h-1zM4 26h1v1h-1zM5 26h1v1h-1zM6 26h1v1h-1zM14 26h1v1h-1zM15 26h1v1h-1zM16 26h1v1h-1zM17 26h1v1h-1zM21 26h1v1h-1zM23 26h1v1h-1zM24 26h1v1h-1zM26 26h1v1h-1zM28 26h1v1h-1zM30 26h1v1h-1zM0 27h1v1h-1zM6 27h1v1h-1zM8 27h1v1h-1zM9 27h1v1h-1zM10 27h1v1h-1zM12 27h1v1h-1zM14 27h1v1h-1zM17 27h1v1h-1zM18 27h1v1h-1zM19 27h1v1h-1zM21 27h1v1h-1zM22 27h1v1h-1zM23 27h1v1h-1zM24 27h1v1h-1zM28 27h1v1h-1zM29 27h1v1h-1zM30 27h1v1h-1zM31 27h1v1h-1zM32 27h1v1h-1zM0 28h1v1h-1zM2 28h1v1h-1zM3 28h1v1h-1zM4 28h1v1h-1zM6 28h1v1h-1zM8 28h1v1h-1zM9 28h1v1h-1zM12 28h1v1h-1zM13 28h1v1h-1zM14 28h1v1h-1zM15 28h1v1h-1zM16 28h1v1h-1zM19 28h1v1h-1zM22 28h1v1h-1zM24 28h1v1h-1zM25 28h1v1h-1zM26 28h1v1h-1zM27 28h1v1h-1zM28 28h1v1h-1zM29 28h1v1h-1zM31 28h1v1h-1zM32 28h1v1h-1zM0 29h1v1h-1zM2 29h1v1h-1zM3 29h1v1h-1zM4 29h1v1h-1zM6 29h1v1h-1zM8 29h1v1h-1zM9 29h1v1h-1zM10 29h1v1h-1zM13 29h1v1h-1zM14 29h1v1h-1zM15 29h1v1h-1zM17 29h1v1h-1zM18 29h1v1h-1zM19 29h1v1h-1zM20 29h1v1h-1zM23 29h1v1h-1zM24 29h1v1h-1zM25 29h1v1h-1zM28 29h1v1h-1zM29 29h1v1h-1zM30 29h1v1h-1zM31 29h1v1h-1zM32 29h1v1h-1zM0 30h1v1h-1zM2 30h1v1h-1zM3 30h1v1h-1zM4 30h1v1h-1zM6 30h1v1h-1zM8 30h1v1h-1zM10 30h1v1h-1zM13 30h1v1h-1zM14 30h1v1h-1zM15 30h1v1h-1zM16 30h1v1h-1zM17 30h1v1h-1zM20 30h1v1h-1zM22 30h1v1h-1zM24 30h1v1h-1zM26 30h1v1h-1zM27 30h1v1h-1zM30 30h1v1h-1zM0 31h1v1h-1zM6 31h1v1h-1zM12 31h1v1h-1zM13 31h1v1h-1zM15 31h1v1h-1zM18 31h1v1h-1zM19 31h1v1h-1zM20 31h1v1h-1zM21 31h1v1h-1zM23 31h1v1h-1zM25 31h1v1h-1zM26 31h1v1h-1zM28 31h1v1h-1zM29 31h1v1h-1zM30 31h1v1h-1zM0 32h1v1h-1zM1 32h1v1h-1zM2 32h1v1h-1zM3 32h1v1h-1zM4 32h1v1h-1zM5 32h1v1h-1zM6 32h1v1h-1zM8 32h1v1h-1zM9 32h1v1h-1zM10 32h1v1h-1zM11 32h1v1h-1zM13 32h1v1h-1zM15 32h1v1h-1zM16 32h1v1h-1zM17 32h1v1h-1zM19 32h1v1h-1zM22 32h1v1h-1zM23 32h1v1h-1zM24 32h1v1h-1zM25 32h1v1h-1zM27 32h1v1h-1zM31 32h1v1h-1z" fill="#000"/></svg></div></div><button type="button" class="lab" id="dqlab" aria-expanded="false" aria-controls="qrpop"></button></aside>
<script>
(() => {
  const NB = {"A": {"adv": 8.125, "h": 10, "g": {"A": "M 6.75,9.62 L 6.15,7.76 L 2.85,7.76 L 2.26,9.62 C 2.21,9.76 2.11,9.87 1.97,9.95 C 1.83,10.01 1.68,10.02 1.53,9.97 C 1.39,9.93 1.28,9.84 1.21,9.71 C 1.14,9.57 1.13,9.42 1.18,9.27 L 3.95,0.58 C 4.05,0.31 4.23,0.18 4.5,0.2 C 4.78,0.18 4.97,0.31 5.06,0.58 L 7.83,9.27 C 7.88,9.42 7.86,9.57 7.79,9.71 C 7.72,9.84 7.62,9.93 7.48,9.97 C 7.33,10.02 7.18,10.01 7.03,9.95 C 6.89,9.87 6.8,9.76 6.75,9.62 Z M 4.5,2.58 L 3.21,6.64 L 5.8,6.64 L 4.5,2.58 Z", "B": "M 1.7,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.63,1.34 7.86,1.9 7.86,2.55 L 7.86,3.28 C 7.86,3.95 7.58,4.56 7.02,5.1 C 7.58,5.66 7.86,6.27 7.86,6.92 L 7.86,7.63 C 7.86,8.3 7.63,8.86 7.17,9.31 C 6.72,9.77 6.16,10 5.49,10 L 1.7,10 C 1.55,10 1.42,9.94 1.31,9.83 C 1.19,9.72 1.14,9.59 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.19,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z M 6.74,7.63 L 6.74,6.92 C 6.74,6.57 6.62,6.28 6.37,6.04 C 6.13,5.79 5.84,5.66 5.49,5.66 L 2.26,5.66 L 2.26,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.37,8.52 C 6.62,8.27 6.74,7.98 6.74,7.63 Z M 6.74,3.28 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.37,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 2.26,1.32 L 2.26,4.53 L 5.49,4.53 C 5.84,4.53 6.13,4.4 6.37,4.16 C 6.62,3.92 6.74,3.62 6.74,3.28 Z", "C": "M 6.74,2.57 C 6.74,2.22 6.62,1.93 6.37,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.52,1.32 C 3.17,1.32 2.87,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 L 2.26,7.63 C 2.26,7.95 2.38,8.24 2.64,8.5 C 2.89,8.75 3.18,8.88 3.52,8.88 L 5.49,8.88 C 5.81,8.88 6.09,8.75 6.35,8.5 C 6.61,8.25 6.74,7.96 6.74,7.62 C 6.74,7.47 6.79,7.34 6.91,7.23 C 7.02,7.12 7.15,7.06 7.3,7.06 C 7.46,7.06 7.59,7.12 7.69,7.23 C 7.8,7.33 7.86,7.46 7.86,7.62 C 7.86,8.28 7.63,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 3.52,10 C 2.87,10 2.31,9.77 1.84,9.31 C 1.37,8.85 1.14,8.29 1.14,7.63 L 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.86,0.2 3.52,0.2 L 5.49,0.2 C 6.16,0.2 6.72,0.43 7.17,0.89 C 7.63,1.34 7.86,1.9 7.86,2.57 C 7.86,2.72 7.8,2.86 7.69,2.97 C 7.59,3.07 7.46,3.13 7.3,3.13 C 7.15,3.13 7.02,3.07 6.91,2.97 C 6.79,2.86 6.74,2.72 6.74,2.57 Z", "D": "M 1.7,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 L 7.86,7.62 C 7.86,8.28 7.62,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 1.7,10 C 1.55,10 1.42,9.94 1.31,9.83 C 1.2,9.72 1.14,9.59 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z M 5.49,1.32 L 2.26,1.32 L 2.26,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.26 6.74,7.96 6.74,7.62 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 Z", "E": "M 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 C 7.86,0.92 7.8,1.05 7.69,1.17 C 7.59,1.27 7.46,1.32 7.3,1.32 L 2.26,1.32 L 2.26,4.54 L 7.3,4.54 C 7.46,4.54 7.59,4.6 7.69,4.71 C 7.8,4.81 7.86,4.94 7.86,5.1 C 7.86,5.26 7.8,5.39 7.69,5.51 C 7.59,5.61 7.46,5.66 7.3,5.66 L 2.26,5.66 L 2.26,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 L 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 Z", "F": "M 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 C 7.86,0.92 7.8,1.05 7.69,1.17 C 7.59,1.27 7.46,1.32 7.3,1.32 L 2.26,1.32 L 2.26,4.54 L 7.3,4.54 C 7.46,4.54 7.59,4.6 7.69,4.71 C 7.8,4.81 7.86,4.94 7.86,5.1 C 7.86,5.26 7.8,5.39 7.69,5.51 C 7.59,5.61 7.46,5.66 7.3,5.66 L 2.26,5.66 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 Z", "G": "M 7.3,4.54 C 7.45,4.54 7.58,4.6 7.69,4.71 C 7.8,4.82 7.86,4.95 7.86,5.1 L 7.86,7.62 C 7.86,8.28 7.62,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 3.52,10 C 2.87,10 2.31,9.77 1.84,9.31 C 1.37,8.85 1.14,8.29 1.14,7.63 L 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.86,0.2 3.52,0.2 L 5.49,0.2 C 6.16,0.2 6.71,0.43 7.17,0.89 C 7.63,1.34 7.86,1.9 7.86,2.57 C 7.86,2.72 7.8,2.86 7.69,2.97 C 7.59,3.07 7.46,3.13 7.3,3.13 C 7.15,3.13 7.02,3.07 6.91,2.97 C 6.79,2.86 6.74,2.72 6.74,2.57 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.52,1.32 C 3.17,1.32 2.88,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 L 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.88,8.76 3.17,8.88 3.52,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.26 6.74,7.96 6.74,7.62 L 6.74,5.66 L 5.06,5.66 C 4.91,5.66 4.78,5.6 4.67,5.49 C 4.55,5.38 4.5,5.25 4.5,5.1 C 4.5,4.94 4.55,4.81 4.65,4.71 C 4.76,4.6 4.9,4.54 5.06,4.54 L 7.3,4.54 Z", "H": "M 1.7,0.2 C 1.86,0.2 1.99,0.26 2.09,0.37 C 2.2,0.47 2.26,0.6 2.26,0.76 L 2.26,4.54 L 6.74,4.54 L 6.74,0.76 C 6.74,0.61 6.79,0.48 6.91,0.37 C 7.02,0.26 7.15,0.2 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 L 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 C 7.14,10 7,9.95 6.89,9.85 C 6.79,9.73 6.74,9.6 6.74,9.44 L 6.74,5.66 L 2.26,5.66 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z", "I": "M 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 C 7.86,0.92 7.8,1.05 7.69,1.17 C 7.59,1.27 7.46,1.32 7.3,1.32 L 5.06,1.32 L 5.06,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 L 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 C 1.14,9.29 1.2,9.16 1.31,9.05 C 1.42,8.94 1.55,8.88 1.7,8.88 L 3.94,8.88 L 3.94,1.32 L 1.7,1.32 C 1.54,1.32 1.41,1.27 1.29,1.17 C 1.19,1.05 1.14,0.92 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 Z", "J": "M 2.26,7.62 C 2.26,7.96 2.38,8.26 2.62,8.52 C 2.88,8.76 3.17,8.88 3.5,8.88 L 5.48,8.88 C 5.82,8.88 6.12,8.76 6.36,8.52 C 6.61,8.26 6.74,7.96 6.74,7.62 L 6.74,1.32 L 1.7,1.32 C 1.54,1.32 1.41,1.27 1.29,1.17 C 1.19,1.05 1.14,0.92 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.45,0.2 7.58,0.26 7.69,0.37 C 7.8,0.48 7.86,0.61 7.86,0.76 L 7.86,7.62 C 7.86,8.27 7.62,8.83 7.16,9.3 C 6.69,9.77 6.13,10 5.48,10 L 3.5,10 C 2.85,10 2.29,9.77 1.82,9.3 C 1.37,8.83 1.14,8.27 1.14,7.62 C 1.14,7.47 1.2,7.34 1.31,7.23 C 1.42,7.12 1.55,7.06 1.7,7.06 C 1.86,7.06 1.99,7.12 2.09,7.23 C 2.2,7.33 2.26,7.46 2.26,7.62 Z", "K": "M 1.7,0.2 C 1.86,0.2 1.99,0.26 2.09,0.37 C 2.2,0.47 2.26,0.6 2.26,0.76 L 2.26,4.54 L 6.92,0.35 C 7.04,0.24 7.18,0.19 7.33,0.2 C 7.48,0.21 7.6,0.27 7.71,0.38 C 7.81,0.5 7.85,0.64 7.84,0.8 C 7.84,0.95 7.78,1.07 7.66,1.17 L 3.29,5.1 L 7.66,9.03 C 7.78,9.13 7.84,9.25 7.84,9.41 C 7.85,9.56 7.81,9.7 7.71,9.82 C 7.6,9.93 7.48,9.99 7.33,10 C 7.18,10.01 7.04,9.96 6.92,9.85 L 2.26,5.66 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z", "L": "M 1.7,0.2 C 1.86,0.2 1.99,0.26 2.09,0.37 C 2.2,0.47 2.26,0.6 2.26,0.76 L 2.26,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 L 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z", "M": "M 3.94,9.44 L 2.26,4.51 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.6 1.19,0.47 1.29,0.37 C 1.41,0.26 1.54,0.2 1.7,0.2 C 1.95,0.2 2.14,0.39 2.26,0.76 L 4.5,7.76 L 6.74,0.76 C 6.86,0.39 7.05,0.2 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 L 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 C 7.14,10 7,9.95 6.89,9.85 C 6.79,9.73 6.74,9.6 6.74,9.44 L 6.74,4.51 L 5.06,9.44 C 4.94,9.81 4.75,10 4.5,10 C 4.25,10 4.06,9.81 3.94,9.44 Z", "N": "M 2.19,0.48 L 6.74,7.62 L 6.74,0.76 C 6.74,0.61 6.79,0.48 6.91,0.37 C 7.02,0.26 7.15,0.2 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 L 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 C 7.08,10 6.92,9.9 6.79,9.71 L 2.26,2.58 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 C 1.9,0.2 2.07,0.29 2.19,0.48 Z", "O": "M 1.14,7.62 L 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 L 7.86,7.62 C 7.86,8.28 7.62,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 3.5,10 C 2.85,10 2.29,9.77 1.82,9.3 C 1.37,8.83 1.14,8.27 1.14,7.62 Z M 5.49,1.32 L 3.5,1.32 C 3.17,1.32 2.88,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 L 2.26,7.62 C 2.26,7.96 2.38,8.26 2.62,8.52 C 2.88,8.76 3.17,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.26 6.74,7.96 6.74,7.62 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 Z", "P": "M 1.7,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.9 C 7.62,1.36 7.86,1.91 7.86,2.57 L 7.86,3.29 C 7.86,3.96 7.63,4.52 7.17,4.97 C 6.71,5.43 6.16,5.66 5.49,5.66 L 2.26,5.66 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z M 6.74,3.29 L 6.74,2.57 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 2.26,1.32 L 2.26,4.54 L 5.49,4.54 C 5.84,4.54 6.13,4.42 6.38,4.18 C 6.62,3.93 6.74,3.64 6.74,3.29 Z", "Q": "M 7.62,6.63 L 6.45,7.8 L 7.68,9.02 C 7.79,9.13 7.84,9.26 7.84,9.41 C 7.85,9.56 7.8,9.69 7.69,9.8 C 7.58,9.92 7.44,9.98 7.29,9.99 C 7.13,9.99 7,9.92 6.89,9.8 L 5.66,8.59 L 4.5,9.75 C 4.33,9.92 4,10 3.5,10 C 2.85,10 2.29,9.77 1.82,9.3 C 1.37,8.83 1.14,8.27 1.14,7.62 L 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 L 7.86,5.94 C 7.86,6.22 7.78,6.45 7.62,6.63 Z M 3.71,5.83 C 3.83,5.72 3.96,5.66 4.11,5.67 C 4.26,5.67 4.4,5.73 4.5,5.84 L 5.65,7 L 6.74,5.93 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.5,1.32 C 3.17,1.32 2.88,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 L 2.26,7.62 C 2.26,7.96 2.38,8.26 2.62,8.52 C 2.88,8.76 3.17,8.88 3.5,8.88 L 3.77,8.88 L 4.86,7.79 L 3.71,6.63 C 3.61,6.53 3.56,6.4 3.56,6.23 C 3.56,6.07 3.61,5.93 3.71,5.83 Z", "R": "M 1.7,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.9 C 7.62,1.36 7.86,1.91 7.86,2.57 L 7.86,3.29 C 7.86,3.96 7.63,4.52 7.17,4.97 C 6.71,5.43 6.16,5.66 5.49,5.66 L 3.91,5.66 L 7.66,9.03 C 7.78,9.14 7.84,9.26 7.84,9.41 C 7.85,9.56 7.81,9.7 7.71,9.82 C 7.6,9.93 7.48,9.99 7.33,10 C 7.18,10.01 7.04,9.96 6.92,9.85 L 2.26,5.66 L 2.26,9.44 C 2.26,9.6 2.2,9.73 2.09,9.85 C 1.99,9.95 1.86,10 1.7,10 C 1.54,10 1.41,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 Z M 6.74,3.29 L 6.74,2.57 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 2.26,1.32 L 2.26,4.54 L 5.49,4.54 C 5.84,4.54 6.13,4.42 6.38,4.18 C 6.62,3.93 6.74,3.64 6.74,3.29 Z", "S": "M 7.69,2.96 C 7.59,3.06 7.46,3.11 7.3,3.11 C 7.14,3.11 7,3.06 6.89,2.96 C 6.79,2.85 6.74,2.71 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.5,1.32 C 3.17,1.32 2.88,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.57 C 2.26,2.9 2.39,3.21 2.67,3.49 C 2.94,3.76 3.29,3.98 3.7,4.16 C 4.12,4.33 4.57,4.53 5.06,4.75 C 5.54,4.96 5.99,5.18 6.4,5.41 C 6.82,5.63 7.17,5.93 7.44,6.32 C 7.72,6.7 7.86,7.13 7.86,7.62 C 7.86,8.28 7.62,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 3.52,10 C 2.87,10 2.31,9.77 1.84,9.31 C 1.37,8.85 1.14,8.29 1.14,7.63 C 1.14,7.47 1.19,7.34 1.29,7.24 C 1.41,7.13 1.54,7.07 1.7,7.07 C 1.86,7.07 1.99,7.13 2.09,7.24 C 2.2,7.34 2.26,7.47 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.88,8.76 3.17,8.88 3.52,8.88 L 5.51,8.88 C 5.85,8.88 6.14,8.76 6.38,8.52 C 6.62,8.27 6.74,7.97 6.74,7.62 C 6.74,7.28 6.6,6.98 6.32,6.71 C 6.05,6.43 5.7,6.21 5.28,6.04 C 4.87,5.86 4.42,5.66 3.94,5.45 C 3.45,5.23 3,5 2.58,4.78 C 2.17,4.55 1.82,4.25 1.54,3.87 C 1.27,3.48 1.14,3.05 1.14,2.57 C 1.14,1.91 1.37,1.36 1.82,0.9 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 C 7.86,2.71 7.8,2.85 7.69,2.96 Z", "T": "M 3.94,9.44 L 3.94,1.32 L 2.26,1.32 L 2.26,2.44 C 2.26,2.6 2.2,2.73 2.09,2.85 C 1.99,2.95 1.86,3 1.7,3 C 1.54,3 1.41,2.95 1.29,2.85 C 1.19,2.73 1.14,2.6 1.14,2.44 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 L 7.86,2.44 C 7.86,2.6 7.8,2.73 7.69,2.85 C 7.59,2.95 7.46,3 7.3,3 C 7.14,3 7,2.95 6.89,2.85 C 6.79,2.73 6.74,2.6 6.74,2.44 L 6.74,1.32 L 5.06,1.32 L 5.06,9.44 C 5.06,9.6 5,9.73 4.89,9.85 C 4.79,9.95 4.66,10 4.5,10 C 4.35,10 4.22,9.94 4.11,9.83 C 4,9.72 3.94,9.59 3.94,9.44 Z", "U": "M 2.26,0.76 L 2.26,7.62 C 2.26,7.96 2.38,8.26 2.62,8.52 C 2.88,8.76 3.17,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.26 6.74,7.96 6.74,7.62 L 6.74,0.76 C 6.74,0.61 6.79,0.48 6.91,0.37 C 7.02,0.26 7.15,0.2 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 L 7.86,7.62 C 7.86,8.28 7.62,8.85 7.16,9.31 C 6.7,9.77 6.15,10 5.49,10 L 3.5,10 C 2.85,10 2.29,9.77 1.82,9.3 C 1.37,8.83 1.14,8.27 1.14,7.62 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 C 1.86,0.2 1.99,0.26 2.09,0.37 C 2.2,0.47 2.26,0.6 2.26,0.76 Z", "V": "M 4.5,7.61 L 6.75,0.56 C 6.8,0.42 6.89,0.32 7.03,0.26 C 7.18,0.18 7.33,0.17 7.48,0.21 C 7.62,0.26 7.72,0.35 7.79,0.49 C 7.86,0.63 7.88,0.77 7.83,0.91 L 5.06,9.61 C 4.97,9.88 4.78,10.01 4.5,9.99 C 4.23,10.01 4.05,9.88 3.95,9.61 L 1.18,0.91 C 1.14,0.77 1.14,0.63 1.21,0.49 C 1.28,0.35 1.39,0.26 1.53,0.21 C 1.68,0.17 1.83,0.18 1.97,0.26 C 2.12,0.32 2.21,0.42 2.26,0.56 L 4.5,7.61 Z", "W": "M 5.06,0.76 L 6.25,5.69 L 6.74,0.76 C 6.76,0.59 6.81,0.46 6.91,0.35 C 7.01,0.25 7.14,0.2 7.3,0.2 C 7.46,0.2 7.59,0.26 7.71,0.37 C 7.82,0.47 7.87,0.6 7.86,0.76 L 7.02,9.44 C 7,9.6 6.94,9.73 6.84,9.85 C 6.74,9.95 6.61,10 6.46,10 C 6.17,10 5.98,9.81 5.9,9.44 L 4.5,2.86 L 3.1,9.44 C 3.02,9.81 2.83,10 2.54,10 C 2.39,10 2.26,9.95 2.16,9.85 C 2.06,9.73 2,9.6 1.98,9.44 L 1.14,0.76 C 1.13,0.6 1.18,0.47 1.29,0.37 C 1.41,0.26 1.54,0.2 1.7,0.2 C 1.86,0.2 1.98,0.25 2.08,0.35 C 2.18,0.46 2.24,0.59 2.26,0.76 L 2.75,5.69 L 3.94,0.76 C 4.02,0.39 4.21,0.2 4.5,0.2 C 4.79,0.2 4.98,0.39 5.06,0.76 Z", "X": "M 6.82,9.75 L 4.5,6.14 L 2.17,9.75 C 2.09,9.88 1.97,9.96 1.81,10 C 1.66,10.03 1.52,9.99 1.39,9.9 C 1.26,9.82 1.18,9.7 1.14,9.55 C 1.11,9.4 1.14,9.26 1.22,9.13 L 3.83,5.1 L 1.22,1.05 C 1.14,0.92 1.11,0.78 1.14,0.63 C 1.18,0.48 1.26,0.37 1.39,0.28 C 1.52,0.19 1.66,0.16 1.81,0.2 C 1.97,0.23 2.09,0.31 2.17,0.44 L 4.5,4.05 L 6.82,0.44 C 6.91,0.31 7.02,0.23 7.17,0.2 C 7.33,0.16 7.48,0.19 7.61,0.28 C 7.74,0.37 7.82,0.48 7.84,0.63 C 7.88,0.78 7.86,0.92 7.78,1.05 L 5.17,5.1 L 7.78,9.13 C 7.86,9.26 7.88,9.4 7.84,9.55 C 7.82,9.7 7.74,9.82 7.61,9.9 C 7.48,9.99 7.33,10.03 7.17,10 C 7.02,9.96 6.91,9.88 6.82,9.75 Z", "Y": "M 3.94,9.44 L 3.94,5.27 L 1.22,1.05 C 1.14,0.92 1.11,0.78 1.14,0.63 C 1.18,0.48 1.26,0.37 1.39,0.28 C 1.52,0.19 1.66,0.16 1.81,0.2 C 1.97,0.23 2.09,0.31 2.17,0.44 L 4.5,4.05 L 6.82,0.44 C 6.91,0.31 7.02,0.23 7.17,0.2 C 7.33,0.16 7.48,0.19 7.61,0.28 C 7.74,0.37 7.82,0.48 7.84,0.63 C 7.88,0.78 7.86,0.92 7.78,1.05 L 5.06,5.27 L 5.06,9.44 C 5.06,9.6 5,9.73 4.89,9.85 C 4.79,9.95 4.66,10 4.5,10 C 4.35,10 4.22,9.94 4.11,9.83 C 4,9.72 3.94,9.59 3.94,9.44 Z", "Z": "M 1.14,0.76 C 1.14,0.6 1.19,0.47 1.29,0.37 C 1.41,0.26 1.54,0.2 1.7,0.2 L 7.3,0.2 C 7.54,0.2 7.71,0.31 7.79,0.52 C 7.88,0.73 7.86,0.93 7.73,1.12 L 2.72,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 L 1.7,10 C 1.49,10 1.33,9.9 1.22,9.71 C 1.11,9.51 1.11,9.32 1.22,9.13 L 6.25,1.32 L 1.7,1.32 C 1.55,1.32 1.42,1.26 1.31,1.15 C 1.2,1.04 1.14,0.91 1.14,0.76 Z", "0": "M 6.74,7.8 L 6.74,3.62 L 2.31,8.15 C 2.48,8.64 2.93,8.88 3.64,8.88 L 5.35,8.88 C 5.75,8.88 6.09,8.79 6.35,8.61 C 6.61,8.44 6.74,8.17 6.74,7.8 Z M 2.26,6.57 L 6.68,2.05 C 6.61,1.82 6.48,1.65 6.29,1.52 C 6.1,1.38 5.89,1.32 5.66,1.32 L 3.34,1.32 C 3.04,1.32 2.78,1.43 2.57,1.64 C 2.36,1.85 2.26,2.09 2.26,2.38 L 2.26,6.57 Z M 7.86,2.38 L 7.86,7.8 C 7.86,8.41 7.64,8.93 7.21,9.36 C 6.79,9.78 6.27,10 5.66,10 L 3.34,10 C 2.73,10 2.21,9.78 1.78,9.36 C 1.35,8.93 1.14,8.41 1.14,7.8 L 1.14,2.38 C 1.14,1.78 1.35,1.26 1.78,0.84 C 2.21,0.41 2.73,0.2 3.34,0.2 L 5.66,0.2 C 6.27,0.2 6.79,0.41 7.21,0.84 C 7.64,1.26 7.86,1.78 7.86,2.38 Z", "1": "M 1.14,9.44 C 1.14,9.29 1.19,9.16 1.31,9.05 C 1.42,8.94 1.55,8.88 1.7,8.88 L 3.94,8.88 L 3.94,1.32 L 1.7,1.32 C 1.54,1.32 1.4,1.27 1.29,1.17 C 1.19,1.05 1.14,0.92 1.14,0.76 C 1.14,0.61 1.19,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 4.5,0.2 C 4.65,0.2 4.78,0.26 4.89,0.37 C 5,0.48 5.06,0.61 5.06,0.76 L 5.06,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.6 7.8,9.73 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 L 1.7,10 C 1.54,10 1.4,9.95 1.29,9.85 C 1.19,9.73 1.14,9.6 1.14,9.44 Z", "2": "M 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.9 C 7.63,1.36 7.86,1.91 7.86,2.57 C 7.86,2.96 7.78,3.33 7.63,3.67 C 7.49,4.02 7.35,4.28 7.2,4.47 C 7.05,4.66 6.83,4.9 6.53,5.21 L 3.01,8.88 L 7.3,8.88 C 7.46,8.88 7.59,8.94 7.69,9.05 C 7.8,9.15 7.86,9.28 7.86,9.44 C 7.86,9.59 7.8,9.72 7.69,9.83 C 7.58,9.94 7.45,10 7.3,10 L 1.7,10 C 1.55,10 1.42,9.94 1.31,9.83 C 1.19,9.72 1.14,9.59 1.14,9.44 C 1.14,9.28 1.19,9.15 1.28,9.06 L 5.73,4.43 C 6.11,4.03 6.37,3.69 6.51,3.43 C 6.66,3.17 6.74,2.88 6.74,2.57 C 6.74,2.25 6.61,1.96 6.36,1.71 C 6.11,1.45 5.82,1.32 5.49,1.32 L 3.5,1.32 C 3.19,1.32 2.9,1.45 2.64,1.7 C 2.38,1.94 2.26,2.22 2.26,2.55 C 2.26,2.71 2.2,2.85 2.09,2.96 C 1.99,3.06 1.86,3.11 1.7,3.11 C 1.55,3.11 1.42,3.06 1.31,2.94 C 1.19,2.83 1.14,2.7 1.14,2.55 Z", "3": "M 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 L 7.86,3.28 C 7.86,3.95 7.58,4.56 7.02,5.1 C 7.58,5.66 7.86,6.27 7.86,6.92 L 7.86,7.63 C 7.86,8.3 7.63,8.86 7.17,9.31 C 6.71,9.77 6.16,10 5.49,10 L 3.5,10 C 2.84,10 2.28,9.77 1.82,9.31 C 1.37,8.86 1.14,8.3 1.14,7.63 C 1.14,7.47 1.19,7.34 1.29,7.24 C 1.41,7.13 1.54,7.07 1.7,7.07 C 1.86,7.07 1.99,7.13 2.09,7.24 C 2.2,7.34 2.26,7.47 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.87,8.76 3.16,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.27 6.74,7.98 6.74,7.63 L 6.74,6.92 C 6.74,6.57 6.62,6.28 6.38,6.04 C 6.13,5.79 5.84,5.66 5.49,5.66 L 3.94,5.66 C 3.78,5.66 3.65,5.61 3.53,5.51 C 3.43,5.39 3.38,5.26 3.38,5.1 C 3.38,4.94 3.43,4.81 3.53,4.71 C 3.65,4.6 3.78,4.54 3.94,4.54 L 5.49,4.54 C 5.84,4.54 6.13,4.42 6.38,4.18 C 6.62,3.92 6.74,3.62 6.74,3.28 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.5,1.32 C 3.16,1.32 2.87,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 C 2.26,2.71 2.2,2.85 2.09,2.96 C 1.99,3.06 1.86,3.11 1.7,3.11 C 1.55,3.11 1.42,3.06 1.31,2.94 C 1.2,2.83 1.14,2.7 1.14,2.55 Z", "4": "M 7.86,0.76 L 7.86,9.44 C 7.86,9.6 7.8,9.74 7.69,9.85 C 7.59,9.95 7.46,10 7.3,10 C 7.15,10 7.02,9.95 6.91,9.83 C 6.79,9.72 6.74,9.59 6.74,9.44 L 6.74,7.76 L 1.7,7.76 C 1.47,7.76 1.3,7.65 1.19,7.43 C 1.1,7.2 1.13,7 1.28,6.82 L 6.85,0.43 C 7.02,0.22 7.23,0.16 7.48,0.24 C 7.73,0.32 7.86,0.49 7.86,0.76 Z M 2.85,6.64 L 6.74,6.64 L 6.74,2.3 L 2.85,6.64 Z", "5": "M 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.87,8.76 3.16,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.27 6.74,7.98 6.74,7.63 L 6.74,6.89 C 6.74,6.56 6.62,6.27 6.38,6.02 C 6.13,5.78 5.84,5.66 5.49,5.66 L 1.7,5.66 C 1.54,5.66 1.41,5.61 1.29,5.51 C 1.19,5.39 1.14,5.26 1.14,5.1 L 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.3,0.2 C 7.46,0.2 7.59,0.26 7.69,0.37 C 7.8,0.47 7.86,0.6 7.86,0.76 C 7.86,0.92 7.8,1.05 7.69,1.17 C 7.59,1.27 7.46,1.32 7.3,1.32 L 2.26,1.32 L 2.26,4.54 L 5.49,4.54 C 6.15,4.54 6.7,4.77 7.16,5.23 C 7.62,5.68 7.86,6.24 7.86,6.89 L 7.86,7.63 C 7.86,8.3 7.63,8.86 7.17,9.31 C 6.71,9.77 6.16,10 5.49,10 L 3.5,10 C 2.84,10 2.28,9.77 1.82,9.31 C 1.37,8.86 1.14,8.3 1.14,7.63 C 1.14,7.47 1.19,7.34 1.29,7.24 C 1.41,7.13 1.54,7.07 1.7,7.07 C 1.86,7.07 1.99,7.13 2.09,7.24 C 2.2,7.34 2.26,7.47 2.26,7.63 Z", "6": "M 5,1 L 3.31,4.54 L 5.49,4.54 C 6.15,4.54 6.7,4.77 7.16,5.23 C 7.62,5.68 7.86,6.24 7.86,6.89 L 7.86,7.63 C 7.86,8.3 7.63,8.86 7.17,9.31 C 6.71,9.77 6.16,10 5.49,10 L 3.5,10 C 2.84,10 2.28,9.77 1.82,9.31 C 1.37,8.86 1.14,8.3 1.14,7.63 L 1.14,6.85 C 1.14,6.73 1.15,6.61 1.17,6.49 C 1.2,6.35 1.21,6.25 1.22,6.18 C 1.24,6.1 1.28,6 1.35,5.86 C 1.41,5.71 1.45,5.62 1.46,5.59 C 1.48,5.55 1.53,5.45 1.61,5.28 C 1.71,5.11 1.75,5.02 1.75,5.02 L 4.01,0.49 C 4.11,0.3 4.28,0.2 4.5,0.2 C 4.68,0.2 4.83,0.29 4.95,0.47 C 5.07,0.63 5.09,0.81 5,1 Z M 5.49,5.66 L 3.5,5.66 C 3.17,5.66 2.88,5.78 2.62,6.01 C 2.38,6.24 2.26,6.52 2.26,6.85 L 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.87,8.76 3.16,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.27 6.74,7.98 6.74,7.63 L 6.74,6.89 C 6.74,6.56 6.62,6.27 6.38,6.02 C 6.13,5.78 5.84,5.66 5.49,5.66 Z", "7": "M 7.8,1.01 L 3.92,9.66 C 3.86,9.8 3.76,9.9 3.62,9.96 C 3.48,10.01 3.33,10.01 3.18,9.94 C 3.04,9.89 2.94,9.79 2.88,9.65 C 2.82,9.51 2.82,9.36 2.89,9.22 L 6.43,1.32 L 1.7,1.32 C 1.54,1.32 1.41,1.27 1.29,1.17 C 1.19,1.05 1.14,0.92 1.14,0.76 C 1.14,0.61 1.2,0.48 1.31,0.37 C 1.42,0.26 1.55,0.2 1.7,0.2 L 7.26,0.2 C 7.47,0.2 7.64,0.28 7.76,0.44 C 7.89,0.6 7.91,0.79 7.8,1.01 Z", "8": "M 5.49,10 L 3.5,10 C 2.84,10 2.28,9.77 1.82,9.31 C 1.37,8.86 1.14,8.3 1.14,7.63 L 1.14,6.92 C 1.14,6.27 1.42,5.66 1.98,5.1 C 1.42,4.56 1.14,3.95 1.14,3.28 L 1.14,2.55 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.29,0.43 2.85,0.2 3.5,0.2 L 5.49,0.2 C 6.15,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 L 7.86,3.28 C 7.86,3.95 7.58,4.56 7.02,5.1 C 7.58,5.66 7.86,6.27 7.86,6.92 L 7.86,7.63 C 7.86,8.3 7.63,8.86 7.17,9.31 C 6.71,9.77 6.16,10 5.49,10 Z M 2.26,2.55 L 2.26,3.28 C 2.26,3.62 2.38,3.92 2.62,4.18 C 2.87,4.42 3.16,4.54 3.5,4.54 L 5.49,4.54 C 5.84,4.54 6.13,4.42 6.38,4.18 C 6.62,3.92 6.74,3.62 6.74,3.28 L 6.74,2.55 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.5,1.32 C 3.16,1.32 2.87,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.55 Z M 5.49,5.66 L 3.5,5.66 C 3.16,5.66 2.87,5.79 2.62,6.04 C 2.38,6.28 2.26,6.57 2.26,6.92 L 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.87,8.76 3.16,8.88 3.5,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.27 6.74,7.98 6.74,7.63 L 6.74,6.92 C 6.74,6.57 6.62,6.28 6.38,6.04 C 6.13,5.79 5.84,5.66 5.49,5.66 Z", "9": "M 4,9.2 L 5.69,5.66 L 3.5,5.66 C 2.85,5.66 2.29,5.43 1.82,4.97 C 1.37,4.52 1.14,3.96 1.14,3.31 L 1.14,2.57 C 1.14,1.9 1.37,1.34 1.82,0.89 C 2.28,0.43 2.84,0.2 3.5,0.2 L 5.49,0.2 C 6.16,0.2 6.71,0.43 7.17,0.89 C 7.63,1.34 7.86,1.9 7.86,2.57 L 7.86,3.35 C 7.86,3.47 7.84,3.6 7.82,3.73 C 7.8,3.85 7.78,3.95 7.76,4.02 C 7.75,4.1 7.71,4.21 7.65,4.36 C 7.58,4.5 7.54,4.59 7.52,4.62 C 7.51,4.65 7.46,4.75 7.37,4.92 C 7.29,5.09 7.24,5.17 7.24,5.18 L 4.99,9.71 C 4.89,9.9 4.72,10 4.5,10 C 4.31,10 4.16,9.92 4.04,9.75 C 3.92,9.57 3.91,9.39 4,9.2 Z M 3.5,4.54 L 5.49,4.54 C 5.83,4.54 6.12,4.42 6.36,4.19 C 6.61,3.96 6.74,3.68 6.74,3.35 L 6.74,2.57 C 6.74,2.22 6.62,1.93 6.38,1.68 C 6.13,1.44 5.84,1.32 5.49,1.32 L 3.5,1.32 C 3.16,1.32 2.87,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.57 L 2.26,3.31 C 2.26,3.64 2.38,3.93 2.62,4.18 C 2.87,4.42 3.16,4.54 3.5,4.54 Z", "$": "M 1.14,7.63 C 1.14,7.47 1.19,7.34 1.29,7.24 C 1.41,7.13 1.54,7.07 1.7,7.07 C 1.86,7.07 1.99,7.13 2.09,7.24 C 2.2,7.34 2.26,7.47 2.26,7.63 C 2.26,7.98 2.38,8.27 2.62,8.52 C 2.88,8.76 3.17,8.88 3.52,8.88 L 5.49,8.88 C 5.84,8.88 6.13,8.76 6.38,8.52 C 6.62,8.27 6.74,7.97 6.74,7.62 C 6.74,7.28 6.6,6.98 6.32,6.71 C 6.05,6.44 5.7,6.22 5.28,6.05 C 4.87,5.87 4.42,5.67 3.94,5.45 C 3.45,5.23 3,5 2.58,4.78 C 2.17,4.55 1.82,4.25 1.54,3.87 C 1.27,3.48 1.14,3.05 1.14,2.57 C 1.14,1.91 1.37,1.36 1.82,0.9 C 2.29,0.43 2.85,0.2 3.5,0.2 L 3.94,0.2 L 3.94,-0.92 C 3.94,-1.08 3.99,-1.21 4.09,-1.31 C 4.21,-1.42 4.34,-1.48 4.5,-1.48 C 4.65,-1.48 4.78,-1.42 4.89,-1.31 C 5,-1.2 5.06,-1.07 5.06,-0.92 L 5.06,0.2 L 5.48,0.2 C 6.14,0.2 6.7,0.43 7.16,0.89 C 7.62,1.34 7.86,1.9 7.86,2.55 C 7.86,2.71 7.8,2.85 7.69,2.96 C 7.59,3.06 7.46,3.11 7.3,3.11 C 7.14,3.11 7,3.06 6.89,2.96 C 6.79,2.85 6.74,2.71 6.74,2.55 C 6.74,2.22 6.61,1.93 6.36,1.68 C 6.12,1.44 5.82,1.32 5.48,1.32 L 3.5,1.32 C 3.17,1.32 2.88,1.44 2.62,1.68 C 2.38,1.93 2.26,2.22 2.26,2.57 C 2.26,2.9 2.39,3.21 2.67,3.49 C 2.94,3.76 3.29,3.98 3.7,4.16 C 4.12,4.33 4.57,4.53 5.06,4.75 C 5.54,4.97 5.99,5.2 6.4,5.42 C 6.82,5.65 7.17,5.95 7.44,6.33 C 7.72,6.7 7.86,7.13 7.86,7.62 C 7.86,8.27 7.62,8.83 7.16,9.3 C 6.69,9.77 6.13,10 5.48,10 L 5.06,10 L 5.06,11.12 C 5.06,11.27 5,11.4 4.89,11.51 C 4.78,11.62 4.65,11.68 4.5,11.68 C 4.34,11.68 4.21,11.62 4.09,11.51 C 3.99,11.41 3.94,11.28 3.94,11.12 L 3.94,10 L 3.52,10 C 2.87,10 2.31,9.77 1.84,9.31 C 1.37,8.85 1.14,8.29 1.14,7.63 Z", ".": "M 3.94,9.44 L 3.94,8.32 C 3.94,8.16 3.99,8.03 4.09,7.93 C 4.21,7.82 4.34,7.76 4.5,7.76 C 4.65,7.76 4.78,7.82 4.89,7.93 C 5,8.04 5.06,8.17 5.06,8.32 L 5.06,9.44 C 5.06,9.6 5,9.74 4.89,9.85 C 4.79,9.95 4.66,10 4.5,10 C 4.34,10 4.21,9.95 4.09,9.85 C 3.99,9.74 3.94,9.6 3.94,9.44 Z", ",": "M 3.94,9.44 L 3.94,8.43 C 3.94,7.99 4.13,7.76 4.5,7.76 C 4.69,7.76 4.83,7.83 4.92,7.96 C 5.01,8.09 5.06,8.25 5.06,8.45 L 5.06,9.54 C 5.06,9.85 5.02,10.1 4.93,10.3 L 4.44,11.53 C 4.38,11.67 4.27,11.71 4.12,11.64 C 3.97,11.58 3.93,11.48 4,11.33 L 4.5,10 C 4.34,10 4.21,9.95 4.09,9.85 C 3.99,9.74 3.94,9.6 3.94,9.44 Z", "\u00b7": "M 3.94,5.45 L 3.94,4.68 C 3.94,4.52 3.99,4.39 4.09,4.29 C 4.21,4.18 4.34,4.12 4.5,4.12 C 4.66,4.12 4.79,4.18 4.89,4.29 C 5,4.39 5.06,4.52 5.06,4.68 L 5.06,5.45 C 5.06,5.61 5,5.75 4.89,5.86 C 4.78,5.96 4.65,6.01 4.5,6.01 C 4.34,6.01 4.21,5.96 4.09,5.86 C 3.99,5.75 3.94,5.61 3.94,5.45 Z", "\u00d7": "M 7.37,2.23 C 7.48,2.34 7.54,2.48 7.54,2.64 C 7.54,2.79 7.48,2.92 7.37,3.03 L 5.3,5.1 L 7.37,7.17 C 7.48,7.29 7.54,7.43 7.54,7.59 C 7.54,7.74 7.48,7.87 7.37,7.97 C 7.26,8.08 7.13,8.14 6.98,8.14 C 6.83,8.14 6.69,8.08 6.57,7.97 L 4.5,5.9 L 2.43,7.97 C 2.31,8.08 2.17,8.14 2.02,8.14 C 1.87,8.14 1.74,8.08 1.63,7.97 C 1.52,7.87 1.46,7.74 1.46,7.59 C 1.46,7.43 1.52,7.29 1.63,7.17 L 3.7,5.1 L 1.63,3.03 C 1.52,2.92 1.46,2.79 1.46,2.64 C 1.46,2.48 1.52,2.34 1.63,2.23 C 1.73,2.12 1.86,2.06 2.02,2.06 C 2.18,2.06 2.31,2.12 2.43,2.23 L 4.5,4.3 L 6.57,2.23 C 6.68,2.12 6.82,2.06 6.98,2.06 C 7.14,2.06 7.27,2.12 7.37,2.23 Z", "+": "M 4.11,1.92 C 4.23,1.8 4.36,1.74 4.51,1.74 C 4.66,1.74 4.79,1.79 4.89,1.91 C 5,2.01 5.06,2.14 5.06,2.3 L 5.06,4.54 L 7.3,4.54 C 7.44,4.54 7.57,4.6 7.68,4.72 C 7.8,4.83 7.86,4.96 7.86,5.11 C 7.86,5.26 7.8,5.39 7.69,5.5 C 7.59,5.61 7.46,5.66 7.3,5.66 L 5.06,5.66 L 5.06,7.9 C 5.06,8.05 5,8.18 4.89,8.29 C 4.79,8.4 4.66,8.46 4.51,8.46 C 4.35,8.46 4.22,8.41 4.11,8.3 C 4,8.19 3.94,8.06 3.94,7.9 L 3.94,5.66 L 1.7,5.66 C 1.55,5.66 1.42,5.61 1.31,5.5 C 1.2,5.39 1.14,5.26 1.14,5.11 C 1.14,4.95 1.19,4.82 1.29,4.71 C 1.41,4.59 1.54,4.54 1.7,4.54 L 3.94,4.54 L 3.94,2.3 C 3.94,2.16 4,2.03 4.11,1.92 Z", "\u2212": "M 1.21,6.61 L 1.21,5.62 L 7.79,5.62 L 7.79,6.61 L 1.21,6.61 Z", "-": "M 7.68,4.72 C 7.8,4.83 7.86,4.96 7.86,5.11 C 7.86,5.26 7.8,5.39 7.69,5.51 C 7.59,5.61 7.46,5.66 7.3,5.66 L 1.7,5.66 C 1.55,5.66 1.42,5.61 1.31,5.51 C 1.2,5.39 1.14,5.26 1.14,5.11 C 1.14,4.95 1.19,4.82 1.29,4.71 C 1.41,4.6 1.54,4.54 1.7,4.54 L 7.3,4.54 C 7.44,4.54 7.57,4.6 7.68,4.72 Z", "/": "M 7.78,1.05 L 2.17,9.75 C 2.09,9.88 1.97,9.96 1.81,10 C 1.66,10.03 1.52,9.99 1.39,9.9 C 1.26,9.82 1.18,9.7 1.14,9.55 C 1.11,9.4 1.14,9.26 1.22,9.13 L 6.82,0.44 C 6.91,0.31 7.02,0.23 7.17,0.2 C 7.33,0.16 7.48,0.19 7.61,0.28 C 7.74,0.37 7.82,0.48 7.84,0.63 C 7.88,0.78 7.86,0.92 7.78,1.05 Z", "(": "M 6.87,-0.36 C 6.87,-0.2 6.81,-0.07 6.7,0.04 C 6.59,0.15 6.46,0.2 6.3,0.2 C 5.96,0.2 5.67,0.32 5.42,0.56 C 5.18,0.8 5.06,1.1 5.06,1.44 L 5.06,8.74 C 5.06,9.08 5.18,9.38 5.42,9.63 C 5.67,9.88 5.97,10 6.3,10 C 6.46,10 6.59,10.05 6.7,10.17 C 6.81,10.28 6.87,10.41 6.87,10.56 C 6.87,10.72 6.81,10.85 6.7,10.95 C 6.59,11.06 6.46,11.12 6.3,11.12 C 5.65,11.12 5.09,10.88 4.62,10.42 C 4.17,9.96 3.94,9.4 3.94,8.74 L 3.94,1.44 C 3.94,0.78 4.17,0.22 4.62,-0.24 C 5.08,-0.69 5.64,-0.92 6.3,-0.92 C 6.46,-0.92 6.59,-0.87 6.7,-0.75 C 6.81,-0.64 6.87,-0.51 6.87,-0.36 Z", ")": "M 2.29,0.04 C 2.18,-0.07 2.13,-0.2 2.13,-0.36 C 2.13,-0.52 2.18,-0.65 2.29,-0.75 C 2.4,-0.87 2.53,-0.92 2.69,-0.92 C 3.35,-0.92 3.9,-0.69 4.36,-0.22 C 4.83,0.24 5.06,0.79 5.06,1.44 L 5.06,8.74 C 5.06,9.39 4.83,9.95 4.36,10.42 C 3.9,10.88 3.35,11.12 2.69,11.12 C 2.53,11.12 2.4,11.06 2.29,10.95 C 2.18,10.85 2.13,10.72 2.13,10.56 C 2.13,10.4 2.18,10.26 2.29,10.15 C 2.4,10.05 2.53,10 2.69,10 C 3.03,10 3.32,9.88 3.56,9.63 C 3.81,9.38 3.94,9.08 3.94,8.74 L 3.94,1.44 C 3.94,1.1 3.81,0.8 3.56,0.56 C 3.32,0.32 3.03,0.2 2.69,0.2 C 2.53,0.2 2.4,0.15 2.29,0.04 Z", "&": "M 6.64,9.8 L 5.77,8.73 L 5.21,9.36 C 4.84,9.78 4.31,10 3.62,10 C 3,10 2.47,9.78 2.04,9.34 C 1.6,8.9 1.38,8.37 1.38,7.75 C 1.38,7.23 1.58,6.71 1.99,6.19 L 2.92,5.06 L 1.85,3.64 C 1.54,3.24 1.38,2.81 1.38,2.36 C 1.38,1.75 1.59,1.24 2.02,0.83 C 2.46,0.41 2.99,0.2 3.62,0.2 C 4.25,0.2 4.79,0.41 5.23,0.83 C 5.67,1.24 5.9,1.75 5.9,2.36 C 5.9,2.84 5.73,3.29 5.39,3.7 L 4.25,5.07 L 5.84,7.12 L 6.66,6.22 C 6.76,6.11 6.88,6.05 7.03,6.05 C 7.19,6.04 7.33,6.09 7.44,6.19 C 7.55,6.3 7.61,6.43 7.61,6.58 C 7.61,6.73 7.56,6.86 7.45,6.98 L 6.5,7.94 L 7.47,9.09 C 7.57,9.21 7.62,9.35 7.61,9.5 C 7.6,9.64 7.53,9.77 7.41,9.87 C 7.3,9.98 7.16,10.02 7,10 C 6.86,9.99 6.73,9.92 6.64,9.8 Z M 4.49,8.56 L 5.13,7.87 L 3.56,5.9 L 2.79,6.86 C 2.57,7.15 2.46,7.43 2.46,7.7 C 2.46,8.04 2.56,8.32 2.78,8.54 C 3,8.77 3.28,8.88 3.62,8.88 C 3.99,8.88 4.28,8.77 4.49,8.56 Z M 4.81,2.38 C 4.81,2.08 4.69,1.82 4.46,1.63 C 4.22,1.42 3.94,1.32 3.62,1.32 C 3.28,1.32 3,1.42 2.78,1.63 C 2.56,1.82 2.46,2.08 2.46,2.38 C 2.46,2.58 2.54,2.8 2.72,3.04 L 3.6,4.23 L 4.54,3.1 C 4.72,2.86 4.81,2.63 4.81,2.38 Z", "\u00ae": "M 7.86,2.09 L 7.86,8.11 C 7.86,8.63 7.67,9.08 7.29,9.45 C 6.9,9.82 6.44,10 5.9,10 L 3.1,10 C 2.56,10 2.1,9.82 1.71,9.45 C 1.33,9.08 1.14,8.63 1.14,8.11 L 1.14,2.09 C 1.14,1.57 1.33,1.12 1.71,0.76 C 2.1,0.39 2.56,0.2 3.1,0.2 L 5.9,0.2 C 6.44,0.2 6.9,0.39 7.29,0.76 C 7.67,1.12 7.86,1.57 7.86,2.09 Z M 7.08,8.11 L 7.08,2.09 C 7.08,1.78 6.96,1.52 6.72,1.29 C 6.49,1.07 6.22,0.96 5.9,0.96 L 3.1,0.96 C 2.78,0.96 2.51,1.07 2.27,1.29 C 2.04,1.52 1.92,1.78 1.92,2.09 L 1.92,8.11 C 1.92,8.43 2.04,8.7 2.26,8.92 C 2.49,9.14 2.77,9.24 3.1,9.24 L 5.9,9.24 C 6.22,9.24 6.5,9.14 6.72,8.92 C 6.96,8.7 7.08,8.43 7.08,8.11 Z M 3.1,2.66 L 4.99,2.66 C 5.32,2.66 5.59,2.78 5.83,3.01 C 6.06,3.25 6.18,3.53 6.18,3.85 L 6.18,4.22 C 6.18,4.54 6.06,4.82 5.83,5.06 C 5.59,5.28 5.32,5.39 4.99,5.39 L 4.21,5.39 L 6.08,7.09 C 6.22,7.21 6.22,7.34 6.09,7.48 C 5.96,7.61 5.83,7.61 5.7,7.49 L 3.38,5.39 L 3.38,7.28 C 3.38,7.37 3.35,7.44 3.29,7.49 C 3.24,7.54 3.17,7.56 3.1,7.56 C 3.02,7.56 2.96,7.54 2.9,7.49 C 2.85,7.44 2.82,7.37 2.82,7.28 L 2.82,2.94 C 2.82,2.87 2.85,2.8 2.9,2.75 C 2.96,2.69 3.02,2.66 3.1,2.66 Z M 5.62,4.22 L 5.62,3.85 C 5.62,3.68 5.56,3.53 5.44,3.41 C 5.32,3.28 5.17,3.22 4.99,3.22 L 3.38,3.22 L 3.38,4.83 L 4.99,4.83 C 5.17,4.83 5.32,4.77 5.44,4.65 C 5.56,4.53 5.62,4.39 5.62,4.22 Z", "'": "M 3.94,2.99 L 3.94,0.76 C 3.94,0.6 3.99,0.47 4.09,0.37 C 4.21,0.26 4.34,0.2 4.5,0.2 C 4.65,0.2 4.78,0.26 4.89,0.37 C 5,0.48 5.06,0.61 5.06,0.76 L 5.06,2.99 C 5.06,3.14 5,3.28 4.89,3.39 C 4.79,3.49 4.66,3.55 4.5,3.55 C 4.34,3.55 4.21,3.49 4.09,3.39 C 3.99,3.28 3.94,3.14 3.94,2.99 Z", "@": "M 5.06,5.10 L 5.06,8.88 L 5.66,8.88 C 5.95,8.88 6.20,8.77 6.42,8.56 C 6.63,8.34 6.74,8.09 6.74,7.80 L 6.74,2.38 C 6.74,2.04 6.60,1.78 6.33,1.60 C 6.07,1.41 5.75,1.32 5.35,1.32 L 3.34,1.32 C 3.07,1.32 2.82,1.43 2.60,1.64 C 2.37,1.86 2.26,2.10 2.26,2.38 C 2.26,2.54 2.20,2.68 2.09,2.79 C 1.99,2.89 1.86,2.94 1.70,2.94 C 1.54,2.94 1.41,2.89 1.29,2.79 C 1.19,2.68 1.14,2.54 1.14,2.38 C 1.14,1.78 1.35,1.26 1.78,0.84 C 2.21,0.41 2.73,0.20 3.34,0.20 L 5.66,0.20 C 6.27,0.20 6.79,0.41 7.22,0.84 C 7.65,1.26 7.86,1.78 7.86,2.38 L 7.86,7.80 C 7.86,8.41 7.65,8.93 7.22,9.36 C 6.79,9.79 6.27,10.00 5.66,10.00 L 3.16,10.00 C 2.60,10.00 2.12,9.80 1.73,9.41 C 1.34,9.01 1.14,8.53 1.14,7.98 L 1.14,6.56 C 1.14,6.00 1.34,5.52 1.73,5.13 C 2.12,4.74 2.60,4.54 3.16,4.54 L 4.50,4.54 C 4.65,4.54 4.78,4.60 4.89,4.71 C 5.00,4.82 5.06,4.95 5.06,5.10 Z M 3.16,8.88 L 3.94,8.88 L 3.94,5.66 L 3.16,5.66 C 2.91,5.66 2.70,5.75 2.53,5.93 C 2.35,6.09 2.26,6.30 2.26,6.56 L 2.26,7.98 C 2.26,8.23 2.35,8.44 2.53,8.61 C 2.70,8.79 2.91,8.88 3.16,8.88 Z", "#": "M 1.31,2.75 C 1.20,2.64 1.14,2.50 1.14,2.34 C 1.14,2.18 1.19,2.05 1.29,1.95 C 1.41,1.84 1.54,1.78 1.70,1.78 L 2.82,1.78 L 2.82,0.76 C 2.82,0.60 2.87,0.47 2.97,0.37 C 3.09,0.26 3.22,0.20 3.38,0.20 C 3.53,0.20 3.66,0.26 3.77,0.37 C 3.88,0.48 3.94,0.61 3.94,0.76 L 3.94,1.78 L 5.06,1.78 L 5.06,0.76 C 5.06,0.60 5.11,0.47 5.21,0.37 C 5.33,0.26 5.46,0.20 5.62,0.20 C 5.77,0.20 5.90,0.26 6.01,0.37 C 6.12,0.48 6.18,0.61 6.18,0.76 L 6.18,1.78 L 7.30,1.78 C 7.46,1.78 7.59,1.84 7.69,1.95 C 7.80,2.05 7.86,2.18 7.86,2.34 C 7.86,2.50 7.80,2.64 7.69,2.75 C 7.59,2.85 7.46,2.90 7.30,2.90 L 6.18,2.90 L 6.18,7.13 L 7.30,7.13 C 7.46,7.13 7.59,7.19 7.69,7.30 C 7.80,7.40 7.86,7.53 7.86,7.69 C 7.86,7.85 7.80,7.98 7.69,8.10 C 7.59,8.20 7.46,8.25 7.30,8.25 L 6.18,8.25 L 6.18,9.44 C 6.18,9.59 6.12,9.72 6.01,9.83 C 5.90,9.94 5.77,10.00 5.62,10.00 C 5.46,10.00 5.33,9.95 5.21,9.85 C 5.11,9.73 5.06,9.60 5.06,9.44 L 5.06,8.25 L 3.94,8.25 L 3.94,9.44 C 3.94,9.59 3.88,9.72 3.77,9.83 C 3.66,9.94 3.53,10.00 3.38,10.00 C 3.22,10.00 3.09,9.95 2.97,9.85 C 2.87,9.73 2.82,9.60 2.82,9.44 L 2.82,8.25 L 1.70,8.25 C 1.55,8.25 1.42,8.20 1.31,8.10 C 1.20,7.98 1.14,7.85 1.14,7.69 C 1.14,7.53 1.19,7.40 1.29,7.30 C 1.41,7.19 1.54,7.13 1.70,7.13 L 2.82,7.13 L 2.82,2.90 L 1.70,2.90 C 1.55,2.90 1.42,2.85 1.31,2.75 Z M 3.94,2.90 L 3.94,7.13 L 5.06,7.13 L 5.06,2.90 L 3.94,2.90 Z", ":": "M 3.94,3.00 L 3.94,1.88 C 3.94,1.72 3.99,1.59 4.09,1.49 C 4.20,1.38 4.34,1.32 4.50,1.32 C 4.65,1.32 4.78,1.38 4.89,1.49 C 5.00,1.60 5.06,1.73 5.06,1.88 L 5.06,3.00 C 5.06,3.16 5.00,3.29 4.89,3.41 C 4.79,3.51 4.66,3.56 4.50,3.56 C 4.34,3.56 4.20,3.51 4.09,3.41 C 3.99,3.29 3.94,3.16 3.94,3.00 Z M 3.94,8.32 L 3.94,7.20 C 3.94,7.04 3.99,6.91 4.09,6.81 C 4.20,6.70 4.34,6.64 4.50,6.64 C 4.65,6.64 4.78,6.70 4.89,6.81 C 5.00,6.92 5.06,7.05 5.06,7.20 L 5.06,8.32 C 5.06,8.48 5.00,8.61 4.89,8.73 C 4.79,8.83 4.66,8.88 4.50,8.88 C 4.34,8.88 4.20,8.83 4.09,8.73 C 3.99,8.61 3.94,8.48 3.94,8.32 Z"}, "top": -0.1, "capH": 10.4}, "B": {"adv": 5.825, "h": 7, "g": {"A": "M 4.61,6.73 L 4.18,5.4 L 1.82,5.4 L 1.4,6.73 C 1.37,6.83 1.3,6.91 1.19,6.96 C 1.09,7.01 0.99,7.01 0.88,6.98 C 0.78,6.95 0.7,6.88 0.65,6.79 C 0.6,6.69 0.6,6.59 0.63,6.48 L 2.61,0.27 C 2.68,0.08 2.81,-0.01 3,0 C 3.2,-0.01 3.33,0.08 3.4,0.27 L 5.38,6.48 C 5.41,6.59 5.4,6.69 5.35,6.79 C 5.3,6.88 5.23,6.95 5.13,6.98 C 5.02,7.01 4.92,7.01 4.81,6.96 C 4.71,6.91 4.64,6.83 4.61,6.73 Z M 3,1.7 L 2.08,4.6 L 3.93,4.6 L 3,1.7 Z", "B": "M 1,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,2.2 C 5.4,2.68 5.2,3.11 4.8,3.5 C 5.2,3.9 5.4,4.33 5.4,4.8 L 5.4,5.31 C 5.4,5.78 5.24,6.18 4.91,6.51 C 4.58,6.84 4.18,7 3.71,7 L 1,7 C 0.89,7 0.8,6.96 0.72,6.88 C 0.64,6.8 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z M 4.6,5.31 L 4.6,4.8 C 4.6,4.55 4.51,4.34 4.34,4.17 C 4.17,3.99 3.96,3.9 3.71,3.9 L 1.4,3.9 L 1.4,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.56 4.6,5.31 Z M 4.6,2.2 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 1.4,0.8 L 1.4,3.09 L 3.71,3.09 C 3.96,3.09 4.17,3 4.34,2.83 C 4.51,2.66 4.6,2.45 4.6,2.2 Z", "C": "M 4.6,1.69 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.3,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 L 1.4,5.31 C 1.4,5.54 1.49,5.74 1.67,5.93 C 1.85,6.11 2.06,6.2 2.3,6.2 L 3.71,6.2 C 3.94,6.2 4.14,6.11 4.32,5.93 C 4.51,5.75 4.6,5.54 4.6,5.3 C 4.6,5.19 4.64,5.1 4.72,5.02 C 4.8,4.94 4.89,4.9 5,4.9 C 5.11,4.9 5.21,4.94 5.28,5.02 C 5.36,5.09 5.4,5.19 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 2.3,7 C 1.83,7 1.43,6.84 1.1,6.51 C 0.77,6.18 0.6,5.78 0.6,5.31 L 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.83,0 2.3,0 L 3.71,0 C 4.18,0 4.58,0.16 4.91,0.49 C 5.24,0.82 5.4,1.22 5.4,1.69 C 5.4,1.8 5.36,1.9 5.28,1.98 C 5.21,2.05 5.11,2.09 5,2.09 C 4.89,2.09 4.8,2.05 4.72,1.98 C 4.64,1.9 4.6,1.8 4.6,1.69 Z", "D": "M 1,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 1,7 C 0.89,7 0.8,6.96 0.72,6.88 C 0.64,6.8 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z M 3.71,0.8 L 1.4,0.8 L 1.4,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.76 4.6,5.55 4.6,5.3 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 Z", "E": "M 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 C 5.4,0.51 5.36,0.61 5.28,0.69 C 5.21,0.76 5.11,0.8 5,0.8 L 1.4,0.8 L 1.4,3.1 L 5,3.1 C 5.11,3.1 5.21,3.14 5.28,3.22 C 5.36,3.29 5.4,3.39 5.4,3.5 C 5.4,3.61 5.36,3.71 5.28,3.79 C 5.21,3.86 5.11,3.9 5,3.9 L 1.4,3.9 L 1.4,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 L 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.21,0.04 5.28,0.12 Z", "F": "M 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 C 5.4,0.51 5.36,0.61 5.28,0.69 C 5.21,0.76 5.11,0.8 5,0.8 L 1.4,0.8 L 1.4,3.1 L 5,3.1 C 5.11,3.1 5.21,3.14 5.28,3.22 C 5.36,3.29 5.4,3.39 5.4,3.5 C 5.4,3.61 5.36,3.71 5.28,3.79 C 5.21,3.86 5.11,3.9 5,3.9 L 1.4,3.9 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 Z", "G": "M 5,3.1 C 5.11,3.1 5.2,3.14 5.28,3.22 C 5.36,3.3 5.4,3.39 5.4,3.5 L 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 2.3,7 C 1.83,7 1.43,6.84 1.1,6.51 C 0.77,6.18 0.6,5.78 0.6,5.31 L 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.83,0 2.3,0 L 3.71,0 C 4.18,0 4.58,0.16 4.91,0.49 C 5.24,0.82 5.4,1.22 5.4,1.69 C 5.4,1.8 5.36,1.9 5.28,1.98 C 5.21,2.05 5.11,2.09 5,2.09 C 4.89,2.09 4.8,2.05 4.72,1.98 C 4.64,1.9 4.6,1.8 4.6,1.69 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.3,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 L 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.84,6.11 2.05,6.2 2.3,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.76 4.6,5.55 4.6,5.3 L 4.6,3.9 L 3.4,3.9 C 3.29,3.9 3.2,3.86 3.12,3.78 C 3.04,3.7 3,3.61 3,3.5 C 3,3.39 3.04,3.29 3.11,3.22 C 3.19,3.14 3.29,3.1 3.4,3.1 L 5,3.1 Z", "H": "M 1,0 C 1.11,0 1.21,0.04 1.28,0.12 C 1.36,0.19 1.4,0.29 1.4,0.4 L 1.4,3.1 L 4.6,3.1 L 4.6,0.4 C 4.6,0.29 4.64,0.2 4.72,0.12 C 4.8,0.04 4.89,0 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 L 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 C 4.89,7 4.79,6.96 4.71,6.89 C 4.64,6.81 4.6,6.71 4.6,6.6 L 4.6,3.9 L 1.4,3.9 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z", "I": "M 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 C 5.4,0.51 5.36,0.61 5.28,0.69 C 5.21,0.76 5.11,0.8 5,0.8 L 3.4,0.8 L 3.4,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 L 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 C 0.6,6.49 0.64,6.4 0.72,6.32 C 0.8,6.24 0.89,6.2 1,6.2 L 2.6,6.2 L 2.6,0.8 L 1,0.8 C 0.89,0.8 0.79,0.76 0.71,0.69 C 0.64,0.61 0.6,0.51 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.21,0.04 5.28,0.12 Z", "J": "M 1.4,5.3 C 1.4,5.55 1.49,5.76 1.66,5.94 C 1.84,6.11 2.05,6.2 2.29,6.2 L 3.7,6.2 C 3.95,6.2 4.16,6.11 4.33,5.94 C 4.51,5.76 4.6,5.55 4.6,5.3 L 4.6,0.8 L 1,0.8 C 0.89,0.8 0.79,0.76 0.71,0.69 C 0.64,0.61 0.6,0.51 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.2,0.04 5.28,0.12 C 5.36,0.2 5.4,0.29 5.4,0.4 L 5.4,5.3 C 5.4,5.77 5.23,6.17 4.9,6.5 C 4.57,6.83 4.17,7 3.7,7 L 2.29,7 C 1.82,7 1.42,6.83 1.09,6.5 C 0.76,6.17 0.6,5.77 0.6,5.3 C 0.6,5.19 0.64,5.1 0.72,5.02 C 0.8,4.94 0.89,4.9 1,4.9 C 1.11,4.9 1.21,4.94 1.28,5.02 C 1.36,5.09 1.4,5.19 1.4,5.3 Z", "K": "M 1,0 C 1.11,0 1.21,0.04 1.28,0.12 C 1.36,0.19 1.4,0.29 1.4,0.4 L 1.4,3.1 L 4.73,0.11 C 4.82,0.03 4.91,-0.01 5.02,0 C 5.13,0.01 5.22,0.05 5.29,0.13 C 5.36,0.22 5.4,0.32 5.39,0.43 C 5.39,0.54 5.35,0.62 5.26,0.69 L 2.14,3.5 L 5.26,6.31 C 5.35,6.38 5.39,6.47 5.39,6.58 C 5.4,6.69 5.36,6.78 5.29,6.87 C 5.22,6.95 5.13,6.99 5.02,7 C 4.91,7.01 4.82,6.97 4.73,6.89 L 1.4,3.9 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z", "L": "M 1,0 C 1.11,0 1.21,0.04 1.28,0.12 C 1.36,0.19 1.4,0.29 1.4,0.4 L 1.4,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 L 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z", "M": "M 2.6,6.6 L 1.4,3.08 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.19 0.71,0.12 C 0.79,0.04 0.89,0 1,0 C 1.18,0 1.31,0.13 1.4,0.4 L 3,5.4 L 4.6,0.4 C 4.69,0.13 4.82,0 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 L 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 C 4.89,7 4.79,6.96 4.71,6.89 C 4.64,6.81 4.6,6.71 4.6,6.6 L 4.6,3.08 L 3.4,6.6 C 3.31,6.87 3.18,7 3,7 C 2.82,7 2.69,6.87 2.6,6.6 Z", "N": "M 1.35,0.2 L 4.6,5.3 L 4.6,0.4 C 4.6,0.29 4.64,0.2 4.72,0.12 C 4.8,0.04 4.89,0 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 L 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 C 4.85,7 4.73,6.93 4.64,6.79 L 1.4,1.7 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 C 1.15,0 1.26,0.07 1.35,0.2 Z", "O": "M 0.6,5.3 L 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 2.29,7 C 1.82,7 1.42,6.83 1.09,6.5 C 0.76,6.17 0.6,5.77 0.6,5.3 Z M 3.71,0.8 L 2.29,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 L 1.4,5.3 C 1.4,5.55 1.49,5.76 1.66,5.94 C 1.84,6.11 2.05,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.76 4.6,5.55 4.6,5.3 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 Z", "P": "M 1,0 L 3.71,0 C 4.18,0 4.57,0.17 4.9,0.5 C 5.23,0.83 5.4,1.22 5.4,1.69 L 5.4,2.21 C 5.4,2.68 5.24,3.08 4.91,3.41 C 4.58,3.74 4.18,3.9 3.71,3.9 L 1.4,3.9 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z M 4.6,2.21 L 4.6,1.69 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 1.4,0.8 L 1.4,3.1 L 3.71,3.1 C 3.96,3.1 4.17,3.01 4.34,2.84 C 4.51,2.67 4.6,2.46 4.6,2.21 Z", "Q": "M 5.23,4.59 L 4.39,5.43 L 5.27,6.3 C 5.35,6.38 5.39,6.47 5.39,6.58 C 5.4,6.69 5.36,6.78 5.28,6.86 C 5.2,6.94 5.1,6.98 4.99,6.99 C 4.88,6.99 4.79,6.95 4.71,6.86 L 3.83,5.99 L 3,6.82 C 2.88,6.94 2.64,7 2.29,7 C 1.82,7 1.42,6.83 1.09,6.5 C 0.76,6.17 0.6,5.77 0.6,5.3 L 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,4.1 C 5.4,4.3 5.34,4.46 5.23,4.59 Z M 2.44,4.02 C 2.52,3.94 2.61,3.9 2.72,3.91 C 2.83,3.91 2.93,3.95 3,4.03 L 3.82,4.86 L 4.6,4.09 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.29,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 L 1.4,5.3 C 1.4,5.55 1.49,5.76 1.66,5.94 C 1.84,6.11 2.05,6.2 2.29,6.2 L 2.48,6.2 L 3.26,5.42 L 2.44,4.59 C 2.37,4.52 2.33,4.43 2.33,4.31 C 2.33,4.19 2.37,4.09 2.44,4.02 Z", "R": "M 1,0 L 3.71,0 C 4.18,0 4.57,0.17 4.9,0.5 C 5.23,0.83 5.4,1.22 5.4,1.69 L 5.4,2.21 C 5.4,2.68 5.24,3.08 4.91,3.41 C 4.58,3.74 4.18,3.9 3.71,3.9 L 2.58,3.9 L 5.26,6.31 C 5.35,6.38 5.39,6.47 5.39,6.58 C 5.4,6.69 5.36,6.78 5.29,6.87 C 5.22,6.95 5.13,6.99 5.02,7 C 4.91,7.01 4.82,6.97 4.73,6.89 L 1.4,3.9 L 1.4,6.6 C 1.4,6.71 1.36,6.81 1.28,6.89 C 1.21,6.96 1.11,7 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 Z M 4.6,2.21 L 4.6,1.69 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 1.4,0.8 L 1.4,3.1 L 3.71,3.1 C 3.96,3.1 4.17,3.01 4.34,2.84 C 4.51,2.67 4.6,2.46 4.6,2.21 Z", "S": "M 5.28,1.97 C 5.21,2.04 5.11,2.08 5,2.08 C 4.89,2.08 4.79,2.04 4.71,1.97 C 4.64,1.89 4.6,1.79 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.29,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.69 C 1.4,1.93 1.5,2.15 1.69,2.35 C 1.89,2.54 2.14,2.7 2.43,2.83 C 2.73,2.95 3.05,3.09 3.4,3.25 C 3.75,3.4 4.07,3.56 4.36,3.72 C 4.66,3.88 4.91,4.1 5.1,4.37 C 5.3,4.64 5.4,4.95 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 2.3,7 C 1.83,7 1.43,6.84 1.1,6.51 C 0.77,6.18 0.6,5.78 0.6,5.31 C 0.6,5.2 0.64,5.1 0.71,5.03 C 0.79,4.95 0.89,4.91 1,4.91 C 1.11,4.91 1.21,4.95 1.28,5.03 C 1.36,5.1 1.4,5.2 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.84,6.11 2.05,6.2 2.3,6.2 L 3.72,6.2 C 3.97,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.55 4.6,5.3 C 4.6,5.06 4.5,4.84 4.3,4.65 C 4.11,4.45 3.86,4.29 3.56,4.17 C 3.27,4.04 2.95,3.9 2.6,3.75 C 2.25,3.59 1.93,3.43 1.63,3.27 C 1.34,3.11 1.09,2.89 0.89,2.62 C 0.7,2.35 0.6,2.04 0.6,1.69 C 0.6,1.22 0.76,0.83 1.09,0.5 C 1.42,0.17 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 C 5.4,1.79 5.36,1.89 5.28,1.97 Z", "T": "M 2.6,6.6 L 2.6,0.8 L 1.4,0.8 L 1.4,1.6 C 1.4,1.71 1.36,1.81 1.28,1.89 C 1.21,1.96 1.11,2 1,2 C 0.89,2 0.79,1.96 0.71,1.89 C 0.64,1.81 0.6,1.71 0.6,1.6 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 L 5.4,1.6 C 5.4,1.71 5.36,1.81 5.28,1.89 C 5.21,1.96 5.11,2 5,2 C 4.89,2 4.79,1.96 4.71,1.89 C 4.64,1.81 4.6,1.71 4.6,1.6 L 4.6,0.8 L 3.4,0.8 L 3.4,6.6 C 3.4,6.71 3.36,6.81 3.28,6.89 C 3.21,6.96 3.11,7 3,7 C 2.89,7 2.8,6.96 2.72,6.88 C 2.64,6.8 2.6,6.71 2.6,6.6 Z", "U": "M 1.4,0.4 L 1.4,5.3 C 1.4,5.55 1.49,5.76 1.66,5.94 C 1.84,6.11 2.05,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.76 4.6,5.55 4.6,5.3 L 4.6,0.4 C 4.6,0.29 4.64,0.2 4.72,0.12 C 4.8,0.04 4.89,0 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 L 5.4,5.3 C 5.4,5.77 5.23,6.18 4.9,6.51 C 4.57,6.84 4.18,7 3.71,7 L 2.29,7 C 1.82,7 1.42,6.83 1.09,6.5 C 0.76,6.17 0.6,5.77 0.6,5.3 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 C 1.11,0 1.21,0.04 1.28,0.12 C 1.36,0.19 1.4,0.29 1.4,0.4 Z", "V": "M 3,5.29 L 4.61,0.26 C 4.64,0.16 4.71,0.09 4.81,0.04 C 4.92,-0.01 5.02,-0.02 5.13,0.01 C 5.23,0.04 5.3,0.11 5.35,0.21 C 5.4,0.3 5.41,0.41 5.38,0.51 L 3.4,6.72 C 3.33,6.92 3.2,7 3,6.99 C 2.81,7 2.68,6.92 2.61,6.72 L 0.63,0.51 C 0.6,0.41 0.6,0.3 0.65,0.21 C 0.7,0.11 0.78,0.04 0.88,0.01 C 0.99,-0.02 1.09,-0.01 1.19,0.04 C 1.3,0.09 1.37,0.16 1.4,0.26 L 3,5.29 Z", "W": "M 3.4,0.4 L 4.25,3.92 L 4.6,0.4 C 4.61,0.28 4.65,0.18 4.72,0.11 C 4.79,0.04 4.89,0 5,0 C 5.11,0 5.21,0.04 5.29,0.12 C 5.37,0.19 5.41,0.29 5.4,0.4 L 4.8,6.6 C 4.79,6.71 4.74,6.81 4.67,6.89 C 4.6,6.96 4.51,7 4.4,7 C 4.19,7 4.06,6.87 4,6.6 L 3,1.9 L 2,6.6 C 1.94,6.87 1.81,7 1.6,7 C 1.49,7 1.4,6.96 1.33,6.89 C 1.26,6.81 1.21,6.71 1.2,6.6 L 0.6,0.4 C 0.59,0.29 0.63,0.19 0.71,0.12 C 0.79,0.04 0.89,0 1,0 C 1.11,0 1.2,0.04 1.27,0.11 C 1.34,0.18 1.39,0.28 1.4,0.4 L 1.75,3.92 L 2.6,0.4 C 2.66,0.13 2.79,0 3,0 C 3.21,0 3.34,0.13 3.4,0.4 Z", "X": "M 4.66,6.82 L 3,4.24 L 1.34,6.82 C 1.28,6.91 1.19,6.97 1.08,7 C 0.97,7.02 0.87,7 0.78,6.93 C 0.69,6.87 0.63,6.79 0.6,6.68 C 0.58,6.57 0.6,6.47 0.66,6.38 L 2.52,3.5 L 0.66,0.61 C 0.6,0.52 0.58,0.42 0.6,0.31 C 0.63,0.2 0.69,0.12 0.78,0.06 C 0.87,-0.01 0.97,-0.03 1.08,0 C 1.19,0.02 1.28,0.08 1.34,0.17 L 3,2.75 L 4.66,0.17 C 4.72,0.08 4.8,0.02 4.91,0 C 5.02,-0.03 5.13,-0.01 5.22,0.06 C 5.31,0.12 5.37,0.2 5.39,0.31 C 5.42,0.42 5.4,0.52 5.34,0.61 L 3.48,3.5 L 5.34,6.38 C 5.4,6.47 5.42,6.57 5.39,6.68 C 5.37,6.79 5.31,6.87 5.22,6.93 C 5.13,7 5.02,7.02 4.91,7 C 4.8,6.97 4.72,6.91 4.66,6.82 Z", "Y": "M 2.6,6.6 L 2.6,3.62 L 0.66,0.61 C 0.6,0.52 0.58,0.42 0.6,0.31 C 0.63,0.2 0.69,0.12 0.78,0.06 C 0.87,-0.01 0.97,-0.03 1.08,0 C 1.19,0.02 1.28,0.08 1.34,0.17 L 3,2.75 L 4.66,0.17 C 4.72,0.08 4.8,0.02 4.91,0 C 5.02,-0.03 5.13,-0.01 5.22,0.06 C 5.31,0.12 5.37,0.2 5.39,0.31 C 5.42,0.42 5.4,0.52 5.34,0.61 L 3.4,3.62 L 3.4,6.6 C 3.4,6.71 3.36,6.81 3.28,6.89 C 3.21,6.96 3.11,7 3,7 C 2.89,7 2.8,6.96 2.72,6.88 C 2.64,6.8 2.6,6.71 2.6,6.6 Z", "Z": "M 0.6,0.4 C 0.6,0.29 0.64,0.19 0.71,0.12 C 0.79,0.04 0.89,0 1,0 L 5,0 C 5.17,0 5.29,0.08 5.35,0.23 C 5.42,0.38 5.4,0.52 5.31,0.66 L 1.73,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 L 1,7 C 0.85,7 0.74,6.93 0.66,6.79 C 0.58,6.65 0.58,6.51 0.66,6.38 L 4.25,0.8 L 1,0.8 C 0.89,0.8 0.8,0.76 0.72,0.68 C 0.64,0.6 0.6,0.51 0.6,0.4 Z", "0": "M 4.6,5.43 L 4.6,2.44 L 1.44,5.68 C 1.56,6.03 1.88,6.2 2.39,6.2 L 3.61,6.2 C 3.9,6.2 4.13,6.14 4.32,6.01 C 4.51,5.88 4.6,5.69 4.6,5.43 Z M 1.4,4.55 L 4.56,1.32 C 4.51,1.16 4.41,1.03 4.28,0.94 C 4.15,0.85 4,0.8 3.83,0.8 L 2.17,0.8 C 1.96,0.8 1.77,0.88 1.62,1.03 C 1.47,1.18 1.4,1.35 1.4,1.56 L 1.4,4.55 Z M 5.4,1.56 L 5.4,5.43 C 5.4,5.86 5.25,6.23 4.94,6.54 C 4.63,6.85 4.26,7 3.83,7 L 2.17,7 C 1.74,7 1.37,6.85 1.06,6.54 C 0.75,6.23 0.6,5.86 0.6,5.43 L 0.6,1.56 C 0.6,1.13 0.75,0.76 1.06,0.46 C 1.37,0.15 1.74,0 2.17,0 L 3.83,0 C 4.26,0 4.63,0.15 4.94,0.46 C 5.25,0.76 5.4,1.13 5.4,1.56 Z", "1": "M 0.6,6.6 C 0.6,6.49 0.64,6.4 0.72,6.32 C 0.8,6.24 0.89,6.2 1,6.2 L 2.6,6.2 L 2.6,0.8 L 1,0.8 C 0.89,0.8 0.79,0.76 0.71,0.69 C 0.64,0.61 0.6,0.51 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 3,0 C 3.11,0 3.2,0.04 3.28,0.12 C 3.36,0.2 3.4,0.29 3.4,0.4 L 3.4,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 L 1,7 C 0.89,7 0.79,6.96 0.71,6.89 C 0.64,6.81 0.6,6.71 0.6,6.6 Z", "2": "M 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.17 4.9,0.5 C 5.23,0.83 5.4,1.22 5.4,1.69 C 5.4,1.97 5.35,2.23 5.24,2.48 C 5.14,2.73 5.04,2.92 4.93,3.05 C 4.82,3.18 4.66,3.36 4.45,3.58 L 1.94,6.2 L 5,6.2 C 5.11,6.2 5.21,6.24 5.28,6.32 C 5.36,6.39 5.4,6.49 5.4,6.6 C 5.4,6.71 5.36,6.8 5.28,6.88 C 5.2,6.96 5.11,7 5,7 L 1,7 C 0.89,7 0.8,6.96 0.72,6.88 C 0.64,6.8 0.6,6.71 0.6,6.6 C 0.6,6.49 0.63,6.4 0.7,6.33 L 3.88,3.02 C 4.15,2.73 4.34,2.5 4.44,2.31 C 4.55,2.12 4.6,1.92 4.6,1.69 C 4.6,1.46 4.51,1.26 4.33,1.08 C 4.15,0.89 3.94,0.8 3.71,0.8 L 2.29,0.8 C 2.06,0.8 1.86,0.89 1.67,1.07 C 1.49,1.24 1.4,1.45 1.4,1.68 C 1.4,1.79 1.36,1.89 1.28,1.97 C 1.21,2.04 1.11,2.08 1,2.08 C 0.89,2.08 0.8,2.04 0.72,1.96 C 0.64,1.88 0.6,1.79 0.6,1.68 Z", "3": "M 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,2.2 C 5.4,2.68 5.2,3.11 4.8,3.5 C 5.2,3.9 5.4,4.33 5.4,4.8 L 5.4,5.31 C 5.4,5.78 5.24,6.18 4.91,6.51 C 4.58,6.84 4.18,7 3.71,7 L 2.29,7 C 1.82,7 1.42,6.84 1.09,6.51 C 0.76,6.18 0.6,5.78 0.6,5.31 C 0.6,5.2 0.64,5.1 0.71,5.03 C 0.79,4.95 0.89,4.91 1,4.91 C 1.11,4.91 1.21,4.95 1.28,5.03 C 1.36,5.1 1.4,5.2 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.83,6.11 2.04,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.56 4.6,5.31 L 4.6,4.8 C 4.6,4.55 4.51,4.34 4.34,4.17 C 4.17,3.99 3.96,3.9 3.71,3.9 L 2.6,3.9 C 2.49,3.9 2.39,3.86 2.31,3.79 C 2.24,3.71 2.2,3.61 2.2,3.5 C 2.2,3.39 2.24,3.29 2.31,3.22 C 2.39,3.14 2.49,3.1 2.6,3.1 L 3.71,3.1 C 3.96,3.1 4.17,3.01 4.34,2.84 C 4.51,2.66 4.6,2.45 4.6,2.2 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.29,0.8 C 2.04,0.8 1.83,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 C 1.4,1.79 1.36,1.89 1.28,1.97 C 1.21,2.04 1.11,2.08 1,2.08 C 0.89,2.08 0.8,2.04 0.72,1.96 C 0.64,1.88 0.6,1.79 0.6,1.68 Z", "4": "M 5.4,0.4 L 5.4,6.6 C 5.4,6.71 5.36,6.81 5.28,6.89 C 5.21,6.96 5.11,7 5,7 C 4.89,7 4.8,6.96 4.72,6.88 C 4.64,6.8 4.6,6.71 4.6,6.6 L 4.6,5.4 L 1,5.4 C 0.83,5.4 0.71,5.32 0.64,5.16 C 0.57,5 0.59,4.86 0.7,4.73 L 4.68,0.16 C 4.8,0.01 4.95,-0.03 5.13,0.03 C 5.31,0.08 5.4,0.21 5.4,0.4 Z M 1.82,4.6 L 4.6,4.6 L 4.6,1.5 L 1.82,4.6 Z", "5": "M 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.83,6.11 2.04,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.56 4.6,5.31 L 4.6,4.78 C 4.6,4.54 4.51,4.33 4.34,4.16 C 4.17,3.99 3.96,3.9 3.71,3.9 L 1,3.9 C 0.89,3.9 0.79,3.86 0.71,3.79 C 0.64,3.71 0.6,3.61 0.6,3.5 L 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 5,0 C 5.11,0 5.21,0.04 5.28,0.12 C 5.36,0.19 5.4,0.29 5.4,0.4 C 5.4,0.51 5.36,0.61 5.28,0.69 C 5.21,0.76 5.11,0.8 5,0.8 L 1.4,0.8 L 1.4,3.1 L 3.71,3.1 C 4.18,3.1 4.57,3.26 4.9,3.59 C 5.23,3.92 5.4,4.31 5.4,4.78 L 5.4,5.31 C 5.4,5.78 5.24,6.18 4.91,6.51 C 4.58,6.84 4.18,7 3.71,7 L 2.29,7 C 1.82,7 1.42,6.84 1.09,6.51 C 0.76,6.18 0.6,5.78 0.6,5.31 C 0.6,5.2 0.64,5.1 0.71,5.03 C 0.79,4.95 0.89,4.91 1,4.91 C 1.11,4.91 1.21,4.95 1.28,5.03 C 1.36,5.1 1.4,5.2 1.4,5.31 Z", "6": "M 3.36,0.57 L 2.15,3.1 L 3.71,3.1 C 4.18,3.1 4.57,3.26 4.9,3.59 C 5.23,3.92 5.4,4.31 5.4,4.78 L 5.4,5.31 C 5.4,5.78 5.24,6.18 4.91,6.51 C 4.58,6.84 4.18,7 3.71,7 L 2.29,7 C 1.82,7 1.42,6.84 1.09,6.51 C 0.76,6.18 0.6,5.78 0.6,5.31 L 0.6,4.75 C 0.6,4.66 0.61,4.58 0.62,4.49 C 0.64,4.4 0.65,4.32 0.66,4.27 C 0.67,4.22 0.7,4.14 0.75,4.04 C 0.8,3.93 0.82,3.87 0.83,3.85 C 0.84,3.82 0.88,3.75 0.94,3.63 C 1.01,3.51 1.04,3.45 1.04,3.44 L 2.65,0.21 C 2.72,0.07 2.84,0 3,0 C 3.13,0 3.24,0.06 3.32,0.19 C 3.41,0.31 3.42,0.44 3.36,0.57 Z M 3.71,3.9 L 2.29,3.9 C 2.05,3.9 1.84,3.98 1.66,4.15 C 1.49,4.32 1.4,4.52 1.4,4.75 L 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.83,6.11 2.04,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.56 4.6,5.31 L 4.6,4.78 C 4.6,4.54 4.51,4.33 4.34,4.16 C 4.17,3.99 3.96,3.9 3.71,3.9 Z", "7": "M 5.36,0.58 L 2.59,6.76 C 2.54,6.86 2.47,6.93 2.37,6.97 C 2.27,7.01 2.17,7.01 2.06,6.96 C 1.96,6.92 1.89,6.85 1.84,6.75 C 1.8,6.65 1.8,6.55 1.85,6.44 L 4.38,0.8 L 1,0.8 C 0.89,0.8 0.79,0.76 0.71,0.69 C 0.64,0.61 0.6,0.51 0.6,0.4 C 0.6,0.29 0.64,0.2 0.72,0.12 C 0.8,0.04 0.89,0 1,0 L 4.97,0 C 5.12,0 5.24,0.06 5.33,0.17 C 5.42,0.28 5.43,0.42 5.36,0.58 Z", "8": "M 3.71,7 L 2.29,7 C 1.82,7 1.42,6.84 1.09,6.51 C 0.76,6.18 0.6,5.78 0.6,5.31 L 0.6,4.8 C 0.6,4.33 0.8,3.9 1.2,3.5 C 0.8,3.11 0.6,2.68 0.6,2.2 L 0.6,1.68 C 0.6,1.21 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 L 5.4,2.2 C 5.4,2.68 5.2,3.11 4.8,3.5 C 5.2,3.9 5.4,4.33 5.4,4.8 L 5.4,5.31 C 5.4,5.78 5.24,6.18 4.91,6.51 C 4.58,6.84 4.18,7 3.71,7 Z M 1.4,1.68 L 1.4,2.2 C 1.4,2.45 1.49,2.66 1.66,2.84 C 1.83,3.01 2.04,3.1 2.29,3.1 L 3.71,3.1 C 3.96,3.1 4.17,3.01 4.34,2.84 C 4.51,2.66 4.6,2.45 4.6,2.2 L 4.6,1.68 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.29,0.8 C 2.04,0.8 1.83,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.68 Z M 3.71,3.9 L 2.29,3.9 C 2.04,3.9 1.83,3.99 1.66,4.17 C 1.49,4.34 1.4,4.55 1.4,4.8 L 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.83,6.11 2.04,6.2 2.29,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.56 4.6,5.31 L 4.6,4.8 C 4.6,4.55 4.51,4.34 4.34,4.17 C 4.17,3.99 3.96,3.9 3.71,3.9 Z", "9": "M 2.64,6.43 L 3.85,3.9 L 2.29,3.9 C 1.82,3.9 1.42,3.74 1.09,3.41 C 0.76,3.08 0.6,2.69 0.6,2.22 L 0.6,1.69 C 0.6,1.22 0.76,0.82 1.09,0.49 C 1.42,0.16 1.82,0 2.29,0 L 3.71,0 C 4.18,0 4.58,0.16 4.91,0.49 C 5.24,0.82 5.4,1.22 5.4,1.69 L 5.4,2.25 C 5.4,2.34 5.39,2.43 5.37,2.52 C 5.36,2.61 5.34,2.68 5.33,2.73 C 5.32,2.78 5.3,2.86 5.25,2.97 C 5.2,3.07 5.17,3.13 5.16,3.16 C 5.15,3.18 5.12,3.25 5.05,3.37 C 4.99,3.49 4.96,3.55 4.96,3.56 L 3.35,6.79 C 3.28,6.93 3.16,7 3,7 C 2.87,7 2.76,6.94 2.67,6.82 C 2.59,6.69 2.58,6.56 2.64,6.43 Z M 2.29,3.1 L 3.71,3.1 C 3.95,3.1 4.16,3.02 4.33,2.85 C 4.51,2.68 4.6,2.48 4.6,2.25 L 4.6,1.69 C 4.6,1.44 4.51,1.23 4.34,1.06 C 4.17,0.89 3.96,0.8 3.71,0.8 L 2.29,0.8 C 2.04,0.8 1.83,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.69 L 1.4,2.22 C 1.4,2.46 1.49,2.67 1.66,2.84 C 1.83,3.01 2.04,3.1 2.29,3.1 Z", "$": "M 0.6,5.31 C 0.6,5.2 0.64,5.1 0.71,5.03 C 0.79,4.95 0.89,4.91 1,4.91 C 1.11,4.91 1.21,4.95 1.28,5.03 C 1.36,5.1 1.4,5.2 1.4,5.31 C 1.4,5.56 1.49,5.77 1.66,5.94 C 1.84,6.11 2.05,6.2 2.3,6.2 L 3.71,6.2 C 3.96,6.2 4.17,6.11 4.34,5.94 C 4.51,5.77 4.6,5.55 4.6,5.3 C 4.6,5.06 4.5,4.84 4.3,4.65 C 4.11,4.46 3.86,4.3 3.56,4.18 C 3.27,4.05 2.95,3.91 2.6,3.75 C 2.25,3.59 1.93,3.43 1.63,3.27 C 1.34,3.11 1.09,2.89 0.89,2.62 C 0.7,2.35 0.6,2.04 0.6,1.69 C 0.6,1.22 0.76,0.83 1.09,0.5 C 1.42,0.17 1.82,0 2.29,0 L 2.6,0 L 2.6,-0.8 C 2.6,-0.91 2.64,-1.01 2.71,-1.08 C 2.79,-1.16 2.89,-1.2 3,-1.2 C 3.11,-1.2 3.2,-1.16 3.28,-1.08 C 3.36,-1 3.4,-0.91 3.4,-0.8 L 3.4,0 L 3.7,0 C 4.17,0 4.57,0.16 4.9,0.49 C 5.23,0.82 5.4,1.21 5.4,1.68 C 5.4,1.79 5.36,1.89 5.28,1.97 C 5.21,2.04 5.11,2.08 5,2.08 C 4.89,2.08 4.79,2.04 4.71,1.97 C 4.64,1.89 4.6,1.79 4.6,1.68 C 4.6,1.44 4.51,1.23 4.33,1.06 C 4.16,0.89 3.95,0.8 3.7,0.8 L 2.29,0.8 C 2.05,0.8 1.84,0.89 1.66,1.06 C 1.49,1.23 1.4,1.44 1.4,1.69 C 1.4,1.93 1.5,2.15 1.69,2.35 C 1.89,2.54 2.14,2.7 2.43,2.83 C 2.73,2.95 3.05,3.09 3.4,3.25 C 3.75,3.41 4.07,3.57 4.36,3.73 C 4.66,3.89 4.91,4.11 5.1,4.38 C 5.3,4.65 5.4,4.95 5.4,5.3 C 5.4,5.77 5.23,6.17 4.9,6.5 C 4.57,6.83 4.17,7 3.7,7 L 3.4,7 L 3.4,7.8 C 3.4,7.91 3.36,8 3.28,8.08 C 3.2,8.16 3.11,8.2 3,8.2 C 2.89,8.2 2.79,8.16 2.71,8.08 C 2.64,8.01 2.6,7.91 2.6,7.8 L 2.6,7 L 2.3,7 C 1.83,7 1.43,6.84 1.1,6.51 C 0.77,6.18 0.6,5.78 0.6,5.31 Z", ".": "M 2.6,6.6 L 2.6,5.8 C 2.6,5.68 2.64,5.59 2.71,5.52 C 2.79,5.44 2.89,5.4 3,5.4 C 3.11,5.4 3.2,5.44 3.28,5.52 C 3.36,5.6 3.4,5.69 3.4,5.8 L 3.4,6.6 C 3.4,6.71 3.36,6.81 3.28,6.89 C 3.21,6.96 3.11,7 3,7 C 2.89,7 2.79,6.96 2.71,6.89 C 2.64,6.81 2.6,6.71 2.6,6.6 Z", ",": "M 2.6,6.6 L 2.6,5.88 C 2.6,5.56 2.73,5.4 3,5.4 C 3.13,5.4 3.23,5.45 3.3,5.54 C 3.37,5.63 3.4,5.75 3.4,5.89 L 3.4,6.67 C 3.4,6.89 3.37,7.07 3.31,7.21 L 2.96,8.09 C 2.91,8.19 2.84,8.21 2.73,8.17 C 2.62,8.13 2.59,8.05 2.64,7.95 L 3,7 C 2.89,7 2.79,6.96 2.71,6.89 C 2.64,6.81 2.6,6.71 2.6,6.6 Z", "\u00b7": "M 2.6,3.75 L 2.6,3.2 C 2.6,3.09 2.64,2.99 2.71,2.92 C 2.79,2.84 2.89,2.8 3,2.8 C 3.11,2.8 3.21,2.84 3.28,2.92 C 3.36,2.99 3.4,3.09 3.4,3.2 L 3.4,3.75 C 3.4,3.86 3.36,3.96 3.28,4.04 C 3.2,4.11 3.11,4.15 3,4.15 C 2.89,4.15 2.79,4.11 2.71,4.04 C 2.64,3.96 2.6,3.86 2.6,3.75 Z", "\u00d7": "M 5.05,1.45 C 5.13,1.53 5.17,1.62 5.17,1.74 C 5.17,1.84 5.13,1.94 5.05,2.02 L 3.57,3.5 L 5.05,4.98 C 5.13,5.07 5.17,5.17 5.17,5.28 C 5.17,5.38 5.13,5.47 5.05,5.55 C 4.97,5.63 4.88,5.67 4.77,5.67 C 4.66,5.67 4.57,5.63 4.48,5.55 L 3,4.07 L 1.52,5.55 C 1.43,5.63 1.34,5.67 1.23,5.67 C 1.12,5.67 1.03,5.63 0.95,5.55 C 0.87,5.47 0.83,5.38 0.83,5.28 C 0.83,5.17 0.87,5.07 0.95,4.98 L 2.43,3.5 L 0.95,2.02 C 0.87,1.94 0.83,1.84 0.83,1.74 C 0.83,1.62 0.87,1.53 0.95,1.45 C 1.02,1.37 1.12,1.33 1.23,1.33 C 1.34,1.33 1.44,1.37 1.52,1.45 L 3,2.93 L 4.48,1.45 C 4.56,1.37 4.66,1.33 4.77,1.33 C 4.88,1.33 4.98,1.37 5.05,1.45 Z", "+": "M 2.72,1.23 C 2.81,1.15 2.9,1.1 3.01,1.1 C 3.12,1.1 3.21,1.14 3.28,1.22 C 3.36,1.29 3.4,1.39 3.4,1.5 L 3.4,3.1 L 5,3.1 C 5.1,3.1 5.19,3.15 5.27,3.23 C 5.36,3.31 5.4,3.4 5.4,3.51 C 5.4,3.62 5.36,3.71 5.28,3.79 C 5.21,3.87 5.11,3.9 5,3.9 L 3.4,3.9 L 3.4,5.5 C 3.4,5.61 3.36,5.7 3.28,5.78 C 3.21,5.86 3.12,5.9 3.01,5.9 C 2.9,5.9 2.8,5.87 2.72,5.79 C 2.64,5.71 2.6,5.62 2.6,5.5 L 2.6,3.9 L 1,3.9 C 0.89,3.9 0.8,3.87 0.72,3.79 C 0.64,3.71 0.6,3.62 0.6,3.51 C 0.6,3.4 0.64,3.3 0.71,3.22 C 0.79,3.14 0.89,3.1 1,3.1 L 2.6,3.1 L 2.6,1.5 C 2.6,1.4 2.64,1.31 2.72,1.23 Z", "\u2212": "M 0.65,4.58 L 0.65,3.87 L 5.35,3.87 L 5.35,4.58 L 0.65,4.58 Z", "-": "M 5.27,3.23 C 5.36,3.31 5.4,3.4 5.4,3.51 C 5.4,3.62 5.36,3.71 5.28,3.79 C 5.21,3.87 5.11,3.9 5,3.9 L 1,3.9 C 0.89,3.9 0.8,3.87 0.72,3.79 C 0.64,3.71 0.6,3.62 0.6,3.51 C 0.6,3.4 0.64,3.3 0.71,3.22 C 0.79,3.14 0.89,3.1 1,3.1 L 5,3.1 C 5.1,3.1 5.19,3.15 5.27,3.23 Z", "/": "M 5.34,0.61 L 1.34,6.82 C 1.28,6.91 1.19,6.97 1.08,7 C 0.97,7.02 0.87,7 0.78,6.93 C 0.69,6.87 0.63,6.79 0.6,6.68 C 0.58,6.57 0.6,6.47 0.66,6.38 L 4.66,0.17 C 4.72,0.08 4.8,0.02 4.91,0 C 5.02,-0.03 5.13,-0.01 5.22,0.06 C 5.31,0.12 5.37,0.2 5.39,0.31 C 5.42,0.42 5.4,0.52 5.34,0.61 Z", "(": "M 4.69,-0.4 C 4.69,-0.29 4.65,-0.19 4.57,-0.11 C 4.5,-0.04 4.4,-0 4.29,-0 C 4.04,-0 3.83,0.09 3.66,0.26 C 3.49,0.43 3.4,0.64 3.4,0.89 L 3.4,6.1 C 3.4,6.35 3.49,6.56 3.66,6.74 C 3.84,6.91 4.05,7 4.29,7 C 4.4,7 4.5,7.04 4.57,7.12 C 4.65,7.2 4.69,7.29 4.69,7.4 C 4.69,7.51 4.65,7.61 4.57,7.68 C 4.5,7.76 4.4,7.8 4.29,7.8 C 3.82,7.8 3.42,7.63 3.09,7.3 C 2.76,6.97 2.6,6.57 2.6,6.1 L 2.6,0.89 C 2.6,0.42 2.76,0.02 3.09,-0.31 C 3.42,-0.64 3.82,-0.8 4.29,-0.8 C 4.4,-0.8 4.5,-0.76 4.57,-0.68 C 4.65,-0.6 4.69,-0.51 4.69,-0.4 Z", ")": "M 1.42,-0.11 C 1.35,-0.19 1.31,-0.29 1.31,-0.4 C 1.31,-0.51 1.35,-0.61 1.42,-0.68 C 1.5,-0.76 1.6,-0.8 1.71,-0.8 C 2.18,-0.8 2.57,-0.63 2.9,-0.3 C 3.23,0.03 3.4,0.42 3.4,0.89 L 3.4,6.1 C 3.4,6.57 3.23,6.97 2.9,7.3 C 2.57,7.63 2.18,7.8 1.71,7.8 C 1.6,7.8 1.5,7.76 1.42,7.68 C 1.35,7.61 1.31,7.51 1.31,7.4 C 1.31,7.29 1.35,7.19 1.42,7.11 C 1.5,7.04 1.6,7 1.71,7 C 1.95,7 2.16,6.91 2.33,6.74 C 2.51,6.56 2.6,6.35 2.6,6.1 L 2.6,0.89 C 2.6,0.64 2.51,0.43 2.33,0.26 C 2.16,0.09 1.95,-0 1.71,-0 C 1.6,-0 1.5,-0.04 1.42,-0.11 Z", "&": "M 4.53,6.86 L 3.91,6.09 L 3.51,6.54 C 3.24,6.85 2.86,7 2.37,7 C 1.93,7 1.55,6.84 1.24,6.53 C 0.93,6.22 0.77,5.84 0.77,5.39 C 0.77,5.02 0.92,4.65 1.21,4.28 L 1.87,3.47 L 1.11,2.46 C 0.88,2.17 0.77,1.87 0.77,1.54 C 0.77,1.11 0.92,0.74 1.23,0.45 C 1.54,0.15 1.92,0 2.37,0 C 2.82,0 3.21,0.15 3.52,0.45 C 3.84,0.74 4,1.11 4,1.54 C 4,1.89 3.88,2.21 3.64,2.5 L 2.82,3.48 L 3.96,4.94 L 4.54,4.3 C 4.61,4.22 4.7,4.18 4.81,4.18 C 4.92,4.17 5.02,4.21 5.1,4.28 C 5.18,4.36 5.22,4.45 5.22,4.56 C 5.22,4.67 5.18,4.76 5.11,4.84 L 4.43,5.53 L 5.12,6.35 C 5.19,6.44 5.23,6.53 5.22,6.64 C 5.21,6.75 5.17,6.84 5.08,6.91 C 5,6.98 4.9,7.01 4.79,7 C 4.68,6.99 4.6,6.95 4.53,6.86 Z M 2.99,5.97 L 3.45,5.48 L 2.33,4.07 L 1.78,4.76 C 1.62,4.97 1.54,5.17 1.54,5.36 C 1.54,5.6 1.62,5.8 1.77,5.96 C 1.93,6.12 2.13,6.2 2.37,6.2 C 2.64,6.2 2.84,6.12 2.99,5.97 Z M 3.22,1.56 C 3.22,1.34 3.14,1.16 2.97,1.02 C 2.8,0.87 2.6,0.8 2.37,0.8 C 2.13,0.8 1.93,0.87 1.77,1.02 C 1.62,1.16 1.54,1.34 1.54,1.56 C 1.54,1.7 1.6,1.86 1.73,2.03 L 2.36,2.88 L 3.03,2.07 C 3.16,1.9 3.22,1.73 3.22,1.56 Z", "\u00ae": "M 5.4,1.35 L 5.4,5.65 C 5.4,6.02 5.26,6.34 4.99,6.61 C 4.72,6.87 4.39,7 4,7 L 2,7 C 1.61,7 1.28,6.87 1.01,6.61 C 0.74,6.34 0.6,6.02 0.6,5.65 L 0.6,1.35 C 0.6,0.98 0.74,0.66 1.01,0.4 C 1.28,0.13 1.61,0 2,0 L 4,0 C 4.39,0 4.72,0.13 4.99,0.4 C 5.26,0.66 5.4,0.98 5.4,1.35 Z M 4.84,5.65 L 4.84,1.35 C 4.84,1.13 4.76,0.94 4.59,0.78 C 4.42,0.62 4.23,0.54 4,0.54 L 2,0.54 C 1.77,0.54 1.58,0.62 1.41,0.78 C 1.24,0.94 1.16,1.13 1.16,1.35 L 1.16,5.65 C 1.16,5.88 1.24,6.07 1.4,6.23 C 1.57,6.38 1.77,6.46 2,6.46 L 4,6.46 C 4.23,6.46 4.43,6.38 4.59,6.23 C 4.76,6.07 4.84,5.88 4.84,5.65 Z M 2,1.76 L 3.35,1.76 C 3.58,1.76 3.78,1.84 3.95,2.01 C 4.12,2.18 4.2,2.38 4.2,2.61 L 4.2,2.87 C 4.2,3.1 4.12,3.3 3.95,3.47 C 3.78,3.63 3.58,3.71 3.35,3.71 L 2.79,3.71 L 4.13,4.92 C 4.23,5.01 4.23,5.1 4.14,5.2 C 4.05,5.29 3.95,5.3 3.86,5.21 L 2.2,3.71 L 2.2,5.06 C 2.2,5.12 2.18,5.17 2.14,5.21 C 2.1,5.24 2.05,5.26 2,5.26 C 1.95,5.26 1.9,5.24 1.86,5.21 C 1.82,5.17 1.8,5.12 1.8,5.06 L 1.8,1.96 C 1.8,1.91 1.82,1.86 1.86,1.82 C 1.9,1.78 1.95,1.76 2,1.76 Z M 3.8,2.87 L 3.8,2.61 C 3.8,2.48 3.76,2.38 3.67,2.29 C 3.58,2.2 3.48,2.16 3.35,2.16 L 2.2,2.16 L 2.2,3.31 L 3.35,3.31 C 3.48,3.31 3.58,3.27 3.67,3.18 C 3.76,3.09 3.8,2.99 3.8,2.87 Z", "'": "M 2.6,1.99 L 2.6,0.4 C 2.6,0.29 2.64,0.19 2.71,0.12 C 2.79,0.04 2.89,0 3,0 C 3.11,0 3.2,0.04 3.28,0.12 C 3.36,0.2 3.4,0.29 3.4,0.4 L 3.4,1.99 C 3.4,2.1 3.36,2.2 3.28,2.28 C 3.21,2.35 3.11,2.39 3,2.39 C 2.89,2.39 2.79,2.35 2.71,2.28 C 2.64,2.2 2.6,2.1 2.6,1.99 Z", "#": "M 0.72 1.82 C 0.64 1.74 0.60 1.65 0.60 1.53 C 0.60 1.42 0.63 1.33 0.71 1.25 C 0.79 1.17 0.88 1.13 1.00 1.13 L 1.80 1.13 L 1.80 0.40 C 1.80 0.29 1.83 0.20 1.91 0.12 C 1.99 0.04 2.08 0.00 2.20 0.00 C 2.30 0.00 2.40 0.04 2.48 0.12 C 2.56 0.20 2.60 0.30 2.60 0.40 L 2.60 1.13 L 3.40 1.13 L 3.40 0.40 C 3.40 0.29 3.43 0.20 3.51 0.12 C 3.59 0.04 3.68 0.00 3.80 0.00 C 3.90 0.00 4.00 0.04 4.08 0.12 C 4.16 0.20 4.20 0.30 4.20 0.40 L 4.20 1.13 L 5.00 1.13 C 5.11 1.13 5.20 1.17 5.28 1.25 C 5.36 1.33 5.40 1.42 5.40 1.53 C 5.40 1.65 5.36 1.74 5.28 1.82 C 5.20 1.90 5.11 1.93 5.00 1.93 L 4.20 1.93 L 4.20 4.95 L 5.00 4.95 C 5.11 4.95 5.20 4.99 5.28 5.07 C 5.36 5.15 5.40 5.24 5.40 5.35 C 5.40 5.47 5.36 5.56 5.28 5.64 C 5.20 5.72 5.11 5.75 5.00 5.75 L 4.20 5.75 L 4.20 6.60 C 4.20 6.71 4.16 6.80 4.08 6.88 C 4.00 6.96 3.90 7.00 3.80 7.00 C 3.68 7.00 3.59 6.97 3.51 6.89 C 3.43 6.81 3.40 6.72 3.40 6.60 L 3.40 5.75 L 2.60 5.75 L 2.60 6.60 C 2.60 6.71 2.56 6.80 2.48 6.88 C 2.40 6.96 2.30 7.00 2.20 7.00 C 2.08 7.00 1.99 6.97 1.91 6.89 C 1.83 6.81 1.80 6.72 1.80 6.60 L 1.80 5.75 L 1.00 5.75 C 0.89 5.75 0.80 5.72 0.72 5.64 C 0.64 5.56 0.60 5.47 0.60 5.35 C 0.60 5.24 0.63 5.15 0.71 5.07 C 0.79 4.99 0.88 4.95 1.00 4.95 L 1.80 4.95 L 1.80 1.93 L 1.00 1.93 C 0.89 1.93 0.80 1.90 0.72 1.82 Z M 2.60 1.93 L 2.60 4.95 L 3.40 4.95 L 3.40 1.93 L 2.60 1.93 Z", ":": "M 2.60 2.00 L 2.60 1.20 C 2.60 1.09 2.63 1.00 2.71 0.92 C 2.79 0.84 2.88 0.80 3.00 0.80 C 3.10 0.80 3.20 0.84 3.28 0.92 C 3.36 1.00 3.40 1.10 3.40 1.20 L 3.40 2.00 C 3.40 2.12 3.36 2.21 3.28 2.29 C 3.20 2.37 3.11 2.40 3.00 2.40 C 2.88 2.40 2.79 2.37 2.71 2.29 C 2.63 2.21 2.60 2.12 2.60 2.00 Z M 2.60 5.80 L 2.60 5.00 C 2.60 4.89 2.63 4.80 2.71 4.72 C 2.79 4.64 2.88 4.60 3.00 4.60 C 3.10 4.60 3.20 4.64 3.28 4.72 C 3.36 4.80 3.40 4.90 3.40 5.00 L 3.40 5.80 C 3.40 5.92 3.36 6.01 3.28 6.09 C 3.20 6.17 3.11 6.20 3.00 6.20 C 2.88 6.20 2.79 6.17 2.71 6.09 C 2.63 6.01 2.60 5.92 2.60 5.80 Z", "@": "M 3.40 3.50 L 3.40 6.20 L 3.83 6.20 C 4.03 6.20 4.21 6.13 4.37 5.97 C 4.52 5.82 4.60 5.64 4.60 5.43 L 4.60 1.56 C 4.60 1.32 4.50 1.13 4.31 1.00 C 4.12 0.87 3.89 0.80 3.61 0.80 L 2.17 0.80 C 1.97 0.80 1.80 0.88 1.64 1.03 C 1.48 1.19 1.40 1.36 1.40 1.56 C 1.40 1.68 1.36 1.77 1.28 1.85 C 1.20 1.93 1.11 1.96 1.00 1.96 C 0.88 1.96 0.79 1.93 0.71 1.85 C 0.63 1.77 0.60 1.68 0.60 1.56 C 0.60 1.13 0.75 0.76 1.06 0.46 C 1.36 0.16 1.73 0.00 2.17 0.00 L 3.83 0.00 C 4.26 0.00 4.63 0.16 4.94 0.46 C 5.24 0.76 5.40 1.13 5.40 1.56 L 5.40 5.43 C 5.40 5.87 5.24 6.24 4.94 6.54 C 4.63 6.85 4.26 7.00 3.83 7.00 L 2.04 7.00 C 1.64 7.00 1.30 6.86 1.02 6.58 C 0.74 6.30 0.60 5.96 0.60 5.56 L 0.60 4.54 C 0.60 4.14 0.74 3.80 1.02 3.52 C 1.30 3.24 1.64 3.10 2.04 3.10 L 3.00 3.10 C 3.10 3.10 3.20 3.14 3.28 3.22 C 3.36 3.30 3.40 3.40 3.40 3.50 Z M 2.04 6.20 L 2.60 6.20 L 2.60 3.90 L 2.04 3.90 C 1.86 3.90 1.71 3.97 1.59 4.09 C 1.46 4.21 1.40 4.36 1.40 4.54 L 1.40 5.56 C 1.40 5.74 1.46 5.89 1.59 6.01 C 1.71 6.14 1.86 6.20 2.04 6.20 Z"}, "top": -0.3, "capH": 7.6}, "C": {"adv": 7.55, "h": 12, "g": {"0": "M 6.08,8.96 L 6.08,5.07 L 1.97,9.28 C 2.13,9.73 2.54,9.96 3.21,9.96 L 4.79,9.96 C 5.16,9.96 5.47,9.88 5.71,9.71 C 5.96,9.55 6.08,9.29 6.08,8.96 Z M 1.92,7.81 L 6.03,3.61 C 5.96,3.41 5.84,3.24 5.66,3.12 C 5.49,3 5.29,2.94 5.08,2.94 L 2.92,2.94 C 2.64,2.94 2.4,3.04 2.2,3.24 C 2.01,3.43 1.92,3.66 1.92,3.93 L 1.92,7.81 Z M 7.12,3.93 L 7.12,8.96 C 7.12,9.52 6.92,10 6.52,10.4 C 6.12,10.8 5.64,11 5.08,11 L 2.92,11 C 2.36,11 1.88,10.8 1.48,10.4 C 1.08,10 0.88,9.52 0.88,8.96 L 0.88,3.93 C 0.88,3.36 1.08,2.89 1.48,2.5 C 1.88,2.1 2.36,1.9 2.92,1.9 L 5.08,1.9 C 5.64,1.9 6.12,2.1 6.52,2.5 C 6.92,2.89 7.12,3.36 7.12,3.93 Z", "1": "M 0.88,10.48 C 0.88,10.34 0.93,10.22 1.03,10.11 C 1.14,10.01 1.26,9.96 1.4,9.96 L 3.48,9.96 L 3.48,2.94 L 1.4,2.94 C 1.25,2.94 1.13,2.89 1.02,2.79 C 0.93,2.69 0.88,2.57 0.88,2.42 C 0.88,2.28 0.93,2.16 1.03,2.05 C 1.14,1.95 1.26,1.9 1.4,1.9 L 4,1.9 C 4.14,1.9 4.26,1.95 4.36,2.05 C 4.47,2.16 4.52,2.28 4.52,2.42 L 4.52,9.96 L 6.6,9.96 C 6.75,9.96 6.87,10.01 6.96,10.11 C 7.07,10.21 7.12,10.33 7.12,10.48 C 7.12,10.63 7.07,10.75 6.96,10.86 C 6.87,10.95 6.75,11 6.6,11 L 1.4,11 C 1.25,11 1.13,10.95 1.02,10.86 C 0.93,10.75 0.88,10.63 0.88,10.48 Z", "2": "M 0.88,4.08 C 0.88,3.48 1.09,2.96 1.52,2.54 C 1.95,2.11 2.47,1.9 3.08,1.9 L 4.92,1.9 C 5.53,1.9 6.04,2.12 6.47,2.55 C 6.9,2.97 7.12,3.49 7.12,4.09 C 7.12,4.46 7.05,4.8 6.91,5.12 C 6.78,5.44 6.65,5.69 6.51,5.86 C 6.37,6.04 6.16,6.27 5.88,6.55 L 2.62,9.96 L 6.6,9.96 C 6.75,9.96 6.87,10.01 6.96,10.11 C 7.07,10.21 7.12,10.33 7.12,10.48 C 7.12,10.62 7.07,10.74 6.96,10.84 C 6.86,10.95 6.74,11 6.6,11 L 1.4,11 C 1.26,11 1.14,10.95 1.03,10.84 C 0.93,10.74 0.88,10.62 0.88,10.48 C 0.88,10.33 0.92,10.21 1.01,10.13 L 5.14,5.82 C 5.5,5.45 5.74,5.14 5.87,4.9 C 6.01,4.66 6.08,4.39 6.08,4.09 C 6.08,3.8 5.96,3.54 5.73,3.3 C 5.49,3.06 5.23,2.94 4.92,2.94 L 3.08,2.94 C 2.78,2.94 2.51,3.06 2.27,3.29 C 2.04,3.52 1.92,3.78 1.92,4.08 C 1.92,4.23 1.87,4.36 1.76,4.46 C 1.67,4.55 1.55,4.6 1.4,4.6 C 1.26,4.6 1.14,4.55 1.03,4.45 C 0.93,4.34 0.88,4.22 0.88,4.08 Z", "3": "M 0.88,4.08 C 0.88,3.48 1.09,2.96 1.52,2.54 C 1.95,2.11 2.47,1.9 3.08,1.9 L 4.92,1.9 C 5.53,1.9 6.04,2.11 6.47,2.54 C 6.9,2.96 7.12,3.48 7.12,4.08 L 7.12,4.76 C 7.12,5.38 6.86,5.95 6.34,6.45 C 6.86,6.97 7.12,7.53 7.12,8.14 L 7.12,8.8 C 7.12,9.42 6.91,9.94 6.48,10.36 C 6.06,10.79 5.54,11 4.92,11 L 3.08,11 C 2.46,11 1.94,10.79 1.52,10.36 C 1.09,9.94 0.88,9.42 0.88,8.8 C 0.88,8.65 0.93,8.53 1.02,8.44 C 1.13,8.33 1.25,8.28 1.4,8.28 C 1.55,8.28 1.67,8.33 1.76,8.44 C 1.87,8.53 1.92,8.65 1.92,8.8 C 1.92,9.12 2.03,9.39 2.26,9.62 C 2.48,9.85 2.75,9.96 3.08,9.96 L 4.92,9.96 C 5.24,9.96 5.52,9.85 5.74,9.62 C 5.97,9.39 6.08,9.12 6.08,8.8 L 6.08,8.14 C 6.08,7.82 5.97,7.54 5.74,7.32 C 5.52,7.08 5.24,6.97 4.92,6.97 L 3.48,6.97 C 3.33,6.97 3.21,6.92 3.1,6.83 C 3.01,6.72 2.96,6.6 2.96,6.45 C 2.96,6.3 3.01,6.18 3.1,6.08 C 3.21,5.98 3.33,5.93 3.48,5.93 L 4.92,5.93 C 5.24,5.93 5.52,5.82 5.74,5.59 C 5.97,5.36 6.08,5.08 6.08,4.76 L 6.08,4.08 C 6.08,3.77 5.97,3.5 5.74,3.28 C 5.52,3.05 5.24,2.94 4.92,2.94 L 3.08,2.94 C 2.75,2.94 2.48,3.05 2.26,3.28 C 2.03,3.5 1.92,3.77 1.92,4.08 C 1.92,4.23 1.87,4.36 1.76,4.46 C 1.67,4.55 1.55,4.6 1.4,4.6 C 1.26,4.6 1.14,4.55 1.03,4.45 C 0.93,4.34 0.88,4.22 0.88,4.08 Z", "4": "M 7.12,2.42 L 7.12,10.48 C 7.12,10.63 7.07,10.75 6.96,10.86 C 6.87,10.95 6.75,11 6.6,11 C 6.46,11 6.34,10.95 6.24,10.85 C 6.13,10.74 6.08,10.62 6.08,10.48 L 6.08,8.92 L 1.4,8.92 C 1.18,8.92 1.03,8.82 0.93,8.61 C 0.84,8.4 0.87,8.21 1.01,8.05 L 6.18,2.11 C 6.34,1.92 6.53,1.86 6.77,1.94 C 7,2.01 7.12,2.17 7.12,2.42 Z M 2.46,7.88 L 6.08,7.88 L 6.08,3.85 L 2.46,7.88 Z", "5": "M 1.92,8.8 C 1.92,9.12 2.03,9.39 2.26,9.62 C 2.48,9.85 2.75,9.96 3.08,9.96 L 4.92,9.96 C 5.24,9.96 5.52,9.85 5.74,9.62 C 5.97,9.39 6.08,9.12 6.08,8.8 L 6.08,8.11 C 6.08,7.8 5.97,7.53 5.74,7.31 C 5.52,7.08 5.24,6.97 4.92,6.97 L 1.4,6.97 C 1.25,6.97 1.13,6.92 1.02,6.83 C 0.93,6.72 0.88,6.6 0.88,6.45 L 0.88,2.42 C 0.88,2.28 0.93,2.16 1.03,2.05 C 1.14,1.95 1.26,1.9 1.4,1.9 L 6.6,1.9 C 6.75,1.9 6.87,1.95 6.96,2.05 C 7.07,2.15 7.12,2.27 7.12,2.42 C 7.12,2.57 7.07,2.69 6.96,2.79 C 6.87,2.89 6.75,2.94 6.6,2.94 L 1.92,2.94 L 1.92,5.93 L 4.92,5.93 C 5.53,5.93 6.04,6.14 6.47,6.57 C 6.9,6.99 7.12,7.51 7.12,8.11 L 7.12,8.8 C 7.12,9.42 6.91,9.94 6.48,10.36 C 6.06,10.79 5.54,11 4.92,11 L 3.08,11 C 2.46,11 1.94,10.79 1.52,10.36 C 1.09,9.94 0.88,9.42 0.88,8.8 C 0.88,8.65 0.93,8.53 1.02,8.44 C 1.13,8.33 1.25,8.28 1.4,8.28 C 1.55,8.28 1.67,8.33 1.76,8.44 C 1.87,8.53 1.92,8.65 1.92,8.8 Z", "6": "M 4.47,2.64 L 2.89,5.93 L 4.92,5.93 C 5.53,5.93 6.04,6.14 6.47,6.57 C 6.9,6.99 7.12,7.51 7.12,8.11 L 7.12,8.8 C 7.12,9.42 6.91,9.94 6.48,10.36 C 6.06,10.79 5.54,11 4.92,11 L 3.08,11 C 2.46,11 1.94,10.79 1.52,10.36 C 1.09,9.94 0.88,9.42 0.88,8.8 L 0.88,8.07 C 0.88,7.96 0.89,7.85 0.91,7.74 C 0.93,7.61 0.95,7.52 0.96,7.45 C 0.97,7.38 1.01,7.28 1.07,7.15 C 1.14,7.01 1.17,6.93 1.18,6.9 C 1.2,6.87 1.24,6.77 1.32,6.62 C 1.41,6.46 1.45,6.38 1.45,6.37 L 3.54,2.17 C 3.64,1.99 3.79,1.9 4,1.9 C 4.17,1.9 4.31,1.98 4.42,2.15 C 4.53,2.3 4.54,2.47 4.47,2.64 Z M 4.92,6.97 L 3.08,6.97 C 2.76,6.97 2.49,7.08 2.26,7.29 C 2.03,7.51 1.92,7.77 1.92,8.07 L 1.92,8.8 C 1.92,9.12 2.03,9.39 2.26,9.62 C 2.48,9.85 2.75,9.96 3.08,9.96 L 4.92,9.96 C 5.24,9.96 5.52,9.85 5.74,9.62 C 5.97,9.39 6.08,9.12 6.08,8.8 L 6.08,8.11 C 6.08,7.8 5.97,7.53 5.74,7.31 C 5.52,7.08 5.24,6.97 4.92,6.97 Z", "7": "M 7.07,2.65 L 3.47,10.69 C 3.4,10.82 3.31,10.91 3.18,10.96 C 3.05,11.01 2.92,11.01 2.78,10.95 C 2.65,10.89 2.55,10.8 2.49,10.67 C 2.44,10.54 2.44,10.41 2.5,10.27 L 5.79,2.94 L 1.4,2.94 C 1.25,2.94 1.13,2.89 1.02,2.79 C 0.93,2.69 0.88,2.57 0.88,2.42 C 0.88,2.28 0.93,2.16 1.03,2.05 C 1.14,1.95 1.26,1.9 1.4,1.9 L 6.56,1.9 C 6.76,1.9 6.92,1.97 7.03,2.12 C 7.15,2.27 7.16,2.44 7.07,2.65 Z", "8": "M 4.92,11 L 3.08,11 C 2.46,11 1.94,10.79 1.52,10.36 C 1.09,9.94 0.88,9.42 0.88,8.8 L 0.88,8.14 C 0.88,7.53 1.14,6.97 1.66,6.45 C 1.14,5.95 0.88,5.38 0.88,4.76 L 0.88,4.08 C 0.88,3.48 1.09,2.96 1.52,2.54 C 1.95,2.11 2.47,1.9 3.08,1.9 L 4.92,1.9 C 5.53,1.9 6.04,2.11 6.47,2.54 C 6.9,2.96 7.12,3.48 7.12,4.08 L 7.12,4.76 C 7.12,5.38 6.86,5.95 6.34,6.45 C 6.86,6.97 7.12,7.53 7.12,8.14 L 7.12,8.8 C 7.12,9.42 6.91,9.94 6.48,10.36 C 6.06,10.79 5.54,11 4.92,11 Z M 1.92,4.08 L 1.92,4.76 C 1.92,5.08 2.03,5.36 2.26,5.59 C 2.48,5.82 2.75,5.93 3.08,5.93 L 4.92,5.93 C 5.24,5.93 5.52,5.82 5.74,5.59 C 5.97,5.36 6.08,5.08 6.08,4.76 L 6.08,4.08 C 6.08,3.77 5.97,3.5 5.74,3.28 C 5.52,3.05 5.24,2.94 4.92,2.94 L 3.08,2.94 C 2.75,2.94 2.48,3.05 2.26,3.28 C 2.03,3.5 1.92,3.77 1.92,4.08 Z M 4.92,6.97 L 3.08,6.97 C 2.75,6.97 2.48,7.08 2.26,7.32 C 2.03,7.54 1.92,7.82 1.92,8.14 L 1.92,8.8 C 1.92,9.12 2.03,9.39 2.26,9.62 C 2.48,9.85 2.75,9.96 3.08,9.96 L 4.92,9.96 C 5.24,9.96 5.52,9.85 5.74,9.62 C 5.97,9.39 6.08,9.12 6.08,8.8 L 6.08,8.14 C 6.08,7.82 5.97,7.54 5.74,7.32 C 5.52,7.08 5.24,6.97 4.92,6.97 Z", "9": "M 3.53,10.26 L 5.1,6.97 L 3.08,6.97 C 2.47,6.97 1.95,6.76 1.52,6.33 C 1.09,5.91 0.88,5.39 0.88,4.78 L 0.88,4.09 C 0.88,3.48 1.09,2.96 1.52,2.54 C 1.94,2.11 2.46,1.9 3.08,1.9 L 4.92,1.9 C 5.54,1.9 6.06,2.11 6.48,2.54 C 6.91,2.96 7.12,3.48 7.12,4.09 L 7.12,4.82 C 7.12,4.94 7.11,5.05 7.08,5.17 C 7.06,5.29 7.04,5.38 7.03,5.45 C 7.02,5.52 6.99,5.62 6.92,5.76 C 6.86,5.89 6.82,5.97 6.81,6.01 C 6.8,6.03 6.75,6.12 6.66,6.28 C 6.59,6.43 6.55,6.52 6.55,6.53 L 4.45,10.72 C 4.36,10.91 4.21,11 4,11 C 3.83,11 3.68,10.92 3.57,10.76 C 3.47,10.6 3.45,10.43 3.53,10.26 Z M 3.08,5.93 L 4.92,5.93 C 5.23,5.93 5.5,5.82 5.73,5.6 C 5.96,5.39 6.08,5.13 6.08,4.82 L 6.08,4.09 C 6.08,3.77 5.97,3.5 5.74,3.28 C 5.52,3.05 5.24,2.94 4.92,2.94 L 3.08,2.94 C 2.75,2.94 2.48,3.05 2.26,3.28 C 2.03,3.5 1.92,3.77 1.92,4.09 L 1.92,4.78 C 1.92,5.1 2.03,5.37 2.26,5.59 C 2.48,5.82 2.75,5.93 3.08,5.93 Z", "+": "M 3.63,3.5 C 3.75,3.38 3.87,3.33 4.01,3.33 C 4.15,3.33 4.27,3.38 4.36,3.48 C 4.47,3.58 4.52,3.7 4.52,3.85 L 4.52,5.93 L 6.6,5.93 C 6.73,5.93 6.85,5.98 6.95,6.1 C 7.06,6.2 7.12,6.32 7.12,6.46 C 7.12,6.6 7.07,6.72 6.96,6.83 C 6.87,6.92 6.75,6.97 6.6,6.97 L 4.52,6.97 L 4.52,9.05 C 4.52,9.19 4.47,9.31 4.36,9.41 C 4.27,9.52 4.15,9.57 4.01,9.57 C 3.87,9.57 3.74,9.52 3.63,9.43 C 3.53,9.32 3.48,9.2 3.48,9.05 L 3.48,6.97 L 1.4,6.97 C 1.26,6.97 1.14,6.92 1.03,6.83 C 0.93,6.72 0.88,6.6 0.88,6.46 C 0.88,6.31 0.93,6.19 1.02,6.08 C 1.13,5.98 1.25,5.93 1.4,5.93 L 3.48,5.93 L 3.48,3.85 C 3.48,3.72 3.53,3.6 3.63,3.5 Z"}, "top": 1.6, "capH": 9.7}};
  const phone = document.getElementById('phone');
  const $ = id => document.getElementById(id);
  const cart = $('cart');
  let state = 'product';
  let addedTimer = null;

  // --- flow ---
  $('panel').addEventListener('click', (e) => { if (e.target.closest('.btn')) return; if (state === 'product') { if (inBag) { openBag(); return; } phone.classList.add('is-open'); state = 'sheet'; haptic([6]); } });
  $('scrim').addEventListener('click', () => { if (state === 'sheet') closeSheet(); });
  $('scrim').addEventListener('touchend', (e) => { if (state === 'sheet') { e.preventDefault(); closeSheet(); } }, { passive: false });
  let inBag = false;
  function closeSheet(){
    if (typeof szClear === 'function') szClear();
    phone.classList.remove('is-open', 'is-sizing', 'sz-show', 'bag-swap', 'bag-enter', 'bag-carry', 'carry-swap'); if (typeof resetChip === 'function') resetChip(); state = 'product';
    if (phone.classList.contains('is-bagview')) { closeBagView(); }
    if (inBag) {                                   // the boot is in the bag: the bar becomes Checkout, the sheet stays in its bagged state
      phone.classList.add('has-bag');
      clearTimeout(addedTimer);
      setTimeout(() => { labAdd.classList.add('hide'); labAdded.classList.add('hide'); labKeep.classList.remove('hide'); }, 500);
    } else resetAdd();
  }

  const labAdd = document.querySelector('.lab-add'), labAdded = document.querySelector('.lab-added'), labKeep = document.querySelector('.lab-keep');
  // the close's own timing must never leak into the next move: any other tap hands the sheet straight back to its usual timing
  phone.addEventListener('pointerdown', (e) => { if (!e.target.closest('#szgrid .cell')) phone.classList.remove('sz-closing'); }, true);
  phone.addEventListener('click', (e) => { if (!e.target.closest('#szgrid .cell')) phone.classList.remove('sz-closing'); }, true);
  $('add').addEventListener('click', (e) => {
    e.stopPropagation();
    if (labKeep.classList.contains('hide') === false) { switchToBag(true); return; }
    if (!labAdd.classList.contains('hide')) {
      labAdd.classList.add('hide');
      labAdded.classList.remove('hide');
      inBag = true; lines = [{ size: size, g: sizeG, qty: 1 }]; updateCart();
      cart.classList.add('one','bump');
      haptic([10]);
      setTimeout(() => cart.classList.remove('bump'), 520);
      // the check draws (0.48s), Added to bag holds a beat, then the sheet becomes the bag on its own
      addedTimer = setTimeout(() => { if (state === 'sheet' && phone.classList.contains('is-open')) carryToBag(); }, 350);
    }
  });
  function resetAdd(){ clearTimeout(addedTimer); setTimeout(() => { labKeep.classList.add('hide'); labAdded.classList.add('hide'); labAdd.classList.remove('hide'); }, 500); }

  function openPay(e){ e.stopPropagation(); if (state !== 'sheet') return; const amount = '$' + (inBag ? total() : PRICE).toLocaleString('en-US') + '.00'; $('amt').textContent = amount; $('amt2').textContent = 'Pay ' + amount; const d = new Date(); d.setDate(d.getDate() + 2); $('aparrive').textContent = d.toLocaleDateString('en-US', { month: 'long', day: 'numeric' }); phone.classList.add('is-pay'); state = 'pay'; haptic([8]); }
  $('applepay').addEventListener('click', openPay);
  $('bagpay').addEventListener('click', openPay);
  function pay(){
    if (state !== 'pay' || phone.classList.contains('is-paid')) return;
    phone.classList.add('is-paid'); haptic([8]);
    renderOrder('Apple Pay');
    // hold on Done, then the sheet leaves the way it came in (same curve and timing) while the page under it turns white
    // hold on Done; the sheet leaves the way it came in over solid black, then the order page's white rises out of the black
    $('apscroll').scrollTo({ top: 0, behavior: 'smooth' });
    setTimeout(() => { phone.classList.add('pay-done', 'pay-reveal'); haptic([10, 40, 20]); }, 1400);   // Done; the order page is ready under the sheet
    setTimeout(() => {                                                      // the sheet leaves as iOS does; the page it uncovers is already there
      phone.classList.remove('is-pay'); state = 'placed';
      // once the sheet is gone and the dim has lifted, the screen is plain white: load the order page there,
      // so Safari sets white bars on a fresh load and the confirmation plays once, on that page
      setTimeout(() => {
        try { sessionStorage.setItem('pp-order', JSON.stringify(lastOrder)); location.replace(location.pathname + '?placed=1'); }
        catch (e) { enterPlaced(); }
      }, 720);
    }, 2200);
  }
  function cancelPay(){
    if (state !== 'pay' || phone.classList.contains('is-paid')) return;
    phone.classList.remove('is-pay'); state = 'sheet';
  }
  $('confirm').addEventListener('click', pay);
  $('pay').addEventListener('dblclick', pay);                  // double-click anywhere on the sheet, like the side button
  let lastPayTap = 0;
  $('pay').addEventListener('touchend', (e) => { if (dragJustEnded) { lastPayTap = 0; return; } const n = Date.now(); if (n - lastPayTap < 320) { e.preventDefault(); pay(); } lastPayTap = n; }, { passive: false });
  $('payx').addEventListener('click', (e) => { e.stopPropagation(); cancelPay(); });
  $('payscrim').addEventListener('click', cancelPay);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { if (state === 'pay') cancelPay(); else if (state === 'checkout') closeCheckout(); else if (state === 'sheet') closeSheet(); }
  });
  // Keep shopping plays the order screen's entrance backwards: the button and cards drop away bottom first,
  // the page underneath is reset out of sight, then the dark screen fades off the product page and its video
  $('keep2').addEventListener('click', () => {
    if (state !== 'placed' || phone.classList.contains('is-leaving')) return;
    haptic([6]); clearTimeout(cleanTimer); phone.classList.remove('placed-clean'); phone.classList.add('is-leaving');   // the layers return, still hidden, before the page leaves
    const u = phone.getBoundingClientRect().width / 402;
    $('order').classList.remove('det');
    // the entrance backwards: buttons first, then the boot tilts away and recedes, then the lines and the check
    const items = [$('oplane'), $('keep2'), $('odetb')].reverse();
    const anims = [];
    items.forEach((el, i) => {
      const hero = el === $('oplane');
      anims.push(el.animate([{ opacity: 1 }, { opacity: 0 }], { duration: hero ? 420 : 300, delay: i * 45, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' }));
      anims.push(el.animate([{ transform: 'none' }, { transform: hero ? HERO_FROM : 'translateY(' + (10 * u) + 'px)' }], { duration: hero ? 520 : 380, delay: i * 45, easing: 'cubic-bezier(0.55, 0, 0.75, 0.2)', fill: 'forwards' }));
    });
    setTimeout(() => {
      if (document.documentElement.classList.contains('boot-placed')) {
        try { sessionStorage.removeItem('pp-order'); } catch (e) {}
        location.replace(location.pathname); return;
      }
      // reset everything under the dark screen with no motion
      phone.classList.add('snap');
      phone.classList.remove('is-paid', 'is-pay', 'pay-done', 'pay-reveal', 'pay-out', 'is-placed', 'is-open', 'is-checkout', 'is-sizing', 'sz-show', 'has-bag', 'is-bagview', 'bag-swap', 'bag-enter');
      ship = 'std'; cart.classList.remove('one'); inBag = false; lines = []; picking = null; panel.style.height = '';
      updateCart(); clearTimeout(addedTimer); labKeep.classList.add('hide'); labAdded.classList.add('hide'); labAdd.classList.remove('hide');
      if (window.__carouselHome) window.__carouselHome();
      void phone.offsetHeight; phone.classList.remove('snap'); void phone.offsetHeight;
      state = 'product';
      phone.classList.remove('is-placed');             // the dark screen fades off
      setTimeout(() => { phone.classList.remove('is-leaving'); anims.forEach(a => a.cancel()); }, 700);
    }, 420 + (items.length - 1) * 45);
  });
  $('back').addEventListener('click', () => { if (state === 'sheet') closeSheet(); });


  // ---------- live text in NB Architekt (glyphs cut from the Figma file) ----------
  function T(str, st, cls){
    const f = NB[st === 'A' ? 'B' : st], s = String(str).toUpperCase();
    const ls = st === 'B' ? (document.documentElement.classList.contains('v2') ? 0.08 : 0.02) * f.h : 0, step = f.adv + ls;   // the small size is letter-spaced: +8% in v2 (11), +2% in v1
    const w = +(s.length * step - (s.length ? ls : 0)).toFixed(2);
    let p = '';
    for (let i = 0; i < s.length; i++) { const d = f.g[s[i]]; if (d) p += '<path transform="translate(' + (i * step).toFixed(3) + ' 0)" d="' + d + '"/>'; }
    return '<svg class="g ' + (cls || '') + '" data-fs="' + ({ A: 15, B: 12, C: 12 }[st] || '') + '" viewBox="0 ' + f.top + ' ' + w + ' ' + f.capH + '" style="width:calc(' + w + ' * var(--k' + st + '));height:calc(' + f.capH + ' * var(--k' + st + '))" fill="currentColor" aria-label="' + s + '">' + p + '</svg>';
  }
  (function setType(){
    const title = '<span class="tl">' + T('Predator® Precision', 'A') + T('David Beckham', 'A') + '</span>';
    document.querySelectorAll('.title, .bag-title').forEach(el => el.innerHTML = title);
    document.querySelector('.bag-title').insertAdjacentHTML('beforeend', '<div class="bthumb" id="bthumb"><img src="order-thumb.webp" alt="" decoding="async"></div>');
    document.querySelectorAll('.price').forEach(el => el.innerHTML = T('$290', 'A'));
    $('get').innerHTML = T('Get it now', 'A');
    $('dqlab').innerHTML = T('View on phone', 'B');
    $('qrpop').style.width = Math.max(56, Math.round($('dqlab').getBoundingClientRect().width) - 28) + 'px';   // narrower than its label, centred on it
    if (!$('dqlab').dataset.wired) {
      $('dqlab').dataset.wired = 1;
      const box = $('deskqr'), set = (on) => { box.classList.toggle('open', on); $('dqlab').setAttribute('aria-expanded', on); };
      $('dqlab').addEventListener('click', (e) => { e.stopPropagation(); set(!box.classList.contains('open')); });
      document.addEventListener('click', (e) => { if (!box.contains(e.target)) set(false); });
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
    }
    document.querySelector('.lab-co').innerHTML = T('Checkout', 'A');
    document.querySelector('.lab-add').innerHTML = T('Add to bag', 'A');
    const ad = document.querySelector('.lab-added .g.t'); if (ad) ad.outerHTML = T('Added to bag', 'A', 't');
  })();
  const ICON = {
    minus: '<svg viewBox="0 0 12 12"><path d="M1.5 6h9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    plus:  '<svg viewBox="0 0 12 12"><path d="M1.5 6h9M6 1.5v9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    trash: '<svg viewBox="0 0 12 12"><path d="M2 3.2h8M4.6 3.2V2h2.8v1.2M3.1 3.2l.5 6.8h4.8l.5-6.8" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    down:  '<svg viewBox="0 0 12 12"><path d="M2.5 4.5L6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
  };
  let bagFull = false;   // the full bag: the sheet grows to full height and lists everything

  // ---------- bag ----------
  const PRICE = 290;
  // the hypothetical: two other products were already in the bag before this page (placeholder pictures)
  const SVG_GUARD = '<svg viewBox="0 0 40 40"><path d="M12 6h16c2 0 3 1.5 3 3.5v15c0 6-5 10.5-11 10.5S9 30.5 9 24.5v-15C9 7.5 10 6 12 6z" fill="#1a1a1a"/><path d="M13 12h14" stroke="#e0e0e0" stroke-width="2" stroke-linecap="round"/></svg>';
  const SVG_SOCK = '<svg viewBox="0 0 40 40"><path d="M14 4h11v18l5 6c2 2.5.5 7-3.5 7H17c-3 0-4.5-2-4.5-4.5L14 24z" fill="#1a1a1a"/><path d="M14 9h11" stroke="#e0e0e0" stroke-width="2"/></svg>';
  const EXTRAS = [{ id: 'x0', name: 'Predator shin guards', sizes: ['XS', 'S', 'M', 'L', 'XL'], size: 'M', qty: 1, price: 45, art: SVG_GUARD }, { id: 'x1', name: 'Football socks, 3 pairs', sizes: ['S', 'M', 'L', 'XL'], size: 'L', qty: 1, price: 22, art: SVG_SOCK }];
  let multi = !!window.PP_MULTI;
  (function(){ const box = document.getElementById('devpick'); if (!box) return;
    const mark = () => box.querySelectorAll('button').forEach(b => { const on = (b.dataset.v === '3') === multi; b.classList.toggle('on', on); b.setAttribute('aria-checked', on); });
    box.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; e.stopPropagation(); multi = b.dataset.v === '3';
      try { sessionStorage.setItem('pp-bag', b.dataset.v); } catch (_) {} mark(); updateCart(); renderBag(); });
    mark(); })();
  const extrasTotal = () => multi ? EXTRAS.reduce((a, x) => a + x.qty * x.price, 0) : 0;
  const extrasCount = () => multi ? EXTRAS.reduce((a, x) => a + x.qty, 0) : 0;
  const isX = v => typeof v === 'string' && v[0] === 'x';
  const xItem = id => EXTRAS.find(x => x.id === id);   // picking an item already in the bag: 'x0', 'x1'
  const SIZES = ['7','7.5','8','8.5','9','9.5','10','10.5','11','11.5','12','12.5','13','13.5','14'];
  const WSIZES = SIZES.map(z => String(+z + 1));          // women's US runs one above men's
  const GLABEL = { M: "Men's", W: "Women's" };
  let pickG = 'M';
  const PROFILE = { size: '9', g: 'M' };                      // the shopper's saved size
  const isMine = (z, g) => z === PROFILE.size && (g || 'M') === PROFILE.g;
  const sizeLabel = (z, g) => (isMine(z, g) ? 'Your size · ' : '') + GLABEL[g || 'M'] + ' ' + z;
  let lineSeq = 0;
  let lines = [], picking = null, methodsOpen = false;  // the bag ends in two buttons; Checkout holds every other way to pay
  const panel = $('panel'), bag = $('bag');
  const total = () => lines.reduce((a, l) => a + l.qty * PRICE, 0) + extrasTotal();
  const count = () => lines.reduce((a, l) => a + l.qty, 0) + extrasCount();

  function updateCart(){
    const n = count(), n1 = cart.querySelector('.n1');
    if (n >= 1) { const tmp = document.createElement('div'); tmp.innerHTML = T(n > 99 ? '99+' : n, 'C', 'n1'); const fresh = tmp.firstChild; n1.replaceWith(fresh); if (n > 1) { cart.classList.remove('bump'); void cart.offsetWidth; cart.classList.add('bump'); setTimeout(() => cart.classList.remove('bump'), 520); } }
    cart.classList.toggle('one', n >= 1);
  }

  function gridSizes(){ if (isX(picking)) return xItem(picking).sizes; return pickG === 'W' ? WSIZES : SIZES; }
  function renderGrid(){
    const cur = isX(picking) ? xItem(picking).size : typeof picking === 'number' && lines[picking] && (lines[picking].g || 'M') === pickG ? lines[picking].size : null;
    $('grid').innerHTML = gridSizes().map(z => '<div class="cell' + (z === cur ? ' sel' : '') + '" data-size="' + z + '">' + T(z, 'A') + '</div>').join('');
  }
  // switching gender: the thumb slides, and the numbers change in a wave from top left, cells holding still
  function setGender(g){
    if (g === pickG) return;
    pickG = g; haptic([5]);
    $('gtog').classList.toggle('w', g === 'W');
    document.querySelectorAll('#gtog .gopt').forEach(o => o.setAttribute('aria-checked', o.dataset.g === g));
    const sizes = gridSizes(), cur = typeof picking === 'number' && (lines[picking].g || 'M') === g ? lines[picking].size : null;
    $('grid').querySelectorAll('.cell').forEach((c, i) => {
      const r = Math.floor(i / 4), k = i % 4, d = (r + k) * 34, z = sizes[i];
      const old = c.querySelector('.g');
      const out = old.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 140, delay: d, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' });
      out.onfinish = () => {
        c.dataset.size = z; c.classList.toggle('sel', z === cur); c.innerHTML = T(z, 'A');
        c.querySelector('.g').animate([{ opacity: 0, transform: 'translateY(3px)' }, { opacity: 1, transform: 'none' }], { duration: 300, easing: 'cubic-bezier(0.25, 0.9, 0.3, 1)' });
      };
    });
  }
  function renderBag(){
    const pk = $('picker'); if (pk.parentNode !== bag) bag.insertBefore(pk, $('others'));   // re-rendering a list must never take the size section with it
    // at quantity 1 the minus is a remove button: one control does both
    const stepper = q => '<div class="step"><i data-act="dec" aria-label="' + (q > 1 ? 'Decrease' : 'Remove') + '">' + ICON.minus + '</i><span class="n">' + T(q, 'A') + '</span><i data-act="inc" aria-label="Increase">' + ICON.plus + '</i></div>';
    const row = (attr, key, art, name, price, chip, editing, q) => '<div class="line" ' + attr + ' data-key="' + key + '"><div class="th">' + art + '</div><div class="tx">' +
      '<div class="nm"><div class="nmt">' + name + '</div><div class="pr">' + T('$' + price.toLocaleString('en-US'), 'A') + '</div></div>' +
      '<div class="ctl"><div class="szchip' + (editing ? ' editing' : '') + '" data-act="size">' + T(chip, 'B') + '</div>' + stepper(q) + '</div></div></div>';
    const BOOT_ART = '<img src="order-thumb.webp" alt="" decoding="async">', BOOT_NAME = T('Predator® Precision', 'B') + T('David Beckham', 'B');
    $('lines').innerHTML = lines.map((l, i) => '<div class="line" data-i="' + i + '" data-key="' + (l.id || (l.id = ++lineSeq)) + '">' +
      '<div class="szchip' + (picking === i ? ' editing' : '') + '" data-act="size">' + T(sizeLabel(l.size, l.g), 'B') + '</div>' + stepper(l.qty) + '</div>').join('');
    $('addsize').innerHTML = T('+ Add another size', 'B');
    $('addsize').classList.toggle('on', picking === 'new');
    $('pickhead').innerHTML = T(picking === 'new' ? 'Add a size' : 'Change size', 'B');
    $('genhead').innerHTML = T('Gender', 'B');
    document.querySelectorAll('#gtog .gopt').forEach(o => { o.innerHTML = T(GLABEL[o.dataset.g], 'A'); o.setAttribute('aria-checked', o.dataset.g === pickG); });
    $('gtog').classList.toggle('w', pickG === 'W');
    renderGrid();
    const others = multi && EXTRAS.length > 0; if (!others) bagFull = false;
    if (!$('bagpill')) $('baghead').innerHTML = T('Your bag', 'B') + '<div class="bagpill" id="bagpill" role="button"><span class="pl"></span><span class="ch">' + ICON.down + '</span></div>';
    const bp = $('bagpill'); bp.style.display = others ? '' : 'none'; bp.classList.toggle('full', bagFull);
    bp.setAttribute('aria-label', bagFull ? 'Show less' : 'Show everything in your bag'); bp.querySelector('.pl').innerHTML = T(count() + ' items', 'B');
    phone.classList.toggle('bag-full', bagFull);
    phone.classList.toggle('multi', multi);
    $('others').innerHTML = multi ? EXTRAS.map(x => row('data-x="' + x.id + '"', x.id, x.art, T(x.name, 'A'), x.qty * x.price, 'Size ' + x.size, picking === x.id, x.qty)).join('') : '';
    // the size section opens under the product being changed
    if (isX(picking)) { const r = $('others').querySelector('[data-x="' + picking + '"]'); if (r) r.after(pk); }
    else if (typeof picking === 'number') { const r = $('lines').querySelector('[data-i="' + picking + '"]'); if (r) r.after(pk); }
    pk.classList.toggle('nog', isX(picking));
    $('totL').innerHTML = T('Subtotal', 'A');
    $('totnote').innerHTML = T('Free shipping · tax at checkout', 'A');
    $('totR').innerHTML = T('$' + total().toLocaleString('en-US'), 'A');
    $('methods').innerHTML = ['Credit or debit card', 'Shop Pay', 'PayPal', 'Afterpay'].map(m => '<div class="m" data-method="' + m + '">' + T(m, 'A') + '</div>').join('') + '<div class="pad"></div>';
    if (!$('more').dataset.built) {
      $('more').dataset.built = '1';
      $('more').innerHTML = '<div class="lab lab-a2 hide"><svg class="g check done" viewBox="19 477 11.4 8.9" aria-hidden="true"><path d="M20 481.707L23 484.707L29 478.207" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" stroke="currentColor" fill="none"/></svg>' + T('Added to bag', 'A', 't') + '</div><div class="lab lab-c2">' + T('Checkout', 'A') + '</div>';
    }
    phone.classList.toggle('methods-open', methodsOpen);
    phone.classList.toggle('is-picking', picking !== null);
    sizeDrawers();
  }
  { const tc = document.querySelector('meta[name=theme-color]'), sync = () => { const c = phone.classList, white = c.contains('to-white') || c.contains('is-placed'), dark = !white && (c.contains('is-pay') || c.contains('pay-out')), on = !white && !dark && c.contains('is-checkout');
      document.documentElement.classList.toggle('ck-dark', on); if (tc) tc.content = on ? '#0f0f0f' : '#ffffff'; };
    new MutationObserver(sync).observe(phone, { attributes: true, attributeFilter: ['class'] }); }
  phone.addEventListener('scroll', () => { if (phone.scrollTop || phone.scrollLeft) { phone.scrollTop = 0; phone.scrollLeft = 0; } });
  panel.addEventListener('scroll', () => { if (panel.scrollTop) panel.scrollTop = 0; });   // older Safari without overflow: clip
  const FIT_MAX = 84;   // how much the bag can tighten, in layout units (see --fit in the styles)
  function envPx(side){ const k = 'probe' + side; let d = envPx[k];
    if (!d) { d = envPx[k] = document.createElement('div'); Object.assign(d.style, { position: 'fixed', top: '0', left: '0', width: '1px', height: 'env(safe-area-inset-' + side + ')', visibility: 'hidden', pointerEvents: 'none' }); document.body.appendChild(d); }
    return d.getBoundingClientRect().height; }
  const satPx = () => envPx('top');
  const panelSab = () => { const v = getComputedStyle(document.documentElement).getPropertyValue('--sab').trim(); return /^[\d.]+px$/.test(v) ? parseFloat(v) : envPx('bottom'); };
  function sizeDrawers(){
    const pk = $('picker'), me = $('methods');
    // max-height a pixel above the content so the drawer takes its exact (fractional) height
    pk.style.maxHeight = picking !== null ? (pk.scrollHeight + 1) + 'px' : '0px';
    const showM = methodsOpen && picking === null;          // the size grid and the payment list take turns
    me.style.maxHeight = showM ? (me.scrollHeight + 1) + 'px' : '0px';
    const ot = $('others'), showO = () => { ot.style.maxHeight = multi && bagFull && (picking === null || isX(picking)) ? (ot.scrollHeight + 1) + 'px' : '0px'; }; showO();
    // panel height = the bag's exact height (drawers resize at once; morphBag animates the move)
    const u = phone.getBoundingClientRect().width / 402, bb = bag.querySelector('.bbtns');
    const measure = () => bag.getBoundingClientRect().height - bb.getBoundingClientRect().height + (methodsOpen ? 48 : 104) * u;
    // the sheet's top must stay clear of the status bar: if it would not, the size section and the bag's top padding tighten
    phone.style.setProperty('--fit', '0'); $('bfill').style.height = '0px';   // measure the content alone, then fill
    pk.style.maxHeight = picking !== null ? (pk.scrollHeight + 1) + 'px' : '0px'; showO();
    let target = measure();
    const room = phone.getBoundingClientRect().height - satPx() - 12 * u - panelSab();
    if (target > room) {
      const f = Math.min(1, (target - room) / (FIT_MAX * u));
      phone.style.setProperty('--fit', f.toFixed(4));
      pk.style.maxHeight = picking !== null ? (pk.scrollHeight + 1) + 'px' : '0px'; showO();
      target = measure();
    }
    const fill = $('bfill');
    if (bagFull && target < room) { fill.style.height = (room - target).toFixed(2) + 'px'; target = room; }   // full height: the list stays at the top, the totals at the bottom
    if (phone.classList.contains('is-open') && phone.classList.contains('is-bagview')) panel.style.height = 'calc(' + target.toFixed(2) + 'px + var(--sab))';
    panel.scrollTop = 0;   // a clipped sheet must never be scrolled by the browser
  }

  function openBag(){
    picking = null; bagFull = multi && EXTRAS.length > 0;   // View bag asks for the whole bag: open it full when there's more than this boot
    phone.classList.add('is-bagview');
    renderBag();
    void panel.offsetHeight;                       // commit the hidden starting state so the build plays
    phone.classList.add('is-open'); state = 'sheet'; haptic([6]);
    sizeDrawers();
  }
  function closeBagView(){
    bagFull = false;
    panel.style.height = '';
    picking = null; 
    setTimeout(() => { if (!phone.classList.contains('is-open')) phone.classList.remove('is-bagview'); }, 640);
  }
  function emptied(){
    inBag = false; lines = []; updateCart(); cart.classList.remove('one');
    phone.classList.remove('has-bag'); closeSheet(); resetAdd();
  }


  // ---------- cart choreography: every change to the bag is measured, applied, then animated ----------
  let EASE_SHEET = window.PP_SHEET.ease, SHEET_MS = window.PP_SHEET.ms; const EASE_FADE = 'cubic-bezier(0.45, 0, 0.2, 1)', EASE_MOVE = 'cubic-bezier(0.25, 0.9, 0.3, 1)';
  // THE REVEAL RULE, taken from the Get it now sheet: content arrives in reading order, each item starting
  // 40ms after the one before, so the timelines overlap heavily. Every item rises 10 on the move curve (720ms)
  // while it fades on the fade curve (500ms). The sheet itself always moves on the sheet curve (620ms).
  const RV = { start: 160, step: 40, rise: 10, fade: 500, move: 720 };
  function reveal(list, start = RV.start, step = RV.step){
    const u = phone.getBoundingClientRect().width / 402, out = [];
    list.forEach((item, i) => {
      const [el, o, d] = Array.isArray(item) ? item : [item, null, null];
      if (!el) return;
      const delay = d != null ? d : start + i * step, to = o != null ? o : +getComputedStyle(el).opacity || 1;
      out.push(el.animate([{ opacity: 0 }, { opacity: to }], { duration: RV.fade, delay, easing: EASE_FADE, fill: 'backwards' }));
      out.push(el.animate([{ transform: 'translateY(' + (RV.rise * u) + 'px)' }, { transform: 'none' }], { duration: RV.move, delay, easing: EASE_MOVE, fill: 'backwards' }));
    });
    return out;
  }
  // a grid follows the same rule, in reading order along its diagonals (upper left to lower right)
  function revealGrid(cells, start){
    return reveal([...cells].map((el, i) => [el, 1, start + (Math.floor(i / 4) + i % 4) * 30]));
  }
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function bagParts(){                       // everything in the bag that can move, keyed so it can be found again after a re-render
    const m = new Map();
    bag.querySelectorAll('.bag-title, #baghead, #addsize, .rule, .total, #totnote, .bbtns').forEach(el => m.set(el.id || el.classList[0], el));
    bag.querySelectorAll('.line').forEach(el => m.set('line|' + el.dataset.key, el));
    return m;
  }
  // measure leaving elements before the change; copies are made afterwards, and only for what actually left
  function snapEls(els){ return els.filter(Boolean).map(el => ({ el: el.cloneNode(true), r: el.getBoundingClientRect(), op: getComputedStyle(el).opacity })); }   // copied now, before the bag re-renders
  function ghosts(snaps){
    const br = bag.getBoundingClientRect();
    return snaps.map(({ el, r, op }) => {
      const g = el;
      Object.assign(g.style, { position: 'absolute', left: (r.left - br.left) + 'px', width: r.width + 'px', height: r.height + 'px', top: 'auto',
        bottom: (br.bottom - r.bottom) + 'px', margin: '0', pointerEvents: 'none', opacity: op, transform: 'none' });
      g.removeAttribute('id'); g.querySelectorAll('[id]').forEach(n => n.removeAttribute('id'));
      g.classList.add('ghost'); bag.appendChild(g); return g;
    });
  }
  const after = (a, fn) => { a.onfinish = fn; a.oncancel = fn; };
  function morphBag(change){
    if (reduceMotion || !phone.classList.contains('is-bagview')) { change(); return; }
    bag.querySelectorAll('.ghost').forEach(g => g.remove());
    const u = phone.getBoundingClientRect().width / 402;
    const before = new Map(); bagParts().forEach((el, k) => before.set(k, el.getBoundingClientRect().top));
    const hadMethods = $('methods').offsetHeight > 0, hadPicker = $('picker').offsetHeight > 0;
    const rowSnaps = hadMethods ? snapEls([...$('methods').querySelectorAll('.lbl, .m')]) : [];
    const pickSnap = hadPicker ? snapEls([$('picker')]) : [];
    const hadOthers = $('others').offsetHeight > 0, othSnap = hadOthers ? snapEls([$('others')]) : [];
    const keyOf = el => !el ? null : el.classList.contains('line') ? 'line|' + el.dataset.key : el.id || el.classList[0];
    const pkPrev0 = keyOf($('picker').previousElementSibling), pkNext0 = keyOf($('picker').nextElementSibling);
    const pr0 = panel.getBoundingClientRect(), panelH0 = pr0.height, P0 = pr0.top;
    cancelAnimationFrame(morphBag.raf); bag.querySelectorAll('.line, .bag > *, #lines .szchip').forEach(el => { el.style.translate = ''; el.style.clipPath = ''; });
    const th = $('bthumb'); th.style.opacity = th.style.transform = '';
    // the full bag moves the boot's title and size pills sideways: note where they sit across before the change
    const wasFull = bagFull, xOf = el => el.getBoundingClientRect().left;
    const x0 = new Map([['title', xOf(bag.querySelector('.bag-title'))]]); $('lines').querySelectorAll('.line').forEach(l => x0.set(l.dataset.key, xOf(l.querySelector('.szchip'))));
    const lineSnaps = new Map(); bag.querySelectorAll('.line').forEach(el => lineSnaps.set('line|' + el.dataset.key, snapEls([el])[0]));
    change();                                  // new layout lands at once; the panel height eases via CSS
    const parts = bagParts();
    const hasMethods = $('methods').offsetHeight > 0, hasPicker = $('picker').offsetHeight > 0;
    const closingGrid = hadPicker && !hasPicker, openingGrid = !hadPicker && hasPicker;
    const hasOthers = $('others').offsetHeight > 0, closingOth = hadOthers && !hasOthers, openingOth = !hadOthers && hasOthers;
    const hold = 0;                            // nothing waits: every piece moves with the sheet's edge, on its curve
    // THE EDGE IS THE ONE CLOCK (motion-principles.md, rule 2). Where will the top edge land? The bottom is fixed, so from the new height.
    const hm = /calc\(([\d.]+)px/.exec(panel.style.height || ''), H1 = hm ? +hm[1] + panelSab() : panelH0, Pf = P0 - (H1 - panelH0);
    const edgeMoves = Math.abs(Pf - P0) > 0.5;
    const edgeP = () => edgeMoves ? Math.min(1, Math.max(0, (P0 - panel.getBoundingClientRect().top) / (P0 - Pf))) : 1;
    const ridersT = [];                        // [el, dy, extra(p)] placed from the edge every frame
    const xOff = new Map();                    // and how far across each of them still has to travel    const tot = bag.querySelector('.total'), travel = tot.getBoundingClientRect().top - before.get('total');   // + when the total moves down
    // measure every part's new place BEFORE animating any of them: a part already moving reads as its old place
    const now = new Map(); parts.forEach((el, k) => now.set(k, el.getBoundingClientRect().top));
    parts.forEach((el, k) => {
      if ((closingOth || openingOth) && $('others').contains(el)) return;
      const nowTop = now.get(k);
      if (before.has(k)) {
        const dy = before.get(k) - nowTop;
        if (Math.abs(dy) > 0.5) { if (edgeMoves) ridersT.push([el, dy]); else el.animate([{ transform: 'translateY(' + dy + 'px)' }, { transform: 'none' }], { duration: SHEET_MS, delay: hold, easing: EASE_SHEET, fill: 'backwards' }); }
      } else if (el.classList.contains('line')) {   // a new line opens out from between its neighbours, riding with the row below it
        let below = el.nextElementSibling;
        while (below && !before.has('line|' + below.dataset.key)) below = below.nextElementSibling;
        const ref = below ? 'line|' + below.dataset.key : 'addsize';
        const dyBelow = before.get(ref) - now.get(ref);
        // it rides down with the same momentum as everything above it, fading in as it travels
        if (edgeMoves) ridersT.push([el, dyBelow]); else el.animate([{ transform: 'translateY(' + dyBelow + 'px)' }, { transform: 'none' }], { duration: SHEET_MS, delay: hold, easing: EASE_SHEET, fill: 'backwards' });
        el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 500, delay: hold + 60, easing: EASE_FADE, fill: 'backwards' });
      }
    });
    // a removed line fades where it was while the rest close over it
    lineSnaps.forEach((snap, k) => { if (!parts.has(k)) ghosts([snap]).forEach(g => after(g.animate([{ opacity: +snap.op }, { opacity: 0 }], { duration: 240, easing: EASE_FADE, fill: 'forwards' }), () => g.remove())); });
    // payment rows leaving: the total pushes them down; they dissolve top first, timings overlapping
    if (hadMethods && !hasMethods) ghosts(rowSnaps).forEach((g, i) => {
      const push = Math.max(0, travel) + 10 * u;
      g.animate([{ transform: 'none' }, { transform: 'translateY(' + push + 'px)' }], { duration: SHEET_MS, easing: EASE_SHEET, fill: 'forwards' });
      after(g.animate([{ opacity: +g.style.opacity }, { opacity: 0 }], { duration: 300, delay: 20 + i * 70, easing: EASE_FADE, fill: 'forwards' }), () => g.remove());
    });
    if (closingGrid) {
      // the size section leaves as ONE piece: down and out, welded under the group above it, sliding behind the hairline
      const [g] = ghosts(pickSnap), h = pickSnap[0].r.height, gb = pickSnap[0].r.bottom;
      const moved = (now.get(pkPrev0) ?? 0) - (before.get(pkPrev0) ?? 0);   // how far the piece above it travels in all
      const belowEl = pkNext0 && pkNext0.startsWith('line|') ? parts.get(pkNext0) : null;
      const hair = () => (belowEl || bag.querySelector(':scope > .rule')).getBoundingClientRect().top;
      if (edgeMoves) ridersT.push([g, 0, p => { const t = moved * p; g.style.translate = '0 ' + t.toFixed(2) + 'px';
        g.style.clipPath = 'inset(0 0 ' + Math.max(0, gb + t - hair()).toFixed(2) + 'px 0)'; g.style.opacity = Math.max(0, 1 - p / 0.55).toFixed(3); if (p >= 1) g.remove(); }]);
      else g.remove();
    }
    // payment rows arriving: they rise with the total and resolve top first
    if (!hadMethods && hasMethods) {
      const lift = Math.max(0, -travel) + 10 * u;
      $('methods').querySelectorAll('.lbl, .m').forEach((el, i) => {
        el.animate([{ transform: 'translateY(' + lift + 'px)' }, { transform: 'none' }], { duration: SHEET_MS, delay: hold, easing: EASE_SHEET, fill: 'backwards' });
        el.animate([{ opacity: 0 }, { opacity: getComputedStyle(el).opacity }], { duration: 380, delay: hold + 90 + i * 70, easing: EASE_FADE, fill: 'backwards' });
      });
    }
    if (openingGrid) {
      // the size section arrives as ONE piece: up and in, welded under the group above it, rising from behind the hairline
      const pk = $('picker'), pb = pk.getBoundingClientRect().bottom, pkPrev = keyOf(pk.previousElementSibling), dyA = (before.get(pkPrev) ?? now.get(pkPrev)) - now.get(pkPrev);
      const nx = pk.nextElementSibling, hair = (nx && nx.offsetHeight ? nx : bag.querySelector(':scope > .rule')).getBoundingClientRect().top;
      if (edgeMoves) ridersT.push([pk, 0, p => { const t = dyA * (1 - p); pk.style.translate = '0 ' + t.toFixed(2) + 'px';
        pk.style.clipPath = p >= 1 ? '' : 'inset(0 0 ' + Math.max(0, pb + t - hair).toFixed(2) + 'px 0)'; }]);
      // inside it, Gender, the toggle, then Add a size, in reading order; then the cells wave in from top left
      reveal([[$('picker').querySelector('.prule'), 1], [$('genhead'), .5], [$('gtog'), 1], [$('pickhead'), .5]], 80);
      revealGrid($('grid').querySelectorAll('.cell'), 240);
    }
    // the other items are welded under the product above them: they ride with it, and show only above the hairline
    const lastKey = keyOf([...$('lines').querySelectorAll('.line')].pop()), aboveMoved = (now.get(lastKey) ?? 0) - (before.get(lastKey) ?? 0);
    const hairTop = () => bag.querySelector(':scope > .rule').getBoundingClientRect().top;
    if (closingOth) {
      // down and out: they ride down with the product above and slide behind the hairline, fading as they go
      const [g] = ghosts(othSnap), gb = othSnap[0].r.bottom;
      if (edgeMoves) ridersT.push([g, 0, p => { const t = aboveMoved * p; g.style.translate = '0 ' + t.toFixed(2) + 'px';
        g.style.clipPath = 'inset(0 0 ' + Math.max(0, gb + t - hairTop()).toFixed(2) + 'px 0)'; g.style.opacity = Math.max(0, 1 - p / 0.6).toFixed(3); if (p >= 1) g.remove(); }]);
      else g.remove();
    }
    if (openingOth) {
      // up and in: they rise welded under the product above, out from behind the hairline, each row resolving in reading order
      const ot = $('others'), ob = ot.getBoundingClientRect().bottom, hair = hairTop();
      if (edgeMoves) ridersT.push([ot, 0, p => { const t = -aboveMoved * (1 - p); ot.style.translate = '0 ' + t.toFixed(2) + 'px';
        ot.style.clipPath = p >= 1 ? '' : 'inset(0 0 ' + Math.max(0, ob + t - hair).toFixed(2) + 'px 0)'; }]);
      reveal([...ot.querySelectorAll('.line')], 80, 60);
    }
    if (wasFull !== bagFull && edgeMoves) {
      // the title and size pills step across on the same clock as the edge, and the picture comes in from the left as they go
      const bt = bag.querySelector('.bag-title'), dxT = x0.get('title') - xOf(bt);
      if (Math.abs(dxT) > 0.5) { xOff.set(bt, dxT); if (!ridersT.some(r => r[0] === bt)) ridersT.push([bt, 0]); }
      $('lines').querySelectorAll('.line').forEach(l => { const c = l.querySelector('.szchip'), dx = (x0.get(l.dataset.key) ?? xOf(c)) - xOf(c); if (Math.abs(dx) > 0.5) { xOff.set(c, dx); ridersT.push([c, 0]); } });
      const opening = bagFull;
      ridersT.push([th, 0, p => { const v = opening ? p : 1 - p, done = p >= 1;
        th.style.opacity = done ? '' : Math.min(1, Math.max(0, (v - 0.15) / 0.7)).toFixed(3); th.style.transform = done ? '' : 'scale(' + (0.9 + 0.1 * v).toFixed(4) + ')'; }]);
    }
    if (ridersT.length) {
      const t0 = performance.now();
      const ride = () => {
        const p = edgeP(), done = p >= 1 || performance.now() - t0 > SHEET_MS + 400;
        ridersT.forEach(([el, dy, fn]) => { if (fn) fn(done ? 1 : p); else el.style.translate = done ? '' : ((xOff.get(el) || 0) * (1 - p)).toFixed(2) + 'px ' + (dy * (1 - p)).toFixed(2) + 'px'; });
        if (!done) morphBag.raf = requestAnimationFrame(ride);
      };
      ride();
    }
  }

  // a swipe down on the full bag takes it back to the short sheet, as an iPhone sheet would
  { let y0 = null;
    bag.addEventListener('touchstart', e => { y0 = bagFull && !e.target.closest('.cell, .gtog') ? e.touches[0].clientY : null; }, { passive: true });
    bag.addEventListener('touchmove', e => { if (y0 !== null && e.touches[0].clientY - y0 > 56) { y0 = null; haptic([6]); morphBag(() => { bagFull = false; picking = null; renderBag(); }); } }, { passive: true });
    bag.addEventListener('touchend', () => { y0 = null; }, { passive: true }); }
  bag.addEventListener('click', (e) => {
    e.stopPropagation();
    const t = e.target.closest('[data-act],[data-size],[data-method],[data-g],#addsize,#bagpill,#more');
    if (!t) return;
    if (t.id === 'bagpill') { haptic([6]); morphBag(() => { bagFull = !bagFull; picking = null; renderBag(); }); return; }
    if (t.id === 'addsize') { morphBag(() => { picking = picking === 'new' ? null : 'new'; if (picking === 'new') pickG = (lines[lines.length - 1] || {}).g || 'M'; renderBag(); }); return; }
    if (t.dataset.g) { setGender(t.dataset.g); return; }
    if (t.id === 'more') { openCheckout('Credit or debit card'); return; }
    if (t.dataset.method) { checkoutWith(t.dataset.method); return; }
    if (t.dataset.size) {
      const z = t.dataset.size;
      if (picking === 'new') {
        const hit = lines.find(l => l.size === z && (l.g || 'M') === pickG); if (hit) hit.qty++; else lines.push({ size: z, g: pickG, qty: 1 });
      } else if (isX(picking)) {
        xItem(picking).size = z;
      } else if (typeof picking === 'number') {
        const line = lines[picking], other = lines.find((l, k) => l.size === z && (l.g || 'M') === pickG && k !== picking);
        if (other) { other.qty += line.qty; lines.splice(picking, 1); } else { line.size = z; line.g = pickG; }
      }
      haptic([6]); morphBag(() => { picking = null; updateCart(); renderBag(); }); return;
    }
    const xr = t.closest('.line') && t.closest('.line').dataset.x;
    if (xr) {                                  // a product that was already in the bag
      const x = xItem(xr), act = t.dataset.act;
      if (act === 'size') { const to = picking === null ? xr : null; morphBag(() => { picking = to; renderBag(); }); return; }
      if (act === 'inc') { x.qty = Math.min(9, x.qty + 1); haptic([4]); updateCart(); renderBag(); return; }
      if (act === 'dec') { haptic([4]); if (x.qty > 1) { x.qty--; updateCart(); renderBag(); } else morphBag(() => { EXTRAS.splice(EXTRAS.indexOf(x), 1); if (picking === xr) picking = null; updateCart(); renderBag(); }); return; }
      return;
    }
    const i = +t.closest('.line').dataset.i, act = t.dataset.act;
    if (act === 'dec' && lines[i].qty === 1 && lines.length === 1) { lines.splice(i, 1); emptied(); return; }
    const removing = act === 'dec' && lines[i].qty === 1;
    if (act === 'inc') { lines[i].qty = Math.min(9, lines[i].qty + 1); haptic([4]); }
    if (act === 'dec') {
      if (lines[i].qty > 1) lines[i].qty--;
      else { lines.splice(i, 1); if (!lines.length) { emptied(); return; } }
      haptic([4]);
    }
    if (act === 'size') { picking = picking === i || picking !== null ? null : i; if (picking === i) pickG = lines[i].g || 'M'; }
    if (act === 'size' || removing) morphBag(() => { updateCart(); renderBag(); });
    else { updateCart(); renderBag(); }
  });
  // ---------- size chip: change size from the Get it now sheet ----------
  let size = '9', sizeG = 'M', szViewG = 'M';
  function renderChip(){ $('chip').innerHTML = T(sizeLabel(size, sizeG), 'B'); }
  // Your size · Men's 9 tightens to Men's 9, the bag's label for the same pair, lined up with the bag chip's 14 inset
  let chipAnims = [];
  function condenseChip(){
    const u = phone.getBoundingClientRect().width / 402, chip = $('chip'), pre = chip.querySelector('.cp-pre'), val = chip.querySelector('.cp-val');
    const c = chip.getBoundingClientRect(), v = val.getBoundingClientRect();
    const dx = (c.left + 14 * u) - v.left, w = v.width + 28 * u;
    const o = { duration: 460, delay: 110, easing: 'cubic-bezier(0.32, 0.72, 0, 1)', fill: 'both' };   // Your size clears before Men's 9 slides over
    chipAnims = [
      pre.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 150, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' }),
      val.animate([{ transform: 'none' }, { transform: 'translateX(' + dx + 'px)' }], o),
      chip.animate([{ width: c.width + 'px' }, { width: w + 'px' }], o)
    ];
  }
  function resetChip(){ chipAnims.forEach(a => a.cancel()); chipAnims = []; }
  function renderSizer(){
    $('szgenhead').innerHTML = T('Gender', 'B');
    $('szhead').innerHTML = T('Your size', 'B');
    document.querySelectorAll('#szgtog .gopt').forEach(o => { o.innerHTML = T(GLABEL[o.dataset.g], 'A'); o.setAttribute('aria-checked', o.dataset.g === szViewG); });
    $('szgtog').classList.toggle('w', szViewG === 'W');
    const list = szViewG === 'W' ? WSIZES : SIZES;
    $('szgrid').innerHTML = list.map(z => '<div class="cell' + (z === size && szViewG === sizeG ? ' sel' : '') + '" data-size="' + z + '">' + T(z, 'A') + '</div>').join('');
  }
  renderChip(); renderSizer();
  // the size picker opens and closes with the same choreography as the bag's
  const EF = 'cubic-bezier(0.45, 0, 0.2, 1)', EM = 'cubic-bezier(0.25, 0.9, 0.3, 1)';
  let szAnims = [], szTimers = [];
  const szClear = () => { szAnims.forEach(a => a.cancel()); szAnims = []; szTimers.forEach(clearTimeout); szTimers = []; };
  function openSizer(){
    szClear(); szViewG = sizeG; renderSizer();
    const u = phone.getBoundingClientRect().width / 402;
    phone.classList.add('is-sizing', 'sz-show'); haptic([5]);
    szAnims.push(...reveal([[$('sizer').querySelector('.prule'), 1], [$('szgenhead'), .5], [$('szgtog'), 1], [$('szhead'), .5]], 80));
    szAnims.push(...revealGrid($('szgrid').querySelectorAll('.cell'), 240));
  }
  function closeSizer(){
    if (!phone.classList.contains('sz-show')) return;
    szClear();
    const u = phone.getBoundingClientRect().width / 402, cells = [...$('szgrid').querySelectorAll('.cell')], rows = Math.ceil(cells.length / 4);
    cells.forEach((el, i) => { const r = Math.floor(i / 4), c = i % 4;
      szAnims.push(el.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translate(' + (-4 * u) + 'px,' + (-6 * u) + 'px) scale(.96)' }], { duration: 220, delay: ((rows - 1 - r) + (3 - c)) * 16, easing: EF, fill: 'forwards' })); });   // quick, overlapping the sheet's move (as it does opening)
    [[$('szhead'), .5, 40], [$('szgtog'), 1, 70], [$('szgenhead'), .5, 100]].forEach(([el, o, d]) =>
      szAnims.push(el.animate([{ opacity: o, transform: 'none' }, { opacity: 0, transform: 'translateY(' + (6 * u) + 'px)' }], { duration: 240, delay: d, easing: EF, fill: 'forwards' })));
    szTimers.push(setTimeout(() => { phone.classList.add('sz-closing'); phone.classList.remove('is-sizing'); }, 60));    // the sheet starts down almost at once, under the fades
    szTimers.push(setTimeout(() => phone.classList.remove('sz-closing'), 60 + 680));    // only for the close itself
    szTimers.push(setTimeout(() => { phone.classList.remove('sz-show'); szClear(); }, 700));
  }
  function szSetGender(g){
    if (g === szViewG) return;
    szViewG = g; haptic([5]);
    $('szgtog').classList.toggle('w', g === 'W');
    document.querySelectorAll('#szgtog .gopt').forEach(o => o.setAttribute('aria-checked', o.dataset.g === g));
    const list = g === 'W' ? WSIZES : SIZES;
    $('szgrid').querySelectorAll('.cell').forEach((c, i) => {
      const r = Math.floor(i / 4), k = i % 4, z = list[i];
      const out = c.querySelector('.g').animate([{ opacity: 1 }, { opacity: 0 }], { duration: 140, delay: (r + k) * 34, easing: EF, fill: 'forwards' });
      out.onfinish = () => { c.dataset.size = z; c.classList.toggle('sel', z === size && g === sizeG); c.innerHTML = T(z, 'A');
        c.querySelector('.g').animate([{ opacity: 0, transform: 'translateY(3px)' }, { opacity: 1, transform: 'none' }], { duration: 300, easing: EM }); };
    });
  }
  $('chip').addEventListener('click', (e) => {
    e.stopPropagation();
    if (state !== 'sheet' || phone.classList.contains('is-bagview')) return;
    if (phone.classList.contains('is-sizing')) closeSizer(); else openSizer();
  });
  $('sizer').addEventListener('click', (e) => {
    e.stopPropagation();
    const g = e.target.closest('[data-g]'); if (g) { szSetGender(g.dataset.g); return; }
    const c = e.target.closest('.cell'); if (!c || !phone.classList.contains('is-sizing')) return;
    size = c.dataset.size; sizeG = szViewG;
    $('szgrid').querySelectorAll('.cell').forEach(el => el.classList.toggle('sel', el === c));
    renderChip(); haptic([6]);
    szTimers.push(setTimeout(closeSizer, 180));
  });

  // primary buttons: Buy with Apple Pay
  $('applepay').innerHTML = T('Buy with Apple Pay', 'A');
  $('bagpay').innerHTML = T('Buy with Apple Pay', 'A');
  // the third state of the add button reads View bag
  labKeep.innerHTML = T('View bag', 'A');
  document.querySelector('.panel .lab-co').innerHTML = T('View bag', 'A');

  // turn the open Get it now sheet into the checkout view, payment options showing

  // Add to bag: one continuous move. The sheet grows into the bag while its title and chip ride the top edge
  // (the chip tightening to Men's 9), Buy with Apple Pay slides down into the place Add to bag held, Added to bag
  // fades, and the bag's contents cascade in top first, the same way the size cells do.
  function carryToBag(){
    if (state !== 'sheet' || phone.classList.contains('is-bagview')) return;
    const u = phone.getBoundingClientRect().width / 402;
    // one curve for the whole carry: the edge, the title and the chip accelerate gently together and share a long, soft landing
    const EASE_C = EASE_SHEET, DUR_C = SHEET_MS, EASE_F = 'cubic-bezier(0.45, 0, 0.2, 1)', EASE_M = 'cubic-bezier(0.25, 0.9, 0.3, 1)';
    const top0 = panel.getBoundingClientRect().top;
    haptic([6]);
    picking = null; methodsOpen = false; bagFull = false;
    phone.classList.add('bag-carry', 'is-bagview');
    renderBag();
    sizeDrawers();                                          // the sheet starts growing now, on the sheet curve
    const dTop = bag.getBoundingClientRect().top - top0;    // how far the top edge will travel (negative: up)
    // the bag holds its title lower, under Your bag: the sheet's title and chip glide down to meet it as they ride the edge
    const sT = document.querySelector('.panel .title').getBoundingClientRect().top - top0, bT = bag.querySelector('.bag-title').getBoundingClientRect().top - bag.getBoundingClientRect().top;
    const drop = bT - sT;
    // the chip sits closer under the title in the bag, so it measures its own landing
    const sC = $('chip').getBoundingClientRect().top - top0, bC = bag.querySelector('.line .szchip').getBoundingClientRect().top - bag.getBoundingClientRect().top;
    // Your bag, the name and the size pill travel as one welded piece, and that piece is tied to the sheet's edge: every
    // frame reads where the edge really is and places all three from that one number. Nothing runs on a clock of its own, so
    // nothing can fall a frame behind the edge and hop (on iPhone the edge's height and a separate animation drift apart).
    const sTitle = document.querySelector('.panel .title'), sChip = $('chip'), head = $('baghead');
    const dChip = bC - sC, edgeEnd = top0 + dTop, span = top0 - edgeEnd || 1;
    // WELDED GROUPS (see motion-principles.md). The bag sits still, anchored to the bottom, so every part's resting place is read once.
    // Blue: Your bag, the name, the size row and Add another size are one piece riding the title and chip, invisible or not.
    // Red: the hairline, Subtotal and its note are one piece that rises out from behind the buttons on the edge's curve.
    const bTitle = bag.querySelector('.bag-title'), linesEl = $('lines'), addEl = $('addsize'), stepEl = bag.querySelector('.line .step');
    const titleNat = bTitle.getBoundingClientRect().top, chipNat = bag.querySelector('.line .szchip').getBoundingClientRect().top;
    const red = [...bag.querySelectorAll(':scope > #others, :scope > .rule, :scope > .total, :scope > #totnote')].filter(el => el.offsetHeight > 0);
    const bbTop = bag.querySelector('.bbtns').getBoundingClientRect().top;
    const redNat = red.map(el => el.getBoundingClientRect()), redRise = bbTop - redNat[0].top;   // far enough to start fully behind the buttons
    const blue = [head, linesEl, addEl];
    [...blue, ...red, stepEl].forEach(el => { el.style.transition = 'none'; });
    head.style.opacity = '0'; stepEl.style.opacity = '0'; addEl.style.opacity = '0'; red.forEach(el => { el.style.opacity = '0'; });
    const clamp = v => Math.min(1, Math.max(0, v));
    const weld = () => {
      if (!phone.classList.contains('bag-carry')) return;
      const p = clamp((top0 - panel.getBoundingClientRect().top) / span);   // the edge's own progress, 0 to 1: the one clock for everything
      sTitle.style.translate = '0 ' + (drop * p).toFixed(2) + 'px';
      sChip.style.translate = '0 ' + (dChip * p).toFixed(2) + 'px';
      const tT = sTitle.getBoundingClientRect().top - titleNat, tC = sChip.getBoundingClientRect().top - chipNat;
      head.style.translate = '0 ' + tT.toFixed(2) + 'px';   // Your bag and the picture ride the name
      linesEl.style.translate = addEl.style.translate = '0 ' + tC.toFixed(2) + 'px';   // the size row and Add another size ride the pill
      head.style.opacity = clamp((p - 0.3) / 0.5).toFixed(3);
      stepEl.style.opacity = clamp((p - 0.3) / 0.5).toFixed(3);
      addEl.style.opacity = (0.5 * clamp((p - 0.4) / 0.5)).toFixed(3);
      const tR = redRise * (1 - p);
      red.forEach((el, i) => {
        el.style.translate = '0 ' + tR.toFixed(2) + 'px';
        el.style.clipPath = 'inset(0 0 ' + Math.max(0, redNat[i].bottom + tR - bbTop).toFixed(2) + 'px 0)';   // nothing shows below the buttons' top
        el.style.opacity = clamp((p - 0.2) / 0.55).toFixed(3);
      });
      requestAnimationFrame(weld);
    };
    weld();
    // the bag's buttons take over at once: the same two buttons, in the same place, pinned to the bottom of the screen
    const a2 = $('more').querySelector('.lab-a2'), c2 = $('more').querySelector('.lab-c2');
    a2.classList.add('snapnow'); c2.classList.add('snapnow'); a2.classList.remove('hide'); c2.classList.add('hide'); void a2.offsetWidth;
    a2.classList.remove('snapnow'); c2.classList.remove('snapnow');
    setTimeout(() => { a2.classList.add('hide'); c2.classList.remove('hide'); }, 200);   // the label changes; the button stays
    // everything new cascades in, top first
    // Your bag sits right under the moving edge, so it only fades: any rise there would fight the edge's landing
    // everything new arrives by the reveal rule, in reading order (the title and chip are already riding in)
    reveal([...bag.querySelectorAll('.line:not(:first-child) .szchip')]);   // everything else is welded above
    // the top edge has landed: the bag's own title and chip take over in exactly the same place
    setTimeout(() => {
      if (!phone.classList.contains('is-bagview')) return;
      phone.classList.add('carry-swap'); phone.classList.remove('bag-carry'); void panel.offsetHeight;
      [sTitle, sChip, ...blue, ...red, stepEl].forEach(el => { el.style.translate = ''; el.style.opacity = ''; el.style.clipPath = ''; });
      void panel.offsetHeight; [...blue, ...red, stepEl].forEach(el => { el.style.transition = ''; });
      requestAnimationFrame(() => { phone.classList.remove('carry-swap'); resetChip(); });
    }, DUR_C + 20);
  }

  function switchToBag(withMethods, justAdded){
    if (state !== 'sheet' || phone.classList.contains('is-bagview')) return;
    haptic([6]);
    const carry = false;
    phone.classList.add('bag-swap');                      // current contents lift and fade
    setTimeout(() => {
      if (!phone.classList.contains('is-open')) return;   // sheet was closed mid-swap
      picking = null; methodsOpen = false; bagFull = false;
      phone.classList.add('bag-enter', 'is-bagview');
      renderBag();
      void panel.offsetHeight;                            // commit the hidden starting state
      phone.classList.remove('bag-enter', 'bag-swap');    // checkout parts build in on the usual delays
      sizeDrawers();
      if (carry) setTimeout(() => {                         // the sheet has grown into the bag: hand over in place
        if (!phone.classList.contains('is-bagview')) return;
        phone.classList.add('carry-swap'); phone.classList.remove('bag-carry'); void panel.offsetHeight;
        requestAnimationFrame(() => { phone.classList.remove('carry-swap'); resetChip(); });
      }, 660);
      if (justAdded) {                                     // once the bag settles, the new line's chip glows so the eye lands there
        const chip = bag.querySelector('.line:last-of-type .szchip') || bag.querySelector('.line .szchip');
        if (chip) chip.animate([{ backgroundColor: 'rgba(255,255,255,.05)' }, { backgroundColor: 'rgba(255,255,255,.28)', offset: .35 }, { backgroundColor: 'rgba(255,255,255,.05)' }],
          { duration: 1100, delay: 520, easing: 'cubic-bezier(0.45, 0, 0.2, 1)' });
      }
    }, carry ? 420 : 270);
  }

  // ---------- swipe down to dismiss: the sheet and the Apple Pay sheet ----------
  let dragJustEnded = false;
  function dismissible(el, scrim, canDrag, close, morph){
    // morph: the sheet shrinks into the bar under the finger (bottom stays anchored) instead of sliding away
    let id = null, y0 = 0, x0 = 0, dragging = false, off = 0, samples = [], H = 1, swallow = false;
    let barH = 0, prevH = '', mover = null;
    const u = () => phone.getBoundingClientRect().width / 402;
    el.addEventListener('pointerdown', (e) => {
      if (!canDrag(e) || id !== null) return;
      id = e.pointerId; y0 = e.clientY; x0 = e.clientX; dragging = false; off = 0; samples = [[e.timeStamp, 0]];
      H = el.getBoundingClientRect().height;
    });
    el.addEventListener('pointermove', (e) => {
      if (e.pointerId !== id) return;
      const dy = e.clientY - y0, dx = e.clientX - x0;
      if (!dragging) {
        if (dy > 8 && dy > Math.abs(dx)) {
          dragging = true; try { el.setPointerCapture(id); } catch (_) {}
          el.style.transition = 'none'; if (scrim) scrim.style.transition = 'none';
          if (morph) {
            barH = $('barprobe').getBoundingClientRect().height; prevH = el.style.height;
            mover = phone.classList.contains('is-bagview') ? $('bag') : null;   // the cart's content is bottom-anchored, so carry it
            if (mover) mover.style.transition = 'none';
          }
          y0 = e.clientY;
        } else if (Math.abs(dy) > 8 || Math.abs(dx) > 8) { id = null; return; }
        else return;
      }
      const d = e.clientY - y0;
      if (morph) {
        const range = Math.max(1, H - barH);
        off = Math.max(-H * 0.04, Math.min(range, d > 0 ? d : d * 0.18));
        const h = H - off, p = Math.max(0, off) / range;          // p: 0 open, 1 bar
        el.style.height = h.toFixed(1) + 'px';
        el.style.borderRadius = (24 * u() * (1 - p)).toFixed(2) + 'px ' + (24 * u() * (1 - p)).toFixed(2) + 'px 0 0';
        const c = Math.round(15 * (1 - p));                          // #0f0f0f open, #000 bar
        el.style.backgroundColor = 'rgb(' + c + ',' + c + ',' + c + ')';
        if (mover) mover.style.transform = 'translate3d(0,' + Math.max(0, off).toFixed(1) + 'px,0)';
        if (scrim) scrim.style.opacity = String(1 - p);
      } else {
        off = d > 0 ? d : d * 0.18;                          // resists being pulled up
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
        if (scrim) scrim.style.opacity = String(Math.max(0, 1 - Math.max(0, off) / H));
      }
      samples.push([e.timeStamp, off]); if (samples.length > 6) samples.shift();
    });
    function end(e){
      if (e.pointerId !== id) return;
      id = null;
      if (!dragging) return;
      dragging = false; swallow = true; dragJustEnded = true; setTimeout(() => { swallow = false; dragJustEnded = false; }, 350);
      const a = samples[0], b = samples[samples.length - 1];
      const v = (b[1] - a[1]) / Math.max(1, b[0] - a[0]);   // px per ms, positive is downward
      const travel = morph ? Math.max(1, H - barH) : H;
      const closing = off > travel * 0.25 || (v > 0.55 && off > 12);
      el.style.transition = ''; if (scrim) { scrim.style.transition = ''; scrim.style.opacity = ''; }
      if (morph) {
        el.style.borderRadius = ''; el.style.backgroundColor = '';
        if (mover) {
          const m = mover; m.style.transition = 'transform var(--dur-sheet) var(--ease-sheet), opacity .3s var(--ease-fade)';
          if (!closing) m.style.transform = '';
          setTimeout(() => { m.style.transition = ''; m.style.transform = ''; }, 680);
        }
        if (closing) { el.style.height = ''; haptic([6]); close(); }   // finishes the last stretch from wherever the finger left it
        else el.style.height = prevH;                                  // springs back to the open size
      } else {
        el.style.transform = '';
        if (closing) { haptic([6]); close(); }
      }
    }
    el.addEventListener('pointerup', end);
    el.addEventListener('pointercancel', end);
    el.addEventListener('click', (e) => { if (swallow) { e.stopPropagation(); e.preventDefault(); } }, true);
  }
  dismissible(panel, $('scrim'), () => state === 'sheet' && phone.classList.contains('is-open'), closeSheet, true);
  // pull down on the card list while it's at the top: the sheet follows the finger and dismisses (iOS behaviour)
  (function(){
    const sc = $('apscroll'), sheet = $('pay'), scrim = $('payscrim');
    let y0 = 0, x0 = 0, pulling = false, off = 0, samples = [];
    sc.addEventListener('touchstart', (e) => { const t = e.touches[0]; y0 = t.clientY; x0 = t.clientX; pulling = false; off = 0; samples = []; }, { passive: true });
    sc.addEventListener('touchmove', (e) => {
      if (state !== 'pay' || phone.classList.contains('is-paid')) return;
      const t = e.touches[0], dy = t.clientY - y0, dx = t.clientX - x0;
      if (!pulling) {
        if (sc.scrollTop <= 0 && dy > 6 && dy > Math.abs(dx)) { pulling = true; y0 = t.clientY; sheet.style.transition = 'none'; scrim.style.transition = 'none'; }
        else return;
      }
      e.preventDefault();
      off = Math.max(0, t.clientY - y0);
      sheet.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      scrim.style.opacity = String(Math.max(0, 1 - off / sheet.getBoundingClientRect().height));
      samples.push([e.timeStamp, off]); if (samples.length > 6) samples.shift();
    }, { passive: false });
    const end = () => {
      if (!pulling) return;
      pulling = false; dragJustEnded = true; setTimeout(() => { dragJustEnded = false; }, 350);
      const a = samples[0] || [0, 0], b = samples[samples.length - 1] || [1, 0];
      const v = (b[1] - a[1]) / Math.max(1, b[0] - a[0]);
      sheet.style.transition = ''; scrim.style.transition = ''; scrim.style.opacity = ''; sheet.style.transform = '';
      if (off > sheet.getBoundingClientRect().height * 0.25 || (v > 0.55 && off > 12)) { haptic([6]); cancelPay(); }
    };
    sc.addEventListener('touchend', end); sc.addEventListener('touchcancel', end);
  })();

  // the header frosts over once content scrolls under it
  $('apscroll').addEventListener('scroll', () => $('pay').classList.toggle('scrolled', $('apscroll').scrollTop > 4), { passive: true });
  // inside the scrolled card list, a downward drag scrolls back up instead of dismissing (as in the real sheet)
  dismissible($('pay'), $('payscrim'), (e) => state === 'pay' && !phone.classList.contains('is-paid') && !(e && e.target.closest('#apscroll') && $('apscroll').scrollTop > 0), cancelPay);

  // ---------- order placed: built from the actual order ----------
  const L = (str, dim) => '<span class="ln' + (dim ? ' dim' : '') + '">' + T(str, 'A') + '</span>';
  function money(n){ return '$' + n.toLocaleString('en-US'); }
  function arrives(){
    const d = new Date(); d.setDate(d.getDate() + 2);
    return d.toLocaleDateString('en-US', { weekday: 'short' }) + ', ' + d.toLocaleDateString('en-US', { month: 'short' }) + ' ' + d.getDate();
  }
  let lastOrder = null;
  function renderOrder(method, o){
    o = o || {};
    const ls = lines.length ? lines : [{ size: size, g: sizeG, qty: 1 }];
    const sum = o.total || ls.reduce((a, l) => a + l.qty * PRICE, 0);
    const num = o.num || 'AA-' + String(10000 + Math.floor(Math.random() * 90000));
    lastOrder = { method, o: Object.assign({}, o, { num }), lines: ls };
    $('otxt').innerHTML = L('Order placed') + L('Predator® Precision') + L('David Beckham') + L('Order# ' + num + '.');
    let h = '';
    ls.forEach(l => {
      h += '<div class="ocard oitem"><div class="othumb"><img src="order-thumb.webp" alt=""></div>' +
           '<div class="otext"><div class="oname">' + TITLE + '</div>' +
           L(GLABEL[l.g || 'M'] + ' US ' + l.size + ' · ' + (l.qty > 1 ? l.qty + ' × ' : '') + money(PRICE), true) + '</div></div>';
    });
    const row = (k, v) => '<div class="orow">' + L(k, true) + L(v) + '</div>';
    h += '<div class="ocard osum">' + row('Ships to', o.shipTo || 'Boise, ID') + '<div class="orule"></div>' +
         row('Arrives', o.arrives || arrives()) + '<div class="orule"></div>' + row('Paid', money(sum) + ' · ' + method) + '<div class="orule"></div>' +
         row('Order#', num) + '</div>';
    $('ocontent').innerHTML = h;
  }
  const TITLE = document.querySelector('.panel .inner .title').innerHTML;
  $('keep2').innerHTML = T('Keep shopping', 'A');
  $('odetb').innerHTML = T('Order details', 'A');
  $('odclose').innerHTML = T('Done', 'A');

  // ---------- the order placed moment ----------
  // The page fades up white; the check, the four lines and the buttons arrive by the reveal rule. The boot is the event:
  // its card starts small and tilted away, upper right corner pushed back in space, and swings forward and up to meet you,
  // while the photo inside settles from a slight zoom. One long soft landing, no overshoot.
  const HERO_FROM = 'perspective(1100px) translate3d(0, 64px, 0) rotateX(16deg) scale(0.84)';   // straight on: folds up and in about the centre
  const EASE_HERO = 'cubic-bezier(0.16, 1, 0.3, 1)';
  let placedAnims = [];
  // load the order placed page; where the browser keeps no session storage, show it in place instead
  function goPlaced(wait = 480){
    try {
      sessionStorage.setItem('pp-order', JSON.stringify(lastOrder));
      phone.classList.add('to-white');                       // fade to plain white, then load the order page on white
      setTimeout(() => location.replace(location.pathname + '?placed=1'), wait);
    } catch (e) { state = 'placed'; enterPlaced(); }
  }
  // once the confirmation has landed, swap to its own page load (white on white, no entrance) so iOS keeps white bars from then on
  function quietSwap(){
    if (state !== 'placed' || phone.classList.contains('is-leaving') || $('order').classList.contains('det')) return;
    try { sessionStorage.setItem('pp-order', JSON.stringify(lastOrder)); location.replace(location.pathname + '?placed=1&still=1'); } catch (e) {}
  }
  let cleanTimer = 0;
  function enterPlaced(){
    placedAnims.forEach(a => a.cancel()); placedAnims = [];
    clearTimeout(cleanTimer);
    cleanTimer = setTimeout(() => { if (phone.classList.contains('is-placed') && !phone.classList.contains('is-leaving')) phone.classList.add('placed-clean'); }, 1250);
    $('order').classList.remove('det');
    phone.classList.add('is-placed');
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    // one plane: the check, the lines and the photo fold up and in together, read top to bottom as they land
    const plane = $('oplane'), inner = $('oheroIn'), D = 160;
    placedAnims.push(plane.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, delay: D, easing: EASE_FADE, fill: 'backwards' }));
    placedAnims.push(plane.animate([{ transform: HERO_FROM }, { transform: 'none' }], { duration: 1500, delay: D, easing: EASE_HERO, fill: 'backwards' }));
    placedAnims.push(inner.animate([{ transform: 'scale(1.16)' }, { transform: 'none' }], { duration: 2000, delay: D, easing: EASE_HERO, fill: 'backwards' }));
    // inside the plane the content still arrives in reading order, so the eye lands on the words first
    placedAnims.push(...[$('oring'), ...$('otxt').children, $('ohero')].map((el, i) => el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 420, delay: D + i * RV.step, easing: EASE_FADE, fill: 'backwards' })));
    placedAnims.push(...reveal([[$('keep2'), 1, 600], [$('odetb'), 1, 640]]));
  }
  // order details: a dark sheet over the white page
  $('odetb').addEventListener('click', () => {
    if (state !== 'placed') return;
    $('order').classList.add('det'); haptic([6]);
    reveal([...$('ocontent').children, $('odclose')]);
  });
  const closeDet = () => $('order').classList.remove('det');
  $('odclose').addEventListener('click', closeDet);
  $('odscrim').addEventListener('click', closeDet);
  // iOS scrolls the whole page to show a focused field; once the keyboard is gone, put the page back
  document.addEventListener('focusout', () => setTimeout(() => {
    const f = document.activeElement; if ((!f || f === document.body) && (window.scrollY || document.documentElement.scrollTop)) window.scrollTo(0, 0);
  }, 150));

  // ---------- boot video: Figma composition (26 above the boot, 43 below, 60 for the dots) at any stage height ----------
  function layoutBoot(){
    const v = $('loop'); if (!v) return;
    const u = phone.getBoundingClientRect().width / 402;
    const R = ($('dots').getBoundingClientRect().top - $('stage').getBoundingClientRect().top) / u;   // room between stage top and the dots
    const s = Math.min(document.documentElement.classList.contains('v2') ? 1.15 : 1, R / (456 + 69));                           // shrink only when the boot and its gaps no longer fit
    const top = (R - 456 * s) * 26 / 69;                             // spare space split 26 : 43, as in the frame
    [v, $('bposter')].forEach(el => { if (!el) return;
      el.style.top = ((top - 61.4 * s) * u).toFixed(2) + 'px';   // the x-ray loop: its heel sits 6.5 lower in frame, so the heel stays put and the boot grows ~20 upward
      el.style.transformOrigin = '50% 0';
      el.style.transform = s < 1 ? 'scale(' + s.toFixed(4) + ')' : ''; });
  }
  layoutBoot();
  addEventListener('resize', layoutBoot);
  if (window.visualViewport) visualViewport.addEventListener('resize', layoutBoot);

  // ---------- photos: fill the image area; each subject (data-fy, fraction of the photo) lands at data-ty of the area (default: centred) ----------
  function layoutShots(){
    const st = $('stage').getBoundingClientRect(), dots = $('dots').getBoundingClientRect();
    const SW = st.width, SH = st.height;
    document.querySelectorAll('#stage .shot').forEach(img => {
      const iw = img.naturalWidth || 1248, ih = img.naturalHeight || 1558, fy = parseFloat(img.dataset.fy || '0.5');
      const T = parseFloat(img.dataset.ty || '0.5') * (SH - 4);   // 4px of the stage runs under the bar
      let s = Math.max(SW / iw, SH / ih);                       // cover the area
      s = Math.max(s, T / fy / ih, (SH - T) / (1 - fy) / ih);   // zoom only if the subject can't reach the target otherwise
      const W = iw * s, H = ih * s;
      const top = Math.min(0, Math.max(SH - H, T - fy * H));    // subject on target, never a gap
      Object.assign(img.style, { width: W.toFixed(2) + 'px', height: H.toFixed(2) + 'px', top: top.toFixed(2) + 'px', bottom: 'auto', marginLeft: (-W / 2).toFixed(2) + 'px' });
    });
  }
  layoutShots();
  addEventListener('resize', layoutShots);
  if (window.visualViewport) visualViewport.addEventListener('resize', layoutShots);
  document.querySelectorAll('#stage .shot').forEach(img => img.complete || img.addEventListener('load', layoutShots));

  // non-Apple Pay methods hand off to a full checkout; in the prototype they complete the order
  // every method other than Apple Pay goes through the checkout page
  function checkoutWith(method){ openCheckout(method); }

  // ---------- checkout ----------
  const METHODS = { 'Credit or debit card': 'card', 'Shop Pay': 'shop', 'PayPal': 'paypal', 'Afterpay': 'afterpay' };
  const MLABEL = { card: 'Card', shop: 'Shop Pay', paypal: 'PayPal', afterpay: 'Afterpay' };
  let ckMethod = 'card', ship = 'std';
  const arriveIn = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return d.toLocaleDateString('en-US', { weekday: 'short' }) + ', ' + d.toLocaleDateString('en-US', { month: 'short' }) + ' ' + d.getDate(); };
  $('cktitle').innerHTML = T('Checkout', 'A');
  document.querySelectorAll('#ck [data-t]').forEach(el => { el.innerHTML = T(el.dataset.t, 'B'); el.classList.add('dim'); });
  $('o-std').innerHTML = L('Standard') + L('Arrives ' + arriveIn(4), true);
  $('o-exp').innerHTML = L('Express') + L('Arrives ' + arriveIn(1), true);
  $('o-std-p').innerHTML = L('Free'); $('o-exp-p').innerHTML = L('$20');
  $('segs').innerHTML = Object.keys(MLABEL).map(k => '<div class="seg" data-m="' + k + '">' + T(MLABEL[k], 'B') + '</div>').join('');
  const subtotal = () => lines.reduce((a, l) => a + l.qty * PRICE, 0) + extrasTotal();
  const shipCost = () => ship === 'exp' ? 20 : 0;
  function renderCheckout(){
    $('cksum').innerHTML = lines.map(l => '<div class="ck-item"><div class="othumb"><img src="order-thumb.webp" alt=""></div><div class="otext"><div class="oname">' + TITLE + '</div>' +
      L(GLABEL[l.g || 'M'] + ' US ' + l.size + ' · ' + (l.qty > 1 ? l.qty + ' × ' : '') + money(PRICE), true) + '</div></div>').join('');
    if (multi) $('cksum').innerHTML += EXTRAS.filter(x => x.qty > 0).map(x => '<div class="ck-item"><div class="othumb oart">' + x.art + '</div><div class="otext"><div class="oname">' + T(x.name, 'A') + '</div>' +
      L('Size ' + x.size + ' · ' + (x.qty > 1 ? x.qty + ' × ' : '') + money(x.price), true) + '</div></div>').join('');   // everything in the bag is in the summary, not only the boots
    const row = (k, v, dim) => '<div class="ck-row">' + L(k, dim) + L(v, dim) + '</div>';
    $('cktot').innerHTML = row('Subtotal', money(subtotal()), true) + row('Shipping', shipCost() ? money(shipCost()) : 'Free', true) + '<div class="ck-rule"></div>' + row('Total', money(subtotal() + shipCost()));
    document.querySelectorAll('#ck .opt').forEach(o => o.classList.toggle('on', o.dataset.ship === ship));
    document.querySelectorAll('#segs .seg').forEach(o => o.classList.toggle('on', o.dataset.m === ckMethod));
    const card = ckMethod === 'card';
    $('paycard').classList.toggle('off', !card); $('handoff').classList.toggle('off', card);
    if (!card) $('handoff').innerHTML = L('You\'ll finish in ' + MLABEL[ckMethod]) + L('Your details carry over.', true) + L('You come back here to confirm.', true);
    $('cklab').innerHTML = T(card ? 'Place order · ' + money(subtotal() + shipCost()) : 'Continue with ' + MLABEL[ckMethod], 'A');
  }
  function openCheckout(method){
    if (!phone.classList.contains('is-bagview')) return;
    ckMethod = METHODS[method] || 'card';
    renderCheckout();
    $('ckscroll').scrollTop = 0;
    document.querySelectorAll('#ck .fld.bad').forEach(f => f.classList.remove('bad'));
    panel.style.height = phone.getBoundingClientRect().height + 'px';   // the cart sheet grows into the page
    phone.classList.add('is-checkout'); state = 'checkout'; haptic([6]);
    clipCkToSheet();
  }
  // the checkout page lives inside the sheet: it is clipped to the sheet's top edge every frame, both ways,
  // so its header can never show above the sheet while the sheet is still rising or falling
  let ckRAF = 0;
  function clipCkToSheet(){
    const ck = $('ck'), t0 = performance.now();
    cancelAnimationFrame(ckRAF);
    let still = 0, last = -1;
    const step = () => {
      const ph = phone.getBoundingClientRect(), top = Math.max(0, panel.getBoundingClientRect().top - ph.top);
      const r = getComputedStyle(panel).borderTopLeftRadius;
      ck.style.clipPath = ck.style.webkitClipPath = 'inset(' + top + 'px 0 0 0 round ' + r + ' ' + r + ' 0 0)';
      still = Math.abs(top - last) < 0.01 ? still + 1 : 0; last = top;
      if (performance.now() - t0 < 2000 && (still < 8 || performance.now() - t0 < 300)) ckRAF = requestAnimationFrame(step);
    };
    step();
  }
  function closeCheckout(){
    if (state !== 'checkout') return;
    document.activeElement && document.activeElement.blur && document.activeElement.blur();
    phone.classList.add('ck-return'); setTimeout(() => phone.classList.remove('ck-return'), 700);
    phone.classList.remove('is-checkout'); state = 'sheet';
    sizeDrawers();                                                      // back down to the cart's height
    clipCkToSheet();
  }
  $('ckback').addEventListener('click', closeCheckout);
  document.querySelectorAll('#ck .opt').forEach(o => o.addEventListener('click', () => { ship = o.dataset.ship; renderCheckout(); }));
  $('segs').addEventListener('click', (e) => { const t = e.target.closest('.seg'); if (!t) return; ckMethod = t.dataset.m; renderCheckout(); });
  // card number in groups of four, expiry as MM / YY
  $('f-cc').addEventListener('input', (e) => { const d = e.target.value.replace(/\D/g, '').slice(0, 19); e.target.value = d.replace(/(.{4})/g, '$1 ').trim(); });
  $('f-exp').addEventListener('input', (e) => { const d = e.target.value.replace(/\D/g, '').slice(0, 4); e.target.value = d.length > 2 ? d.slice(0, 2) + ' / ' + d.slice(2) : d; });
  $('f-cvc').addEventListener('input', (e) => { e.target.value = e.target.value.replace(/\D/g, '').slice(0, 4); });
  document.querySelectorAll('#ck .fld').forEach(f => f.addEventListener('input', () => f.classList.remove('bad')));
  // signed in: checkout opens already filled from the account (test card, demo address); every field stays editable
  const ACCOUNT = { 'f-email': 'hello@aaronjackson.studio', 'f-name': 'Aaron Jackson', 'f-addr': '1234 W Bannock St', 'f-city': 'Boise',
                    'f-state': 'ID', 'f-zip': '83702', 'f-cc': '4242424242424242', 'f-exp': '1228', 'f-cvc': '123' };
  Object.keys(ACCOUNT).forEach(id => { const f = $(id); f.value = ACCOUNT[id]; f.dispatchEvent(new Event('input', { bubbles: true })); });   // the field's own formatting runs
  function ckValid(){
    const need = ['f-email', 'f-name', 'f-addr', 'f-city', 'f-state', 'f-zip'].concat(ckMethod === 'card' ? ['f-cc', 'f-exp', 'f-cvc'] : []);
    const ok = (id) => { const v = $(id).value.trim();
      if (id === 'f-email') return /.+@.+\..+/.test(v);
      if (id === 'f-cc') return v.replace(/\D/g, '').length >= 13;
      if (id === 'f-exp') return /^\d{2} \/ \d{2}$/.test(v);
      if (id === 'f-cvc') return v.length >= 3;
      return v.length > 0; };
    const bad = need.filter(id => !ok(id));
    bad.forEach(id => $(id).classList.add('bad'));
    if (bad.length) {   // bring the first empty field into view by scrolling the checkout list only, never the screen
      const f = $(bad[0]), sc = $('ckscroll'), y = f.getBoundingClientRect().top - sc.getBoundingClientRect().top + sc.scrollTop - sc.clientHeight / 2 + f.offsetHeight / 2;
      sc.scrollTo({ top: Math.max(0, Math.min(y, sc.scrollHeight - sc.clientHeight)), behavior: 'smooth' });
      setTimeout(() => f.focus({ preventScroll: true }), 350); haptic([20, 40, 20]); }
    return !bad.length;
  }
  $('ckplace').addEventListener('click', () => {
    if (state !== 'checkout' || !ckValid()) return;
    document.activeElement && document.activeElement.blur && document.activeElement.blur();
    $('ckwait').innerHTML = '<i class="spin"></i>' + T(ckMethod === 'card' ? 'Processing' : 'Opening ' + MLABEL[ckMethod], 'A');
    $('cklab').classList.add('hide'); $('ckwait').classList.remove('hide');
    const last4 = $('f-cc').value.replace(/\D/g, '').slice(-4);
    const city = $('f-city').value.trim(), st = $('f-state').value.trim();
    setTimeout(() => {
      renderOrder(ckMethod === 'card' ? 'Card ' + last4 : MLABEL[ckMethod], {
        email: $('f-email').value.trim(), shipTo: city + (st ? ', ' + st.toUpperCase() : ''), arrives: arriveIn(ship === 'exp' ? 1 : 4), total: subtotal() + shipCost() });
      haptic([10, 40, 20]); goPlaced();
      setTimeout(() => { $('cklab').classList.remove('hide'); $('ckwait').classList.add('hide'); }, 900);
    }, 1100);
  });

  // ---------- redlines: press S (or tap with three fingers). Text is measured by its text box, as in Figma; values are whole Figma units ----------
  (function(){
    const RL_SEL = ['.title', '.chip', '.price', '.btn', '.lab-get', '.dots', '.heart', '.cart', '.back', '.sizer .head', '.sizer .gtog', '.sizer .grid4',
      '.bag-title', '#baghead', '#totnote', '.line .szchip', '.line .step', '#addsize', '#picker .prule', '.sizer .prule', '#genhead', '#gtog', '#pickhead', '#grid', '.bag .rule', '.bag .total', '#methods .m',
      '.ocard', '.oring2', '.otxt .ln', '.ohero', '.okeep', '.odetb', '.odclose', '.ck-title', '.ck-back', '.ck-sec', '.ck-place'].join(',');
    let on = false, timer = null;
    const layer = document.createElement('div');
    layer.id = 'redline';
    layer.style.cssText = 'position:fixed;inset:0;z-index:99999;pointer-events:none;display:none;font:600 10px/1 ui-monospace,SFMono-Regular,Menlo,monospace';
    document.body.appendChild(layer);
    const RED = '#ff2d55';
    const plain = (cs) => cs.backgroundColor.replace(/\s/g, '').match(/rgba\(\d+,\d+,\d+,0\)|transparent/) && parseFloat(cs.borderTopWidth) === 0 && cs.boxShadow === 'none';
    const visible = (el) => {
      let r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 0.25) return null;
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return null;
        if (n !== el && cs.overflow !== 'visible') { const c = n.getBoundingClientRect(); if (r.bottom <= c.top + 0.5 || r.top >= c.bottom - 0.5) return null; }   // clipped away
      }
      const cs = getComputedStyle(el);
      // unboxed text is measured by its letters; boxes lose their padding where they have no fill
      if (plain(cs)) {
        const uu = phone.getBoundingClientRect().width / 402;
        const ink = [...el.querySelectorAll('.g')].map(g => {
          const q = g.getBoundingClientRect(), fs = +g.dataset.fs; if (!fs || !q.width) return q;
          const h = fs * 0.92 * (+g.dataset.lines || 1) * uu, c = (q.top + q.bottom) / 2;            // the line box Figma draws for this text
          return { left: q.left, right: q.right, width: q.width, top: c - h / 2, bottom: c + h / 2 };
        }).filter(q => q.width > 0);
        if (ink.length && [...el.querySelectorAll('*')].filter(n => !n.closest('svg.g') || n.matches('svg.g')).filter(n => !n.classList.contains('tl')).length === el.querySelectorAll('svg.g').length) {
          r = ink.reduce((a, q) => ({ left: Math.min(a.left, q.left), top: Math.min(a.top, q.top), right: Math.max(a.right, q.right), bottom: Math.max(a.bottom, q.bottom) }), { left: 1e9, top: 1e9, right: -1e9, bottom: -1e9 });
        } else {
          const pt = parseFloat(cs.paddingTop), pb = parseFloat(cs.paddingBottom);
          r = { left: r.left, right: r.right, top: r.top + pt, bottom: r.bottom - pb };
        }
        r.width = r.right - r.left; r.height = r.bottom - r.top;
      }
      return r;
    };
    function surface(){
      if (phone.classList.contains('is-placed')) return $('order');
      if (phone.classList.contains('is-checkout')) return $('ck');
      if (phone.classList.contains('is-open')) return panel;
      return phone;
    }
    function draw(){
      const u = phone.getBoundingClientRect().width / 402, fmt = (px) => Math.round(px / u);
      const box = surface(), b0 = box.getBoundingClientRect(), P = phone.getBoundingClientRect();
      const B = { left: Math.max(b0.left, P.left), right: Math.min(b0.right, P.right), top: b0.top, bottom: Math.min(b0.bottom, P.bottom) }; B.width = B.right - B.left;
      const clipTop = Math.max(B.top, 0), clipBot = Math.min(B.bottom, innerHeight);
      let items = [...box.querySelectorAll(RL_SEL)].map(el => ({ el, r: visible(el) })).filter(o => o.r && o.r.bottom > clipTop && o.r.top < clipBot);
      if (box === phone) items = items.filter(o => !o.el.closest('.panel .inner, .order, .ck, .pay'));
      if (!phone.classList.contains('sz-show')) items = items.filter(o => !o.el.closest('.sizer'));
      items = items.filter(o => !o.el.closest('.ghost'));
      // keep the outermost of nested matches
      items = items.filter(o => !items.some(p => p !== o && p.el.contains(o.el)));
      let h = '';
      const line = (x1, y1, x2, y2) => h += '<div style="position:absolute;left:' + Math.min(x1, x2) + 'px;top:' + Math.min(y1, y2) + 'px;width:' + Math.max(1, Math.abs(x2 - x1)) + 'px;height:' + Math.max(1, Math.abs(y2 - y1)) + 'px;background:' + RED + '"></div>';
      const tag = (x, y, v) => h += '<div style="position:absolute;left:' + x + 'px;top:' + y + 'px;transform:translate(-50%,-50%);background:' + RED + ';color:#fff;padding:3px 4px;border-radius:3px;white-space:nowrap">' + v + '</div>';
      const vgap = (x, y1, y2) => { if (y2 - y1 < 0.5) return; line(x, y1, x, y2); line(x - 3, y1, x + 4, y1); line(x - 3, y2, x + 4, y2); tag(x + 14, (y1 + y2) / 2, fmt(y2 - y1)); };
      const hgap = (y, x1, x2) => { if (x2 - x1 < 0.5) return; line(x1, y, x2, y); line(x1, y - 3, x1, y + 4); line(x2, y - 3, x2, y + 4); tag((x1 + x2) / 2, y - 9, fmt(x2 - x1)); };
      items.forEach(({ r }) => h += '<div style="position:absolute;left:' + r.left + 'px;top:' + r.top + 'px;width:' + r.width + 'px;height:' + r.height + 'px;outline:1px solid rgba(255,45,85,.55);outline-offset:-0.5px"></div>');
      // vertical: each element to the nearest one below it that shares some width
      items.forEach(({ r }) => {
        let best = null;
        items.forEach(({ r: s }) => { if (s === r || s.top < r.bottom - 0.5) return; const ov = Math.min(r.right, s.right) - Math.max(r.left, s.left); if (ov < 4) return; if (!best || s.top < best.top) best = s; });
        if (best) { const x = (Math.max(r.left, best.left) + Math.min(r.right, best.right)) / 2; vgap(x, r.bottom, best.top); }
      });
      // the surface's top edge to whatever sits highest, and the lowest thing to the bottom edge
      if (items.length) {
        const first = items.reduce((a, b) => b.r.top < a.r.top ? b : a).r, last = items.reduce((a, b) => b.r.bottom > a.r.bottom ? b : a).r;
        if (B.top >= 0) vgap(first.left + 24, B.top, first.top);
        vgap(last.left + 24, last.bottom, Math.min(B.bottom, innerHeight));
        // side insets, measured once per distinct left edge
        const seen = new Set();
        items.forEach(({ r }) => { const k = Math.round(r.left); if (seen.has(k) || r.left - B.left < 1 || r.left - B.left > B.width / 2) return; seen.add(k); hgap(r.top + r.height / 2, Math.max(B.left, 0), r.left); });
        const widest = items.reduce((a, b) => b.r.width > a.r.width ? b : a).r; hgap(widest.top + widest.height / 2, widest.right, Math.min(B.right, innerWidth));
      }
      layer.innerHTML = h;
    }
    function toggle(){ on = !on; layer.style.display = on ? 'block' : 'none'; clearInterval(timer); if (on) { draw(); timer = setInterval(draw, 200); } }
    addEventListener('keydown', (e) => { if ((e.key === 's' || e.key === 'S') && !e.metaKey && !e.ctrlKey && !e.altKey && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) toggle(); });
    addEventListener('touchstart', (e) => { if (e.touches.length === 3) toggle(); }, { passive: true });
  })();

  function haptic(p){ if (navigator.vibrate) try { navigator.vibrate(p); } catch(e){} }

  // --- boot loop ---
  const vid = $('loop');
  const play = () => { const p = vid.play(); if (p && p.catch) p.catch(() => {}); };
  const showVid = () => vid.classList.add('on');
  if (vid.requestVideoFrameCallback) vid.requestVideoFrameCallback(() => requestAnimationFrame(showVid));
  else vid.addEventListener('playing', () => setTimeout(showVid, 120), { once: true });
  play();
  document.addEventListener('visibilitychange', () => { if (!document.hidden && !userPaused) play(); });
  ['touchend','click'].forEach(ev => document.addEventListener(ev, () => { if (!userPaused) play(); }, { once: true, passive: true }));
  // --- carousel: hand-driven, spring-settled, infinite by wrapping each slide around a circle ---
  const stage = $('stage');
  const slides = [...stage.querySelectorAll('.slide')];
  const N = slides.length;
  const pars = slides.map(sl => sl.querySelector('.par'));
  $('dots').innerHTML = '<i></i>'.repeat(5);
  const dots = [...$('dots').children];
  // the dot window (Figma 1a): active pill 8 by 4 at x 14, dots 4 at 25 and 34, more fading in and out at the edges.
  // As you swipe the active pill narrows out of one dot and widens into the next. In the grid (Figma 1b) it settles
  // to three plain dots, 42 wide, and the grid button turns white.
  const KF = [[-1, 4, 2, 0], [-0.5, 8, 3, 0], [0, 14, 4, 1], [1, 25, 4, 1], [2, 34, 4, 1], [3, 42, 2, 0]];
  const GROW = 4;
  function kf(t){
    if (t <= KF[0][0]) return KF[0].slice(1);
    for (let i = 1; i < KF.length; i++) if (t <= KF[i][0]) {
      const a = KF[i - 1], b = KF[i], p = (t - a[0]) / (b[0] - a[0]);
      return [a[1] + (b[1] - a[1]) * p, a[2] + (b[2] - a[2]) * p, a[3] + (b[3] - a[3]) * p];
    }
    return KF[KF.length - 1].slice(1);
  }
  let onPhoto = false, gridOn = false, gg = 0, gLeaving = false;   // gLeaving: the grid is closing onto a slide      // gg: 0 carousel, 1 grid
  window.__ppGG = (v) => { gg = v; renderDots(); };   // for checking the controls' shape at a given point of their move
  function renderDots(){
    const box = $('dots'), u = box.clientHeight / 24, base = Math.floor(pos);
    // into the grid the dots have nothing to say (Figma 303:8262): the pill keeps its full height on the left while its
    // right end pinches in perspective, slides in under the grid button and fades out toward it, as the button slides to
    // the centre. The two close in on each other; out of the grid it all reverses.
    const bx = 213 - 24 * gg;                                   // grid button: beside the dots, then centred (402 / 2 - 12)
    const pw = 46 - 22 * gg;                                    // the pill shortens from 46 toward 24
    // the tilt shortens what you see, so place it by its seen width: its right end lands 2 clear of the button, then slides
    // up to 12 under it
    const th = 46 * gg * Math.PI / 180, seen = pw * Math.cos(th) * 60 / (60 + pw * Math.sin(th));
    const right = bx - 2 + 14 * gg;
    box.style.left = 'calc(var(--u) * ' + (right - seen).toFixed(3) + ')'; box.style.width = 'calc(var(--u) * ' + pw.toFixed(3) + ')';
    box.style.opacity = Math.max(0, 1 - Math.pow(gg, 1.6)).toFixed(3);
    box.style.transformOrigin = '0% 50%';
    box.style.transform = gg ? 'perspective(' + (60 * u).toFixed(1) + 'px) rotateY(' + (46 * gg).toFixed(2) + 'deg)' : '';
    // fade out toward the right, finishing where the button begins, so the two greys never stack into a dark seam
    const under = Math.max(0, 14 * gg - 1), endPct = Math.max(30, 100 - 100 * under / Math.max(1, seen)), startPct = Math.max(0, endPct - 45 * gg);
    const m = gg ? 'linear-gradient(to right, #000 0%, #000 ' + startPct.toFixed(1) + '%, transparent ' + endPct.toFixed(1) + '%)' : '';
    box.style.webkitMaskImage = m; box.style.maskImage = m;
    box.style.pointerEvents = gg > 0.5 ? 'none' : '';
    $('gbtn').style.left = 'calc(var(--u) * ' + bx.toFixed(3) + ')';
    const on = [255, 255, 255, 1], off = onPhoto ? [255, 255, 255, 0.4] : [0, 0, 0, 0.2];
    for (let j = -1; j < 4; j++) {
      const k = base + j, t = k - pos, el = dots[mod(k, 5)].style;
      let [x, d, o] = kf(t);
      const w = Math.max(0, 1 - Math.abs(t)) * (1 - gg);       // 1 in the active slot, 0 one slot away or in the grid
      const width = d + GROW * w;
      const c = off.map((v, i) => i < 3 ? Math.round(v + (on[i] - v) * w) : +(v + (on[i] - v) * w).toFixed(3));
      el.left = ((x - width / 2) * u).toFixed(2) + 'px'; el.top = ((24 - d) / 2 * u).toFixed(2) + 'px';
      el.width = (width * u).toFixed(2) + 'px'; el.height = (d * u).toFixed(2) + 'px'; el.borderRadius = (d * u / 2).toFixed(2) + 'px';
      // into the grid the dots go one by one, nearest the button first, so none is ever seen clipped by the pinching pill
      const q = Math.min(1, Math.max(0, x / pw)), fade = Math.min(1, Math.max(0, (gg - (1 - q) * 0.4) / 0.3));
      el.background = 'rgba(' + c.join(',') + ')'; el.opacity = (o * (1 - fade)).toFixed(3);
    }
  }
  const PAR = 0.36;                     // inner layer travels 36% slower than the slide
  const mod = (a, n) => ((a % n) + n) % n;
  const wrapRel = r => { r = mod(r + N / 2, N) - N / 2; return r; };   // nearest copy of a slide around the circle
  let pos = 0, vel = 0, target = 0, anim = false, real = 0, userPaused = false;
  let W = stage.clientWidth;
  addEventListener('resize', () => { W = stage.clientWidth; render(); });

  function render(){
    for (let k = 0; k < N; k++) {
      const rel = wrapRel(k - pos);                       // slides from current position, -N/2..N/2
      const visible = Math.abs(rel) < 1.001;
      slides[k].style.visibility = visible ? 'visible' : 'hidden';
      if (!visible) continue;
      slides[k].style.transform = 'translate3d(' + (rel * W).toFixed(2) + 'px,0,0)';
      pars[k].style.transform = 'translate3d(' + (-rel * W * PAR).toFixed(2) + 'px,0,0)';
    }
    const r = mod(Math.round(pos), N);
    real = r;
    onPhoto = r !== 0 && (!gridOn || gLeaving);   /* closing onto a photo: the controls take its look as the flight starts, not after it lands */ $('dots').classList.toggle('photo', onPhoto); $('gbtn').classList.toggle('photo', onPhoto); phone.classList.toggle('on-photo', onPhoto);
    renderDots();
    const bootOn = Math.abs(wrapRel(0 - pos)) < 0.999;      // slide 1 anywhere on screen
    const vidLive = gridOn || bootOn;                        // in the grid the video plays in its square
    if (vidLive && !userPaused) { if (vid.paused) play(); } else if (!vidLive && !vid.paused) vid.pause();
  }

  // spring: tuned like an iOS page settle (response ~0.42s, slightly under critical damping)
  const STIFF = 230, DAMP = 2 * Math.sqrt(STIFF) * 0.92;
  let last = 0;
  function step(t){
    if (!anim) return;
    const dt = Math.min(0.032, (t - (last || t)) / 1000) || 0.016; last = t;
    const a = -STIFF * (pos - target) - DAMP * vel;
    vel += a * dt; pos += vel * dt;
    if (Math.abs(pos - target) < 0.0005 && Math.abs(vel) < 0.002) { pos = target; vel = 0; anim = false; }
    render();
    if (anim) requestAnimationFrame(step);
  }
  function settleTo(t, v0){ target = t; vel = v0; if (!anim) { anim = true; last = 0; requestAnimationFrame(step); } }

  // gesture
  let g = null;                                   // active pointer gesture
  const samples = [];
  stage.addEventListener('pointerdown', (e) => {
    if (state !== 'product') return;
    stage.setPointerCapture(e.pointerId);
    anim = false;                                 // grab it mid-flight
    g = { id: e.pointerId, x0: e.clientX, y0: e.clientY, p0: pos, t0: performance.now(), moved: false, start: Math.round(pos) };
    samples.length = 0; samples.push([g.t0, e.clientX]);
  });
  stage.addEventListener('pointermove', (e) => {
    if (!g || e.pointerId !== g.id) return;
    const dx = e.clientX - g.x0;
    if (Math.abs(dx) > 6) g.moved = true;
    pos = g.p0 - dx / W;
    const t = performance.now(); samples.push([t, e.clientX]);
    while (samples.length > 2 && t - samples[0][0] > 90) samples.shift();
    render();
  });
  function release(e){
    if (!g || e.pointerId !== g.id) return;
    const t = performance.now();
    let v = 0;                                          // finger velocity, slides per second (positive = forward)
    if (samples.length > 1) { const [ta, xa] = samples[0], [tb, xb] = samples[samples.length - 1]; if (tb > ta) v = -((xb - xa) / W) / ((tb - ta) / 1000); }
    if (!g.moved && t - g.t0 < 350) { g = null; tap(); return; }
    // project where the flick is heading, then move at most one slide from where the gesture began
    let to = Math.round(pos + v * 0.16);
    to = Math.max(g.start - 1, Math.min(g.start + 1, to));
    g = null;
    settleTo(to, v);
  }
  stage.addEventListener('pointerup', release);
  stage.addEventListener('pointercancel', release);

  function go(d){ const base = anim ? target : Math.round(pos); settleTo(base + d, vel); }
  window.__carouselHome = () => { pos = 0; target = 0; vel = 0; anim = false; render(); const v = $('loop'); if (v) { try { v.currentTime = 0; } catch (_) {} const p = v.play(); if (p && p.catch) p.catch(() => {}); } };
  document.addEventListener('keydown', (e) => {
    if (state !== 'product' || gridOn) return;
    if (e.key === 'ArrowRight') go(1);
    if (e.key === 'ArrowLeft') go(-1);
  });

  // tap the boot to pause / resume (slide 1 only)
  function tap(){
    if (state !== 'product' || real !== 0) return;
    userPaused = !userPaused;
    if (userPaused) vid.pause(); else play();
    phone.classList.toggle('is-paused', userPaused);
    haptic([5]);
  }
  render();

  // ---------- gallery grid (Figma H01 · Product-gallery concept 1b) ----------
  // Tap the grid button: the photo you're on (or the boot video, still playing) shrinks straight into its square, and
  // the rest bloom in by distance from it, nearest first. Tap a square, or the button again: that square grows back into
  // the carousel while the others fade away, farthest first. The real image and video elements make the journey, so
  // nothing has to load mid-flight and nothing flashes.
  const CELLS = [{ src: 'poster.jpg', cls: 'boot' }, { src: 'g12.webp' }, { src: 'g01.webp' }, { src: 'g05.webp', cls: 'bot' },
    { src: 'g03.webp', cls: 'bot' }, { src: 'g08.webp' }, { src: 'g10.webp' }, { src: 'g06.webp' }, { src: 'g07.webp' },
    { src: 'g11-v2.webp' }, { src: 'g04.webp', cls: 'dim' }, { src: 'g09.webp' }];
  const ggrid = $('ggrid');
  ggrid.innerHTML = CELLS.map((c, k) => '<div class="gc ' + (c.cls || '') + '" data-k="' + k + '"><img src="' + c.src + '" alt="" decoding="async" draggable="false"></div>').join('');
  const gcells = [...ggrid.children];
  let gBusy = false;
  const G_EASE = 'cubic-bezier(0.22, 1, 0.36, 1)';     // long, soft landing
  const G_OPEN = 980, G_CLOSE = 820, G_BLOOM = 1000, G_STEP = 55, G_LEAVE = 560, G_LSTEP = 30;
  const G_SOFT = 'cubic-bezier(0.33, 0, 0.2, 1)';   // the squares' fade: no pop at the start, a long soft finish, so the wave reads as one
  const G_UI = 520;                                   // the controls: quick enough that you never wait on them (ease-out quart)

  // fit the grid to the room there is: the gap above the dots always matches the gap below them; when height runs
  // short the cells shorten toward squares, then the rows close up
  function layoutGrid(){
    const u = $('dots').clientHeight / 24, st = stage.getBoundingClientRect(), dr = $('dots').getBoundingClientRect();
    const pnl = document.querySelector('.phone > .panel'), cta = $('csgo');
    const barEl = pnl && pnl.offsetParent ? pnl : (cta && cta.offsetParent ? cta : null);   // the bar, or in version 2 the Add to bag button
    const bar = barEl ? barEl.getBoundingClientRect().top : dr.bottom + 24 * u;
    // Two shapes only, never something in between: portrait cells (83.5 x 104, as in Figma) when they fit, otherwise true squares.
    // The space above the pagination always equals the space below it. When squares leave room, it goes between the rows.
    const gap = Math.max(12 * u, bar - dr.bottom);
    const room = dr.top - (st.top + 3 * u) - gap;                    // from the top of the image area down to that gap
    const W = 83.5 * u, RG = 26 * u, PORTRAIT = 4 * 104 * u + 3 * RG, SQUARE = 4 * W + 3 * RG;
    let h, rg, H;
    if (room >= PORTRAIT) { h = 104 * u; rg = RG; }                   // portrait fits
    else if (room >= SQUARE) { h = W; rg = (room - 4 * W) / 3; }       // commit to 1:1; the spare room opens up the rows
    else { const k = room / SQUARE; h = W * k; rg = RG * k; }          // small screens: squares shrink, still 1:1
    H = 4 * h + 3 * rg;
    const cw = Math.min(W, h);
    ggrid.style.height = H.toFixed(2) + 'px';
    ggrid.style.top = (dr.top - gap - H - phone.getBoundingClientRect().top).toFixed(2) + 'px';   // sits on the pagination
    ggrid.style.gridAutoRows = h.toFixed(2) + 'px'; ggrid.style.rowGap = rg.toFixed(2) + 'px';
    ggrid.style.gridTemplateColumns = 'repeat(3, ' + cw.toFixed(2) + 'px)';
  }
  addEventListener('resize', () => { if (!gBusy) layoutGrid(); });

  function rel(r, o){ return { x: r.left - o.left, y: r.top - o.top, w: r.width, h: r.height }; }
  function px(g){ return { left: g.x + 'px', top: g.y + 'px', width: g.w + 'px', height: g.h + 'px' }; }
  function cellFit(k, cw, ch, iw, ih){
    const sc = Math.max(cw / iw, ch / ih), w = iw * sc, h = ih * sc;
    return { x: (cw - w) / 2, y: CELLS[k].cls === 'bot' ? ch - h : (ch - h) / 2, w, h };
  }
  // the element that carries slide k (the boot video, or the photo), its natural size, and its place in the stage
  function media(k){ return k === 0 ? vid : slides[k].querySelector('.shot'); }
  function natural(el){ return el === vid ? { w: vid.videoWidth || 1320, h: vid.videoHeight || 1760 } : { w: el.naturalWidth || 1248, h: el.naturalHeight || 1558 }; }
  function stageBox(P){ const st = stage.getBoundingClientRect(); return { x: st.left - P.left, y: st.top - P.top, w: st.width, h: st.height - 4 }; }
  // borrow an element out of the page for the flight, and put it back exactly as it was
  const homes = new Map();
  function borrow(el){ if (!homes.has(el)) homes.set(el, { parent: el.parentNode, next: el.nextSibling, css: el.style.cssText }); return el; }
  function giveBack(el){ const h = homes.get(el); if (!h) return; h.parent.insertBefore(el, h.next); el.style.cssText = h.css; homes.delete(el); }
  function place(el, g, extra){ el.style.cssText = 'position:absolute;margin:0;max-width:none;bottom:auto;right:auto;object-fit:cover;opacity:1;-webkit-mask-image:none;mask-image:none;' +
    'left:' + g.x + 'px;top:' + g.y + 'px;width:' + g.w + 'px;height:' + g.h + 'px;' + (extra || ''); }
  // the boot video lives in the first square while the grid is open, still playing
  function videoToCell(){
    const c = gcells[0], r = c.getBoundingClientRect(), n = natural(vid);
    borrow(vid); c.appendChild(vid); place(vid, cellFit(0, r.width, r.height, n.w, n.h));
    if (!userPaused && vid.paused) play();
  }
  function animGG(to, D){
    const from = gg, t0 = performance.now(), ease = (t) => 1 - Math.pow(1 - t, 4);
    (function f(now){ const t = Math.min(1, (now - t0) / D); gg = from + (to - from) * ease(t); renderDots(); if (t < 1) requestAnimationFrame(f); })(t0);
  }
  // the flying photo sits just under the dots in the page, so the controls stay on top of it and the sheet stays on top of everything
  // the boot video is drawn narrower than the screen on shorter phones, with white around it: its flight carries that white, so
  // nothing behind ever shows through at the edges (the photos fill their frame and need no backing)
  function makeClone(k){ const cl = document.createElement('div'); cl.className = 'gclone'; if (k === 0) cl.style.background = '#fff'; phone.insertBefore(cl, $('dots')); return cl; }

  function gridOpen(){
    if (gridOn || gBusy || state !== 'product') return;
    gBusy = true; anim = false; vel = 0; pos = target = Math.round(pos); render();
    layoutGrid();
    const k = mod(Math.round(pos), N), P = phone.getBoundingClientRect(), el = media(k);
    const er = el.getBoundingClientRect(), box = stageBox(P);
    const from = { x: er.left - P.left - box.x, y: er.top - P.top - box.y, w: er.width, h: er.height };
    const cell = gcells[k], cr = rel(cell.getBoundingClientRect(), P), n = natural(el), fit = cellFit(k, cr.w, cr.h, n.w, n.h);
    const cl = makeClone(k); borrow(el); cl.appendChild(el); place(el, from);
    let ov = null; if (CELLS[k].cls === 'dim') { ov = document.createElement('div'); ov.className = 'ov'; cl.appendChild(ov); }
    gridOn = true; phone.classList.add('is-grid'); stage.classList.add('gq');
    $('gbtn').classList.add('on'); $('gbtn').setAttribute('aria-pressed', 'true'); render();
    if (k !== 0) videoToCell();
    gcells.forEach(c => { c.getAnimations().forEach(a => a.cancel()); c.style.opacity = 0; });
    const R = parseFloat(getComputedStyle(cell).borderRadius) || 12;
    const o = { duration: G_OPEN, easing: G_EASE, fill: 'forwards' };
    const a1 = cl.animate([{ ...px(box), borderRadius: '0px' }, { ...px(cr), borderRadius: R + 'px' }], o);
    el.animate([px(from), px(fit)], o);
    if (ov) ov.animate([{ opacity: 0 }, { opacity: 1 }], o);
    // the rest bloom in by distance from this square, nearest first: fade, settle from 94% and come into focus
    gcells.forEach((c, j) => {
      if (j === k) return;
      const r = rel(c.getBoundingClientRect(), P), d = Math.hypot(r.x - cr.x, r.y - cr.y) / cr.h;
      // one smooth wave: small steps between squares so the timelines overlap heavily, each fading on a soft curve while it settles
      const delay = 120 + d * G_STEP;
      c.animate([{ opacity: 0 }, { opacity: 1 }], { duration: G_BLOOM * 0.8, delay, easing: G_SOFT, fill: 'forwards' });
      c.animate([{ transform: 'scale(0.96)', filter: 'blur(4px)' }, { transform: 'none', filter: 'blur(0px)' }], { duration: G_BLOOM, delay, easing: G_EASE, fill: 'forwards' });
    });
    animGG(1, G_UI); haptic([6]);
    a1.onfinish = () => {
      if (k === 0) { cell.appendChild(el); place(el, fit); }      // the video stays live in its square
      else giveBack(el);
      el.getAnimations().forEach(a => a.cancel());                 // the flight's last frame must not stay pinned to it
      cell.style.opacity = 1; cl.remove(); gBusy = false;
    };
    Promise.all(gcells.flatMap(c => c.getAnimations().map(a => a.finished))).then(() => {
      if (!gridOn) return; gcells.forEach(c => { c.style.opacity = 1; c.getAnimations().forEach(a => a.cancel()); });
    }).catch(() => {});
  }
  function gridClose(k){
    if (!gridOn || gBusy) return;
    gBusy = true;
    const P = phone.getBoundingClientRect(), cell = gcells[k], cr = rel(cell.getBoundingClientRect(), P);
    // where the carousel will show slide k: settle it there (hidden), measure, then fly the square's image to it
    const back = vid.parentNode === gcells[0] ? true : false;
    if (back) { giveBack(vid); }
    gLeaving = true; pos = target = k; vel = 0; anim = false; render();
    const el = k === 0 ? vid : cell.querySelector('img'), box = stageBox(P);
    const tr = media(k).getBoundingClientRect();
    const to = { x: tr.left - P.left - box.x, y: tr.top - P.top - box.y, w: tr.width, h: tr.height };
    const n = natural(media(k)), fit = cellFit(k, cr.w, cr.h, n.w, n.h);
    const cl = makeClone(k); borrow(el); cl.appendChild(el); place(el, fit);
    let ov = null; if (CELLS[k].cls === 'dim') { ov = document.createElement('div'); ov.className = 'ov'; cl.appendChild(ov); }
    if (k === 0 && !userPaused && vid.paused) play();
    const R = parseFloat(getComputedStyle(cell).borderRadius) || 12;
    const o = { duration: G_CLOSE, easing: G_EASE, fill: 'forwards' };
    cell.getAnimations().forEach(a => a.cancel()); cell.style.opacity = 0;
    const a1 = cl.animate([{ ...px(cr), borderRadius: R + 'px' }, { ...px(box), borderRadius: '0px' }], o);
    el.animate([px(fit), px(to)], o);
    if (ov) ov.animate([{ opacity: 1 }, { opacity: 0 }], o);
    // the others drift back and fade, farthest first, so the last to go are the ones beside it
    const ds = gcells.map(c => { const r = rel(c.getBoundingClientRect(), P); return Math.hypot(r.x - cr.x, r.y - cr.y) / cr.h; });
    const dmax = Math.max(...ds);
    gcells.forEach((c, j) => {
      if (j === k) return;
      // hold exactly as it is now, then fade: fill 'both' keeps it there through its delay (without it the square blinks out
      // during the wait and pops back, which reads as a white flash across the grid)
      const cs = getComputedStyle(c), from = { opacity: cs.opacity, transform: cs.transform === 'none' ? 'none' : cs.transform, filter: cs.filter === 'none' ? 'blur(0px)' : cs.filter };
      c.getAnimations().forEach(a => a.cancel());
      c.style.opacity = from.opacity;
      // the entrance in reverse, as one smooth wave: farthest first, small steps, a soft fade with a slight drift back and out of focus
      c.animate([from, { opacity: 0, transform: 'scale(0.96)', filter: 'blur(4px)' }], { duration: G_LEAVE, delay: (dmax - ds[j]) * G_LSTEP, easing: G_SOFT, fill: 'both' });
    });
    animGG(0, G_UI); haptic([6]);
    a1.onfinish = () => {
      giveBack(el); el.getAnimations().forEach(a => a.cancel());
      stage.classList.remove('gq'); gridOn = false; gLeaving = false; phone.classList.remove('is-grid');
      $('gbtn').classList.remove('on'); $('gbtn').setAttribute('aria-pressed', 'false');
      gcells.forEach(c => { c.getAnimations().forEach(a => a.cancel()); c.style.opacity = 0; });
      render(); cl.remove(); gBusy = false;
    };
  }
  $('gbtn').addEventListener('click', (e) => { e.stopPropagation(); if (gridOn) gridClose(mod(Math.round(pos), N)); else gridOpen(); });
  $('dots').addEventListener('click', () => { if (gridOn) gridClose(mod(Math.round(pos), N)); });
  ggrid.addEventListener('click', (e) => { const c = e.target.closest('.gc'); if (c) gridClose(+c.dataset.k); });
  // ---------- landing: the boot fades up and grows in from its heel, then the page arrives in reading order ----------
  if (document.documentElement.classList.contains('landing')) {
    let landed = false;
    const land = () => {
      if (landed) return; landed = true;
      const html = document.documentElement, boot = $('boot');
      const vr = vid.getBoundingClientRect(), br = boot.getBoundingClientRect();
      const heelX = vr.left + vr.width / 2 - br.left, heelY = vr.top + vr.height * 0.9227 - br.top;   // the heel, in the boot's box
      html.classList.add('land-go'); void html.offsetWidth;      // CSS fades off first, or Safari runs them over the reveal (the header pops, vanishes, then fades in)
      html.classList.remove('landing'); setTimeout(() => html.classList.remove('land-go'), 1600);
      if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      boot.style.transformOrigin = heelX.toFixed(1) + 'px ' + heelY.toFixed(1) + 'px';
      boot.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 700, easing: EASE_FADE, fill: 'backwards' });
      boot.animate([{ transform: 'scale(0.9)' }, { transform: 'none' }], { duration: 1400, easing: 'cubic-bezier(0.16, 1, 0.3, 1)', fill: 'backwards' });
      reveal([[$('back'), null, 200], [document.querySelector('.phone > .heart'), null, 220], [$('cart'), null, 240],
              [document.querySelector('.phone > .title'), null, 280], [document.querySelector('.phone > .price'), null, 320], [$('dots'), null, 560], [$('gbtn'), null, 600]]);
      panel.animate([{ transform: 'translateY(100%)' }, { transform: 'none' }], { duration: SHEET_MS, delay: 420, easing: EASE_SHEET, fill: 'backwards' });
    };
    const bp = $('bposter');
    if (bp.complete && bp.naturalWidth) requestAnimationFrame(land);
    else { bp.addEventListener('load', () => requestAnimationFrame(land), { once: true }); bp.addEventListener('error', land, { once: true }); }
    setTimeout(land, 1500);   // never wait longer than this for the poster
  }
  if (document.documentElement.classList.contains('boot-placed')) {
    let data = null;
    try { data = JSON.parse(sessionStorage.getItem('pp-order') || 'null'); } catch (e) {}
    if (data) {
      lines = data.lines || []; renderOrder(data.method, data.o);
      state = 'placed'; vid.pause();
      phone.classList.add('is-placed', 'placed-clean');
      if (/[?&]still=1\b/.test(location.search)) history.replaceState(null, '', location.pathname + '?placed=1');   // already on screen: no entrance
      else { enterPlaced(); clearTimeout(cleanTimer); }
      document.documentElement.classList.add('placed-go');
    } else {
      document.documentElement.classList.remove('boot-placed');
      history.replaceState(null, '', location.pathname);
    }
  }
})();
</script>
</body>
</html>
'''

rep = {
  '__BACK__': glyph('back'),
  '__HEART__': '<svg class="g" viewBox="0 0 18 15" fill="none" overflow="visible"><path transform="translate(0.874 0.88)" d="M 8.125975608825684 13.220259666442871 L 1.0259751081466675 6.320259094238281 C -0.5740249156951904 4.720259070396423 -0.27402496337890625 1.720259189605713 1.7259750366210938 0.5202591419219971 C 3.4259750843048096 -0.47974085807800293 5.525974988937378 0.02025926113128662 6.725975036621094 1.5202592611312866 L 8.125975608825684 3.220259189605713 L 9.525975227355957 1.5202592611312866 C 10.725975275039673 0.02025926113128662 12.825975179672241 -0.47974085807800293 14.525975227355957 0.5202591419219971 C 16.525975227355957 1.720259189605713 16.825976014137268 4.720259070396423 15.22597599029541 6.320259094238281 L 8.125975608825684 13.220259666442871 Z" stroke="currentColor" stroke-width="1.5"/></svg>',
  '__CART__': '<svg class="g" viewBox="0 0 18 15" fill="none" overflow="visible"><path d="M0 3 L2.5714 15 L15.4286 15 L18 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  '__BAG0__N': glyph('bag-0', cls='n0'),
  '__BAG1__N': glyph('bag-1', cls='n1'),
  '__TITLE__': glyph('title', extra='data-fs="16" data-lines="2"'),
  '__PRICE__': glyph('price'),
  '__GET__': glyph('btn-get-it-now'),
  '__CHECKOUT__': glyph('btn-checkout-bar'),
  '__CHIP__': glyph('chip-your-size-9'),
  '__ADD__': glyph('btn-add-to-bag'),
  '__ADDED__': glyph('btn-added-to-bag', cls='t'),
  '__KEEP__': glyph('btn-keep-shopping'),
  '__APPLEPAY__': glyph('btn-apple-pay'),
  '__APPLEPAY2__': glyph('btn-apple-pay-2'),
  '__KEEP2__': glyph('btn-keep-shopping-2'),
}
for k, v in rep.items():
    html = html.replace(k, v)
open('/home/claude/proto/index.html', 'w').write(html)
# ---- version 2: the bag as cards (v2.html); everything else is shared ----
import importlib.util as _iu
_sp = _iu.spec_from_file_location('v2_parts', '/home/claude/proto/v2_parts.py'); _v2 = _iu.module_from_spec(_sp); _sp.loader.exec_module(_v2)
h2 = html.replace('<html lang="en">', '<html lang="en" class="v2">', 1)
h2 = h2.replace('<title>Predator Precision · prototype</title>', '<title>Predator Precision · prototype v2</title>', 1)
assert h2.count('</style>\n</head>') == 1 or h2.count('</style>') >= 1
i = h2.index('</style>'); h2 = h2[:i] + _v2.V2_CSS + h2[i:]
k = '<div class="u pay" id="pay"'; assert h2.count(k) == 1; h2 = h2.replace(k, _v2.V2_HTML.strip('\n') + '\n  ' + k)
j = h2.rindex('})();\n</script>'); h2 = h2[:j] + _v2.V2_JS + h2[j:]
open('/home/claude/proto/v2.html', 'w').write(h2)
print(len(html)//1024, 'KB')
