{const wv=view.clientWidth,hv=view.clientHeight;PXs=wv/2;PYs=hv*.66;
  const tt=inRoom?0:TILT0;TILT+=(tt-TILT)*Math.min(1,dt*6);if(Math.abs(tt-TILT)<.05)TILT=tt;
  world.style.transformStyle=TILT>.01?'preserve-3d':'flat';view.classList.toggle('flat3',TILT<.5);
  if(inRoom){CAMX=(ROOM.x0+ROOM.x1)/2;CAMY=(ROOM.y0+ROOM.y1)/2+25;PYs=hv/2}
  else{CAMX=Math.max(vw/2,Math.min(W-vw/2,HV.cx));CAMY=Math.max(300,Math.min(H-120,S.y))}
  {const E_=k=>k<0?0:k>1?1:k*k*(3-2*k);HPY=S.y;
   if(state==='shoot')HPY=GUN.y+(S.y-GUN.y)*E_(gs.t/.8);
   else if(state==='aura'&&au.t>=8&&au.t<9.2)HPY=RADIO.y+(S.y-RADIO.y)*E_((au.t-8)/1.2);
   hp.style.transformOrigin=S.x+'px '+HPY+'px'}
  const shx=(Math.random()-.5)*S.shake*VS,shy=(Math.random()-.5)*S.shake*VS;
  view.style.perspective=PERS+'px';view.style.perspectiveOrigin=PXs+'px '+PYs+'px';
  view.style.setProperty('--tilt',TILT.toFixed(2)+'deg');
  world.style.transform=`translate3d(${PXs+shx}px,${PYs+shy}px,0) rotateX(${TILT}deg) scale(${VS}) translate3d(${-CAMX}px,${-CAMY}px,0)`;camX=CAMX-vw/2}
 updateMer();
