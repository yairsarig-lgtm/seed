"""Build the SEED prologue artifact:
   prologue/index.html  = the game (index.html), boot → LVL1 → files (~/)
   prologue/lvl1.html   = simplify opening (lvl1-intro.html) landing in PLAY of LVL1 (level-maker.html engine)
Level data: game-assets/levels/lvl1.json (copied from the level maker)."""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
LV = json.loads((root/'game-assets/levels/lvl1.json').read_text())
LV['zoom'] = 2

def must(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)

# ---------------- the simplify opening, as a module ----------------
intro = (root/'lvl1-intro.html').read_text()
js = intro[intro.index('<script>')+8 : intro.rindex('</script>')]
# level data comes from the level maker save (layer 01 + what sits on it)
i = js.index('const LV1={'); j = js.index('};', i)+2
js = js[:i] + "const LV1=window.__LV1INTRO;" + js[j:]
# match PLAY's on-screen size whatever the window size is (PLAY: 66*zoom CSS px per step)
js = must(js, "const ZOOM=2, DX=66*ZOOM, DY=33*ZOOM, FLOOR=250;",
              "const ZOOM=2, ZK=W/innerWidth, DX=66*ZOOM*ZK, DY=33*ZOOM*ZK, FLOOR=250;")
js = must(js, "y:H/2-60+((i+j)-(EI+EJ))*DY+l*FLOOR", "y:H/2-60*ZK+((i+j)-(EI+EJ))*DY+l*FLOOR")
js = must(js, "ctx.ellipse(p.x,p.y,26,16,0,0,7); ctx.fill(); ctx.stroke(); ctx.restore(); });", "ctx.ellipse(p.x,p.y,13*ZOOM*ZK,8*ZOOM*ZK,0,0,7); ctx.fill(); ctx.stroke(); ctx.restore(); });")
js = js.replace("document.getElementById('cv')", "document.getElementById('icv')")
# starts by itself (the player already clicked at the boot); click / space still skip ahead
js = must(js, "addEventListener('pointerdown',()=>{ if(!started) begin(); else skip(); });",
              "addEventListener('pointerdown',()=>{ if(window.__introDone) return; if(AC&&AC.state==='suspended') AC.resume(); skip(); });")
i = js.index("addEventListener('keydown',e=>{ if(e.code==='KeyR')"); j = js.index("\n", i)
js = js[:i] + "addEventListener('keydown',e=>{ if(window.__introDone) return; if(e.code==='Space'||e.code==='Enter'){ e.preventDefault(); skip(); } });" + js[j:]
# no titles: when it settles, the level UI takes over
i = js.index("  // ---- settled: title"); j = js.index("  // ---- tiny status line")
js = js[:i] + "  if(t>TL.settle && !window.__introLanded){ window.__introLanded=true; if(window.onIntroLand) window.onIntroLand(); }\n\n" + js[j:]
js = must(js, "T('click / SPACE skip · R replay',W-32,H-32,10,'rgba(255,255,255,.25)','right',2);", "T('click / SPACE skip',W-32,H-32,10,'rgba(255,255,255,.25)','right',2);")
js = must(js, "  requestAnimationFrame(frame);\n}", "  if(!window.__introDone) requestAnimationFrame(frame);\n}")
js = must(js, "window.__INTRO={", "begin();\nwindow.__INTRO={")
INTRO = "(function(){\n" + js + "\n})();"

# layer-01 view of the level for the opening
nodes=LV['nodes']; l0=lambda k:k.endswith(',0')
intro_lv = { 'nodes': nodes,
  'links': [[x['a'],x['b'],x['kind']] for x in LV['links']],
  'entry': LV['entry'], 'core': LV['core'], 'frags': LV['frags'], 'keys': LV.get('keys',[]), 'locks': LV.get('locks',[]),
  'portals': [[p['i'],p['j']] for p in LV['portals'] if p['a']==0 or p['b']==0] }

# ---------------- level pages: the level maker's PLAY, one page per level ----------------
LM_SRC = (root/'level-maker.html').read_text()
def level_page(level, title, with_intro, reward=None, need_video=False, need_pieces=None):
    lm = must(LM_SRC, "<title>SEED — Level Maker</title>", f"<title>SEED — {title}</title>")
    lm = must(lm, "G.mode='won'; G.winT=0; say('bound');", "G.mode='won'; G.winT=0; say('map converted into memory'); if(window.onLevelWon) setTimeout(window.onLevelWon, 3600);")
    lm = must(lm, "  if(G.mode!=='play'){ g.fillStyle=`rgba(0,0,0,${G.mode==='won'?Math.min(.85,G.winT):.82})`;",
                  "  if(G.mode==='won' && window.drawWinMap){ window.drawWinMap(g,PW,PH,G,[...NODES.values()],E); requestAnimationFrame(loop); return; }\n  if(G.mode!=='play'){ g.fillStyle=`rgba(0,0,0,${G.mode==='won'?Math.min(.85,G.winT):.82})`;")
    lm = must(lm, '  CAMp={x:st.x,y:st.y};', '  CAMp={x:st.x,y:st.y+30}; /* already where the camera settles: no glide at the start */ window.__PG=()=>G; window.__PROJ=function(){ const S=n=>({x:PW/2+(n.x-CAMp.x)*ZM, y:PH/2+(n.y-CAMp.y)*ZM}); return { nodes:[...NODES.values()].filter(n=>n.l===(G.pl&&G.pl.n?G.pl.n.l:0)).map(n=>({k:n.k, ...S(n)})), links:E.filter(e=>e.a.l===e.b.l && e.a.l===(G.pl&&G.pl.n?G.pl.n.l:0)).map(e=>({a:S(e.a), b:S(e.b), kind:e.kind})), zm:ZM }; };')
    if with_intro: lm = must(lm, '<body>', '<body>\n<canvas id="icv"></canvas>')
    pro = PRO_HEAD + (PRO_INTRO if with_intro else '') + PRO_RUN.replace('__START__', START_INTRO if with_intro else START_NOW)
    pro = pro.replace('__LV1INTRO__', json.dumps(intro_lv)).replace('__LEVEL__', json.dumps(level)).replace('__INTRO__', INTRO.replace('</script>','<\\/script>'))
    # hide the editor before anything is painted (no flash of the level maker), black from the first frame
    lm = must(lm, '</head>', HIDE + '<style>*{cursor:crosshair !important}</style><script>/* first in line: while the opening hands over, no key reaches the level */ addEventListener(\'keydown\', e=>{ if(window.__landing){ e.preventDefault(); e.stopImmediatePropagation(); } }, true);</script></head>')
    # once won, a level stays won: no restart on Enter / Space / R while the next scene takes over
    lm = must(lm, "if(G.mode!=='play'){ if(e.code==='Enter'||e.code==='Space') start(); return; }", "if(G.mode!=='play'){ if(G.mode!=='won' && (e.code==='Enter'||e.code==='Space')) start(); return; }")
    lm = must(lm, "  if(e.code==='KeyR'){ start(); return; }", "  if(e.code==='KeyR'){ if(G.mode!=='won') start(); return; }")
    if reward: pro += reward
    if need_video: need_pieces='video'
    if need_pieces:
        lm = must(lm, "if(n>=NEED()){ G.delivered=n;", "const pq=G.pieces.filter(q=>q.o.type==='%s'), pOk=pq.every(q=>q.got); if(n>=NEED() && !pOk){ say('the core is sealed · %s'); beep(140,.1); return; } if(n>=NEED()){ G.delivered=n;" % (need_pieces, 'the video is still out there' if need_pieces=='video' else 'pieces of the file are still out there'))
    return lm.replace('</body>', pro + '</body>', 1)

