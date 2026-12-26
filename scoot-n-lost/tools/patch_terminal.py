#!/usr/bin/env python3
# Style « faux terminal » pour menus + boutons d'action + joystick + HUD. S'applique une fois à ../2d/index.html
import os,sys
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2d','index.html')
s=open(P,encoding='utf8').read()
if 'id="termcss"' in s: sys.exit('déjà appliqué')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)

CSS=r'''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/ubuntu-mono/400.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/vt323/400.css">
<style id="termcss">
*{-webkit-tap-highlight-color:transparent}
/* --- menus = faux terminal --- */
#title,#over,#endo,#rot{background:#070707!important;flex-direction:column;justify-content:flex-end!important;align-items:flex-start!important;gap:0!important;padding:4.5%!important;text-align:left;font:400 clamp(12px,1.35vw,17px)/1.45 'Ubuntu Mono',ui-monospace,Menlo,Consolas,monospace!important;color:#b9b9b4}
#title>*:not(.term),#over>*:not(.term),#endo>*:not(.term){display:none!important}
#rot>*:not(.term){display:none!important}
.term{white-space:pre-wrap;max-width:100%;pointer-events:none}.term div{min-height:1.45em}
.term .ok{color:#7fa37a}.term .dim{color:#5d5d59}.term .err{color:#b0605a}.term .imp{color:#e6e6e1}
.term .help{color:#5d5d59;margin-top:.9em}
.cur{display:inline-block;width:.6em;height:1.1em;background:#b9b9b4;vertical-align:-.17em;animation:curb 1.06s steps(1) infinite}@keyframes curb{50%{opacity:0}}
/* --- boutons d'action / HUD --- */
body #hud button,body #craft{font:400 clamp(30px,3.4vw,44px)/1 'VT323',ui-monospace,monospace!important;text-transform:uppercase;letter-spacing:.06em;color:#ecece6;background:rgba(0,0,0,.55);border:1px solid rgba(236,236,230,.35);padding:10px 22px;border-radius:0;height:auto;min-width:0;box-shadow:0 0 16px rgba(236,236,230,.12);text-shadow:0 0 8px rgba(236,236,230,.35);user-select:none;-webkit-user-select:none}
body #craft{font-size:clamp(20px,2.2vw,26px)!important;padding:4px 12px;box-shadow:none}
body #hud button::before{content:'[E]';background:#ecece6;color:#000;padding:0 .3em;margin-right:.5em;text-shadow:none}
body #hud #opt2::before,body #hud #opt8::before{content:'[F]'}body #hud #again::before{content:'[R]'}
#hud #msg{display:none}
#snd{font:400 21px/1 'VT323',monospace!important;text-transform:uppercase;letter-spacing:.06em;color:#e2e2dc!important;background:none!important;border:0!important;text-shadow:0 0 8px rgba(226,226,220,.35),0 1px 0 #000;padding:0!important}
#snd::before{content:'MENU';display:block;font-size:15px;opacity:.55}
#mini{filter:none}
@media (pointer:coarse){body #hud{transform:translate(-50%,-100%)!important;flex-direction:row!important;align-items:flex-start!important;gap:6px!important;right:auto!important;bottom:auto!important}
 body #hud button{min-width:0!important;height:auto!important;font-size:clamp(26px,5.2vw,38px)!important;padding:8px 18px!important}
 #inv{left:calc(140px + env(safe-area-inset-left,0px))!important}
 *{user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}}
/* --- joystick (mobile) --- */
#joy{display:none;position:fixed;left:calc(22px + env(safe-area-inset-left,0px));bottom:calc(22px + env(safe-area-inset-bottom,0px));width:100px;height:100px;border-radius:50%;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.25);z-index:100003;touch-action:none}
#joy i{position:absolute;left:31px;top:31px;width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.4);pointer-events:none}
@media (pointer:coarse){#joy{display:block}}
#view{touch-action:none}
#fade{background:#000!important;transition:opacity .6s!important}
</style>'''
rep('</head>',CSS+'\n</head>')
rep('fade.style.opacity=0;setTimeout(()=>{state=\'play\'},260)},270)}','fade.style.opacity=0;setTimeout(()=>{state=\'play\'},600)},640)}',2)

