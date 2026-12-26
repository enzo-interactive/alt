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
"""const QS=new URLSearchParams(location.search),TILT0=+(QS.get('tilt')||54),PERS=+(QS.get('pers')||1400);let CAMYs=null,CAMXl=0,CAMYl=0,TILT=TILT0,CAMX=800,CAMY=560,PXs=0,PYs=0,HPY=560;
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
rep("if(radioEl){radioEl.style.transform='';radioEl.style.left=S.x+'px';radioEl.style.top=(S.y+10)+'px'}","if(radioEl){if(radioEl.parentNode!==world)world.appendChild(radioEl);radioEl.style.transform='';radioEl.style.left=S.x+'px';radioEl.style.top=(S.y+10)+'px'}")
rep("function reset(){","function reset(){if(radioEl&&radioEl.parentNode!==world)world.appendChild(radioEl);[...hp.children].forEach(c=>{if(c!==bang&&c!==flash&&c!==radioEl)c.remove()});")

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
open(OUT,'w',encoding='utf8').write(s)
print('ok',len(s))