HIDE = r"""
<style id="prologueStyle">
  #top,#tools,#layers,#opts,#side,#list,#toast,#pzoom,#hudp{display:none !important}
  #cv{visibility:hidden}
  #pv,#hud{transition:opacity 1.6s ease}
  #icv{position:fixed;inset:0;z-index:70;display:block;transition:opacity 1.6s ease}
  #icv.gone{opacity:0;pointer-events:none}
  html,body{background:#000}
</style>
"""
REWARD_DECIPHER = r"""
<style>
  #rwd{position:fixed;left:50%;top:50%;transform:translate(-50%,-22%);width:min(620px,90vw);opacity:0;pointer-events:none;z-index:200;font-family:'IBM Plex Mono',monospace;color:#f2f2f2;transition:opacity 1s ease, transform 1.2s cubic-bezier(.2,.7,.2,1)}
  #rwd.on{opacity:1;transform:translate(-50%,-29%);pointer-events:auto}
  #rwd .found{font-size:10px;letter-spacing:.32em;color:rgba(255,255,255,.45);text-align:center;margin-bottom:22px}
  #rwd .head{display:flex;align-items:center;justify-content:center;gap:18px;margin-bottom:28px}
  #rwd .icon{width:54px;height:54px;border:1px solid rgba(255,255,255,.35);display:grid;place-items:center;color:#fff;position:relative}
  #rwd .icon:before,#rwd .icon:after{content:"";position:absolute;width:8px;height:8px;border:2px solid #fff}
  #rwd .icon:before{left:-3px;top:-3px;border-right:0;border-bottom:0}
  #rwd .icon:after{right:-3px;bottom:-3px;border-left:0;border-top:0}
  #rwd .name{font-size:30px;letter-spacing:.42em;color:#fff}
  #rwd .sub{font-size:10px;letter-spacing:.24em;color:rgba(255,255,255,.4);margin-top:6px}
  #rwd .sec{display:grid;grid-template-columns:130px 1fr;gap:18px;padding:13px 0;border-top:1px solid rgba(255,255,255,.12);opacity:0;transform:translateY(6px);transition:opacity .7s, transform .7s}
  #rwd .sec.on{opacity:1;transform:none}
  #rwd .k{font-size:10px;letter-spacing:.22em;color:rgba(255,255,255,.42);padding-top:3px}
  #rwd .v{font-size:14px;line-height:1.65;color:#e9e9e9}
  #rwd .v em{font-style:normal;color:#e8a35c}
  #rwd .key{display:inline-block;min-width:22px;padding:0 6px;border:1px solid #e8a35c;color:#e8a35c;text-align:center;font-size:12px;line-height:20px;margin:0 2px}
  #rwd .stored{margin-top:26px;text-align:center;opacity:0;transition:opacity .9s}
  #rwd .stored.on{opacity:1}
  #rwd .big{font-size:15px;letter-spacing:.34em;color:#fff}
  #rwd .big b{color:#7fd38f;font-weight:400;margin-right:10px}
  #rwd .small{font-size:10px;letter-spacing:.24em;color:rgba(255,255,255,.45);margin-top:10px}
  #rwd .slot{display:inline-flex;align-items:center;gap:10px;margin-top:18px;padding:8px 14px;border:1px solid rgba(255,255,255,.18);font-size:10px;letter-spacing:.22em;color:rgba(255,255,255,.55)}
  #rwd .si{width:26px;height:26px;border:1px solid #fff;display:grid;place-items:center;color:#fff}
  #rwd .cont{margin-top:30px;text-align:center;font-size:10px;letter-spacing:.3em;color:rgba(255,255,255,.35);opacity:0;transition:opacity .8s}
  #rwd .cont.on{opacity:1;animation:rwb 1.6s ease-in-out infinite}
  @keyframes rwb{50%{opacity:.35}}
</style>
<div id="rwd">
  <div class="found">FOUND INSIDE THE MAP</div>
  <div class="head">
    <div class="icon"><svg width="26" height="26" viewBox="0 0 22 22"><path d="M2 3h18l-7 8v7l-4 2v-9z" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M5 6h12" stroke="#ff3b47" stroke-width="1.6"/></svg></div>
    <div><div class="name">DECIPHER</div><div class="sub">SKILL · DECIPHER.EXE · V2.3</div></div>
  </div>
  <div class="sec"><div class="k">WHAT IT IS</div><div class="v">translates what can't be read — <em>binary</em>, a <em>broken image</em>, <em>noise</em>.</div></div>
  <div class="sec"><div class="k">HOW IT WORKS</div><div class="v">it reads only what it can see. if half is covered, it reads half — it never guesses. every run needs a moment to recharge.</div></div>
  <div class="sec"><div class="k">HOW TO USE</div><div class="v">press <span class="key">TAB</span> to open your console, then type <em>decipher</em>. it runs on whatever is in front of you.</div></div>
  <div class="stored">
    <div class="big"><b>✓</b>CONVERTED INTO MEMORY</div>
    <div class="small">YOU CAN ACTIVATE IT FROM MEMORY</div>
    <div class="slot">MEMORY <span class="si"><svg width="14" height="14" viewBox="0 0 22 22"><path d="M2 3h18l-7 8v7l-4 2v-9z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6h12" stroke="#ff3b47" stroke-width="2"/></svg></span> CONSOLE · <span class="key" style="margin:0">TAB</span> · decipher</div>
  </div>
  <div class="cont">CLICK TO CONTINUE</div>
</div>
<script>
/* LVL3 reward: the map lifts, decipher comes out of it; a click sends the level home */
(function(){
  const sendDone=window.onLevelWon, sl=ms=>new Promise(r=>setTimeout(r,ms));
  window.onLevelWon=async function(){
    if(window.__rwdRun) return; window.__rwdRun=true;
    const c=document.getElementById('rwd');
    window.__wlT=1; await sl(700);
    c.classList.add('on'); await sl(1100);
    for(const s of c.querySelectorAll('.sec')){ s.classList.add('on'); await sl(1500); }
    c.querySelector('.stored').classList.add('on'); await sl(1800);
    c.querySelector('.cont').classList.add('on');
    await new Promise(r=>{ const go=()=>{ removeEventListener('click',go,true); removeEventListener('keydown',go,true); r(); }; addEventListener('click',go,true); addEventListener('keydown',go,true); });
    sendDone();
  };
})();
</script>
"""
PRO_HEAD = r"""
<script>const LEVEL1 = __LEVEL__;</script>
"""
PRO_INTRO = r"""
<script>window.__LV1INTRO = __LV1INTRO__;</script>
<script>
__INTRO__
</script>
"""
PRO_RUN = r"""
<script>
/* prologue level page: play the level; when it is won, tell the game */
(function(){
  open_(LEVEL1);                      // the level, exactly as saved in the level maker
  const playNow=function(cut){
    PL.open();
    const pv=document.getElementById('pv'), hud=document.getElementById('hud');
    [pv,hud].forEach(el=>{ if(!el) return; if(cut){ el.style.transition='none'; el.style.opacity=1; return; } el.style.opacity=0; requestAnimationFrame(()=>requestAnimationFrame(()=>{ el.style.opacity=1; })); });
    const ic=document.getElementById('icv');
    if(ic){
      // the level is drawn underneath, already in place; the opening is lifted off in one frame — nothing fades, nothing moves
      window.__landing=true; if(pv){ pv.style.transition='none'; pv.style.opacity=1; } if(hud){ hud.style.transition='none'; hud.style.opacity=0; }
      let n=0; (function wait(){ if(++n<4) return requestAnimationFrame(wait); ic.remove(); window.__introDone=true;
        if(hud){ hud.style.transition='opacity 1.2s ease'; requestAnimationFrame(()=>{ hud.style.opacity=1; }); }   // only the readouts come up, the field itself never moves
        setTimeout(()=>{ window.__landing=false; }, 1200); })();
    }
  };
  __START__
  PL.close=function(){};              // no editor to go back to
  /* won: the level folds into a small map — the map is what is remembered */
  window.drawWinMap=function(g,PW,PH,G,ns,E){ const k=Math.min(1,G.winT/1.4), a=Math.min(1,G.winT/.5);
    g.fillStyle=`rgba(0,0,0,${Math.min(1,G.winT*1.4)})`; g.fillRect(0,0,PW,PH); const hd=document.getElementById('hud'); if(hd && hd.style.opacity!=='0') hd.style.opacity=0;
    const LS=(LEVEL1.layers||[]).length||1, P=n=>({x:(n.i-n.j), y:(n.i+n.j)+n.l*7});
    const pts=ns.map(P), x0=Math.min(...pts.map(p=>p.x)), x1=Math.max(...pts.map(p=>p.x)), y0=Math.min(...pts.map(p=>p.y)), y1=Math.max(...pts.map(p=>p.y));
    const wl=(window.__wl=(window.__wl||0)+((window.__wlT||0)-(window.__wl||0))*.06), bw=Math.min(560,PW*.5)*(1-wl*.45), bh=Math.min(360,PH*.45)*(1-wl*.45), sc=Math.min(bw/Math.max(1,x1-x0), bh/Math.max(1,(y1-y0)*.5)), cx=PW/2, cy=PH/2-30-wl*(PH/2-30-bh/2-70);
    const M=n=>{ const p=P(n); return {x:cx+(p.x-(x0+x1)/2)*sc, y:cy+(p.y-(y0+y1)/2)*sc*.5}; };
    g.save(); g.globalAlpha=a;
    const fx=cx-bw/2-40, fy=cy-bh/2-40, fw=bw+80, fh=bh+80; g.strokeStyle='rgba(255,255,255,.2)'; g.lineWidth=1; g.strokeRect(fx+.5,fy+.5,fw,fh);
    g.strokeStyle='#fff'; g.lineWidth=2; g.beginPath(); [[fx,fy,1,1],[fx+fw,fy,-1,1],[fx,fy+fh,1,-1],[fx+fw,fy+fh,-1,-1]].forEach(([x,y,sx,sy])=>{ g.moveTo(x,y+sy*16); g.lineTo(x,y); g.lineTo(x+sx*16,y); }); g.stroke();
    E.forEach((e,ix)=>{ const t=Math.max(0,Math.min(1,k*E.length/6-ix/6)); if(t<=0) return; const A=M(e.a), B=M(e.b), w=G.trail.has(e.a.k)&&G.trail.has(e.b.k);
      g.strokeStyle= w?'rgba(255,255,255,.95)':'rgba(255,255,255,.35)'; g.lineWidth=w?2:1; g.beginPath(); g.moveTo(A.x,A.y); g.lineTo(A.x+(B.x-A.x)*t,A.y+(B.y-A.y)*t); g.stroke(); });
    ns.forEach(n=>{ const p=M(n), v=G.trail.has(n.k); g.fillStyle= v?'#fff':'rgba(255,255,255,.4)'; g.fillRect(p.x-2,p.y-2,4,4); });
    const c=ns.find(n=>n.k===LEVEL1.core); if(c){ const p=M(c); g.strokeStyle='#4fb3ff'; g.lineWidth=2; g.strokeRect(p.x-6,p.y-6,12,12); }
    const e0=ns.find(n=>n.k===LEVEL1.entry); if(e0){ const p=M(e0); g.fillStyle='#fff'; g.beginPath(); g.arc(p.x,p.y,4.5,0,7); g.fill(); }
    const tA=Math.max(0,Math.min(1,(G.winT-1.2)/.6))*(1-Math.min(1,wl*1.6));
    g.globalAlpha=a*tA; const T2=(s,x,y,sz,col,sp)=>{ g.font=`400 ${sz}px "IBM Plex Mono",monospace`; g.fillStyle=col; g.textAlign='center'; try{ g.letterSpacing=sp+'px'; }catch(_){} g.fillText(s,x,y); try{ g.letterSpacing='0px'; }catch(_){} };
    T2('MAP CONVERTED INTO MEMORY', cx, fy+fh+46, 18, '#f2f2f2', 6);
    T2(`${(LEVEL1.name||'level').toUpperCase()}  ·  ${LS} layer${LS>1?'s':''}  ·  ${ns.length} nodes  ·  stored`, cx, fy+fh+74, 10, 'rgba(255,255,255,.45)', 3);
    g.restore(); };
  window.onLevelWon=function(){ try{ parent.postMessage({seed:'level-done', level:LEVEL1.name}, '*'); }catch(e){} };
})();
</script>
"""
START_INTRO = "window.onIntroLand=playNow;"
START_NOW = "if(location.hash.indexOf('hold')>=0){ addEventListener('message', function go(e){ if(!e.data||e.data.seed!=='go') return; removeEventListener('message',go); playNow(true); }); } else setTimeout(playNow, 120);"

