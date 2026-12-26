#!/usr/bin/env python3
# Ajoute collisions + déplacement plus fluide à ../2d/index.html (à lancer une seule fois)
import os,sys
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2d','index.html')
s=open(P,encoding='utf8').read()
if 'const SOL=[]' in s: sys.exit('déjà appliqué')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)

# 1. état : vitesse lissée
rep("const S={x:800,y:560,h:104,",'const SOL=[],PADX=16,PADY=9,FOOT={arbre:[.11,13],sapin:[.17,11],caillou:[.4,0],buisson:[.38,15],tente:[.4,30],maison:[.41,34]};\n'+"const S={vx:0,vy:0,sd:0,sk:0,x:800,y:560,h:104,")

# 2. solides + résolution + évitement (avant setTarget)
LIB='''/* ===== COLLISIONS : ellipses au sol (pieds des décors) ===== */
function buildSolids(sc){SOL.length=0;if(inRoom)return;sc.props.forEach(p=>{const f=FOOT[p.type];if(!f)return;const w=(p.tex?HSIZE[p.tex]:SIZES[p.type])[0],rx=w*f[0];SOL.push({x:p.x,y:p.y-2,rx,ry:f[1]||rx*.5,t:p.type})});
 resolveHero()}
function resolveHero(){if(inRoom)return;for(let k=0;k<3;k++)for(const o of SOL){const a=o.rx+PADX,b=o.ry+PADY;let u=(S.x-o.x)/a,v=(S.y-o.y)/b,d=u*u+v*v;if(d<1){if(d<1e-4){u=0;v=1;d=1}const f=1.002/Math.sqrt(d);S.x=o.x+u*f*a;S.y=o.y+v*f*b}}}
function snapOut(x,y){if(inRoom)return[x,y];for(let k=0;k<3;k++)for(const o of SOL){const a=o.rx+PADX+4,b=o.ry+PADY+4;let u=(x-o.x)/a,v=(y-o.y)/b,d=u*u+v*v;if(d<1){if(d<1e-4){u=0;v=1;d=1}const f=1.01/Math.sqrt(d);x=o.x+u*f*a;y=o.y+v*f*b}}return[Math.max(40,Math.min(W-40,x)),Math.max(110,Math.min(H-20,y))]}
function moveHero(mx,my){const n=Math.max(1,Math.ceil(Math.max(Math.abs(mx),Math.abs(my))/6));for(let i=0;i<n;i++){S.x=Math.max(40,Math.min(W-40,S.x+mx/n));S.y=Math.max(110,Math.min(H-20,S.y+my/n));resolveHero()}}
/* évitement : si un décor barre le chemin vers la cible, on vise un point de contournement */
function steer(dx,dy,d){const L=Math.min(d,200);let best=null,bt=9;
 for(const o of SOL){const a=o.rx+PADX+10,b=o.ry+PADY+10,px=(S.x-o.x)/a,py=(S.y-o.y)/b,ux=dx*L/a,uy=dy*L/b,uu=ux*ux+uy*uy;if(uu<1e-9)continue;
  let t=-(px*ux+py*uy)/uu;t=Math.max(0,Math.min(1,t));const qx=px+ux*t,qy=py+uy*t;if(qx*qx+qy*qy<1&&t<bt){bt=t;best={o,a,b,ux,uy,qx,qy}}}
 if(!best)return[dx,dy];let nx=best.qx,ny=best.qy;const nl=Math.hypot(nx,ny);
 if(nl<.12){const ul=Math.hypot(best.ux,best.uy)||1;if(!S.sd)S.sd=Math.sign(dx*(S.ty-best.o.y)-dy*(S.tx-best.o.x))||1;nx=-best.uy/ul*S.sd;ny=best.ux/ul*S.sd}else{nx/=nl;ny/=nl;S.sd=Math.sign(nx*best.uy-ny*best.ux)*-1||S.sd}
 const wx=best.o.x+nx*1.4*best.a,wy=best.o.y+ny*1.4*best.b,vx=wx-S.x,vy=wy-S.y,vl=Math.hypot(vx,vy)||1;return[vx/vl,vy/vl]}
'''
rep("function setTarget(e,ping_){",LIB+"function setTarget(e,ping_){")
rep("else if(S.ty>H-70)S.ty=H-20;if(ping_){","else if(S.ty>H-70)S.ty=H-20;S.sd=0;S.sk=0;{const q=snapOut(S.tx,S.ty);S.tx=q[0];S.ty=q[1]}if(ping_){")

# 3. construire les solides à chaque écran
rep("BUBS.splice(0).forEach(e=>{if(e.bub){e.bub.el.remove();e.bub=null}});NPCS=[];if(Q.stage==='hitch')","buildSolids(sc);BUBS.splice(0).forEach(e=>{if(e.bub){e.bub.el.remove();e.bub=null}});NPCS=[];if(Q.stage==='hitch')")
rep("function buildScreen(){if(inRoom)return buildRoom();","function buildScreen(){if(inRoom){SOL.length=0;return buildRoom()}")

# 4. boucle de déplacement : accélération douce + collisions + arrêt si bloqué
rep("if(S.tx!==null&&!dx&&!dy){const vx=S.tx-S.x,vy=S.ty-S.y,d=Math.hypot(vx,vy);if(d>6){dx=vx/d;dy=vy/d}else S.tx=null}",
"let tgt=false;if(S.tx!==null&&!dx&&!dy){const vx=S.tx-S.x,vy=S.ty-S.y,d=Math.hypot(vx,vy);if(d>8){dx=vx/d;dy=vy/d;tgt=true;const q=steer(dx,dy,d);dx=q[0];dy=q[1]}else{S.tx=null;S.sd=0}}")
rep("const len=Math.hypot(dx,dy);moving=len>0;\n  if(moving){dx/=len;dy/=len;S.x=Math.max(40,Math.min(W-40,S.x+dx*310*dt));S.y=Math.max(110,Math.min(H-20,S.y+dy*310*dt));",
"const len=Math.hypot(dx,dy);moving=len>0;\n  {const wx=len?dx/len*310:0,wy=len?dy/len*310:0,k=Math.min(1,dt*(len?18:22));S.vx+=(wx-S.vx)*k;S.vy+=(wy-S.vy)*k}\n  const sp=Math.hypot(S.vx,S.vy);\n  if(moving||sp>25){if(len){dx/=len;dy/=len}const ox=S.x,oy=S.y;if(inRoom){S.x=Math.max(40,Math.min(W-40,S.x+S.vx*dt));S.y=Math.max(110,Math.min(H-20,S.y+S.vy*dt))}else moveHero(S.vx*dt,S.vy*dt);\n   if(tgt&&dt>0){if(Math.hypot(S.x-ox,S.y-oy)<sp*dt*.3){S.sk+=dt;if(S.sk>.35){S.tx=null;S.sk=0}}else S.sk=0}\n   if(!moving&&sp<=25){S.vx=S.vy=0}\n")
rep("if(state==='play'){\n  let dx=","if(state!=='play'){S.vx=0;S.vy=0}\n if(state==='play'){\n  let dx=")
open(P,'w',encoding='utf8').write(s)
print('ok')