JS=r'''
/* ===== TERMINAL : écrans de texte, joystick, anti double-clic, bouton sur l'objet ===== */
const JOY={on:false,x:0,y:0};
function termRun(el,lines,help){let t=el.querySelector(':scope>.term');if(t)t.remove();t=document.createElement('div');t.className='term';el.appendChild(t);const id=el._tid=(el._tid||0)+1;let i=0;
 const row=(c,h)=>{const d=document.createElement('div');if(c)d.className=c;d.innerHTML=h;t.appendChild(d);return d};
 const fmt=l=>{const m=/^\[(OK|FAILED|WARN)\]\s?(.*)$/.exec(l[1]);if(!m)return l[1];const k=m[1];return (k==='OK'?'[  <span class="ok">OK</span>  ] ':k==='WARN'?'[ <span class="err">WARN</span> ] ':'[<span class="err">FAILED</span>] ')+m[2]};
 const step=()=>{if(el._tid!==id)return;if(i>=lines.length){row('','n@lost:~$ <span class="cur"></span>');if(help)row('help',help);return}
  const l=lines[i++];row(l[0],fmt(l));setTimeout(step,Math.random()<.18?120+Math.random()*180:14+Math.random()*50)};step()}
const HELPGO=()=>COARSE?'touche l’écran pour continuer':'appuie sur une touche ou clique pour continuer';
function termTitle(){termRun(title,[['dim','scoot-n-lost 1.0 — boot'],['ok','[OK] Started scoot-n-lost.service'],['ok','[OK] Mounted /dev/typo'],['dim','     chargement des lettres… 33 glyphes'],['ok','[OK] Reached target carte-papier'],['ok','[OK] Started n.service (sprite dessiné à la main)'],['err','[WARN] route: véhicules non surveillés'],['imp','scoot n Lost']],HELPGO())}
function termTuto(){termRun(title,[['dim','$ man scoot'],['imp','AIDE'],['','- touche l’écran : le personnage va où tu veux'],['','- pour changer d’écran : touche le bord de la carte'],['','- pour donner un objet : prends-le avec le doigt dans l’inventaire'],['','- quand un bouton apparaît : appuie dessus']],HELPGO())}
function termOver(){termRun(over,[['err','[FAILED] n.service: processus terminé'],['dim','     cause: contact fatal'],['ok','[OK] Stopped scoot-n-lost.service'],['imp','GAME OVER']],COARSE?'touche l’écran pour rejouer':'R ou clic pour rejouer')}
function termEnd(n){termRun(endo,[['ok','[OK] Reached target fin'],['dim','     page '+n+' trouvée'],['imp','Aller à la page '+n]],'touche l’écran pour retourner au menu de la machine')}
termTitle();
{const r=document.getElementById('rot');if(r){r.innerHTML='';r.className='term-host';termRun(r,[['err','[FAILED] orientation: portrait non supporté'],['','n@lost:~$ tourne l’appareil en mode paysage']].slice(0,1),'tourne l’appareil en mode paysage · ou touche pour jouer quand même')}}
/* joystick */
{const j=document.createElement('div');j.id='joy';j.innerHTML='<i></i>';document.body.appendChild(j);const k=j.firstChild;let pid=null;
 const mv=e=>{const r=j.getBoundingClientRect(),cx=r.left+50,cy=r.top+50;let x=e.clientX-cx,y=e.clientY-cy;const d=Math.hypot(x,y),m=31;if(d>m){x*=m/d;y*=m/d}k.style.transform=`translate(${x}px,${y}px)`;const n=Math.hypot(x,y)/m;if(n<.25){JOY.x=JOY.y=0}else{JOY.x=x/m;JOY.y=y/m}JOY.on=true;S.tx=null};
 j.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();sfx.start();pid=e.pointerId;j.setPointerCapture(pid);mv(e)});
 j.addEventListener('pointermove',e=>{if(e.pointerId===pid)mv(e)});
 const up=e=>{if(e.pointerId!==pid)return;pid=null;JOY.on=false;JOY.x=JOY.y=0;k.style.transform=''};j.addEventListener('pointerup',up);j.addEventListener('pointercancel',up)}
/* anti double-déclenchement 400 ms sur les boutons d'action */
[...hudEl.querySelectorAll('button'),hudEl].forEach(b=>{if(b===hudEl)return;b.addEventListener('click',e=>{const n=performance.now();if(n-(b._lc||-1e9)<400){e.stopImmediatePropagation();e.preventDefault();return}b._lc=n},true)});
/* bouton d'action au-dessus de l'objet ; hors champ : bas centre */
function hudPlace(hr){const vis=b=>b&&b.style.display&&b.style.display!=='none';let el=null;
 if(vis(opt2))el=radioEl;else if(vis(opt3))el=tentEl;else if(vis(opt5))el=gunEl;else if(vis(opt4))el=world.querySelector('.prop[data-t=maison]');
 let x=hr.left+hr.width/2,y=hr.top-12;
 if(el&&el.isConnected){const r=el.getBoundingClientRect(),cx=r.left+r.width/2;if(r.width&&cx>50&&cx<innerWidth-50&&r.top>70&&r.top<innerHeight-30){x=cx;y=r.top-10}else{x=innerWidth/2;y=innerHeight-24}}
 hudEl.style.setProperty('left',x+'px','important');hudEl.style.setProperty('top',y+'px','important')}
'''
# JS inséré avant le dernier </script> du jeu principal : après l'IIFE du bouton son
rep("b.textContent=muted?'Son : non':'Son : oui'})})();\n</script>","b.textContent=muted?'Son : non':'Son : oui'})})();"+JS+"</script>")
# titre HTML initial -> on garde, mais le terminal est dessiné par-dessus
rep("title.innerHTML=TUTO;","title.innerHTML=TUTO;termTuto();")
rep("function gameOver(){if(overOn)return;overOn=true;","function gameOver(){if(overOn)return;overOn=true;termOver();")
rep("function endText(n){menuOn();","function endText(n){termEnd(n);menuOn();")
# joystick dans la boucle
rep("dy=(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w||keys.z?1:0);","dy=(keys.arrowdown||keys.s?1:0)-(keys.arrowup||keys.w||keys.z?1:0);if(JOY.on&&!dx&&!dy){dx=JOY.x;dy=JOY.y}")
# placement du bouton
rep("hudEl.style.top=(hr.top-12)+'px'}","hudEl.style.top=(hr.top-12)+'px';hudPlace(hr)}")
open(P,'w',encoding='utf8').write(s);print('ok')