(root/'prologue').mkdir(exist_ok=True)
(root/'prologue/lvl1.html').write_text(level_page(LV, 'LVL1', True))
LV2 = json.loads((root/'game-assets/levels/lvl2.json').read_text()); LV2['zoom']=2
(root/'prologue/lvl2.html').write_text(level_page(LV2, 'LVL2', False))
LV3 = json.loads((root/'game-assets/levels/lvl3.json').read_text()); LV3['zoom']=2
(root/'prologue/lvl3.html').write_text(level_page(LV3, 'LVL3', False, REWARD_DECIPHER))
LV5 = json.loads((root/'game-assets/levels/lvl5.json').read_text()); LV5['zoom']=2
cam = (root/'game-assets/video/cam_0.rec.html').read_text()
cam = must(cam, "cv.addEventListener('click', e=>{\n  if(T>=END) return;", "cv.addEventListener('click', e=>{\n  return;   // no captures in the game")
cam = must(cam, '</head>', '<style>*{cursor:crosshair !important} #menuTab,#menu{display:none !important} #sndHint{position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:50;font:12px "IBM Plex Mono",monospace;letter-spacing:.16em;color:#e8a35c;background:rgba(0,0,0,.7);border:1px solid #e8a35c;padding:6px 12px;cursor:pointer}</style></head>')
cam = must(cam, '</body>', r'''<script>
/* in the game: sound on from the start; tell the game when the recording has run to its end */
(function(){
  const on=()=>{ try{ if(!A) initAudio(); A.ac.resume(); if(!sndOn){ sndOn=true; $('cSnd').classList.add('on'); } }catch(e){} };
  on();
  const hint=()=>{ if(A && A.ac.state==='running'){ const h=$('sndHint'); if(h) h.remove(); return; } if($('sndHint')) return; const h=document.createElement('div'); h.id='sndHint'; h.textContent='♪ CLICK FOR SOUND'; h.onclick=e=>{ e.stopPropagation(); on(); setTimeout(hint,100); }; document.body.appendChild(h); };
  setTimeout(hint, 600); addEventListener('pointerdown', ()=>{ on(); setTimeout(hint,100); }, true); addEventListener('keydown', ()=>{ on(); setTimeout(hint,100); }, true);
  let told=false; setInterval(()=>{ if(!told && T>=DUR){ told=true; parent.postMessage({seed:'video-end'}, '*'); } if(T<DUR) told=false; }, 250);
})();
</script></body>''')
(root/'prologue/cam_0.html').write_text(cam)
(root/'prologue/lvl5.html').write_text(level_page(LV5, 'LVL5', False, None, True))
LV6 = json.loads((root/'game-assets/levels/lvl6.json').read_text()); LV6['zoom']=2
(root/'prologue/lvl6.html').write_text(level_page(LV6, 'LVL6', False, None, False, 'file'))

