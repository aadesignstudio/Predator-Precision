# Version 2 of the prototype: the bag as cards (Figma: new 1, new 1b, new 1c).
# build.py writes index.html (version 1) and v2.html (this). Everything else is shared.

V2_CSS = r"""
/* ===================== VERSION 2: THE BAG AS CARDS ===================== */
html.v2 .panel, html.v2 .scrim{display:none!important}
/* the page in version 2: the bottom UI is the Add to bag button (44, 16 above the bottom). Pagination sits 48 above it,
   the photos end 24 above it, and the grid ends 48 above the pagination */
html.v2 .devpick{display:none}   /* the bag-contents picker is gone in v2; ?bag=3 still loads the three-item bag */
html.v2{ --kB: calc(var(--u) * 11 / 10); --kC: calc(var(--u) * 11 / 13); }   /* one pair across the version: 14 in the cards (15 for the page title), 11 for every label */
@media (max-width: 520px){ html.v2{ --kB: calc(11px / 10); --kC: calc(11px / 13); } }
html.v2{ --barh: calc(var(--u)*60 + var(--sab)); --dotgap: calc(var(--u)*16); --gow: 216; }   /* Add to bag is 216 wide, 3 times the pagination (72). */ /* pagination sits 16 above the button, the same 16 the button sits above the page's bottom edge */
/* the photos run to the bottom of the screen, under Add to bag (and Safari's bar), so the pagination can sit 24 above the button */
html.v2 .stage{height:calc(100% - var(--stop) + 2px)}
/* Add to bag is made of the same material as the pagination and the grid button: grey on white, dark glass over a photo, where its words turn white */
html.v2 .cs-go{transition:background-color .35s var(--ease-out),-webkit-backdrop-filter .35s,backdrop-filter .35s}
html.v2 .cs-go .l1,html.v2 .cs-go .l2,html.v2 .cs-go .l3{transition:color .35s var(--ease-out)}
html.v2 .phone.on-photo .cs-go{background:rgba(0,0,0,.35);-webkit-backdrop-filter:blur(50px);backdrop-filter:blur(50px)}
html.v2 .phone.on-photo .cs-go .l1,html.v2 .phone.on-photo .cs-go .l3,html.v2 .phone.is-open-cs .cs-go .l2{color:#fff}
html.v2 .phone.is-open-cs .cs-go{background:rgba(0,0,0,.35);-webkit-backdrop-filter:blur(50px);backdrop-filter:blur(50px)}
/* the order page: its two buttons are the flow's own buttons (44 tall, 12 round, 4 apart, 14 type), 16 above the bottom */
html.v2 .obtns{--kA: calc(var(--u) * 14 / 10);margin-top:calc(var(--u)*4);gap:calc(var(--u)*4)}
@media (max-width: 520px){ html.v2 .obtns{ --kA: calc(14px / 10); } }
html.v2 .okeep,html.v2 .odetb{height:calc(var(--u)*44)}
html.v2 .okeep{background:#000}
html.v2 .odetb{background:rgba(0,0,0,.1)}
html.v2 .ostack{padding-bottom:calc(var(--u)*16 + var(--sab))}
.cs{display:none}
html.v2 .cs{display:block;position:absolute;inset:0;z-index:12;pointer-events:none;
  --kA: calc(var(--u) * 14 / 10); --kB: calc(var(--u) * 11 / 10);
  --csb: calc(var(--u) * 16 + var(--sab));}
@media (max-width: 520px){ html.v2 .cs{ --kA: calc(14px / 10); --kB: calc(11px / 10); } }
.cs .g{display:block;color:inherit;fill:currentColor}
.cs .g path{fill:currentColor}
.cs-scrim{position:absolute;inset:0;background:rgba(0,0,0,.5);-webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px);opacity:0;visibility:hidden}
.cs.open .cs-scrim{pointer-events:auto}
/* text boxes: Figma measures from the text box, so each line sits in one (0.92 leading, 1.0 for the two-line names) */
.cs .tb{display:flex;align-items:center;height:calc(9.2 * var(--kA))}
.cs .tbs{display:flex;align-items:center;height:calc(9.2 * var(--kB))}
.cs .nm2{display:flex;flex-direction:column}
.cs .nm2 .g{margin:calc(1.2 * var(--kA)) 0}
.cs .dim{opacity:.65}
/* the button that becomes Checkout */
.cs-go{position:absolute;left:calc(var(--u) * (402 - var(--gow)) / 2);width:calc(var(--u) * var(--gow));bottom:var(--csb);height:calc(var(--u) * 44);border-radius:calc(var(--u) * 12);
  background:rgba(0,0,0,.1);overflow:hidden;pointer-events:auto;cursor:pointer;-webkit-tap-highlight-color:transparent;color:#000}
.cs-go .wh{position:absolute;inset:0;background:#fff;opacity:0}
.cs-go .lb{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.cs-go .l2,.cs-go .l3,.cs-go .l4,.cs-go .l5{opacity:0}
.cs-go .spin{width:calc(var(--u)*14);height:calc(var(--u)*14);border-radius:50%;border:2px solid rgba(0,0,0,.15);border-top-color:#0e0e0e;margin-right:calc(var(--u)*10);animation:spin .8s linear infinite}
/* Buy with Apple Pay opens up out of the top of Checkout, 4 above it */
.cs-ap{position:absolute;left:calc(var(--u) * 16);width:calc(var(--u) * 370);bottom:calc(var(--csb) + var(--u) * 48);height:0;border-radius:calc(var(--u) * 12);
  background:rgba(0,0,0,.35);-webkit-backdrop-filter:blur(50px);backdrop-filter:blur(50px);overflow:hidden;pointer-events:auto;cursor:pointer;color:#fff;visibility:hidden}
.cs-ap .lb{position:absolute;left:0;right:0;bottom:0;height:calc(var(--u) * 44);display:flex;align-items:center;justify-content:center}
/* the bag card opens up out of the top of Apple Pay, 4 above it */
.cs-card{position:absolute;left:calc(var(--u) * 16);width:calc(var(--u) * 370);bottom:calc(var(--csb) + var(--u) * 96);height:0;border-radius:calc(var(--u) * 12);
  background:rgba(0,0,0,.35);-webkit-backdrop-filter:blur(50px);backdrop-filter:blur(50px);overflow:hidden;pointer-events:auto;color:#fff;visibility:hidden}
.cs-in{position:absolute;left:0;right:0;top:0;padding:calc(var(--u) * 32) calc(var(--u) * 16) calc(var(--u) * 40)}
.cs-card.full .cs-in{bottom:0;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;scrollbar-width:none}
.cs-card.full .cs-in::-webkit-scrollbar{display:none}
.cs-head{position:relative;display:flex;align-items:center;justify-content:space-between;height:calc(9.2 * var(--kB));margin-bottom:calc(var(--u) * 32)}
.cs-pill{position:absolute;right:0;top:50%;transform:translateY(-50%);height:calc(var(--u) * 21.2);min-width:calc(var(--u) * 36);padding:0 calc(var(--u) * 12);border-radius:999px;
  background:rgba(0,0,0,.1);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.cs-pill > *{grid-area:1/1;display:flex;align-items:center}
.cs-pill .ch svg{width:calc(var(--u) * 12);height:calc(var(--u) * 12);color:#fff}
.cs-pill .ch{opacity:0}
.cs-pill.full{padding:0}
.cs-pill.full .pl{opacity:0}
.cs-pill.full .ch{opacity:1}
.cs-pill .pl,.cs-pill .ch{transition:opacity .28s var(--ease-fade)}
/* a product: in the short card, its name over its size and quantity; in the full bag, a picture on the left */
.cs-row{position:relative}
.cs-row + .cs-row{margin-top:calc(var(--u) * 16)}
.cs-th{position:absolute;left:0;top:0;width:calc(var(--u) * 60);height:calc(var(--u) * 60);border-radius:calc(var(--u) * 6);background:#fff;overflow:hidden;display:grid;place-items:center;opacity:0;pointer-events:none}
.cs-th img{width:100%;height:100%;object-fit:contain;display:block}
.cs-th svg{width:62%;height:62%}
.cs-tx{display:flex;flex-direction:column;gap:calc(var(--u) * 16)}
.cs-card.full .cs-row{min-height:calc(var(--u) * 60)}
/* in the full bag every row, another size of the boot included, sits 32 from the one above, like the other products */
.cs-card.full .cs-row + .cs-row{margin-top:calc(var(--u) * 32)}
.cs-card.full .cs-th{opacity:1}
/* the full bag's pictures are 60: the name and its size line sit beside it, 8 apart */
.cs-card.full .cs-tx{margin-left:calc(var(--u) * 76);gap:calc(var(--u) * 8)}
.cs-nmrow{display:flex;justify-content:space-between;align-items:flex-start}
.cs-ln{display:flex;align-items:center;justify-content:space-between;height:calc(var(--u) * 28)}
.cs-chip{height:calc(var(--u) * 28);padding:0 calc(var(--u) * 12);border-radius:calc(var(--u) * 6);background:rgba(0,0,0,.1);display:flex;align-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .25s var(--ease-fade),color .25s var(--ease-fade)}
.cs-chip.on{background:#fff;color:#000}
.cs-step{display:flex;align-items:center;gap:calc(var(--u) * 6)}
.cs-step i{width:calc(var(--u) * 28);height:calc(var(--u) * 28);border-radius:calc(var(--u) * 6);background:rgba(0,0,0,.1);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.cs-step i svg{width:calc(var(--u) * 12);height:calc(var(--u) * 12);color:#fff}
.cs-step .n{width:calc(var(--u) * 24);display:flex;justify-content:center}
.cs-add{margin-top:calc(var(--u) * 16);height:calc(9.2 * var(--kB));display:flex;align-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent;align-self:flex-start;width:max-content}
.cs-rule{height:1px;background:rgba(255,255,255,.1)}
.cs-oth{margin-top:calc(var(--u) * 32)}
.cs-oth .cs-rule{margin-bottom:calc(var(--u) * 32)}
.cs-oth .cs-row + .cs-row{margin-top:calc(var(--u) * 32)}
.cs-tot{margin-top:calc(var(--u) * 32)}
.cs-tot .cs-rule{margin-bottom:calc(var(--u) * 12)}
.cs-trow{display:flex;justify-content:space-between;align-items:flex-start}
.cs-tl{display:flex;flex-direction:column;gap:0}
/* the total's lines stack like a product name: same tight line pitch */
.cs-tl .tb{height:auto}
.cs-tl .tb .g{margin:calc(1.2 * var(--kA)) 0}
.cs-trow > .tb{height:auto}
.cs-trow > .tb .g{margin:calc(1.2 * var(--kA)) 0}
/* sizes open under the product being changed */
.cs-pick{margin-top:calc(var(--u) * 16);display:grid;grid-template-columns:repeat(4, 1fr);gap:calc(var(--u) * 6)}
.cs-gt{margin-top:calc(var(--u) * 16);display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--u) * 2);padding:calc(var(--u) * 2);height:calc(var(--u) * 40);box-sizing:border-box;border-radius:calc(var(--u) * 6);background:rgba(0,0,0,.1)}   /* as tall as a size cell, same corners */
.cs-gt + .cs-pick{margin-top:calc(var(--u) * 6)}
.cs-gt i{border-radius:calc(var(--u) * 4);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .25s var(--ease-fade),color .25s var(--ease-fade)}
.cs-gt i.on{background:#fff;color:#000}
/* more sizes of the boot in the short card: one name, then a line per size */
.cs-card:not(.full) .cs-row.nn{margin-top:calc(var(--u) * 8)}
.cs-pick .c{height:calc(var(--u) * 40);border-radius:calc(var(--u) * 6);background:rgba(0,0,0,.1);display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.cs-pick .c.on{background:#fff;color:#000}
.cs .ghost{position:absolute;pointer-events:none;margin:0}
/* checkout lives in the card: the same header as the bag (label left, pill right), the form under it, Place order on the white button */
.cs-card .ck{inset:0;z-index:2}
.cs-card .ck-top,.cs-card .ck-foot{display:none}
.cs-card .ck-title{left:0;right:0;top:calc(var(--u)*32);height:calc(9.2 * var(--kB));align-items:center;justify-content:center}
.cs-card .ck-back{left:calc(var(--u)*16);right:auto;top:calc(var(--u)*32 + 4.6 * var(--kB) - var(--u)*10.6);width:calc(var(--u)*36);height:calc(var(--u)*21.2);border-radius:999px;background:rgba(0,0,0,.1)}
.cs-card .ck-back svg{width:calc(var(--u)*12);height:calc(var(--u)*12)}
.cs-card .ck-scroll{padding:calc(var(--u)*73.2) calc(var(--u)*16) calc(var(--u)*32);
  -webkit-mask-image:linear-gradient(transparent calc(var(--u)*56), #000 calc(var(--u)*73), #000 calc(100% - var(--u)*24), transparent);mask-image:linear-gradient(transparent calc(var(--u)*56), #000 calc(var(--u)*73), #000 calc(100% - var(--u)*24), transparent)}
/* checkout lists the products the way the bag does: no container (in checkout a container means something to fill in),
   60 pictures radius 6, the name and its line 16 to the right and 8 apart, rows 32 apart */
.cs-card .ck-sum{background:none;padding:0;border-radius:0;gap:calc(var(--u) * 32)}
.cs-card .ck-item{align-items:center;gap:calc(var(--u) * 16)}   /* nothing to edit here, so the text centres on its picture */
.cs-card .ck-item .othumb{width:calc(var(--u) * 60);height:calc(var(--u) * 60);border-radius:calc(var(--u) * 6)}
.cs-card .ck-item .otext{gap:calc(var(--u) * 8)}
.cs-card .fld,.cs-card .opt,.cs-card .seg,.cs-card .handoff{background:rgba(0,0,0,.1)}
.cs-card .fld:focus,.cs-card .opt.on{background:rgba(0,0,0,.18)}
.cs-card .seg.on{background:#fcfcfc}
/* checkout fields type in NB Architekt: the input stays (16, so iOS doesn't zoom) but its own text is invisible, spaced in a monospace so
   every character takes the same width as a glyph; the glyphs, the placeholder and a caret are drawn over it */
html.v2 .fw{position:relative;display:block;flex:1;min-width:0}
html.v2 .fw > .fld{font-family:ui-monospace,"SF Mono",Menlo,monospace !important;color:transparent;-webkit-text-fill-color:transparent;caret-color:transparent}
html.v2 .fw > .fld::placeholder{color:transparent}
html.v2 .fw > .fld:-webkit-autofill{-webkit-text-fill-color:transparent}
html.v2 .fw .fg{position:absolute;inset:0;padding:0 calc(var(--u)*14);overflow:hidden;clip-path:inset(0 calc(var(--u)*14));pointer-events:none;display:flex;align-items:center;color:#fff}
html.v2 .fw .fgi{position:relative;display:flex;align-items:center;white-space:nowrap}
html.v2 .fw .fg .g{display:block;fill:currentColor;color:inherit;flex:none}
html.v2 .fw .fg.ph .fgi{opacity:.35}
html.v2 .fw .fc{position:absolute;top:50%;width:1.5px;height:calc(var(--u)*16);margin-top:calc(var(--u)*-8);background:#fff;border-radius:1px;opacity:0;animation:fcb 1s steps(1) infinite}
html.v2 .fw.on .fc{opacity:1}
@keyframes fcb{50%{visibility:hidden}}
/* fields stay at 16 (smaller makes iOS zoom in on focus), but sit tighter: 44 tall like the buttons */
.cs-card .fld{height:calc(var(--u)*44);padding:0 calc(var(--u)*14);border-radius:calc(var(--u)*12);font-size:16px}
.cs-card .opt{height:calc(var(--u)*52);padding:0 calc(var(--u)*14)}
.cs-card .seg{height:calc(var(--u)*36)}
.cs-card .ck-sec{margin-top:calc(var(--u)*24)}
.cs-card .ck-sec:first-child{margin-top:0}
.cs-card .ck-sec{gap:calc(var(--u)*6)}
.cs-card .ck-pair{gap:calc(var(--u)*6)}
html.v2 .phone.is-checkout .cs-in{visibility:hidden}
/* ---------- the desktop picture of the phone: Safari around the page (status bar on top, the tab bar at the bottom) ---------- */
.sf{display:none}
@media (min-aspect-ratio: 402/874) and (min-width: 521px){
  html.v2{ --sab: calc(var(--u) * 95); }                        /* the page ends above Safari's tab bar, as it does on the phone */
  html.v2.boot-placed .phone > .sf{display:block!important}
  html.v2 .sf{display:block;position:absolute;inset:0;z-index:19;pointer-events:none;color:#000;--sfg:rgba(255,255,255,.72);--sfl:rgba(0,0,0,.08)}
  html.v2 .phone.on-photo .sf,html.v2 .phone.is-open-cs .sf,html.v2 .phone.is-checkout .sf,html.v2 .phone.is-pay .sf{color:#fff;--sfg:rgba(44,44,46,.72);--sfl:rgba(255,255,255,.1)}
  .sf, .sf *{transition:color .35s var(--ease-fade),background-color .35s var(--ease-fade),border-color .35s var(--ease-fade)}
  .sf-sb{position:absolute;left:0;right:0;top:0;height:calc(var(--u)*62);font:600 calc(var(--u)*17)/1 -apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;letter-spacing:-.01em}
  .sf-sb .t{position:absolute;left:calc(var(--u)*42);width:calc(var(--u)*54);top:calc(var(--u)*23);text-align:center}
  .sf-sb .ic{position:absolute;right:calc(var(--u)*34);top:calc(var(--u)*24);display:flex;align-items:center;gap:calc(var(--u)*6)}
  .sf-sb .ic svg{display:block;height:calc(var(--u)*13);width:auto}
  .sf-bar > *{position:absolute;top:calc(var(--u)*778);height:calc(var(--u)*48);border-radius:999px;background:var(--sfg);
    -webkit-backdrop-filter:blur(24px) saturate(1.8);backdrop-filter:blur(24px) saturate(1.8);box-shadow:inset 0 0 0 .5px var(--sfl),0 calc(var(--u)*6) calc(var(--u)*24) rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center}
  .sf-back{left:calc(var(--u)*33);width:calc(var(--u)*48)}
  .sf-url{left:calc(var(--u)*89);width:calc(var(--u)*218);font:400 calc(var(--u)*15)/1 -apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;letter-spacing:-.01em}
  .sf-tabs{left:calc(var(--u)*315);width:calc(var(--u)*48)}
  .sf-bar svg{display:block;width:calc(var(--u)*22);height:calc(var(--u)*22)}
  .sf-url svg{position:absolute;top:50%;margin-top:calc(var(--u)*-9);width:calc(var(--u)*18);height:calc(var(--u)*18)}
  .sf-url svg:first-child{left:calc(var(--u)*14)}
  .sf-url svg:last-child{right:calc(var(--u)*14)}
  .sf-home{position:absolute;left:50%;bottom:calc(var(--u)*8);width:calc(var(--u)*140);height:calc(var(--u)*5);margin-left:calc(var(--u)*-70);border-radius:999px;background:currentColor}
}
html.v2 .ck{z-index:13}
html.v2 .payscrim{z-index:13}
html.v2 .phone.is-checkout .ck{clip-path:none!important;-webkit-clip-path:none!important}
html.v2 .phone.is-open-cs .devpick{opacity:0;pointer-events:none}
"""

