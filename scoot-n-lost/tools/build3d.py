#!/usr/bin/env python3
# Portage 3D de scoot n Lost : lit ../2d/index.html, applique le portage, écrit ../index.html
# Usage :  python3 tools/build3d.py
import re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,'..','2d','index.html')
OUT=os.path.join(HERE,'..','index.html')
s=open(SRC,encoding='utf8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    assert n==count,(n,old[:90])
    s=s.replace(old,new)

CSS3D=open(os.path.join(HERE,'3d.css'),encoding='utf8').read()
rep('</head>','<style id="css3d">'+CSS3D+'</style></head>')

# ---------- globals 3D + projections ----------
rep("function setTarget(e,ping_){const r=world.getBoundingClientRect();S.tx=Math.max(40,Math.min(W-40,(e.clientX-r.left)/VS));S.ty=Math.max(110,Math.min(H-20,(e.clientY-r.top)/VS));",
"""const QS=new URLSearchParams(location.search),TILT0=+(QS.get('tilt')||48),PERS=+(QS.get('pers')||1700);let TILTU=+(new URLSearchParams(location.search).get('tilt')||48),CAMYs=null,CAMXl=0,CAMYl=0,TILT=TILT0,CAMX=800,CAMY=560,PXs=0,PYs=0,HPY=560;
/* écran -> sol (inverse de la projection) et sol+hauteur -> écran */
function unproject(sx,sy){const dx=sx-PXs,dy=sy-PYs,t=TILT*Math.PI/180,sn=Math.sin(t),cs=Math.cos(t);const v=dy*PERS/(PERS*cs+dy*sn),u=dx*(PERS-v*sn)/PERS;return[CAMX+u/VS,CAMY+v/VS]}
function projectPt(x,y,h){const t=TILT*Math.PI/180,u=(x-CAMX)*VS,v=(y-CAMY)*VS,z=v*Math.sin(t),k=PERS/(PERS-z);return[PXs+u*k,PYs+(v*Math.cos(t)-(h||0)*VS)*k]}
function setTarget(e,ping_){const g=unproject(e.clientX,e.clientY);S.tx=Math.max(40,Math.min(W-40,g[0]));S.ty=Math.max(110,Math.min(H-20,g[1]));""")

# ---------- caméra ----------
old=s[s.index("const cx=(inRoom?vw/2-(ROOM.x0+ROOM.x1)/2"):s.index("opt.style.display='none';opt2.style.display")]
new=open(os.path.join(HERE,'cam.js'),encoding='utf8').read()
s=s.replace(old,new)

# ---------- plan « vertical » du n + calques ----------
rep("const splat=mk('layer');splat.id='splat';const fx=mk('layer');",
    "const splat=mk('layer');splat.id='splat';const fx=mk('layer');fx.style.transformStyle='preserve-3d';const hp=mk('hplane');hp.id='hp';hp.appendChild(bang);const bubsEl=document.createElement('div');bubsEl.id='bubs';document.body.appendChild(bubsEl);")
rep("flash=mk('flash');","flash=mk('flash',hp);")
rep("world.appendChild(cigEl);}","hp.appendChild(cigEl);}")
rep("d.style.cssText=`left:${x}px;top:${y}px;${css}`;world.appendChild(d);d.addEventListener('animationend'","d.style.cssText=`left:${x}px;top:${y}px;${css}`;(cls==='ring'?world:hp).appendChild(d);d.addEventListener('animationend'")
rep("g.innerHTML=`<img src=\"${TEX('fusil')}\" alt=\"\">`;world.appendChild(g);gunEl=g;fr.sx=","g.innerHTML=`<img src=\"${TEX('fusil')}\" alt=\"\">`;hp.appendChild(g);gunEl=g;fr.sx=")
rep("g.innerHTML=`<img src=\"${TEX('fusil')}\" alt=\"\">`;world.appendChild(g);HV.gun=g;","g.innerHTML=`<img src=\"${TEX('fusil')}\" alt=\"\">`;hp.appendChild(g);HV.gun=g;")
# suicide : le fusil posé quitte le sol pour le plan du n
rep("state='shoot';gs.t=0;gs.side=GUN.x>=S.x?1:-1;","state='shoot';gs.t=0;if(gunEl)hp.appendChild(gunEl);gs.side=GUN.x>=S.x?1:-1;")
# radio qui lévite
rep("if(radioEl&&state==='aura'){radioEl.style.left=rx+'px';","if(radioEl&&state==='aura'){if(au.t>=8&&radioEl.parentNode!==hp)hp.appendChild(radioEl);radioEl.style.left=rx+'px';")
rep("if(radioEl){radioEl.style.transform='';radioEl.style.left=S.x+'px';radioEl.style.top=(S.y+10)+'px'}","if(radioEl){if(radioEl.parentNode!==radioEl._home)radioEl._home.appendChild(radioEl);radioEl.style.transform='';radioEl.style.left=S.x+'px';radioEl.style.top=(S.y+10)+'px'}")
rep("function reset(){","function reset(){if(radioEl&&radioEl.parentNode!==radioEl._home)radioEl._home.appendChild(radioEl);[...hp.children].forEach(c=>{if(c!==bang&&c!==flash&&c!==radioEl)c.remove()});")

# ---------- hero : plan debout ----------
rep("hero.style.clipPath='inset(-300px -300px 0px -300px)'","body.style.clipPath='inset(-300px -300px 0px -300px)'")
rep("hero.style.clipPath='';shadow.style.display=''","body.style.clipPath='';shadow.style.display=''")
s=s.replace("hero.style.opacity=","body.style.opacity=")
rep("const overHero=ev=>{const r=hero.getBoundingClientRect();","const overHero=ev=>{const r=body.getBoundingClientRect();")
rep("flyItem('tabac',tentEl||hero)","flyItem('tabac',tentEl||body)")
rep("const hr=hero.getBoundingClientRect();hudEl.style.left","const hr=body.getBoundingClientRect();hudEl.style.left")

# ---------- bulles ----------
rep("el.textContent=text;world.appendChild(el);e.bub={el,t:ms/1000}","el.textContent=text;bubsEl.appendChild(el);e.bub={el,t:ms/1000}")
rep("b.el.style.left=e.x+'px';b.el.style.top=(e.y+(e.dy||0)-(e.h||104)-10)+'px';","{const pr=projectPt(e.x,e.y,(e.h||104)+10-(e.dy||0));b.el.style.left=pr[0]+'px';b.el.style.top=pr[1]+'px'}")

# ---------- moitiés (voiture / radio) ----------
rep("const d=mk('half'),sh=mk('hs',d),b=mk('hb spr',d);","const d=mk('half'),sh=mk('hs',d),hu=mk('hu',d),b=mk('hb spr',hu);")
# ---------- particules debout ----------
rep("p.el.style.transform=`translate(${p.gx}px,${p.gy-p.z}px) rotate(${p.rot}rad)`","p.el.style.transform=`translate3d(${p.gx}px,${p.gy}px,0) rotateX(${-TILT}deg) translate(0,${-p.z}px) rotate(${p.rot}rad)`")
# ---------- lettres : dy = décalage dans le plan du sprite ----------
rep("n.el.style.top=(n.y+n.dy)+'px';","n.el.style.top=n.y+'px';")
rep("n.el.style.transform=`translate(${shiv}px,${-hop}px)","n.el.style.transform=`translate(${shiv}px,${-hop+n.dy}px)")
rep("left:${n.x}px;top:${n.y+n.dy}px;z-index:${Math.round(n.y)-1};transform-origin:50% 100%;transform:scale(1.35,.07)","left:${n.x}px;top:${n.y}px;z-index:${Math.round(n.y)-1};transform-origin:50% 100%;transform:translateY(${n.dy}px) scale(1.35,.07)")

# ---------- salle : la zone cliquable suit la vraie boîte du sprite (ancré en bas au centre) ----------
rep("const x=parseFloat(o.el.style.left),y=parseFloat(o.el.style.top),w=parseFloat(o.el.style.width),h=parseFloat(o.el.style.height),m=14;","const w=parseFloat(o.el.style.width),h=parseFloat(o.el.style.height),x=parseFloat(o.el.style.left)-w/2,y=parseFloat(o.el.style.top)-h,m=14;")

# ======================================================================
rep("stains=[];buildScreen();","stains=[];")
rep("termTitle();\n{const r=","termTitle();\nbuildScreen();\n{const r=")
# ---------- v3 : une seule grande carte, joystick seul, lettre g, maison ----------
# lettre g : posée sur le sol (plus de décalage vers le bas)
rep("['g',96,137,36]","['g',96,137,0]")
# déplacement tactile retiré (le clic souris reste possible sur ordinateur)
rep("if(inRoom){const o=roomHit(e);if(o){roomAct(o);return}}setTarget(e,true)});","if(inRoom){const o=roomHit(e);if(o){roomAct(o);return}}if(e.pointerType==='mouse')setTarget(e,true)});")
rep("if(e.buttons&&state==='play'&&!(inRoom&&roomHit(e)))setTarget(e,false)","if(e.pointerType==='mouse'&&e.buttons&&state==='play'&&!(inRoom&&roomHit(e)))setTarget(e,false)")
# plus de changement d'écran : la carte est continue
rep("function edge(dx,dy){","function edge(dx,dy){return;")
rep("function moveHero(mx,my){const n=Math.max(1,Math.ceil(Math.max(Math.abs(mx),Math.abs(my))/6));for(let i=0;i<n;i++){S.x=Math.max(40,Math.min(W-40,S.x+mx/n));S.y=Math.max(110,Math.min(H-20,S.y+my/n));resolveHero()}}",
"""function moveHero(mx,my){const n=Math.max(1,Math.ceil(Math.max(Math.abs(mx),Math.abs(my))/6));for(let i=0;i<n;i++){
 const lx=cur.c>0?-1e9:40,hx=cur.c<COLS-1?1e9:W-40,ly=cur.r>0?-1e9:110,hy=cur.r<ROWS-1?1e9:H-20;
 S.x=Math.max(lx,Math.min(hx,S.x+mx/n));S.y=Math.max(ly,Math.min(hy,S.y+my/n));resolveHero();shiftMap()}}
function shiftMap(){let ch=false;
 while(S.x<0&&cur.c>0){cur.c--;S.x+=W;if(HV.cx!==undefined)HV.cx+=W;ch=true}
 while(S.x>=W&&cur.c<COLS-1){cur.c++;S.x-=W;if(HV.cx!==undefined)HV.cx-=W;ch=true}
 while(S.y<0&&cur.r>0){cur.r--;S.y+=H;if(CAMYs!==null)CAMYs+=H;ch=true}
 while(S.y>=H&&cur.r<ROWS-1){cur.r++;S.y-=H;if(CAMYs!==null)CAMYs-=H;ch=true}
 if(ch)buildScreen()}""")
rep("function reset(){if(radioEl&&radioEl.parentNode!==radioEl._home)radioEl._home.appendChild(radioEl);","function reset(){if(radioEl&&radioEl.parentNode!==radioEl._home)radioEl._home.appendChild(radioEl);LAY.forEach(l=>l.el.remove());LAY.clear();")
rep("world.querySelector('.prop[data-t=maison]')","(PR.find(q=>q.t==='maison'&&q.y>0&&q.y<H&&q.x>0&&q.x<W)||{}).el")
rep("function buildRoom(){scrEls.splice(0).forEach(e=>e.remove());","function buildRoom(){scrEls.splice(0).forEach(e=>e.remove());detachLayers();PR.length=0;")
# addSea : hôte + rangée
rep("function addSea(c){if(c>0)return;const e=seaEdge(),s=H/e.VH,R=rng(cur.r*7+3),","function addSea(c,host,rr){host=host||world;rr=rr===undefined?cur.r:rr;if(c>0)return;const e=seaEdge(),s=H/e.VH,R=rng(rr*7+3),")
rep(" world.appendChild(d);scrEls.push(d);\n const l=document.createElement('img');l.className='sealim';"," host.appendChild(d);\n const l=document.createElement('img');l.className='sealim';")
rep("height:${H}px`;world.appendChild(l);scrEls.push(l)}","height:${H}px`;host.appendChild(l)}")
# buildScreen : calques mis en cache (3x3 autour de l'écran courant)
i0=s.index("function buildScreen(){");i1=s.index("updateMini()}",i0)+len("updateMini()}")
NEW=r"""const LAY=new Map(),PR=[],MARG={l:700,r:700,t:780,b:420};
function layerFor(c,r){const k=c+','+r;let L=LAY.get(k);if(L)return L;
 const el=document.createElement('div');el.className='lay';el.style.cssText='position:absolute;left:0;top:0;width:0;height:0;transform-style:preserve-3d';
 const sc=SCREENS[k],recs=[];L={el,recs,c,r};addSea(c,el,r);
 if(r===0){const rd=document.createElement('div');rd.id='road';rd.style.height=ROAD.h+'px';rd.style.top=ROAD.y+'px';rd.style.left=(c?0:SEA_W)+'px';rd.style.width=(W-(c?0:SEA_W))+'px';rd.style.overflow='hidden';
  for(let i=0;i<Math.ceil(W/ROAD.tile);i++){const t=document.createElement('div');t.className='tile'+(ROAD.src?' has':'');t.style.cssText=`width:${ROAD.tile}px;height:${ROAD.h}px`;t.innerHTML=ROAD.src?`<img src="${ROAD.src}" alt="">`:'route';rd.appendChild(t)}
  el.prepend(rd)}
 sc.props.forEach(p=>{if(p.type==='panneau')return;if(p.type==='fusil'&&GUN_TAKEN)return;const [w,h]=p.tex?HSIZE[p.tex]:SIZES[p.type],src=p.src||(p.tex?TEX(p.tex):TEXMAP[p.type]?TEX(TEXMAP[p.type]):null),d=document.createElement('div');d.className='prop'+(src?' has':'');d.dataset.t=p.type;
  d.style.cssText=`left:${p.x}px;top:${p.y}px;width:${w}px;height:${h}px;--w:${w}px;--h:${h}px;z-index:${p.z!==undefined?p.z:Math.round(p.y)};opacity:${p.op||1};transform:rotate(${p.rot||0}deg) scaleX(${p.fx||1})`;
  d.innerHTML=src?`<img src="${src}" alt="" decoding="sync">`:(p.label||p.type);
  const f=FOOT[p.type];if(f){const rx=w*f[0],ry=f[1]||rx*.5,g=document.createElement('div');g.className='gsh';g.style.cssText=`left:${p.x-rx*1.5}px;top:${p.y-ry*1.6-2}px;width:${rx*3}px;height:${ry*3.2}px`;el.appendChild(g)}
  d._home=el;el.appendChild(d);recs.push({el:d,x:p.x,y:p.y,w,h,t:p.type})});
 LAY.set(k,L);return L}
function detachLayers(){LAY.forEach(l=>l.el.remove())}
function buildScreen(){scrEls.splice(0).forEach(e=>e.remove());detachLayers();PR.length=0;SOL.length=0;if(inRoom)return buildRoom();
 world.style.background='var(--ground)';radioEl=null;gunEl=null;tentEl=null;
 for(let dr=-1;dr<=1;dr++)for(let dc=-1;dc<=1;dc++){const c=cur.c+dc,r=cur.r+dr;if(c<0||c>=COLS||r<0||r>=ROWS)continue;const L=layerFor(c,r),ox=dc*W,oy=dr*H,isCur=!dc&&!dr;
  L.el.style.left=ox+'px';L.el.style.top=oy+'px';world.appendChild(L.el);
  L.recs.forEach(q=>{if(!q.el.parentNode)return;const ax=q.x+ox,ay=q.y+oy,kk=(q.t==='herbe'||q.t==='chemin')?.5:1,vis=isCur||(ax>-MARG.l*kk&&ax<W+MARG.r*kk&&ay>-MARG.t*kk&&ay<H+MARG.b*kk);q.el.style.display=vis?'':'none';if(!vis)return;
   if(isCur){if(q.t==='radio')radioEl=q.el;if(q.t==='fusil')gunEl=q.el;if(q.t==='tente')tentEl=q.el}
   PR.push({el:q.el,x:ax,y:ay,w:q.w,h:q.h,t:q.t});const f=FOOT[q.t];if(f&&ax>-300&&ax<W+300&&ay>-300&&ay<H+300){const rx=q.w*f[0];SOL.push({x:ax,y:ay-2,rx,ry:f[1]||rx*.5,t:q.t})}})}
 resolveHero();BUBS.splice(0).forEach(e=>{if(e.bub){e.bub.el.remove();e.bub=null}});NPCS=[];if(Q.stage==='hitch')makeFollowers();else if(cur.c===2&&cur.r===0)makeNpcs();splat.innerHTML='';stains.splice(0);parts.splice(0).forEach(q=>q.el.remove());updateMini()}"""
s=s[:i0]+NEW+s[i1:]


# ======================================================================
# ---------- v4 : base-commandes (joystick, A, B, rouge, regard) ----------
BC=os.path.join(HERE,'base-commandes')
_bi=open(os.path.join(BC,'index.html'),encoding='utf8').read()
MARK=_bi[_bi.index('<div id="joystick"'):_bi.index('<div id="terminal"')]
CMDJS=open(os.path.join(BC,'commandes.js'),encoding='utf8').read().replace("const jeu = $('jeu');","const jeu = $('view');").replace("const COURSE = 31;","const KS = matchMedia('(pointer:coarse)').matches ? .7 : 1, COURSE = 31;").replace("(e.clientX - ox) / COURSE, y = (e.clientY - oy) / COURSE","(e.clientX - ox) / (COURSE * KS), y = (e.clientY - oy) / (COURSE * KS)")
assert "$('view')" in CMDJS
rep('<div id="hud">',MARK+'<script>'+CMDJS+'</script>\n<div id="hud">')
# plus de déplacement au clic/toucher : le joystick (gauche) suffit
rep("if(e.pointerType==='mouse')setTarget(e,true)});","});")
rep("if(e.pointerType==='mouse'&&e.buttons&&state==='play'&&!(inRoom&&roomHit(e)))setTarget(e,false)","")
# lecture des commandes à chaque image + pause
rep("function frame(now){\n","function frame(now){\n Commandes.lire();if(!Commandes.tenu('A'))ACONS=false;if(PAUSED){last=now;requestAnimationFrame(frame);return}\n")
rep("if(JOY.on&&!dx&&!dy){dx=JOY.x;dy=JOY.y}","let CMD=false;if(!dx&&!dy&&(Commandes.x||Commandes.y)){dx=Commandes.x;dy=Commandes.y;CMD=true}")
rep("{const wx=len?dx/len*310:0,wy=len?dy/len*310:0,","{const SPD=310*(Commandes.pousse||(Commandes.tenu('A')&&!ACONS)?1.6:1),mg=CMD?Math.min(1,len):1,wx=len?dx/len*SPD*mg:0,wy=len?dy/len*SPD*mg:0,")
rep("const JOY={on:false,x:0,y:0};","""const JOY={on:false,x:0,y:0};let ACONS=false,PAUSED=false;
const pauseEl=document.createElement('div');pauseEl.id='pausel';pauseEl.className='ovl';pauseEl.style.cssText='display:none;opacity:0;transition:opacity .3s';document.body.appendChild(pauseEl);
function canPause(){return !(state==='title'||state==='tuto'||overOn||endo.style.display==='flex')}
function setPause(v){if(v===PAUSED)return;if(v&&!canPause())return;PAUSED=v;
 if(v){try{AU.main.pause()}catch(e){}pauseEl.style.display='flex';void pauseEl.offsetWidth;pauseEl.style.opacity=1;termRun(pauseEl,[['dim','$ kill -STOP n'],['ok','[OK] Paused scoot-n-lost.service'],['imp','PAUSE']],'rouge ou A pour reprendre')}
 else{try{AU.main.play().catch(()=>{})}catch(e){}pauseEl.style.opacity=0;setTimeout(()=>{if(!PAUSED)pauseEl.style.display='none'},300)}}
pauseEl.addEventListener('pointerdown',()=>{setPause(false);ACONS=true});
document.addEventListener('visibilitychange',()=>{if(document.hidden)setPause(true)});
const FKEY=k=>dispatchEvent(new KeyboardEvent('keydown',{key:k}));
Commandes.quand('rouge',()=>setPause(!PAUSED));
Commandes.quand('A',()=>{ACONS=true;if(PAUSED){setPause(false);return}if(state==='talk'){nextLine();return}if(overOn){reset();return}ACONS=false});
const actionB=()=>{if(PAUSED)return;if(state==='play'&&!inRoom&&nearR())FKEY('f');else FKEY('e')};
Commandes.quand('B',actionB);
Commandes.quand('tap',()=>{if(state==='play')actionB()});""")
# aide du tutoriel
rep("['','- touche l’écran : le personnage va où tu veux'],['','- pour changer d’écran : touche le bord de la carte'],['','- pour donner un objet : prends-le avec le doigt dans l’inventaire'],['','- quand un bouton apparaît : appuie dessus']",
"['','- joystick : bouger (à fond, ou A tenu : courir)'],['','- B : agir, ramasser, entrer'],['','- glisser à droite : changer l’angle de vue'],['','- rouge : pause']")

# ---------- v5 : parler à un PNJ = bouton A (plus de dialogue automatique) ----------
rep("if(NPCS.length&&nearGroup()<330){if(Q.stage==='wait')startTalk(","if(NPCS.length&&nearGroup()<330&&TALKREQ){TALKREQ=false;if(Q.stage==='wait')startTalk(")
rep("if(vis(opt2))el=radioEl;","if(vis(optT)&&NPCS.length)el=NPCS[NPCS.length>>1].el;else if(vis(opt2))el=radioEl;")
rep("let ACONS=false,PAUSED=false;","""let ACONS=false,PAUSED=false,TALKREQ=false;
const talkable=()=>state==='play'&&!inRoom&&NPCS.length>0&&nearGroup()<330&&(Q.stage==='wait'||(Q.stage==='fetch'&&Q.stuff));
const optT=document.createElement('button');optT.id='optT';optT.textContent='Parler';optT.style.display='none';hudEl.insertBefore(optT,document.getElementById('again'));optT.addEventListener('click',()=>{if(talkable())TALKREQ=true});""")
rep("Commandes.lire();if(!Commandes.tenu('A'))ACONS=false;","Commandes.lire();if(!Commandes.tenu('A'))ACONS=false;{const tk=talkable();optT.style.display=tk?'inline-block':'none';if(!tk)TALKREQ=false}")
rep("if(state==='talk'){nextLine();return}if(overOn){reset();return}ACONS=false});","if(state==='talk'){nextLine();return}if(overOn){reset();return}if(talkable()){TALKREQ=true;return}ACONS=false});")

# ---------- v6 : boutons d'action = texture du bouton A / B ; réglage du son dans le menu pause ----------
import re as _re,urllib.parse as _up
def _svg(n): return _up.quote(_re.search(r'<button id="btn'+n+r'".*?(<svg.*?</svg>)',MARK,_re.S).group(1),safe="/:=' ")
STYLE_BTN="""
body #hud button:not(#again){display:flex;flex-direction:column;align-items:center;gap:0;background:none!important;border:0!important;box-shadow:none!important;padding:0 6px!important;min-width:0;font:0/0 'VT323',monospace!important;color:transparent;text-shadow:0 1px 0 #000,0 0 8px #000}
body #hud button:not(#again)::before{content:''!important;display:block;width:62px;height:68px;margin:0;padding:0;background:url("data:image/svg+xml;utf8,"""+_svg('B')+"""") center/contain no-repeat!important;color:transparent!important}
body #hud #optT:not(#again)::before{background-image:url("data:image/svg+xml;utf8,"""+_svg('A')+"""")!important}
body #hud button:active::before{transform:translateY(4px)}
#snd{display:none!important}
#pausel{background:#070707!important;flex-direction:column;justify-content:flex-end!important;align-items:flex-start!important;gap:0!important;padding:4.5%!important;text-align:left;font:400 clamp(12px,1.35vw,17px)/1.45 'Ubuntu Mono',ui-monospace,Menlo,Consolas,monospace!important;color:#b9b9b4}
#pausel>*:not(.term){display:none!important}
.term button{pointer-events:auto;font:inherit;font-size:1.5em;line-height:1.3;color:#a3a39d;background:none;border:0;padding:.1em 1em .1em 0;text-align:left;cursor:pointer;display:block}
.term button:hover,.term button:focus-visible{color:#e6e6e1;outline:0}
"""
rep('</head>','<style id="cssBtn">'+STYLE_BTN+'</style></head>')
assert 'id="cssBtn"' in s
rep("if(i>=lines.length){row('','n@lost:~$ <span class=\"cur\"></span>');if(help)row('help',help);return}","if(i>=lines.length){row('','n@lost:~$ <span class=\"cur\"></span>');if(el._after)el._after(t,row);if(help)row('help',help);return}")
rep("pauseEl.addEventListener('pointerdown',()=>{setPause(false);ACONS=true});","""pauseEl._after=(t,row)=>{const mk=(txt,fn)=>{const bt=document.createElement('button');bt.textContent=txt;bt.addEventListener('click',e=>{e.stopPropagation();fn(bt)});t.appendChild(bt);return bt};
 mk('> reprendre',()=>{setPause(false);ACONS=true})};
pauseEl.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;setPause(false);ACONS=true});""")

# ===== v7 : fins = compteur de points (seul 272, groupe 722) =====
rep("function endText(n){termEnd(n);menuOn();document.getElementById('endt').textContent='Aller à la page '+n;endo.style.display='flex';void endo.offsetWidth;endo.style.opacity=1}",
"""function endText(n){menuOn();endo.style.display='flex';void endo.offsetWidth;endo.style.opacity=1;endPts(n===35?272:722)}
function endPts(P){let box=endo.querySelector(':scope>.pts');if(box)box.remove();box=document.createElement('div');box.className='pts';
 box.innerHTML='<div class="pn">000</div><div class="pw">points</div><div class="pg" style="visibility:hidden">Aller à la page 34</div><div class="pm" style="visibility:hidden">&gt; retour au menu système</div>';endo.appendChild(box);
 const pn=box.querySelector('.pn'),pm=box.querySelector('.pm');endo._ready=false;const T=3200,t0=performance.now();let done=false;
 const fin=()=>{if(done)return;done=true;pn.textContent=String(P).padStart(3,'0');pn.classList.add('ok');pm.style.visibility='visible';box.querySelector('.pg').style.visibility='visible';endo._ready=true};
 endo._skip=fin;const tick=now=>{if(done)return;const k=Math.min(1,(now-t0)/T),e=1-Math.pow(1-k,3);
  pn.textContent=String(Math.round(P*e)).padStart(3,'0');if(k<1)requestAnimationFrame(tick);else fin()};requestAnimationFrame(tick)}""")
rep("const replay=()=>{if(goneEnd)return;","const replay=()=>{if(goneEnd)return;if(!endo._ready){endo._skip&&endo._skip();endo._sk=performance.now();return}if(performance.now()-(endo._sk||0)<500)return;")
PTSCSS=""" body #endo>.pts{display:block!important}
 #endo .pn{font:700 clamp(110px,30vw,380px)/.85 'Ubuntu Mono',ui-monospace,Menlo,Consolas,monospace;color:#ebe7da;letter-spacing:0;font-variant-numeric:tabular-nums;text-shadow:0 0 18px rgba(236,236,230,.18)}
 #endo .pn.ok{animation:pok .5s steps(2) 1}
 #endo .pw{font:400 clamp(28px,6vw,72px)/1 'Ubuntu Mono',ui-monospace,Menlo,Consolas,monospace;color:#ebe7da;margin:.1em 0 .45em .1em}
 #endo .pg{font:400 clamp(18px,2.6vw,34px)/1.2 'Ubuntu Mono',ui-monospace,Menlo,Consolas,monospace;color:#ebe7da;margin:0 0 1.1em .12em}
 #endo .pm{font:400 clamp(13px,1.5vw,19px)/1.4 'Ubuntu Mono',ui-monospace,monospace;color:#8f8f8a}
 @keyframes pok{50%{opacity:.35}}
"""
rep('</head>','<style id="cssPts">'+PTSCSS+'</style></head>')

# ===== v8 : inventaire du kit (4 cases, menu A/B au-dessus de la case) =====
_ci=_bi.index('<div id="cases">');CASES=_bi[_ci:_bi.index('</div>',_ci)+6]
assert CASES.count('class="case"')==4
rep('<div id="joystick"',CASES+'<div id="joystick"')
rep("inv={slots:[null,null],searched:false}","inv={slots:[null,null,null,null],searched:false}")
rep("const slots=[...invEl.querySelectorAll('.slot')]","const slots=[...document.querySelectorAll('.case')]")
rep("el.innerHTML=it?`<img src=\"${TEX(ITEMS[it].tex)}\" alt=\"\">`:'';","el.querySelectorAll('.obj').forEach(x=>x.remove());if(it)el.insertAdjacentHTML('beforeend',`<span class=\"obj\"><img src=\"${TEX(ITEMS[it].tex)}\" alt=\"\"></span>`);")
rep("craft.disabled=!inv.slots.includes('tabac')}","craft.disabled=!inv.slots.includes('tabac');try{renderMain()}catch(e){}}")
rep("slots.forEach(bindSlot);","")
rep("Commandes.quand('rouge',()=>setPause(!PAUSED));","""var enMain=null,cmOpen=false,cmLast=0;
const cm=document.createElement('div');cm.id='cmenu';cm.hidden=true;cm.innerHTML='<button id="cmA" type="button" aria-label="A"></button><button id="cmB" type="button" aria-label="B"></button>';document.body.appendChild(cm);
const caseI=()=>Commandes.caseActive-1;
function closeCM(){cmOpen=false;cm.hidden=true}
function openCM(){const i=caseI();if(!inv.slots[i]||state!=='play'||PAUSED){closeCM();return}cmOpen=true;cm.hidden=false;const r=slots[i].getBoundingClientRect();cm.style.left=(r.left+r.width/2)+'px';cm.style.bottom=(innerHeight-r.top+8)+'px'}
function renderMain(){let g=document.getElementById('inhand');const it=enMain!==null?inv.slots[enMain]:null;if(!it){enMain=null;if(g)g.remove();return}
 if(!g){g=document.createElement('img');g.id='inhand';g.alt='';hero.appendChild(g)}g.src=TEX(ITEMS[it].tex)}
function useCase(i){const it=inv.slots[i];closeCM();if(!it||state!=='play')return;
 if(it==='cigarette'){inv.slots[i]=null;renderInv();smoke()}
 else if(it==='fusil')fireInv(i);
 else{enMain=enMain===i?null:i;renderMain()}}
function craftCase(i){closeCM();if(inv.slots[i]==='tabac'&&state==='play')craftCig()}
cm.querySelector('#cmA').addEventListener('click',e=>{e.stopPropagation();useCase(caseI())});
cm.querySelector('#cmB').addEventListener('click',e=>{e.stopPropagation();craftCase(caseI())});
Commandes.quand('case',n=>{const same=n===cmLast;cmLast=n;if(PAUSED||state!=='play'){closeCM();return}if(cmOpen&&same){closeCM();return}openCM()});
Commandes.quand('rouge',()=>{if(cmOpen){closeCM();return}setPause(!PAUSED)});""")
rep("Commandes.quand('A',()=>{ACONS=true;","Commandes.quand('A',()=>{if(cmOpen){ACONS=true;useCase(caseI());return}ACONS=true;")
rep("const actionB=()=>{if(PAUSED)return;","const actionB=()=>{if(PAUSED)return;if(cmOpen){craftCase(caseI());return}")
rep("Commandes.quand('tap',()=>{if(state==='play')actionB()});","Commandes.quand('tap',()=>{if(cmOpen){closeCM();return}if(state==='play')actionB()});")
rep("Commandes.lire();if(!Commandes.tenu('A'))ACONS=false;","Commandes.lire();if(cmOpen&&(state!=='play'||Commandes.x||Commandes.y))closeCM();if(!Commandes.tenu('A'))ACONS=false;")
CASECSS="""
body #inv{display:none!important}
#cases{position:fixed;bottom:calc(22px + env(safe-area-inset-bottom,0px));left:0;right:0;display:flex;justify-content:center;gap:11px;pointer-events:none;z-index:100001;opacity:.88}
.case{position:relative;width:57px;height:57px;padding:0;margin:0;border:0;background:none;pointer-events:auto;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.case svg{display:block;width:57px;height:57px}
.case[aria-pressed=true] rect{stroke:#fff}
.case .obj{position:absolute;inset:7px;display:flex;align-items:center;justify-content:center;pointer-events:none}
.case .obj img{display:block;width:auto;height:auto;max-width:100%;max-height:100%;flex:none;object-fit:contain;aspect-ratio:auto;pointer-events:none}
.case.pop{animation:slotpop .35s ease-out}.case.mix{animation:slotwig .5s linear}
@media(max-width:640px){#cases{bottom:calc(218px + env(safe-area-inset-bottom,0px))}}
#cmenu{position:fixed;z-index:100002;display:flex;gap:8px;transform:translateX(-50%)}
#cmenu[hidden]{display:none}
#cmenu button{width:62px;height:68px;border:0;padding:0;background:center/contain no-repeat;cursor:pointer;filter:drop-shadow(0 2px 4px #000)}
#cmenu #cmA{background-image:url("data:image/svg+xml;utf8,"""+_svg('A')+"""")}
#cmenu #cmB{background-image:url("data:image/svg+xml;utf8,"""+_svg('B')+"""")}
#inhand{position:absolute;right:-14px;bottom:14%;width:34px;height:34px;object-fit:contain;pointer-events:none;z-index:5}
"""
rep('</head>','<style id="cssCases">'+CASECSS+'</style></head>')

# ===== v9 : polices intégrées (plus de chargement externe) =====
import base64
def _ff(fam,w,f):
    d=base64.b64encode(open(os.path.join(HERE,'fonts',f),'rb').read()).decode()
    return "@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}"%(fam,w,d)
FONTCSS=_ff('Ubuntu Mono',400,'ubuntu-mono-latin-400-normal.woff2')+_ff('Ubuntu Mono',700,'ubuntu-mono-latin-700-normal.woff2')+_ff('VT323',400,'vt323-latin-400-normal.woff2')
rep('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ubuntu-mono/400.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/vt323/400.css">','<style id="fonts">'+FONTCSS+'</style>')
assert 'jsdelivr' not in s

# ===== v11 : bulles (textures du kit) avec pages et « A » pour continuer =====
def _b64(p): return base64.b64encode(open(p,'rb').read()).decode()
BUB_S=_b64(os.path.join(HERE,'bulles','bulle-petite.png'));BUB_W=_b64(os.path.join(HERE,'bulles','bulle-large.png'));NOISE=_b64(os.path.join(HERE,'bulles','grain.png'))
import re as _re
def _sub(name,pat,newtxt,flags=_re.S):
    global s
    m=_re.search(pat,s,flags);assert m,name
    s=s[:m.start()]+newtxt+s[m.end():]
_sub('say',r"function say\(e,text,ms=2200\)\{.*?\n",r"""function say(e,text,ms=2200,kind){if(e.bub)e.bub.el.remove();const k=kind||bubKind(text),el=document.createElement('div');el.className='sb '+k;el.style.setProperty('--bw',BW()+'px');
 el.innerHTML='<div class="bt"><div class="bi"></div></div><i class="ba"></i>';el.querySelector('.bi').textContent=text;bubsEl.appendChild(el);e.bub={el,t:ms/1000};if(!BUBS.includes(e))BUBS.push(e)}
const BW=()=>matchMedia('(pointer:coarse)').matches||innerHeight<520?270:320;
const bubKind=t=>t.replace(/[\s.…]/g,'').length<=3&&t.length<=8||t.replace(/\s/g,'').length<=6?'s':'w';
function bubPages(t,k){if(k==='s')return[t];const m=document.createElement('div');m.className='sb meas w';m.style.setProperty('--bw',BW()+'px');m.innerHTML='<div class="bt"><div class="bi"></div></div>';document.body.appendChild(m);const bi=m.querySelector('.bi');
 const run=()=>{const lh=parseFloat(getComputedStyle(bi).lineHeight)||18,out=[];let cur='';for(const w of t.split(' ')){const test=cur?cur+' '+w:w;bi.textContent=test;if(bi.getBoundingClientRect().height>lh*3+2&&cur){out.push(cur);cur=w}else cur=test}if(cur)out.push(cur);return out};
 let o=run();if(o.length>1){m.classList.add('paged');o=run()}m.remove();return o}
""")
_sub('typeBub',r"function typeBub\(e\)\{.*?\n",r"""function typeBub(e){const el=e.bub.el.querySelector('.bi'),full=el.textContent;el.innerHTML='<span></span><span style="visibility:hidden"></span>';el.children[1].textContent=full;TYP.push({el,full,c:0})}
""")
_sub('nextLine',r"function nextLine\(\)\{clearBubs\(\).*?TALK\.t=1\.3\+txt\.length\*\.045\}\n",r"""function nextLine(){
 if(TYP.some(y=>y.el.isConnected&&y.c<y.full.length)){TYP.forEach(y=>y.c=1e9);updTyp(0);return}
 if(TALK.pgs&&TALK.pg<TALK.pgs.length-1){TALK.pg++;talkShow();return}
 clearBubs();TALK.i++;if(TALK.i>=TALK.q.length){const cb=TALK.cb;TALK.cb=null;TALK.pgs=null;state='play';cb&&cb();return}
 const[w,txt]=TALK.q[TALK.i];const ws=who(w);TALK.ws=ws;TALK.cx=ws.reduce((s,e)=>s+e.x,0)/ws.length;TALK.kind=bubKind(txt);TALK.pgs=bubPages(txt,TALK.kind);TALK.pg=0;talkShow();TALK.t=1.3+txt.length*.045}
function talkShow(){const tx=TALK.pgs[TALK.pg],more=TALK.pg<TALK.pgs.length-1;TALK.ws.forEach(e=>{say(e,tx,9e5,TALK.kind);const el=e.bub.el;el.classList.add('long');if(TALK.pgs.length>1)el.classList.add('paged');if(TALK.pg>0)el.classList.add('nopop');if(more)el.classList.add('more');typeBub(e)})}
""")
rep("{const pr=projectPt(e.x,e.y,(e.h||104)+10-(e.dy||0));b.el.style.left=pr[0]+'px';b.el.style.top=pr[1]+'px'}","{const pr=projectPt(e.x,e.y,(e.h||104)+10-(e.dy||0)),bw=b.el.offsetWidth||0,bh=b.el.offsetHeight||0,tx=b.el.classList.contains('s')?.208:.085;b.el.style.left=Math.max(bw*tx+6,Math.min(innerWidth-bw*(1-tx)-6,pr[0]))+'px';b.el.style.top=Math.max(bh+6,pr[1])+'px'}")
BUBCSS=f"""
.sb{{--bw:320px;--fs:16px;--tx:-8.5%;position:absolute;pointer-events:none;box-sizing:border-box;width:var(--bw);aspect-ratio:1877/668;background:url(data:image/png;base64,{BUB_W}) 0 0/100% 100% no-repeat;border:0;border-radius:0;padding:0;max-width:none;color:#37161f;font:700 var(--fs)/1.2 Univers,'Univers LT Std','Univers Next Pro','Univers 55','Helvetica Neue',Helvetica,Arial,sans-serif;text-align:center;transform:translate(var(--tx),-100%);transform-origin:8.5% 100%;animation:sbpop2 .18s ease-out}}
.sb::before,.sb::after{{content:none!important}}
.sb,.sb.long{{font-size:var(--fs)!important;border-width:0!important;border-radius:0!important;padding:0!important;max-width:none!important}}
.sb.s{{--tx:-20.8%;width:calc(var(--bw)*.409);aspect-ratio:768/668;background-image:url(data:image/png;base64,{BUB_S});transform-origin:20.8% 100%}}
.sb.nopop{{animation:none}}
.sb .bt{{position:absolute;left:5%;right:5%;top:5%;height:70%;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.sb.s .bt{{left:8%;right:8%}}
.sb.s .bi{{font-size:calc(var(--fs)*1.5)}}
.sb .bi{{width:100%;overflow-wrap:break-word}}
.sb.paged .bt{{left:13%}}
.sb .ba{{display:none;position:absolute;left:3.6%;bottom:24%;width:calc(var(--bw)*.078);aspect-ratio:74/82;background:url("data:image/svg+xml;utf8,{_svg('A')}") center/contain no-repeat;animation:bapulse 1s ease-in-out infinite}}
.sb.more .ba{{display:block}}
.sb.meas{{position:fixed;left:-9999px;top:0;visibility:hidden;animation:none;transform:none}}
.sb.meas .bt{{position:static;height:auto;display:block;overflow:visible;width:calc(var(--bw)*.9)}}
.sb.meas.paged .bt{{width:calc(var(--bw)*.82)}}
@keyframes sbpop2{{from{{transform:translate(var(--tx),-100%) scale(.3)}}70%{{transform:translate(var(--tx),-100%) scale(1.07)}}to{{transform:translate(var(--tx),-100%) scale(1)}}}}
@keyframes bapulse{{50%{{transform:translateY(2px) scale(.92)}}}}
@media(pointer:coarse),(max-height:520px){{.sb{{--fs:13px}}}}
"""
rep('</head>','<style id="cssBub">'+BUBCSS+'</style></head>')

# ===== v12 : mobile propre (commandes plus petites, perspective douce, plus de bandes) =====
MOBCSS=f"""
html{{-webkit-text-size-adjust:100%;text-size-adjust:100%}}
@media(pointer:coarse){{
 html,body{{overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}}
 body::after{{display:block!important;content:'';position:fixed;inset:0;z-index:100000;pointer-events:none;opacity:.07;background:url(data:image/png;base64,{NOISE});background-size:96px 96px}}
 #joystick{{width:108px!important;left:calc(14px + env(safe-area-inset-left,0px))!important;bottom:calc(14px + env(safe-area-inset-bottom,0px))!important}}
 #boutons{{width:100px!important;height:120px!important;right:calc(14px + env(safe-area-inset-right,0px))!important;bottom:calc(14px + env(safe-area-inset-bottom,0px))!important}}
 #btnA{{width:50px!important;top:22px!important}}#btnB{{width:49px!important}}#btnR{{width:41px!important}}
 #cases{{bottom:calc(12px + env(safe-area-inset-bottom,0px))!important;gap:8px!important}}
 .case,.case svg{{width:40px!important;height:40px!important}}.case .obj{{inset:5px!important}}
 #cmenu button{{width:44px;height:48px}}
 body #hud button:not(#again)::before{{width:46px!important;height:50px!important}}
 .touche{{display:none!important}}
}}
"""
rep('</head>','<style id="cssMob">'+MOBCSS+'</style></head>')

# ===== v13 : audio (fond = tourterelle), plus de son de menu, plus d'écran d'aide =====
import re as _re2,base64 as _b
_fond=_b.b64encode(open(os.path.join(HERE,'audio','fond.mp3'),'rb').read()).decode()
s,_n=_re2.subn(r'"main":\s*"[^"]*"',lambda m:'"main": "'+_fond+'"',s,count=1);assert _n==1
rep("AU.main.loop=true;AU.main.volume=.3;","AU.main.loop=true;AU.main.volume=.6;")
rep("AU.main.volume=.3;if(started)","AU.main.volume=.6;if(started)")
s=s.replace("AU.main.volume=.12","AU.main.volume=.24")
rep("function menuOn(){try{AU.main.pause();AU.menu.loop=true;AU.menu.volume=.85;AU.menu.currentTime=0;AU.menu.play()}catch(e){}}","function menuOn(){try{AU.main.pause()}catch(e){}}")
rep("(state==='title'||state==='tuto'?AU.menu:AU.main).play().catch(()=>{})","if(state!=='title'&&state!=='tuto')AU.main.play().catch(()=>{})")
rep("function startGame(){if(state==='title'){state='tuto';title.innerHTML=TUTO;termTuto();try{sfx.start()}catch(e){}if(COARSE){try{const de=document.documentElement;(de.requestFullscreen?de.requestFullscreen({navigationUI:'hide'}):Promise.reject()).then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape')).catch(()=>{})}catch(e){}}return}if(state!=='tuto')return;","function startGame(){if(state==='title')state='tuto';if(state!=='tuto')return;")

# ===== v14 : plein écran automatique (téléphone) + recouvrement des raccords entre zones =====
rep('</head>','<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#070707"></head>')
FULLJS=r"""
(function(){if(!matchMedia('(pointer:coarse)').matches)return;const de=document.documentElement;
 const isFull=()=>document.fullscreenElement||document.webkitFullscreenElement;
 function goFull(){if(isFull())return;const rf=de.requestFullscreen||de.webkitRequestFullscreen;if(!rf)return;
  try{const p=rf.call(de,{navigationUI:'hide'});const lk=()=>{try{screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape').catch(()=>{})}catch(e){}};
   if(p&&p.then)p.then(lk).catch(()=>{});else lk()}catch(e){}}
 ['pointerup','touchend','click'].forEach(ev=>addEventListener(ev,goFull,{capture:true,passive:true}));
})();
"""
rep('</script>\n</body>','</script><script>'+FULLJS+'</script>\n</body>') if '</script>\n</body>' in s else rep('</body>','<script>'+FULLJS+'</script></body>')
# raccords : la route déborde de 2 px de chaque côté, la limite de mer aussi
rep("rd.style.left=(c?0:SEA_W)+'px';rd.style.width=(W-(c?0:SEA_W))+'px'","rd.style.left=(c?-2:SEA_W-2)+'px';rd.style.width=(W-(c?0:SEA_W)+4)+'px'")
rep("for(let i=0;i<Math.ceil(W/ROAD.tile);i++){const t=document.createElement('div');t.className='tile'+(ROAD.src?' has':'');t.style.cssText=`width:${ROAD.tile}px;height:${ROAD.h}px`;t.innerHTML=ROAD.src?`<img src=\"${ROAD.src}\" alt=\"\">`:'route';rd.appendChild(t)}","for(let i=0;i<Math.ceil((W+4)/ROAD.tile);i++){const t=document.createElement('div');t.className='tile'+(ROAD.src?' has':'');t.style.cssText=`width:${ROAD.tile}px;height:${ROAD.h}px`;t.innerHTML=ROAD.src?`<img src=\"${ROAD.src}\" alt=\"\">`:'route';if(((c%2+2)+i)%2)t.firstChild.style.transform='scaleX(-1)';rd.appendChild(t)}")
rep("l.style.cssText=`left:${SEA_W-e.xm*s}px;top:0;height:${H}px`;host.appendChild(l)}","l.style.cssText=`left:${SEA_W-e.xm*s}px;top:-2px;height:${H+4}px`;host.appendChild(l)}") if "l.style.cssText=`left:${SEA_W-e.xm*s}px;top:0;height:${H}px`;host.appendChild(l)}" in s else None

# ===== v15 : durcissement GPU + interrupteurs de diagnostic (?t=1/2/3) =====
DIAG=r"""<style id="v15">#world{will-change:auto!important;box-shadow:none!important;background:transparent!important}</style>
<script>(function(){const t=(location.search.match(/[?&]t=(\d)/)||[])[1];if(!t)return;const st=document.createElement('style');
if(t==='1')st.textContent='body::after{display:none!important}#view::before,#view::after{display:none!important}';
if(t==='2')st.textContent='.prop,.car,.hu,#body,#hero{backface-visibility:visible!important}.prop,.car,.hu,#body{translate:none!important}';
if(t==='3')window.FLAT3=1;
document.head.appendChild(st)})();</script></head>"""
rep('</head>',DIAG)

open(OUT,'w',encoding='utf8').write(s)
print('ok',len(s))