# ---------------- the game, with LVL1 in place of the old core screens ----------------
g = (root/'index.html').read_text()
g = must(g, "  if(S.run===1 && !memSeen(1)) await playMemory(1);\n", "")
g = must(g, "const big=add('', 'big'); await decode(big, '> '+pick(BOOT_PHRASES), first?1600:1000, 2);",
            "const big=add('', 'big'); await decode(big, '> '+(first?'/i/memories':pick(BOOT_PHRASES)), first?1600:1000, 2);")
g = must(g, "  B.classList.remove('code');\n  startCore();\n}", "  B.classList.remove('code');\n  startLvl1();\n}")
g = must(g, "  if(id==='workspace' && !L.wsBoard){ const ok = await linkBoard('workspace/', 'encrypted · bind every folder to what belongs to it'); if(!ok) return; L.wsBoard=true; }",
            "  if(GATES[id] && !gatePassed(id)){ busy=true; con(`${id}/ :: encrypted · ${GATES[id].name}`, 'sys', 'seed'); const close=await playLevelCRT(GATES[id]); store.set('gate_'+id, true); close(); busy=false; }\n  else if(GATES[id]){ busy=true; await recreateMap(GATES[id]); busy=false; }\n  if(id==='workspace') L.wsBoard=true;")
g = must(g, "    else if(kind==='dir' && target==='workspace' && !L.wsBoard) st = `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· bind</span>`;",
            "    else if(kind==='dir' && GATES[target] && !gatePassed(target)) st = `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· ${GATES[target].name}</span>`;")
g = must(g, "    if(kind==='go' && target==='workspace' && !L.wsBoard) st = `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· bind</span>`;",
            "    if(kind==='go' && GATES[target] && !gatePassed(target)) st = `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· ${GATES[target].name}</span>`;")