V2_HTML = r"""
  <div class="sf" aria-hidden="true">
    <div class="sf-sb"><span class="t">9:41</span><span class="ic">
      <svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx=".8" fill="currentColor"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8" fill="currentColor"/><rect x="10" y="3" width="3" height="9" rx=".8" fill="currentColor"/><rect x="15" y="0" width="3" height="12" rx=".8" fill="currentColor"/></svg>
      <svg viewBox="0 0 16 12"><path d="M8 2.6c2.2 0 4.2.8 5.7 2.2l1.2-1.3C13.1 1.8 10.7.8 8 .8S2.9 1.8 1.1 3.5l1.2 1.3C3.8 3.4 5.8 2.6 8 2.6zm0 3.6c1.2 0 2.4.5 3.2 1.2l1.3-1.3C11.3 5 9.7 4.4 8 4.4S4.7 5 3.5 6.1l1.3 1.3C5.6 6.7 6.8 6.2 8 6.2zm0 3.6c.4 0 .9.2 1.2.5L8 11.5l-1.2-1.2c.3-.3.8-.5 1.2-.5z" fill="currentColor"/></svg>
      <svg viewBox="0 0 28 13"><rect x=".5" y=".5" width="24" height="12" rx="3.8" fill="none" stroke="currentColor" opacity=".4"/><rect x="2" y="2" width="21" height="9" rx="2.5" fill="currentColor"/><path d="M26 4.5v4c.8-.3 1.3-1.1 1.3-2s-.5-1.7-1.3-2z" fill="currentColor" opacity=".45"/></svg></span></div>
    <div class="sf-bar">
      <div class="sf-back"><svg viewBox="0 0 22 22"><path d="M13.5 4.5 7 11l6.5 6.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="sf-url"><svg viewBox="0 0 20 20"><path d="M3.5 6h13M3.5 10h13M3.5 14h8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>aaronjackson.studio</span><svg viewBox="0 0 20 20"><path d="M15.6 10.6A5.8 5.8 0 1 1 13.8 5.4M14.4 2.8v3.3h-3.3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="sf-tabs"><svg viewBox="0 0 22 22"><rect x="7" y="3.5" width="11.5" height="11.5" rx="2.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 8.2v8.2A2.6 2.6 0 0 0 6.6 19h8.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div>
    </div>
    <div class="sf-home"></div>
  </div>
  <div class="cs" id="cs" aria-live="polite">
    <div class="cs-scrim" id="csscrim"></div>
    <div class="cs-card" id="cscard" role="dialog" aria-label="Your bag"><div class="cs-in" id="csin"></div></div>
    <div class="cs-ap" id="csap" role="button" aria-label="Buy with Apple Pay"><div class="lb" id="csapl"></div></div>
    <div class="cs-go" id="csgo" role="button"><div class="wh"></div><div class="lb l1" id="csl1"></div><div class="lb l2" id="csl2"></div><div class="lb l3" id="csl3"></div><div class="lb l4" id="csl4"></div><div class="lb l5" id="csl5"></div></div>
  </div>
"""

