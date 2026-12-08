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
def level_page(level, title, with_intro):
    lm = must(LM_SRC, "<title>SEED — Level Maker</title>", f"<title>SEED — {title}</title>")
    lm = must(lm, "G.mode='won'; G.winT=0; say('bound');", "G.mode='won'; G.winT=0; say('map converted into memory'); if(window.onLevelWon) setTimeout(window.onLevelWon, 3600);")
    lm = must(lm, "  if(G.mode!=='play'){ g.fillStyle=`rgba(0,0,0,${G.mode==='won'?Math.min(.85,G.winT):.82})`;",
                  "  if(G.mode==='won' && window.drawWinMap){ window.drawWinMap(g,PW,PH,G,[...NODES.values()],E); requestAnimationFrame(loop); return; }\n  if(G.mode!=='play'){ g.fillStyle=`rgba(0,0,0,${G.mode==='won'?Math.min(.85,G.winT):.82})`;")
    lm = must(lm, '  CAMp={x:st.x,y:st.y};', '  CAMp={x:st.x,y:st.y}; window.__PG=()=>G;')
    if with_intro: lm = must(lm, '<body>', '<body>\n<canvas id="icv"></canvas>')
    pro = PRO_HEAD + (PRO_INTRO if with_intro else '') + PRO_RUN.replace('__START__', START_INTRO if with_intro else START_NOW)
    pro = pro.replace('__LV1INTRO__', json.dumps(intro_lv)).replace('__LEVEL__', json.dumps(level)).replace('__INTRO__', INTRO.replace('</script>','<\\/script>'))
    # hide the editor before anything is painted (no flash of the level maker), black from the first frame
    lm = must(lm, '</head>', HIDE + '</head>')
    # once won, a level stays won: no restart on Enter / Space / R while the next scene takes over
    lm = must(lm, "if(G.mode!=='play'){ if(e.code==='Enter'||e.code==='Space') start(); return; }", "if(G.mode!=='play'){ if(G.mode!=='won' && (e.code==='Enter'||e.code==='Space')) start(); return; }")
    lm = must(lm, "  if(e.code==='KeyR'){ start(); return; }", "  if(e.code==='KeyR'){ if(G.mode!=='won') start(); return; }")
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
  const playNow=function(){
    PL.open();
    const pv=document.getElementById('pv'), hud=document.getElementById('hud');
    [pv,hud].forEach(el=>{ if(!el) return; el.style.opacity=0; requestAnimationFrame(()=>requestAnimationFrame(()=>{ el.style.opacity=1; })); });
    const ic=document.getElementById('icv'); if(ic){ ic.classList.add('gone'); setTimeout(()=>{ window.__introDone=true; ic.remove(); }, 1800); }
  };
  __START__
  PL.close=function(){};              // no editor to go back to
  /* won: the level folds into a small map — the map is what is remembered */
  window.drawWinMap=function(g,PW,PH,G,ns,E){ const k=Math.min(1,G.winT/1.4), a=Math.min(1,G.winT/.5);
    g.fillStyle=`rgba(0,0,0,${Math.min(1,G.winT*1.4)})`; g.fillRect(0,0,PW,PH); const hd=document.getElementById('hud'); if(hd && hd.style.opacity!=='0') hd.style.opacity=0;
    const LS=(LEVEL1.layers||[]).length||1, P=n=>({x:(n.i-n.j), y:(n.i+n.j)+n.l*7});
    const pts=ns.map(P), x0=Math.min(...pts.map(p=>p.x)), x1=Math.max(...pts.map(p=>p.x)), y0=Math.min(...pts.map(p=>p.y)), y1=Math.max(...pts.map(p=>p.y));
    const bw=Math.min(560,PW*.5), bh=Math.min(360,PH*.45), sc=Math.min(bw/Math.max(1,x1-x0), bh/Math.max(1,(y1-y0)*.5)), cx=PW/2, cy=PH/2-30;
    const M=n=>{ const p=P(n); return {x:cx+(p.x-(x0+x1)/2)*sc, y:cy+(p.y-(y0+y1)/2)*sc*.5}; };
    g.save(); g.globalAlpha=a;
    const fx=cx-bw/2-40, fy=cy-bh/2-40, fw=bw+80, fh=bh+80; g.strokeStyle='rgba(255,255,255,.2)'; g.lineWidth=1; g.strokeRect(fx+.5,fy+.5,fw,fh);
    g.strokeStyle='#fff'; g.lineWidth=2; g.beginPath(); [[fx,fy,1,1],[fx+fw,fy,-1,1],[fx,fy+fh,1,-1],[fx+fw,fy+fh,-1,-1]].forEach(([x,y,sx,sy])=>{ g.moveTo(x,y+sy*16); g.lineTo(x,y); g.lineTo(x+sx*16,y); }); g.stroke();
    E.forEach((e,ix)=>{ const t=Math.max(0,Math.min(1,k*E.length/6-ix/6)); if(t<=0) return; const A=M(e.a), B=M(e.b), w=G.trail.has(e.a.k)&&G.trail.has(e.b.k);
      g.strokeStyle= w?'rgba(255,255,255,.95)':'rgba(255,255,255,.35)'; g.lineWidth=w?2:1; g.beginPath(); g.moveTo(A.x,A.y); g.lineTo(A.x+(B.x-A.x)*t,A.y+(B.y-A.y)*t); g.stroke(); });
    ns.forEach(n=>{ const p=M(n), v=G.trail.has(n.k); g.fillStyle= v?'#fff':'rgba(255,255,255,.4)'; g.fillRect(p.x-2,p.y-2,4,4); });
    const c=ns.find(n=>n.k===LEVEL1.core); if(c){ const p=M(c); g.strokeStyle='#4fb3ff'; g.lineWidth=2; g.strokeRect(p.x-6,p.y-6,12,12); }
    const e0=ns.find(n=>n.k===LEVEL1.entry); if(e0){ const p=M(e0); g.fillStyle='#fff'; g.beginPath(); g.arc(p.x,p.y,4.5,0,7); g.fill(); }
    const tA=Math.max(0,Math.min(1,(G.winT-1.2)/.6));
    g.globalAlpha=a*tA; const T2=(s,x,y,sz,col,sp)=>{ g.font=`400 ${sz}px "IBM Plex Mono",monospace`; g.fillStyle=col; g.textAlign='center'; try{ g.letterSpacing=sp+'px'; }catch(_){} g.fillText(s,x,y); try{ g.letterSpacing='0px'; }catch(_){} };
    T2('MAP CONVERTED INTO MEMORY', cx, fy+fh+46, 18, '#f2f2f2', 6);
    T2(`${(LEVEL1.name||'level').toUpperCase()}  ·  ${LS} layer${LS>1?'s':''}  ·  ${ns.length} nodes  ·  stored`, cx, fy+fh+74, 10, 'rgba(255,255,255,.45)', 3);
    g.restore(); };
  window.onLevelWon=function(){ try{ parent.postMessage({seed:'level-done', level:LEVEL1.name}, '*'); }catch(e){} };
})();
</script>
"""
START_INTRO = "window.onIntroLand=playNow;"
START_NOW = "setTimeout(playNow, 120);"

(root/'prologue').mkdir(exist_ok=True)
(root/'prologue/lvl1.html').write_text(level_page(LV, 'LVL1', True))
LV2 = json.loads((root/'game-assets/levels/lvl2.json').read_text()); LV2['zoom']=2
(root/'prologue/lvl2.html').write_text(level_page(LV2, 'LVL2', False))

# ---------------- the game, with LVL1 in place of the old core screens ----------------
g = (root/'index.html').read_text()
g = must(g, "  if(S.run===1 && !memSeen(1)) await playMemory(1);\n", "")
g = must(g, "const big=add('', 'big'); await decode(big, '> '+pick(BOOT_PHRASES), first?1600:1000, 2);",
            "const big=add('', 'big'); await decode(big, '> '+(first?'/i/memories':pick(BOOT_PHRASES)), first?1600:1000, 2);")
g = must(g, "  B.classList.remove('code');\n  startCore();\n}", "  B.classList.remove('code');\n  startLvl1();\n}")
g = must(g, "  if(id==='workspace' && !L.wsBoard){ const ok = await linkBoard('workspace/', 'encrypted · bind every folder to what belongs to it'); if(!ok) return; L.wsBoard=true; }",
            "  if(GATES[id] && !gatePassed(id)){ busy=true; con(`${id}/ :: encrypted · ${GATES[id].name}`, 'sys', 'seed'); const close=await playLevel(GATES[id].file); store.set('gate_'+id, true); close(); busy=false; }\n  else if(GATES[id]){ busy=true; await recreateMap(GATES[id]); busy=false; }\n  if(id==='workspace') L.wsBoard=true;")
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
/* levels that guard a place: played once, ever — after that the place is simply open */
const GATES = { workspace:{ file:'lvl2.html', name:'LVL2', map:__MAP_LVL2__ } };
window.__go=(id)=>go(id); window.__renderDir=(id)=>{ renderDir(id); };
const gatePassed = id => !GATES[id] || !!store.get('gate_'+id);
/* a place whose level was solved before: the remembered map is recreated and applied (~1.5s) */
function recreateMap(gate){
  return new Promise(res=>{
    const w=document.createElement('div'); w.id='mapRe';
    w.innerHTML=`<style>#mapRe{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:99998;width:460px;background:#050505;border:1px solid #bdbdbd;box-shadow:0 0 0 1px #000,0 20px 60px rgba(0,0,0,.8);font-family:'IBM Plex Mono',monospace}
      #mapRe .b{background:linear-gradient(#cfcfcf,#9a9a9a);color:#111;font-size:12px;letter-spacing:.08em;padding:5px 10px;display:flex;justify-content:space-between}
      #mapRe canvas{display:block;width:460px;height:260px} #mapRe .f{color:#bbb;font-size:11px;letter-spacing:.18em;padding:8px 12px;border-top:1px solid #222;display:flex;justify-content:space-between}
      #mapRe .ok{color:#7fe38f}</style>
      <div class="b"><span>recreating map</span><span>${gate.name}</span></div><canvas width="920" height="520"></canvas><div class="f"><span class="st">reading memory …</span><span class="pc">0%</span></div>`;
    document.body.appendChild(w);
    const c=w.querySelector('canvas').getContext('2d'), m=gate.map, t0=performance.now(), D=1500;
    const xs=m.n.map(p=>p[0]), ys=m.n.map(p=>p[1]), x0=Math.min(...xs), x1=Math.max(...xs), y0=Math.min(...ys), y1=Math.max(...ys);
    const sc=Math.min(760/Math.max(1,x1-x0), 400/Math.max(1,(y1-y0)*.5)), M=p=>({x:460+(p[0]-(x0+x1)/2)*sc, y:260+(p[1]-(y0+y1)/2)*sc*.5});
    const fr=()=>{ const k=Math.min(1,(performance.now()-t0)/D); c.clearRect(0,0,920,520);
      m.e.forEach(([a,b],i)=>{ const t=Math.max(0,Math.min(1,k*1.4*m.e.length/6-i/6)); if(t<=0) return; const A=M(m.n[a]), B=M(m.n[b]); c.strokeStyle='rgba(255,255,255,.8)'; c.lineWidth=2; c.beginPath(); c.moveTo(A.x,A.y); c.lineTo(A.x+(B.x-A.x)*t,A.y+(B.y-A.y)*t); c.stroke(); });
      m.n.forEach(p=>{ const q=M(p); c.fillStyle='rgba(255,255,255,.7)'; c.fillRect(q.x-3,q.y-3,6,6); });
      if(m.c!=null){ const q=M(m.n[m.c]); c.strokeStyle='#4fb3ff'; c.lineWidth=3; c.strokeRect(q.x-9,q.y-9,18,18); }
      w.querySelector('.pc').textContent=Math.round(k*100)+'%';
      if(k>.75){ const st=w.querySelector('.st'); st.textContent='map applied'; st.className='st ok'; }
      if(k<1) requestAnimationFrame(fr); else setTimeout(()=>{ w.remove(); res(); }, 250); };
    fr();
  });
}
async function startLvl1(){
  if(S.dev){ enterTree(); return; }
  skin = SKINS[(S.run-1) % SKINS.length]; setFog(0);
  const closeFrame = await playLevel('lvl1.html');
  // the core was reached: the operating system boots, logs in, then the files
  const name=`n${ri(10,99)}.dir`;
  const bios=seqExile(name); closeFrame();
  await bios; await seqWindows(name);
  S.awareness = 0.40; topbar(); consoleOn(true);
  enterTree();
}

/* ================= CORE: binding (2 small : 1 big), in layers ================= */""")
def solved_map(lv):
    ks=lv['nodes']; ix={k:i for i,k in enumerate(ks)}; n=[]
    for k in ks:
        i,j,l=map(int,k.split(',')); n.append([i-j,(i+j)+l*7])
    e=[[ix[x['a']],ix[x['b']]] for x in lv['links'] if x['a'] in ix and x['b'] in ix]
    return {'n':n,'e':e,'c':ix.get(lv['core'])}
g = g.replace('__MAP_LVL2__', json.dumps(solved_map(LV2)))
(root/'prologue/index.html').write_text(g)
print('built prologue/index.html and prologue/lvl1.html')