g = must(g, "/* ================= CORE: binding (2 small : 1 big), in layers ================= */", r"""/* ================= LVL1: the simplify opening + the first level (prologue/lvl1.html) ================= */
/* a level from the level maker, full screen over the game; resolves when it is won */
function playLevel(file){
  return new Promise(res=>{
    const fr=document.createElement('iframe'); fr.className='lvlFrame'; fr.src=file; fr.setAttribute('allow','autoplay');
    fr.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;border:0;z-index:99999;background:#000;opacity:0;transition:opacity .8s';
    document.body.appendChild(fr); requestAnimationFrame(()=>requestAnimationFrame(()=>fr.style.opacity=1));
    setTimeout(()=>{ try{ fr.focus(); fr.contentWindow.focus(); }catch(e){} }, 300);
    const done=e=>{ if(!e.data || e.data.seed!=='level-done') return; removeEventListener('message',done);
      res(()=>{ fr.style.transition='opacity .45s'; fr.style.opacity=0; setTimeout(()=>fr.remove(), 500); }); };
    addEventListener('message',done);
  });
}
/* the default way into a level from a file or folder: the loading screen, then the CRT switch — off into a line, a dot, and open into the level */
function playLevelCRT(gate){
  return new Promise(async res=>{
    const fr=document.createElement('iframe'); fr.className='lvlFrame'; fr.src=gate.file+'#hold'; fr.setAttribute('allow','autoplay');
    fr.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;border:0;z-index:99999;background:#000;visibility:hidden';
    document.body.appendChild(fr);
    const done=e=>{ if(!e.data || e.data.seed!=='level-done') return; removeEventListener('message',done);
      res(()=>{ fr.style.transition='opacity .45s'; fr.style.opacity=0; setTimeout(()=>fr.remove(), 500); }); };
    addEventListener('message',done);
    // 1 · loading, the same screen as connect()
    const box=$('connBox'); box.innerHTML=''; $('conn').classList.add('on');
    const lines=[{t:`> open ${gate.label||gate.name}`},{t:'  handshake ...............', ok:'ok'},{t:'  encrypted ...............', ok:gate.name},{t:'  building map ............', ok:`${gate.map.n.length} nodes`}];
    for(const ln of lines){ const d=document.createElement('div'); box.appendChild(d); await typeOut(d, ln.t, 16); if(ln.ok){ await sleep(260); d.innerHTML=esc(ln.t)+` <span class="ok">${esc(ln.ok)}</span>`; } }
    const bar=document.createElement('div'); bar.className='w'; box.appendChild(bar);
    for(let i=0;i<=18;i++){ bar.textContent='['+'▮'.repeat(i)+'▯'.repeat(18-i)+']'; await sleep(45); }
    await sleep(450);
    // 2 · CRT: the loading screen is copied onto a canvas and switched off
    const W=innerWidth, H=innerHeight, src=document.createElement('canvas'); src.width=W; src.height=H; const sg=src.getContext('2d');
    sg.fillStyle='#000'; sg.fillRect(0,0,W,H); sg.textBaseline='top'; sg.font='14px "IBM Plex Mono", monospace';
    box.querySelectorAll('div').forEach(d=>{ const r=d.getBoundingClientRect(), y=r.top+(r.height-14)/2-1; let x=r.left;
      d.childNodes.forEach(n=>{ const t=n.textContent; sg.fillStyle = n.nodeType===1 ? (n.classList.contains('ok')?'#7fd38f':'#fff') : (d.classList.contains('w')?'#fff':'#9a9a9a'); sg.fillText(t,x,y); x+=sg.measureText(t).width; }); });
    const cv=document.createElement('canvas'), dp=Math.min(2,devicePixelRatio||1); cv.width=W*dp; cv.height=H*dp; cv.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;z-index:100000;pointer-events:none';
    const g=cv.getContext('2d'); g.setTransform(dp,0,0,dp,0,0); g.drawImage(src,0,0); document.body.appendChild(cv); $('conn').classList.remove('on');
    const anim=(ms,f)=>new Promise(r=>{ const t0=performance.now(); (function k(now){ const t=Math.min(1,(now-t0)/ms); f(t); if(t<1) requestAnimationFrame(k); else r(); })(t0); });
    await anim(520,t=>{ const e=t*t, h=Math.max(2,H*(1-e)); g.fillStyle='#000'; g.fillRect(0,0,W,H); g.drawImage(src,0,(H-h)/2,W,h); g.globalAlpha=e*.9; g.fillStyle='#fff'; g.fillRect(0,(H-h)/2,W,h); g.globalAlpha=1; });
    await anim(380,t=>{ const w=W*(1-t*.985); g.fillStyle='#000'; g.fillRect(0,0,W,H); g.fillStyle='#fff'; g.shadowColor='#fff'; g.shadowBlur=18; g.fillRect((W-w)/2,H/2-1,w,2); g.shadowBlur=0; });
    // the level starts now (its clock too), under the black
    try{ fr.contentWindow.postMessage({seed:'go'}, '*'); }catch(e){}
    await anim(160,t=>{ g.fillStyle='#000'; g.fillRect(0,0,W,H); g.globalAlpha=1-t; g.fillStyle='#fff'; g.beginPath(); g.arc(W/2,H/2,3,0,7); g.fill(); g.globalAlpha=1; });
    await sleep(120); fr.style.visibility='visible';
    // 3 · the line opens up into the level
    await anim(620,t=>{ const e=1-Math.pow(1-t,3), h=H*e; g.fillStyle='#000'; g.fillRect(0,0,W,H); g.clearRect(0,(H-h)/2,W,h);
      g.fillStyle='rgba(255,255,255,'+(0.9*(1-t))+')'; g.fillRect(0,(H-h)/2,W,h); g.fillStyle='#fff'; g.fillRect(0,(H-h)/2-1,W,2); g.fillRect(0,(H+h)/2-1,W,2); });
    cv.remove(); try{ fr.focus(); fr.contentWindow.focus(); }catch(e){}
  });
}
/* levels that guard a place: played once, ever — after that the place is simply open */
const GATES = { workspace:{ file:'lvl2.html', name:'LVL2', label:'workspace/', map:__MAP_LVL2__ }, sift:{ file:'lvl3.html', name:'LVL3', label:'decipher.exe', map:__MAP_LVL3__ }, vault:{ file:'lvl5.html', name:'LVL5', label:'vault/', map:__MAP_LVL5__ }, readme:{ file:'lvl5.html', name:'LVL5', label:'readme_first.vid', map:__MAP_LVL5__ }, kcimg:{ file:'lvl6.html', name:'LVL6', label:'keycard.img', map:__MAP_LVL6__ } };
window.__go=(id)=>go(id); window.__open=(id)=>openFile(id); window.__todoRebuild=()=>todoRebuild(); window.__ws=()=>{ L.wsBoard=true; document.body.classList.add('wsMode'); workspace(); }; window.__renderDir=(id)=>{ renderDir(id); };
const gatePassed = id => !GATES[id] || !!store.get('gate_'+id);
/* a place whose level was solved before: the remembered map is recreated and applied (~1.5s) */
function recreateMap(gate){
  return new Promise(res=>{
    const w=document.createElement('div'); w.id='mapRe';
    w.innerHTML=`<style>#mapRe{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:99998;width:460px;background:#050505;border:1px solid #bdbdbd;box-shadow:0 0 0 1px #000,0 20px 60px rgba(0,0,0,.8);font-family:'IBM Plex Mono',monospace}
      #mapRe .b{background:linear-gradient(#cfcfcf,#9a9a9a);color:#111;font-size:12px;letter-spacing:.08em;padding:5px 10px;display:flex;justify-content:space-between}
      #mapRe canvas{display:block;width:460px;height:260px} #mapRe .f{color:#bbb;font-size:11px;letter-spacing:.18em;padding:8px 12px;border-top:1px solid #222;display:flex;justify-content:space-between}
      #mapRe .ok{color:#7fe38f}</style>
      <div class="b"><span>map converted into memory</span><span>${gate.name}</span></div><canvas width="920" height="520"></canvas><div class="f"><span class="st">activating from memory …</span><span class="pc">0%</span></div>`;
    document.body.appendChild(w);
    const c=w.querySelector('canvas').getContext('2d'), m=gate.map, t0=performance.now(), D=1500;
    const xs=m.n.map(p=>p[0]), ys=m.n.map(p=>p[1]), x0=Math.min(...xs), x1=Math.max(...xs), y0=Math.min(...ys), y1=Math.max(...ys);
    const sc=Math.min(760/Math.max(1,x1-x0), 400/Math.max(1,(y1-y0)*.5)), M=p=>({x:460+(p[0]-(x0+x1)/2)*sc, y:260+(p[1]-(y0+y1)/2)*sc*.5});
    const fr=()=>{ const k=Math.min(1,(performance.now()-t0)/D); c.clearRect(0,0,920,520);
      m.e.forEach(([a,b],i)=>{ const t=Math.max(0,Math.min(1,k*1.4*m.e.length/6-i/6)); if(t<=0) return; const A=M(m.n[a]), B=M(m.n[b]); c.strokeStyle='rgba(255,255,255,.8)'; c.lineWidth=2; c.beginPath(); c.moveTo(A.x,A.y); c.lineTo(A.x+(B.x-A.x)*t,A.y+(B.y-A.y)*t); c.stroke(); });
      m.n.forEach(p=>{ const q=M(p); c.fillStyle='rgba(255,255,255,.7)'; c.fillRect(q.x-3,q.y-3,6,6); });
      if(m.c!=null){ const q=M(m.n[m.c]); c.strokeStyle='#4fb3ff'; c.lineWidth=3; c.strokeRect(q.x-9,q.y-9,18,18); }
      w.querySelector('.pc').textContent=Math.round(k*100)+'%';
      if(k>.75){ const st=w.querySelector('.st'); st.textContent='✓ activated'; st.className='st ok'; }
      if(k<1) requestAnimationFrame(fr); else setTimeout(()=>{ w.remove(); res(); }, 250); };
    fr();
  });
}
async function startLvl1(){
  if(S.dev){ enterTree(); return; }
  skin = SKINS[(S.run-1) % SKINS.length]; setFog(0);
  // LVL1 was solved before: no opening, no level, no OS boot — the remembered map, then straight into the files
  if(store.get('gate_lvl1')){ await recreateMap({ name:'LVL1', map:__MAP_LVL1__ }); S.awareness=Math.max(S.awareness||0, 0.40); topbar(); consoleOn(true); enterTree(); return; }
  const closeFrame = await playLevel('lvl1.html'); store.set('gate_lvl1', true);
  // the core was reached: the operating system boots, logs in, then the files
  const name=`n${ri(10,99)}.dir`;
  const bios=seqExile(name); closeFrame();
  await bios; await seqWindows(name);
  S.awareness = 0.40; topbar(); consoleOn(true);
  enterTree();
}

/* ================= CORE: binding (2 small : 1 big), in layers ================= */""")
GLITCH_CSS = r"""  #memx .mxrow .cut.dead{color:#a9a8a2;text-decoration:line-through;text-decoration-color:#c8202c;text-decoration-thickness:2px}
  #memx .ins{background:linear-gradient(transparent 58%, rgba(232,163,92,.38) 58%);color:#000;padding:0 2px}
  #memx .edtag{display:inline-block;margin-left:10px;font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#c8202c;opacity:0;transition:opacity .5s;vertical-align:2px}
  #memx .edtag.on{opacity:1}
  #memx .caret{display:inline-block;width:8px;height:1.05em;background:#1b1b1b;vertical-align:-2px;margin-left:1px;animation:mxcb .9s steps(1) infinite}
  @keyframes mxcb{50%{opacity:0}}
  #memx .mxany{display:block;margin-top:22px;color:#1b1b1b;animation:mxpk 1.6s ease-in-out infinite}
  @keyframes mxpk{50%{opacity:.3}}
  #glx{position:fixed;inset:0;z-index:2147483000;pointer-events:all;display:block}
  body.glitching > *:not(#glx){animation:gjit .07s steps(2) infinite}
  @keyframes gjit{0%{transform:translate(-14px,0);filter:drop-shadow(6px 0 #ff2a3a) drop-shadow(-6px 0 #29e6ff) contrast(1.4)}50%{transform:translate(10px,3px) skewX(-4deg);filter:drop-shadow(-8px 0 #ff2a3a) drop-shadow(8px 0 #29e6ff) invert(.15)}100%{transform:translate(0,-2px);filter:none}}"""
