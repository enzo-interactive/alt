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
CMDJS=open(os.path.join(BC,'commandes.js'),encoding='utf8').read().replace("const jeu = $('jeu');","const jeu = $('view');")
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

open(OUT,'w',encoding='utf8').write(s)
print('ok',len(s))
