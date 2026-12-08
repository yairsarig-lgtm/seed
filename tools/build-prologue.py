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

# ---------------- the level maker, in prologue mode ----------------
lm = (root/'level-maker.html').read_text()
lm = must(lm, "<title>SEED — Level Maker</title>", "<title>SEED — LVL1</title>")
# the level is won → tell the game
lm = must(lm, "G.mode='won'; G.winT=0; say('bound');", "G.mode='won'; G.winT=0; say('bound'); if(window.onLevelWon) setTimeout(window.onLevelWon, 2600);")
PRO = r"""
<style id="prologueStyle">
  #top,#tools,#layers,#opts,#side,#list,#toast,#pzoom,#hudp{display:none !important}
  #cv{visibility:hidden}
  #pv,#hud{transition:opacity 1.6s ease}
  #icv{position:fixed;inset:0;z-index:70;display:block;transition:opacity 1.6s ease}
  #icv.gone{opacity:0;pointer-events:none}
</style>
<canvas id="icv"></canvas>
<script>
window.__LV1INTRO = __LV1INTRO__;
const LEVEL1 = __LEVEL__;
</script>
<script>
__INTRO__
</script>
<script>
/* prologue: the opening lands → LVL1 is played → the game continues into the files */
(function(){
  open_(LEVEL1);                      // the level, exactly as saved in the level maker
  window.onIntroLand=function(){
    PL.open();
    const pv=document.getElementById('pv'), hud=document.getElementById('hud');
    [pv,hud].forEach(el=>{ if(!el) return; el.style.opacity=0; requestAnimationFrame(()=>requestAnimationFrame(()=>{ el.style.opacity=1; })); });
    const ic=document.getElementById('icv'); ic.classList.add('gone');
    setTimeout(()=>{ window.__introDone=true; ic.remove(); }, 1800);
  };
  PL.close=function(){};              // no editor to go back to
  window.onLevelWon=function(){ try{ parent.postMessage({seed:'lvl1-done'}, '*'); }catch(e){} };
})();
</script>
"""
PRO = PRO.replace('__LV1INTRO__', json.dumps(intro_lv)).replace('__LEVEL__', json.dumps(LV)).replace('__INTRO__', INTRO.replace('</script>','<\\/script>'))
lm = lm.replace('</body>', PRO + '</body>', 1)
(root/'prologue').mkdir(exist_ok=True)
(root/'prologue/lvl1.html').write_text(lm)

# ---------------- the game, with LVL1 in place of the old core screens ----------------
g = (root/'index.html').read_text()
g = must(g, "  if(S.run===1 && !memSeen(1)) await playMemory(1);\n", "")
g = must(g, "const big=add('', 'big'); await decode(big, '> '+pick(BOOT_PHRASES), first?1600:1000, 2);",
            "const big=add('', 'big'); await decode(big, '> '+(first?'/i/memories':pick(BOOT_PHRASES)), first?1600:1000, 2);")
g = must(g, "  B.classList.remove('code');\n  startCore();\n}", "  B.classList.remove('code');\n  startLvl1();\n}")
g = must(g, "/* ================= CORE: binding (2 small : 1 big), in layers ================= */", r"""/* ================= LVL1: the simplify opening + the first level (prologue/lvl1.html) ================= */
function startLvl1(){
  if(S.dev){ enterTree(); return; }
  skin = SKINS[(S.run-1) % SKINS.length]; setFog(0);
  const fr=document.createElement('iframe'); fr.id='lvl1Frame'; fr.src='lvl1.html'; fr.setAttribute('allow','autoplay');
  fr.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;border:0;z-index:99999;background:#000;opacity:1;transition:opacity 1.2s';
  document.body.appendChild(fr); setTimeout(()=>{ try{ fr.focus(); fr.contentWindow.focus(); }catch(e){} }, 300);
  const done=async e=>{ if(!e.data || e.data.seed!=='lvl1-done') return; removeEventListener('message',done);
    // the core was reached: the operating system boots, logs in, then the files
    const name=`n${ri(10,99)}.dir`;
    const bios=seqExile(name);                       // starts under the fading level
    fr.style.opacity=0; setTimeout(()=>fr.remove(), 1300);
    await bios; await seqWindows(name);
    S.awareness = 0.40; topbar(); consoleOn(true);
    enterTree(); };
  addEventListener('message',done);
}

/* ================= CORE: binding (2 small : 1 big), in layers ================= */""")
(root/'prologue/index.html').write_text(g)
print('built prologue/index.html and prologue/lvl1.html')