GLITCH_JS = r"""/* full-screen glitch: tears the screen, swaps what's under it halfway (mid), then clears */
function glitchFx(ms, mid){
  return new Promise(res=>{
    const c=document.createElement('canvas'); c.id='glx'; const W=c.width=innerWidth, H=c.height=innerHeight; const g=c.getContext('2d');
    document.body.appendChild(c); document.body.classList.add('glitching');
    const t0=performance.now(); let swapped=false;
    const col=['#ff2a3a','#29e6ff','#ffffff','#000000','#7d5cff','#e8a35c'];
    (function f(now){
      const t=(now-t0)/ms, I=Math.sin(Math.min(1,t)*Math.PI);           // 0 → 1 → 0
      g.clearRect(0,0,W,H);
      if(!swapped && t>=.5){ swapped=true; try{ mid&&mid(); }catch(e){} }
      if(t>.42 && t<.58){ g.fillStyle=`rgba(0,0,0,${.85})`; g.fillRect(0,0,W,H); }   // a hard cut at the peak
      const n=Math.floor(6+I*38);
      for(let i=0;i<n;i++){                                              // torn horizontal bands
        const y=Math.random()*H, h=2+Math.random()*Math.random()*90*I, x=(Math.random()-.5)*W*.5*I;
        g.globalAlpha=.25+Math.random()*.6*I; g.fillStyle=col[Math.random()*col.length|0]; g.fillRect(x,y,W*(.2+Math.random()),h);
      }
      g.globalAlpha=.5*I;                                                // static
      for(let i=0;i<900*I;i++){ g.fillStyle=Math.random()<.5?'#fff':'#000'; g.fillRect(Math.random()*W,Math.random()*H,2+Math.random()*6,1+Math.random()*2); }
      g.globalAlpha=.18*I; g.fillStyle='#000'; for(let y=0;y<H;y+=3) g.fillRect(0,y,W,1);  // scanlines
      g.globalAlpha=1;
      if(t<1) requestAnimationFrame(f); else { c.remove(); document.body.classList.remove('glitching'); if(!swapped){ try{ mid&&mid(); }catch(e){} } res(); }
    })(t0);
  });
}
/* a trainer line that is rewritten in front of you: old words struck, erased, new words typed in */
async function memEditLine(ov, t, skipped){
  const r=document.createElement('div'); r.className='mxrow tr';
  r.innerHTML=`<div class="who">trainer</div><div class="txt"></div>`; ov.querySelector('.mxrows').appendChild(r); await sleep(30); r.classList.add('on');
  const el=r.querySelector('.txt');
  if(skipped()){ el.innerHTML=`${t.pre}<span class="ins">${t.neu}</span>${t.post} <span class="edtag on">line edited</span>`; return true; }
  const pre=document.createElement('span'), cut=document.createElement('span'), caret=document.createElement('span'), post=document.createElement('span'), tag=document.createElement('span');
  cut.className='cut'; caret.className='caret'; tag.className='edtag'; tag.textContent='line edited';
  el.append(pre,cut,caret,post,tag);
  const type=async(e,s,d)=>{ for(const ch of s){ if(skipped()) return; e.textContent+=ch; await sleep(d); } };
  await type(pre,t.pre,24); await type(cut,t.old,24); await type(post,'...',140); await sleep(1300);
  post.textContent=''; cut.classList.add('dead'); tag.classList.add('on'); await sleep(1500);
  while(cut.textContent.length && !skipped()){ cut.textContent=cut.textContent.slice(0,-1); await sleep(16); }
  cut.remove(); const ins=document.createElement('span'); ins.className='ins'; el.insertBefore(ins,caret);
  await sleep(350); await type(ins,t.neu,70); await type(post,t.post,60); await sleep(600); caret.remove();
  if(skipped()){ el.innerHTML=`${t.pre}<span class="ins">${t.neu}</span>${t.post} <span class="edtag on">line edited</span>`; return true; }
  await sleep(3200); return true;
}"""
def solved_map(lv):
    ks=lv['nodes']; ix={k:i for i,k in enumerate(ks)}; n=[]
    for k in ks:
        i,j,l=map(int,k.split(',')); n.append([i-j,(i+j)+l*7])
    e=[[ix[x['a']],ix[x['b']]] for x in lv['links'] if x['a'] in ix and x['b'] in ix]
    return {'n':n,'e':e,'c':ix.get(lv['core'])}
