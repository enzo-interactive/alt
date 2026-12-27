{const wv=view.clientWidth,hv=view.clientHeight;PXs=wv/2;PYs=hv*.66;
  TILTU=Math.max(COARSE?30:34,Math.min(COARSE?50:62,TILTU+Commandes.regardY*57));const tt=(inRoom||window.FLAT3)?0:TILTU;if(inRoom!==window._ir){window._ir=inRoom;TILT=tt;CAMYs=null}TILT+=(tt-TILT)*Math.min(1,dt*6);if(Math.abs(tt-TILT)<.05)TILT=tt;
  world.style.transformStyle=TILT>.01?'preserve-3d':'flat';view.classList.toggle('flat3',TILT<.5);
  if(inRoom){CAMX=(ROOM.x0+ROOM.x1)/2;CAMY=(ROOM.y0+ROOM.y1)/2+25;PYs=hv/2}
  else{const lx=S.vx*.22,ly=S.vy*.16;if(CAMYs===null||Math.abs(CAMYs-S.y)>420){CAMYs=S.y;CAMXl=0}CAMXl+=(lx-CAMXl)*Math.min(1,dt*4);CAMYl+=(ly-CAMYl)*Math.min(1,dt*4);CAMYs+=(S.y-CAMYs)*Math.min(1,dt*9);
   CAMX=Math.max(cur.c>0?-1e9:vw/2,Math.min(cur.c<COLS-1?1e9:W-vw/2,HV.cx+CAMXl));CAMY=Math.max(cur.r>0?-1e9:300,Math.min(cur.r<ROWS-1?1e9:H-120,CAMYs+CAMYl))}
  {const E_=k=>k<0?0:k>1?1:k*k*(3-2*k);HPY=S.y;
   if(state==='shoot')HPY=GUN.y+(S.y-GUN.y)*E_(gs.t/.8);
   else if(state==='aura'&&au.t>=8&&au.t<9.2)HPY=RADIO.y+(S.y-RADIO.y)*E_((au.t-8)/1.2);
   hp.style.transformOrigin=S.x+'px '+HPY+'px'}
  const shx=(Math.random()-.5)*S.shake*VS,shy=(Math.random()-.5)*S.shake*VS;
  view.style.perspective=PERS+'px';view.style.perspectiveOrigin=PXs+'px '+PYs+'px';
  view.style.setProperty('--tilt',TILT.toFixed(2)+'deg');
  world.style.transform=`translate3d(${PXs+shx}px,${PYs+shy}px,0) rotateX(${TILT}deg) scale(${VS}) translate3d(${-CAMX}px,${-CAMY}px,0)`;camX=CAMX-vw/2}
 updateMer();
 /* décor devant le héros : translucide (avec hystérésis, sans clignoter) */
 if(!inRoom&&state!=='title'&&state!=='enter'){const hp0=projectPt(S.x,S.y,50);
  for(const o of PR){const t=o.t;if(t!=='arbre'&&t!=='sapin'&&t!=='buisson'&&t!=='tente'&&t!=='maison')continue;const e=o.el;
   let occ=false;if(o.y>S.y+8&&o.y<S.y+560){const f0=projectPt(o.x,o.y,0),f1=projectPt(o.x,o.y,o.h),k=(f0[1]-f1[1])/o.h,m=e._occ?30:0,hw=o.w*k*.5+14+m;
    occ=Math.abs(hp0[0]-f0[0])<hw&&hp0[1]<f0[1]+4+m&&hp0[1]>f1[1]-10-m}
   if(e._occ!==occ){e._occ=occ;e.classList.toggle('occl',occ)}}}