V2_JS = r"""
  // ===================== VERSION 2: THE BAG AS CARDS =====================
  // Signed in, so the size is known: Add to bag adds it. The button widens into Checkout, Buy with Apple Pay opens up 4 above it,
  // and the bag card opens up 4 above that. Everything moves on one clock: the sheet curve, driven frame by frame.
  if (document.documentElement.classList.contains('v2')) (() => {
    const cs = $('cs'), card = $('cscard'), inn = $('csin'), ap = $('csap'), go = $('csgo'), scr = $('csscrim');
    const U = () => phone.getBoundingClientRect().width / 402;
    const ACCT = { size: '9', g: 'M' };                       // from the account
    // the sheet curve as a function, so every piece can be placed from one progress value
    const bez = (x1, y1, x2, y2) => t => { if (t <= 0) return 0; if (t >= 1) return 1;
      let u = t; for (let i = 0; i < 8; i++) { const cx = 3 * x1 * u * (1 - u) * (1 - u) + 3 * x2 * u * u * (1 - u) + u * u * u - t;
        const d = 3 * x1 * (1 - u) * (1 - u) + 6 * (x2 - x1) * u * (1 - u) + 3 * (1 - x2) * u * u; if (Math.abs(cx) < 1e-5 || !d) break; u -= cx / d; u = Math.min(1, Math.max(0, u)); }
      return 3 * y1 * u * (1 - u) * (1 - u) + 3 * y2 * u * u * (1 - u) + u * u * u; };
    const m = /cubic-bezier\(([^)]+)\)/.exec(EASE_SHEET), E = bez(...m[1].split(',').map(Number));
    const soft = bez(0.33, 0, 0.2, 1), clamp = v => Math.min(1, Math.max(0, v)), lerp = (a, b, t) => a + (b - a) * t;
    let open = false, full = false, pick = null, raf = 0, busy = false;
    $('csl1').innerHTML = T('Add to bag', 'A'); $('csl2').innerHTML = T('Checkout', 'A'); $('csl3').innerHTML = T('View bag', 'A');
    $('csapl').innerHTML = T('Buy with Apple Pay', 'A');

    const tb = (s, cls) => '<span class="tb ' + (cls || '') + '">' + T(s, 'A') + '</span>';
    const tbs = (s, cls) => '<span class="tbs ' + (cls || '') + '">' + T(s, 'B') + '</span>';
    const name2 = (a, b) => '<div class="nm2">' + T(a, 'A') + T(b, 'A') + '</div>';
    const step = (q, act) => '<div class="cs-step"><i data-a="' + act + '-dec" aria-label="' + (q > 1 ? 'Decrease' : 'Remove') + '">' + ICON.minus + '</i><span class="n">' + tb(q) + '</span><i data-a="' + act + '-inc" aria-label="Increase">' + ICON.plus + '</i></div>';
    const BOOT_IMG = '<img src="order-thumb.webp" alt="" decoding="async">';
    const items = () => lines.reduce((a, l) => a + l.qty, 0) + extrasCount();
    const others = () => multi && EXTRAS.length > 0;
    let vG = ACCT.g;                                          // the gender the open size grid shows
    const picker = (sizes, cur, key) => '<div class="cs-pick" data-f="pick-' + key + '-' + (key[0] === 'x' ? '' : vG) + '">' + sizes.map(z => '<div class="c' + (z === cur ? ' on' : '') + '" data-z="' + z + '" data-k="' + key + '">' + tbs(z) + '</div>').join('') + '</div>';
    const gtog = (key) => '<div class="cs-gt" data-f="gt-' + key + '"><i class="' + (vG === 'M' ? 'on' : '') + '" data-a="g" data-g="M">' + tbs("Men's") + '</i><i class="' + (vG === 'W' ? 'on' : '') + '" data-a="g" data-g="W">' + tbs("Women's") + '</i></div>';
    const bootPicker = (cur, curG, key) => gtog(key) + picker(vG === 'W' ? WSIZES : SIZES, curG === vG ? cur : null, key);
    const bootLabel = (z, g) => isMine(z, g) ? 'Your size · ' + z : (g === 'W' ? "Women's · " : "Men's · ") + z;

    function render(){
      const n = items();
      let h = '<div class="cs-head" data-f="head">' + tbs('Your bag') + '<div class="cs-pill' + (full ? ' full' : '') + '" id="cspill" data-f="pill" role="button" aria-label="' + (full ? 'Show less' : 'Show everything in your bag') + '">' +
        '<span class="pl">' + tbs(n + (n === 1 ? ' item' : ' items')) + '</span><span class="ch">' + ICON.down + '</span></div></div>';
      h += '<div class="cs-list">';
      lines.forEach((l, i) => {
        const key = 'b' + (l.id || (l.id = ++lineSeq));
        const named = full || i === 0;
        h += '<div class="cs-row' + (named ? '' : ' nn') + '" data-f="' + key + '"><div class="cs-th" data-f="' + key + 'th">' + BOOT_IMG + '</div><div class="cs-tx">' +
          (named ? '<div class="cs-nmrow" data-f="' + key + 'nm">' + name2('Predator® Precision', 'David Beckham') + '</div>' : '') +
          '<div class="cs-ln" data-f="' + key + 'ln"><div class="cs-chip' + (pick === i ? ' on' : '') + '" data-a="chip" data-i="' + i + '">' + tbs(bootLabel(l.size, l.g || 'M')) + '</div>' + step(l.qty, 'b' + i) + '</div></div></div>';
        if (pick === i) h += bootPicker(l.size, l.g || 'M', 'b' + i);
      });
      h += '<div class="cs-add tbs" data-a="add" data-f="add">' + T('+ Add another size', 'B') + '</div>';
      if (pick === 'new') h += bootPicker(null, null, 'new');
      h += '</div>';
      if (full && others()) {
        h += '<div class="cs-oth"><div class="cs-rule" data-f="orule"></div>';
        EXTRAS.forEach(x => {
          h += '<div class="cs-row" data-f="' + x.id + '"><div class="cs-th" data-f="' + x.id + 'th">' + x.art + '</div><div class="cs-tx">' +
            '<div class="cs-nmrow" data-f="' + x.id + 'nm">' + name2(x.name, '$' + x.price * x.qty) + '</div>' +
            '<div class="cs-ln" data-f="' + x.id + 'ln"><div class="cs-chip' + (pick === x.id ? ' on' : '') + '" data-a="chip" data-i="' + x.id + '">' + tbs('Size · ' + x.size) + '</div>' + step(x.qty, x.id) + '</div></div></div>';
          if (pick === x.id) h += picker(x.sizes, x.size, x.id);
        });
        h += '</div>';
      }
      h += '<div class="cs-tot" data-f="tot"><div class="cs-rule"></div><div class="cs-trow"><div class="cs-tl">' + tb('Subtotal', 'dim') + tb('Tax at checkout', 'dim') + tb('Free shipping', 'dim') + '</div>' + tb(money(total())) + '</div></div>';
      inn.innerHTML = h;
      card.classList.toggle('full', full);
      updateCart();
    }

    // ---- geometry: where every piece sits for a given state ----
    const gow = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--gow')) || 216;
    const goW = (o) => (o ? 370 : gow()) * U(), goL = (o) => (o ? 16 : (402 - gow()) / 2) * U();
    const natH = () => { const s = inn.style.cssText; inn.style.position = 'absolute'; inn.style.bottom = 'auto'; inn.style.overflow = 'visible'; const hh = inn.scrollHeight; inn.style.cssText = s; return hh; };
    const csbPx = () => parseFloat(getComputedStyle(go).bottom) || 16 * U();
    const cardBottom = (a) => csbPx() + 48 * U() + 44 * U() * a + 4 * U() * clamp(a * 4);   /* the two gaps become one only as Apple Pay folds right away */          // 4 above Apple Pay while it is there; 4 above Checkout when it has gone
    const fullH = (a = 1) => { const ph = phone.getBoundingClientRect().height, b = cardBottom(a); const hdr = parseFloat(getComputedStyle(phone).getPropertyValue('--hdr')) || 0;
      const top = hdr >= 0 && !(window.matchMedia && matchMedia('(max-width: 520px)').matches) ? 63 * U() : Math.max(16 * U(), envPx('top') + 8 * U());   // the desktop picture draws a status bar: stay 16 below its island
      return ph - b - top; };
    const cardTarget = () => full ? fullH(1) : Math.min(natH(), fullH(1));
    let cur = { p: 0, h: 0, a: 0, k: 0 };                      // what is on screen now: open, card height, Apple Pay open, in checkout
    function place(p, h, a = p, k = 0){
      cur = { p, h, a, k };
      // one path for width: Checkout, Apple Pay and the card all widen from the small button together
      const w = lerp(goW(false), goW(true), p), l = lerp(goL(false), goL(true), p);
      [go, ap, card].forEach(el => { el.style.width = w + 'px'; el.style.left = l + 'px'; });
      go.querySelector('.wh').style.opacity = k.toFixed(3);   // the button keeps its glass through the bag; it turns white only as it becomes Place order
      const inBagLabel = !!lines.length;
      $('csl1').style.opacity = inBagLabel ? 0 : clamp(1 - p * 2.2).toFixed(3);
      $('csl3').style.opacity = inBagLabel ? clamp(1 - p * 2.2).toFixed(3) : 0;
      const waiting = !$('ckwait').classList.contains('hide');
      $('csl2').style.opacity = (clamp((p - 0.35) / 0.5) * clamp(1 - k * 2)).toFixed(3);
      $('csl4').style.opacity = waiting ? 0 : clamp((k - 0.4) / 0.6).toFixed(3);
      $('csl5').style.opacity = waiting ? 1 : 0;
      const apH = 44 * U() * a;
      ap.style.height = apH + 'px';
      ap.style.backgroundColor = 'rgba(0,0,0,' + (0.35 + 0.65 * clamp((a - 0.3) / 0.7)).toFixed(3) + ')';   // glass first, solid black by the time it's full height
      $('csapl').style.opacity = clamp((a - 0.7) / 0.3).toFixed(3);   // no squashed, clipped label: it shows once the button has nearly its height
      card.style.bottom = cardBottom(a) + 'px';
      ap.style.visibility = a > 0.001 && p > 0.001 ? 'visible' : 'hidden';
      card.style.visibility = scr.style.visibility = p > 0.001 ? 'visible' : 'hidden';
      ap.style.opacity = clamp(Math.min(p, a) / 0.25).toFixed(3); card.style.opacity = clamp(p / 0.25).toFixed(3);
      card.style.height = h + 'px';
      scr.style.opacity = clamp(p).toFixed(3);
    }
    place(0, 0);

    // ---- motion: one clock for everything; each piece reads the same eased progress ----
    function run(dur, frame, done){
      cancelAnimationFrame(raf); const t0 = performance.now();
      const f = (now) => { const t = clamp((now - t0) / dur); frame(E(t), t); if (t < 1) raf = requestAnimationFrame(f); else { done && done(); } };
      raf = requestAnimationFrame(f); frame(0, 0);
    }
    // content enters in reading order, heavily overlapped: each piece fades and rises a little
    // Your bag and the item count arrive almost at once, pinned to the card's top corners, so you know where you are while it grows.
    // Each product then comes in welded: name, size line and + Add another size share one timeline (same opacity, same rise).
    function cascade(start, stepMs, rise){
      const ease = 'cubic-bezier(0.22, 1, 0.36, 1)';
      const head = inn.querySelector('[data-f="head"]');
      if (head) head.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 360, delay: 40, easing: ease, fill: 'backwards' });
      const top = [...inn.querySelectorAll('[data-f]')].filter(e => e !== head && !e.closest('[data-f="head"]') && e.offsetParent !== null && !e.dataset.f.endsWith('th')
        && !(e.parentElement && e.parentElement.closest('[data-f]') && inn.contains(e.parentElement.closest('[data-f]'))));
      let k = -1;
      top.forEach(el => {
        const f = el.dataset.f;
        if (f !== 'add') k++;                               // + Add another size rides with the product above it
        el.animate([{ opacity: 0, transform: 'translateY(' + rise + 'px)' }, { opacity: 1, transform: 'none' }],
          { duration: 520, delay: start + k * stepMs, easing: ease, fill: 'backwards' });
      });
      if (full) inn.querySelectorAll('.cs-th').forEach((el, k) => el.animate([{ opacity: 0, transform: 'scale(.92)' }, { opacity: 1, transform: 'none' }],
        { duration: 520, delay: start + k * stepMs * 2, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'backwards' }));
    }
    // the pagination and grid icon step out while the card is open and only come back once it has fully closed,
    // so nothing shows through the glass as it shrinks
    const pgEls = () => [document.querySelector('.dots'), document.querySelector('.gbtn')].filter(Boolean);
    let pgAnims = [];
    const pgHide = () => { pgAnims.forEach(a => a.cancel()); pgAnims = pgEls().map(el => el.animate([{ opacity: getComputedStyle(el).opacity }, { opacity: 0 }], { duration: 160, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' })); pgEls().forEach(el => el.style.pointerEvents = 'none'); };
    const pgShow = () => { pgAnims.forEach(a => a.cancel()); pgAnims = pgEls().map(el => { const a = el.animate([{ opacity: 0 }, { opacity: getComputedStyle(el).opacity }], { duration: 280, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }); return a; }); pgEls().forEach(el => el.style.pointerEvents = ''); };
    function openStack(){
      if (busy) return; open = true; busy = true; pick = null; state = 'sheet';
      cs.classList.add('open'); phone.classList.add('is-open-cs'); pgHide();
      render(); inn.scrollTop = 0;
      const h1 = cardTarget(), p0 = cur.p, h0 = cur.h;
      cascade(170, 60, 10 * U());                               // the details arrive as the card reaches its width
      run(SHEET_MS, (e) => place(lerp(p0, 1, e), lerp(h0, h1, e)), () => { busy = false; });
    }
    function closeStack(){
      if (busy && !open) return; open = false; busy = true; pick = null;
      phone.classList.remove('is-open-cs');
      inn.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' });
      const p0 = cur.p, h0 = cur.h;
      run(SHEET_MS, (e) => place(lerp(p0, 0, e), lerp(h0, 0, e), lerp(cur.a, 0, e)), () => {
        busy = false; cs.classList.remove('open'); inn.getAnimations().forEach(a => a.cancel()); full = false; card.classList.remove('full');
        pgShow();
        if (state === 'sheet') state = 'product';
      });
    }

    // ---- changes inside the open card: measure, change, then every piece rides from where it was to where it is ----
    const rel = (el) => { const r = el.getBoundingClientRect(), c = card.getBoundingClientRect(); return { x: r.left - c.left, y: r.top - c.top, w: r.width, h: r.height }; };
    function morph(change, opts){
      opts = opts || {};
      cancelAnimationFrame(raf);
      inn.querySelectorAll('[data-f]').forEach(el => { el.style.translate = ''; el.style.opacity = ''; el.style.scale = ''; });
      const before = new Map(); inn.querySelectorAll('[data-f]').forEach(el => { if (el.offsetParent !== null) before.set(el.dataset.f, { r: rel(el), el }); });
      const st0 = inn.scrollTop, h0 = cur.h, wasFullM = full;
      change();
      render();
      const h1 = cardTarget();
      if (opts.keepScroll) inn.scrollTop = st0;
      // where each piece lands, measured as if the card already had its new height
      card.style.height = h1 + 'px';
      const now = new Map(); inn.querySelectorAll('[data-f]').forEach(el => { if (el.offsetParent !== null) now.set(el.dataset.f, { r: rel(el), el }); });
      card.style.height = h0 + 'px';
      const movers = [], enters = [], leaves = [];
      now.forEach((v, k) => { const b = before.get(k); if (b) movers.push({ el: v.el, dx: b.r.x - v.r.x, dy: b.r.y - v.r.y }); else enters.push(v.el); });
      // a piece inside a piece that moves already rides with it: give it only the difference, or it travels twice
      const byEl = new Map(movers.map(m => [m.el, { dx: m.dx, dy: m.dy }]));   // raw deltas, measured against the card
      movers.forEach(m => { let p = m.el.parentElement; while (p && p !== inn) { const pm = byEl.get(p); if (pm) { m.dx -= pm.dx; m.dy -= pm.dy; break; } p = p.parentElement; } });
      before.forEach((v, k) => { if (!now.has(k) && !v.el.closest('[data-f]:not([data-f="' + k + '"])')?.isConnected) leaves.push(v); });
      // pieces that leave: a still copy fades where it was, riding with the card
      const ghosts = leaves.filter(v => !before.has(v.el.parentElement?.closest('[data-f]')?.dataset.f) || !now.has(v.el.parentElement?.closest('[data-f]')?.dataset.f))
        .map(v => { const g = v.el.cloneNode(true); g.classList.add('ghost'); g.removeAttribute('data-f'); g.querySelectorAll('[data-f]').forEach(x => x.removeAttribute('data-f'));
          Object.assign(g.style, { left: v.r.x + 'px', top: v.r.y + 'px', width: v.r.w + 'px', height: v.r.h + 'px' }); card.appendChild(g); return g; });
      // the thumbnails: in from the left, a little scale, as the names and sizes step across to make room
      // pictures only belong to the full bag: they come in when it opens, never for a new line in the short card
      const thIn = full ? enters.filter(e => e.classList.contains('cs-th')) : [], thOut = ghosts.filter(g => g.classList.contains('cs-th') && wasFullM);
      const enterOther = enters.filter(e => !e.classList.contains('cs-th'));
      run(SHEET_MS, (e, t) => {
        card.style.height = lerp(h0, h1, e) + 'px'; cur.h = lerp(h0, h1, e);
        movers.forEach(m => { m.el.style.translate = (m.dx * (1 - e)).toFixed(2) + 'px ' + (m.dy * (1 - e)).toFixed(2) + 'px'; });
        if (opts.thumbs !== false) {
          thIn.forEach(el => { const v = clamp((e - 0.1) / 0.75); el.style.opacity = v.toFixed(3); el.style.translate = (-24 * U() * (1 - e)).toFixed(2) + 'px 0'; el.style.scale = (0.9 + 0.1 * e).toFixed(4); });
          thOut.forEach(g => { g.style.opacity = clamp(1 - e / 0.6).toFixed(3); g.style.translate = (-24 * U() * e).toFixed(2) + 'px 0'; g.style.scale = (1 - 0.1 * e).toFixed(4); });
        }
        ghosts.forEach(g => {
          if (g.classList.contains('cs-th')) return;
          if (g.classList.contains('cs-pick')) {           // sizes being put away clear out quickly, settling back, before anything travels over them
            const v = soft(clamp(t / 0.22)); g.style.opacity = (1 - v).toFixed(3); g.style.translate = '0 ' + (-8 * U() * v).toFixed(2) + 'px'; g.style.scale = (1 - 0.03 * v).toFixed(4);
          } else g.style.opacity = clamp(1 - t / 0.35).toFixed(3); });
        enterOther.forEach((el, k) => { const d = 0.18 + k * 0.05, v = soft(clamp((t - d) / 0.5)); el.style.opacity = v.toFixed(3); el.style.translate = '0 ' + ((1 - v) * 10 * U()).toFixed(2) + 'px'; });
      }, () => {
        inn.querySelectorAll('[data-f]').forEach(el => { el.style.translate = ''; el.style.opacity = ''; el.style.scale = ''; });
        ghosts.forEach(g => g.remove()); card.style.height = h1 + 'px'; cur.h = h1;
      });
    }

    // ---- taps ----
    go.addEventListener('click', (e) => {
      e.stopPropagation(); haptic([6]);
      if (!open) {
        if (!lines.length) { lines = [{ size: ACCT.size, g: ACCT.g, qty: 1 }]; inBag = true; full = false; }
        else full = others();                                // View bag asks for the whole bag
        openStack(); return;
      }
      if (state === 'checkout') { $('ckplace').click(); return; }   // Place order
      toCheckout();
    });
    ap.addEventListener('click', (e) => { if (!open) return; openPay(e); });
    scr.addEventListener('click', () => { if (open && !busy) closeStack(); });
    card.addEventListener('click', (e) => {
      const t = e.target.closest('[data-a], .cs-pill, .c'); if (!t || busy) return; e.stopPropagation();
      if (t.classList.contains('cs-pill')) { haptic([6]); pick = null; morph(() => { full = !full; }); return; }
      if (t.classList.contains('c')) { haptic([6]); const z = t.dataset.z, k = t.dataset.k;
        morph(() => {
          if (k === 'new') { const same = lines.find(l => l.size === z && (l.g || 'M') === vG); if (same) same.qty++; else lines.push({ size: z, g: vG, qty: 1 }); }
          else if (k[0] === 'b') { const l = lines[+k.slice(1)]; l.size = z; l.g = vG; }
          else { const x = EXTRAS.find(x => x.id === k); if (x) x.size = z; }
          pick = null; }, { keepScroll: true }); return; }
      const a = t.dataset.a;
      if (a === 'chip') { haptic([6]); const i = t.dataset.i, v = isX(i) ? i : +i; morph(() => { pick = pick === v ? null : v; if (!isX(i)) vG = lines[v].g || 'M'; }, { keepScroll: true }); return; }
      if (a === 'add') { haptic([6]); morph(() => { pick = pick === 'new' ? null : 'new'; vG = ACCT.g; }, { keepScroll: true }); return; }
      if (a === 'g') { if (t.dataset.g === vG) return; haptic([6]); morph(() => { vG = t.dataset.g; }, { keepScroll: true }); return; }
      const mm = /^(b(\d+)|x\d+)-(inc|dec)$/.exec(a);
      if (mm) { haptic([6]);
        const isB = mm[2] !== undefined, idx = +mm[2], x = isB ? null : EXTRAS.find(x => x.id === mm[1]);
        const q = isB ? lines[idx].qty : x.qty;
        if (mm[3] === 'inc' || q > 1) {                     // quantity only: the number changes in place
          if (isB) lines[idx].qty += mm[3] === 'inc' ? 1 : -1; else x.qty += mm[3] === 'inc' ? 1 : -1;
          morph(() => {}, { keepScroll: true }); return; }
        // the minus at 1 removes it
        if (isB && lines.length === 1) { lines = []; inBag = false; updateCart(); closeStack(); return; }
        morph(() => { if (isB) lines.splice(idx, 1); else EXTRAS.splice(EXTRAS.indexOf(x), 1); pick = null; if (!others() && lines.length < 2) full = false; }, { keepScroll: true });
      }
    });
    // swipe down: the full bag goes back to the short card; the short card closes
    { let y0 = null;
      card.addEventListener('touchstart', e => { y0 = (state !== 'checkout' && inn.scrollTop <= 0 && !e.target.closest('.c, .cs-step i, .ck')) ? e.touches[0].clientY : null; }, { passive: true });
      card.addEventListener('touchmove', e => { if (y0 !== null && e.touches[0].clientY - y0 > 56) { y0 = null; if (busy) return; haptic([6]); if (full) morph(() => { full = false; pick = null; }); else closeStack(); } }, { passive: true });
      card.addEventListener('touchend', () => { y0 = null; }, { passive: true }); }

    // ---- checkout stays in the card: it grows to full height, Apple Pay folds away under it, Checkout becomes Place order ----
    card.appendChild($('ck'));
    $('cktitle').innerHTML = T('Checkout', 'B');
    const mirror = () => { $('csl4').innerHTML = $('cklab').innerHTML; $('csl5').innerHTML = $('ckwait').innerHTML; place(cur.p, cur.h, cur.a, cur.k); };
    new MutationObserver(mirror).observe($('cklab'), { childList: true, subtree: true });
    new MutationObserver(mirror).observe($('ckwait'), { childList: true, attributes: true, attributeFilter: ['class'] });
    function toCheckout(){
      if (busy) return; busy = true; haptic([6]); pick = null;
      renderCheckout(); mirror(); $('ckscroll').scrollTop = 0;
      inn.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, easing: 'cubic-bezier(0.45, 0, 0.2, 1)', fill: 'forwards' });
      const h0 = cur.h, h1 = fullH(0);
      run(SHEET_MS, (e, t) => {
        place(1, lerp(h0, h1, e), 1 - e, e);
        if (t > 0.22 && !phone.classList.contains('is-checkout')) { phone.classList.add('is-checkout'); state = 'checkout'; }
      }, () => { busy = false; });
    }
    function fromCheckout(){
      if (busy) return; busy = true;
      document.activeElement && document.activeElement.blur && document.activeElement.blur();
      phone.classList.remove('is-checkout'); state = 'sheet';
      inn.getAnimations().forEach(a => a.cancel());
      render(); inn.scrollTop = 0;
      const h0 = cur.h, h1 = cardTarget();
      cascade(160, 40, 10 * U());
      run(SHEET_MS, (e) => place(1, lerp(h0, h1, e), e, 1 - e), () => { busy = false; });
    }
    $('ckback').removeEventListener('click', closeCheckout); $('ckback').addEventListener('click', (e) => { e.stopPropagation(); fromCheckout(); });
    // after Apple Pay is cancelled the card is still there; after paying, the order page takes over as before
    const devp = document.getElementById('devpick');
    if (devp) devp.addEventListener('click', () => { if (!open) updateCart(); });
    updateCart();
  })();

  // ---------- checkout fields drawn in NB Architekt ----------
  if (document.documentElement.classList.contains('v2')) (function glyphFields(){
    const flds = [...document.querySelectorAll('#ck .fld')];
    let adv = 0;
    const measure = () => {
      const probe = document.createElement('span'); probe.style.cssText = 'position:absolute;visibility:hidden';
      probe.innerHTML = T('MMMMMMMMMM', 'A'); $('cscard').appendChild(probe);
      const w = probe.firstChild.getBoundingClientRect().width / 10; probe.remove();
      if (!w) return false;
      adv = w;
      const cs = getComputedStyle(flds[0]), m = document.createElement('span');
      m.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;letter-spacing:0;font-family:' + cs.fontFamily + ';font-size:' + cs.fontSize + ';font-weight:' + cs.fontWeight;
      m.textContent = 'MMMMMMMMMM'; document.body.appendChild(m);
      const mono = m.getBoundingClientRect().width / 10; m.remove();
      flds.forEach(x => x.style.letterSpacing = (adv - mono) + 'px');
      return true;
    };
    flds.forEach(f => {
      if (f.type === 'email') f.type = 'text';   // email fields hide their caret position; inputmode still brings up the email keyboard
      const w = document.createElement('span'); w.className = 'fw';
      if (f.style.flex) { w.style.flex = f.style.flex; f.style.flex = ''; }
      f.parentNode.insertBefore(w, f); w.appendChild(f);
      w.insertAdjacentHTML('beforeend', '<span class="fg"><span class="fgi"></span></span><span class="fc"></span>');
      const fg = w.querySelector('.fg'), fgi = w.querySelector('.fgi'), fc = w.querySelector('.fc');
      const draw = () => {
        if (!adv && !measure()) return;
        const v = f.value, ph = !v;
        fg.classList.toggle('ph', ph);
        fgi.innerHTML = T(ph ? f.placeholder : v, 'A');
        fgi.style.transform = 'translateX(' + (-f.scrollLeft) + 'px)';
        const pad = parseFloat(getComputedStyle(fg).paddingLeft);
        const at = f.selectionStart == null ? v.length : f.selectionStart;
        fc.style.left = (pad + at * adv - f.scrollLeft) + 'px';
        fc.style.animation = 'none'; void fc.offsetWidth; fc.style.animation = '';
      };
      f._draw = draw;
      ['input','change','keyup','click','select','scroll'].forEach(e => f.addEventListener(e, () => requestAnimationFrame(draw)));
      f.addEventListener('focus', () => { w.classList.add('on'); requestAnimationFrame(draw); });
      f.addEventListener('blur', () => w.classList.remove('on'));
      f.addEventListener('animationstart', draw);
    });
    document.addEventListener('selectionchange', () => { const a = document.activeElement; if (a && a._draw) a._draw(); });
    const all = () => { adv = 0; flds.forEach(f => f._draw()); };
    new MutationObserver(() => requestAnimationFrame(all)).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', () => requestAnimationFrame(all));
    requestAnimationFrame(all);
  })();

"""