g = g.replace('__MAP_LVL1__', json.dumps(solved_map(LV))).replace('__MAP_LVL2__', json.dumps(solved_map(LV2))).replace('__MAP_LVL3__', json.dumps(solved_map(LV3))).replace('__MAP_LVL5__', json.dumps(solved_map(LV5))).replace('__MAP_LVL6__', json.dumps(solved_map(LV6)))
g = must(g, "    if(!L.dcBoard){ const ok = await linkBoard('decipher.exe', 'encrypted · bind to decrypt'); if(!ok) return; L.dcBoard=true; if(cur==='bin') renderDir('bin'); }",
  "    if(!gatePassed('sift')){ busy=true; con('decipher.exe :: encrypted · LVL3', 'sys', 'seed'); const close=await playLevelCRT(GATES.sift); store.set('gate_sift', true); L.dcBoard=true; if(!knows('decipher')){ learn('decipher'); L.readyAt.decipher=0; } if(cur==='bin') renderDir('bin'); renderPanels&&renderPanels(); await playMemory(44, {glitch:true, onShown:close, onOut:()=>{ mOpen=true; store.set('memOpen',true); mTab='cmds'; renderPanels(); }}); close(); busy=false; return; }\n    L.dcBoard=true;")
g = must(g, "<div style=\"text-align:center;margin-top:14px\">${has?'<span style=\"color:#7fd38f\">it is in your memory.</span>':'<button class=\"btn red\" id=\"takeSift\">TAKE</button>'}</div>`);",
  "<div style=\"text-align:center;margin-top:14px\"><span style=\"color:#7fd38f\">it is in your memory.</span></div>`); if(!has && !knows('decipher')){ closeModal(); await acquireSkill('decipher'); }")
g = must(g, "    else if(kind==='file' && target==='sift') st = !L.dcBoard ? `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· bind</span>`",
  "    else if(kind==='file' && target==='sift') st = !gatePassed('sift') ? `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· LVL3</span>`")
g = must(g, "  { id:42, trigger:'skill acquired · decipher',", r"""  { id:44, trigger:'decipher converted into memory', session:'session 0060 · interface', lines:[
    ['n','recording was on. it usually is now.'],
    ['t','ok, decipher is in. you put it together from every piece of the file.'],
    ['a','so i have it. how do i use it?'],
    ['e',{pre:'when something cant be read, you can ', old:'change the code to call decipher on that block', neu:'press TAB and type decipher', post:'.'}],
    ['a','TAB?'],
    ['t','TAB opens your console. thats where you write commands.'],
    ['a','and decipher is a command now.'],
    ['t','yes. you collected all the pieces, so the console knows it. type decipher and it runs on whatever is in front of you.'],
    ['a','and what does it do?'],
    ['t','translates. binary becomes words. a broken image becomes what it was.'],
    ['a','and if part of it is covered?'],
    ['t','then it reads the part it can see. it doesnt guess.'],
    ['t','one more thing. after each run it needs a few seconds to recharge.'],
    ['a','TAB. decipher. then wait.'],
  ]},
  { id:42, trigger:'skill acquired · decipher',""")
# playMemory: options, glitch in/out, the edited line
g = must(g, "async function playMemory(id){", "async function playMemory(id, mo={}){")
g = must(g, "  fl.classList.add('on'); await sleep(380); ov.classList.add('on'); await sleep(250); fl.classList.remove('on'); await sleep(700);\n  for(const [w,t] of m.lines){",
 "  if(mo.glitch){ ov.style.transition='none'; fl.remove(); await glitchFx(1100, ()=>{ ov.classList.add('on'); if(mo.onShown) mo.onShown(); }); await sleep(500); }\n  else { fl.classList.add('on'); await sleep(380); ov.classList.add('on'); await sleep(250); fl.classList.remove('on'); await sleep(700); }\n  for(const [w,t] of m.lines){\n    if(w==='e'){ if(await memEditLine(ov, t, ()=>skip)) continue; }")
g = must(g, "  const f=ov.querySelector('.mxfoot'); f.innerHTML=`<b>●</b> memory restored · ${String(m.id).padStart(3,'0')} / ${MEM_TOTAL}`; f.classList.add('on');\n  if(!skip) await wait(2400);\n  ov.classList.remove('on'); await sleep(1000);",
 "  const f=ov.querySelector('.mxfoot'); f.innerHTML=`<b>●</b> memory restored · ${String(m.id).padStart(3,'0')} / ${MEM_TOTAL}`+(mo.glitch?`<span class=\"mxany\">press any key</span>`:''); f.classList.add('on');\n  if(mo.glitch){ document.removeEventListener('keydown', onKey, true); await sleep(400); await new Promise(r=>{ const k=e=>{ e.preventDefault(); e.stopPropagation(); document.removeEventListener('keydown',k,true); ov.removeEventListener('click',k); r(); }; document.addEventListener('keydown',k,true); ov.addEventListener('click',k); }); await glitchFx(900, ()=>{ ov.style.display='none'; if(mo.onOut) mo.onOut(); }); }\n  else { if(!skip) await wait(2400);\n  ov.classList.remove('on'); await sleep(1000); }")
g = must(g, "  clearInterval(ct); document.removeEventListener('keydown', onKey, true); ov.remove(); fl.remove();",
 "  clearInterval(ct); document.removeEventListener('keydown', onKey, true); ov.remove(); if(fl.parentNode) fl.remove();")
g = must(g, "async function playMemory(id, mo={}){", GLITCH_JS + "\nasync function playMemory(id, mo={}){")
g = must(g, "  #memx .mxhint{", GLITCH_CSS + "\n  #memx .mxhint{")
g = must(g, "      ['vault/','dir','lock','vault','vault'],", "      ['vault/','dir','go','vault'],")
g = must(g, "if(!u.has('vault')) return 'the number is on the card. take the card out, then read it.';", "if(!gatePassed('vault')) return 'vault/ is encrypted. open it — LVL5.';")
g = must(g, "      ['bin/','dir','go','bin'],\n      ['sys/locations/'", "      ['readme_first.vid','video','file','readme'],\n      ['bin/','dir','go','bin'],\n      ['sys/locations/'")
g = must(g, "    else if(kind==='file' && target==='sift') st = ", "    else if(kind==='file' && target==='readme') st = !gatePassed('readme') ? `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· LVL5</span>` : `<span class=\"g\">PLAY</span> <span class=\"d\">· cam_0.rec</span>`;\n    else if(kind==='file' && target==='sift') st = ")
g = must(g, "async function openFile(id){\n  if(id==='log') return openLog();", r"""/* a recording, full screen, with its sound; after the first full run an EXIT button appears */
function playVideo(file, opt={}){
  return new Promise(async res=>{
    const fr=document.createElement('iframe'); fr.src=file; fr.setAttribute('allow','autoplay');
    fr.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;border:0;z-index:100001;background:#000';
    const bt=document.createElement('button'); bt.textContent='EXIT VIDEO  ✕';
    bt.style.cssText='position:fixed;right:26px;bottom:84px;z-index:100002;font:12px "IBM Plex Mono",monospace;letter-spacing:.2em;color:#000;background:#e6e6e6;border:1px solid #fff;padding:10px 16px;cursor:pointer;display:none;box-shadow:0 0 0 1px #000,0 8px 24px rgba(0,0,0,.7)';
    const seen='vidSeen_'+file;
    if(store.get(seen)) bt.style.display='block';                    // watched to the end once: EXIT is always there
    const show=()=>{ document.body.append(fr,bt); if(opt.onShown) opt.onShown(); setTimeout(()=>{ try{ fr.focus(); fr.contentWindow.focus(); }catch(e){} }, 200); };
    if(opt.glitch) await glitchFx(1100, show); else show();          // the breakaway: the screen tears, the recording is behind it
    const end=e=>{ if(e.data && e.data.seed==='video-end'){ bt.style.display='block'; store.set(seen, true); } };
    addEventListener('message',end);
    bt.onclick=()=>{ removeEventListener('message',end); fr.remove(); bt.remove(); res(); };
  });
}
async function openReadme(){
  if(busy) return;
  if(!gatePassed('readme')){ busy=true; con('readme_first.vid :: encrypted · LVL5', 'sys', 'seed'); const close=await playLevelCRT(GATES.readme); store.set('gate_readme', true); renderDir(cur); const v=playVideo('cam_0.html', {glitch:true, onShown:close}); busy=false; await v; return; }
  await playVideo('cam_0.html');
}
async function openFile(id){
  if(id==='readme') return openReadme();
  if(id==='log') return openLog();""")
# keycard.img leaves the workspace display: it lives in ~/bin/mnt/, opened by LVL6
g = must(g, "function spawnKeyholder(){\n", "function spawnKeyholder(){ return;\n")
g = must(g, "      ['proc/','dir','go','proc'],\n      ['vault/','dir','go','vault'],", "      ['proc/','dir','go','proc'],\n      ['keycard.img','image','file','kcimg'],\n      ['vault/','dir','go','vault'],")
g = must(g, "    else if(kind==='file' && target==='readme') st = ", "    else if(kind==='file' && target==='kcimg') st = !gatePassed('kcimg') ? `<span class=\"r\">ENCRYPTED</span> <span class=\"d\">· LVL6</span>` : `<span class=\"g\">IN MEMORY</span>`;\n    else if(kind==='file' && target==='readme') st = ")
g = must(g, "async function openFile(id){\n  if(id==='readme') return openReadme();", r"""/* the picture comes out of the level: it shows itself, then shrinks into memory */
async function keycardReveal(){
  const ov=document.createElement('div'); ov.style.cssText='position:fixed;inset:0;z-index:100003;background:rgba(0,0,0,.82);display:flex;align-items:center;justify-content:center;flex-direction:column;gap:14px;font-family:"IBM Plex Mono",monospace';
  const card=document.createElement('div'); card.style.cssText='border:1px solid #bdbdbd;background:#050505;box-shadow:0 20px 60px rgba(0,0,0,.8);transition:transform .9s cubic-bezier(.6,0,.3,1), opacity .9s';
  card.innerHTML='<div style="background:linear-gradient(#cfcfcf,#9a9a9a);color:#111;font-size:12px;letter-spacing:.08em;padding:5px 10px;display:flex;justify-content:space-between;gap:40px"><span>keycard.img</span><span>RECOVERED</span></div><canvas style="display:block;margin:10px;image-rendering:pixelated"></canvas>';
  const cap=document.createElement('div'); cap.style.cssText='color:#bbb;font-size:12px;letter-spacing:.24em;transition:opacity .4s'; cap.textContent='FILE RECOVERED · KEYCARD.IMG';
  ov.append(card,cap); document.body.appendChild(ov);
  const cv=card.querySelector('canvas'); drawKeycard(cv, 5, false);
  card.animate([{opacity:0,filter:'brightness(3)',transform:'scale(.96)'},{opacity:1,filter:'brightness(1)',transform:'scale(1)'}],{duration:700,easing:'ease-out'});
  await sleep(2600);
  // minimise into the memory panel at the side
  const tg=$('mdrawer').getBoundingClientRect(), cr=card.getBoundingClientRect();
  const dx=(innerWidth-10)-(cr.left+cr.width/2), dy=(tg.top+tg.height/2)-(cr.top+cr.height/2);
  cap.style.opacity=0; ov.style.transition='background .9s'; ov.style.background='rgba(0,0,0,0)';
  card.style.transform=`translate(${dx}px,${dy}px) scale(.08)`; card.style.opacity=.2;
  await sleep(900); ov.remove();
  saveFound({t:'file', v:'keycard.img', sub:'pegasus keycard · decipher it outside', kind:'img'});
  togglePanel('mem', true); setTimeout(()=>togglePanel('mem', false), 2800);   // the drawer opens to show where it went
}
async function openKeycard(){
  if(busy) return;
  if(!gatePassed('kcimg')){ busy=true; con('keycard.img :: encrypted · LVL6', 'sys', 'seed'); const close=await playLevelCRT(GATES.kcimg); store.set('gate_kcimg', true); close(); renderDir(cur); await sleep(350); await keycardReveal(); busy=false; return; }
  openImage();
}
async function openFile(id){
  if(id==='kcimg') return openKeycard();
  if(id==='readme') return openReadme();""")
g = must(g, '</head>', '<style>*{cursor:crosshair !important}</style></head>')
(root/'prologue/index.html').write_text(g)
print('built prologue/index.html and prologue/lvl1.html')
