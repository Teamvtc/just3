"""JUST 3 · les vidéos « une seule info » du soir (validées par Simon le 16/12/2026).

    python3 moteur/solo.py DATE                  les 3 vidéos : reels/actu-DATE-france.mp4, -monde.mp4, -smile.mp4 (Instagram)
                                                 et reels/actu-DATE-france-tiktok.mp4, … (TikTok : seule la flèche de fin change)
    python3 moteur/solo.py DATE smile            une seule
    python3 moteur/solo.py DATE --planche        contrôle rapide : une planche de 12 images par vidéo dans /tmp, sans fabriquer les vidéos
    python3 moteur/solo.py plan DATE             heures de publication et musiques du jour (rotation automatique)

Lit editions/DATE/actu.json (textes déjà vérifiés), editions/DATE/videos.json (accroches et deuxième page) et les scènes
de editions/DATE/dessins.py (liste SCENES ; sinon, le dessin fixe dessin-K.svg s'anime simplement).
Mode d'emploi complet : VIDEOS.md.

Déroulé calé sur 100 battements par minute (Simon, 18/12 : « trop rapide au niveau des textes, on a pas le temps de les lire ») :
ouverture 3,6 s · l'info 7,2 s · la deuxième page 6 s (4,8 s si elle est très courte) · fin 3 s, soit 19,8 s au plus. Voir rythme()."""
import sys, os, re, json, asyncio, math, subprocess, tempfile, shutil, datetime, importlib.util
ICI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(ICI)
sys.path.insert(0, ICI); sys.dont_write_bytecode = True
import reel, just3, dessins
from just3 import C, AN, CAP, HBG, HINK, HLP, TRIM, LAB, GRAIN, NB, NNB, icon, logo_hdr, fr, fit, date_longue
from scenes import CIELS

W, H, L, R, TOP, BAR, BEAT, FPS = 540, 960, 60, 450, 184, reel.BAR, reel.BEAT, 30
ID = "font-family: 'Inter Display', Inter, sans-serif; font-weight: 700; letter-spacing: -0.015em"
BANDE, YW = 312, 356                                                  # bas du bandeau, haut du mot géant
T1, T2, T3, FIN = BAR, 3 * BAR, 4.5 * BAR, 5.75 * BAR                 # ancien rythme (jusqu'au 18/12) : 2,4 · 7,2 · 10,8 · 13,8 s


def rythme(i, x):
    """Temps des changements de page pour une info. Simon, 19/12 : la durée dépend du nombre de signes, 16 par seconde à partir du 20/12.
    Chaque page dure signes / 16, arrondi à la demi-mesure (1,2 s) au-dessus, pour rester sur le temps de la musique.
    Ouverture 3,6 s et fin 4,8 s (depuis le 31/12), fixes. 24 s au plus avec les limites de texte ; la musique est prolongée si besoin (boucles-solo.json)."""
    duree = lambda n, mini: max(mini, math.ceil(round(n / SIGNES_S / (BAR / 2), 3)) * BAR / 2)
    t1 = 1.5 * BAR; t2 = t1 + duree(len(i['word']) + len(i['s']), 2.5 * BAR); t3 = t2 + duree(len(x['mot2']) + len(x['texte2']), 2 * BAR)
    return round(t1, 3), round(t2, 3), round(t3, 3), round(t3 + 2 * BAR, 3)   # fin de 4,8 s (2 mesures), page de fin validée par Simon le 31/12
SIGNES_S = 16                                                        # vitesse de lecture choisie par Simon le 19/12
NOMS = ['france', 'monde', 'smile']
FORT = ['#FF9DC2', '#7FC6F7', '#FFC93C']                              # surlignage du passage fort, par rubrique
ENCRE_OUV = [HBG, C[1][1], C[2][1]]                                   # texte de l'ouverture (ciel prune : crème)

# ---------- rotation des musiques et des heures (Simon, 16/12 : « essaye toutes les musiques et fais-les tourner ») ----------
DEBUT = datetime.date(2026, 12, 17)
MUSIQUES = [('Morning Light', 'essai-3.mp3'), ('A Fresh Start', 'a-fresh-start.mp3'), ('Morning Fingerpicks', 'morning-fingerpicks.mp3'),
            ('Sunny Morning Pick 2', 'sunny-morning-pick-2.mp3'), ('Sunny Café Groove', 'sunny-cafe-groove.mp3'), ('Morning Briefing', 'essai-2.mp3')]
HEURES = ['18:00', '19:30', '21:00']

def plan(date):
    """Cycle de 6 jours : chaque morceau passe une fois par rubrique et une fois par horaire ; chaque rubrique passe deux fois à chaque heure."""
    j = (datetime.date.fromisoformat(date) - DEBUT).days
    return [dict(video=NOMS[r], heure=HEURES[(r + j) % 3], musique=MUSIQUES[(j + 2 * r) % 6][0], fichier=MUSIQUES[(j + 2 * r) % 6][1], cycle=j // 6 + 1) for r in range(3)]

# ---------- la scène ----------
JS = r'''
const cl=(x)=>Math.max(0,Math.min(1,x)), eo=(x)=>1-Math.pow(1-cl(x),3), eio=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}, eb=(x)=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=(s)=>document.querySelector(s), $$=(s)=>[...document.querySelectorAll(s)], op=(e,v)=>{e.style.opacity=v};
const KO=T1/2.4, TP=T1+2.6, SURG=S.entree==='surgit', LAT=S.entree==='gauche'||S.entree==='droite', SENS=S.entree==='gauche'?-1:1;
const VIF=S.vif?new Function('t','r','cl','eo','eio','eb','return ('+S.vif+')'):null;
const alea=(j)=>{const v=Math.sin(j*127.1+31.7)*43758.5453;return v-Math.floor(v)};
// présence du sujet (0 = hors champ, 1 = en place) et page où il se trouve
function presence(t){
  if(t<T1-0.05){ if(S.mystere==='cache'){ if(SURG&&S.regard) return S.regard*eo((t/KO-0.35)/0.3)*(1-eio((t/KO-1.9)/0.24)); return 0; } return eb((t+0.35)/0.5); }
  if(S.mystere==='cache'&&t<T1+0.6) return eb((t-T1+0.05)/0.36);
  if(SURG||(LAT&&S.x2!==S.x)){
    if(S.sujet2&&t>=TP&&t<TP+0.5) return 1-eio((t-TP)/0.26);
    if(S.sujet2&&t>=TP+0.5&&t<TP+1.2) return eb((t-TP-0.5)/0.36);
    if(t>=T2-0.45&&t<T2+0.3) return 1-eio((t-T2+0.45)/0.3);
    if(t>=T2+0.3&&t<T2+1.2) return eb((t-T2-0.3)/0.36);
  }
  return 1;
}
function sujet(t,Z){
  const pr=presence(t), x0=(t>=T2+0.3)?S.x2:S.x, vis=S.sujet2&&t>=TP+0.5&&t<T2+0.1&&(SURG||LAT)?S.sujet2:(S.sujet2&&!(SURG||LAT)&&t>=TP+0.1?S.sujet2:S.sujet);
  if(pr<=0.001) return '';
  let dx=0, dy=0, sx=1, sy=1, rot=0;
  if(SURG) dy=(1-pr)*(S.haut+14); else if(LAT) dx=SENS*(1-pr)*(330/Z+120); else if(S.entree==='tombe') dy=-(1-pr)*(560/Z); else { sx=sy=Math.max(0.001,pr); }
  if(S.vie==='flotte'){ dy+=2.2*Math.sin(t*3.1); rot+=1.6*Math.sin(t*2.2); }
  if(S.vie==='respire'){ const b=0.03*Math.sin(t*3.2); sy*=1+b; sx*=1-b*0.6; }
  if(S.vie==='roule'){ dy+=1.3*Math.sin(t*21); rot+=0.8*Math.sin(t*9); }
  if(S.vie==='balance') rot+=3.2*Math.sin(t*2.6);
  if(S.vie==='vole'){ dy+=7*Math.sin(t*2.4); dx+=5*Math.sin(t*1.3); rot+=2*Math.sin(t*2.4+1); }
  // choc à l'arrivée, puis un petit saut au milieu de la première page et au changement de page (jamais d'image figée)
  const arr=S.mystere==='cache'?T1+(S.entree==='tombe'?0.2:0.12):T1;
  const k=t-arr; if(S.vie!=='fixe'&&k>0&&k<0.7){ const a=0.16*Math.exp(-k*7)*Math.cos(k*24); sy*=1-a; sx*=1+a*0.8; }
  if(S.vie!=='fixe'&&!(SURG||(LAT&&S.x2!==S.x))) for(const h of [TP,T2+0.1]){ const u=(t-h)/0.42; if(u>0&&u<1){ const am=S.vie==='roule'?0.3:1; dy-=17*am*Math.sin(Math.PI*u); rot+=5*am*Math.sin(2*Math.PI*u); } const v=t-h-0.42; if(v>0&&v<0.5){ const a=0.11*Math.exp(-v*9)*Math.cos(v*26); sy*=1-a; sx*=1+a*.8; } }
  const clin=((t/KO>1.0&&t/KO<1.1)||(t>T1&&(t%2.3)<0.11))?0.12:1, reg=t<T1?3.2*(eio((t/KO-1.15)/0.15)-2*eio((t/KO-1.55)/0.18)):0;
  const g=vis.split('{CLIN}').join(clin).split('{REG}').join(reg.toFixed(2));
  const omb=S.mystere==='ombre'&&t<T1, flash=S.mystere==='ombre'?Math.max(0,1-(t-T1)/0.25):0;
  return `<g transform="translate(${x0+dx} ${S.y+dy}) rotate(${rot}) scale(${S.s*sx} ${S.s*sy})" ${omb?'filter="url(#omb)" opacity=".82"':''}>${g}</g>`+(S.mystere==='ombre'&&t>=T1&&flash>0?`<g transform="translate(${x0+dx} ${S.y+dy}) rotate(${rot}) scale(${S.s*sx} ${S.s*sy})" filter="url(#bl)" opacity="${flash}">${g}</g>`:'');
}
function ambiance(t,y0){
  let s='';
  if(S.amb==='eau'){
    const y=S.sol; let d=`M-200 ${y+600}V${y}`; for(let x=-200;x<=760;x+=7) d+=`L${x} ${(y+1.8+1.9*Math.sin(x/16+t*2.4)+0.9*Math.sin(x/6.5-t*3.1)).toFixed(2)}`;
    s+=`<path d="${d}V${y+600}Z" fill="url(#eau)"/>`;
    for(const [x,dy,l,k] of [[150,24,36,0],[232,54,30,1],[352,38,40,2],[300,84,32,3],[172,90,42,4],[392,100,30,5],[60,40,36,6],[470,50,34,7],[20,80,30,8],[520,92,30,9]]) s+=`<path d="M${x+8*Math.sin(t*1.2+k)} ${y+dy}q${l/4} -4 ${l/2} 0t${l/2} 0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".55"/>`;
    const X=(t>=T2+0.1)?S.x2:S.x, R=[[-0.6,S.x],[0.35*KO,S.x],[1.2*KO,S.x],[1.9*KO,S.x],[T1,S.x],[T1+1.4,S.x],[TP+0.1,S.x],[TP+0.5,S.x],[T2-0.4,S.x],[T2+0.3,S.x2],[T2+2,S.x2]];
    if(SURG) for(const [t0,x] of R) for(let j=0;j<3;j++){ const u=(t-t0-0.28*j)/1.25; if(u>0&&u<1) s+=`<ellipse cx="${x}" cy="${y+7}" rx="${30+88*u}" ry="${4+12*u}" fill="none" stroke="#fff" stroke-width="2" opacity="${0.75*(1-u)}"/>`; }
    if(SURG&&S.mystere==='cache'&&t<T1) s+=`<ellipse cx="${S.x}" cy="${y+21}" rx="54" ry="11" fill="#0B2E4A" opacity=".2"/>`;
    if(SURG) for(const [a,b,x] of [[-0.6,0.4,S.x],[1.85*KO,T1,S.x],[TP+0.1,TP+0.5,S.x],[T2-0.2,T2+0.35,(S.x+S.x2)/2]]) for(let j=0;j<7;j++){ const t0=a+(b-a)*j/7,u=(t-t0)/0.62; if(u>0&&u<1) s+=`<circle cx="${x-24+48*alea(j+a*7)+3*Math.sin(t*9+j)}" cy="${y+39-35*u}" r="${2.6+((j*5)%6)*0.6}" fill="#EAF7FD" opacity="${0.9*Math.min(1,(1-u)*4)}"/>`; }
  }
  if(S.amb==='route'){ const v=t<T1?150:150*Math.exp(-(t-T1)*5), p=t<T1?150*t:150*T1+30*(1-Math.exp(-(t-T1)*5)); for(let j=0;j<22;j++){ const x=-220+((j*48+SENS*p)%1056+1056)%1056; s+=`<path d="M${x} ${S.sol+13}h26" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>`; } }
  if(S.amb==='neige'||S.amb==='pluie') for(let j=0;j<46;j++){ const n=S.amb==='neige', v=n?46+30*alea(j):420, h=470, y=((alea(j+50)*h+v*t)%h)-300, x=-60+660*alea(j+9)+(n?9*Math.sin(t*1.6+j):-y*0.12); s+=n?`<circle cx="${x}" cy="${y}" r="${1.8+2*alea(j+3)}" fill="#fff" opacity=".9"/>`:`<path d="M${x} ${y}l-2 15" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".6"/>`; }
  if(S.amb==='poussiere'||S.amb==='etincelles') for(let j=0;j<26;j++){ const e=S.amb==='etincelles', u=((alea(j)+t*(e?0.55:0.16))%1), x=-40+640*alea(j+11)+10*Math.sin(t+j), y=S.sol-8-(e?150:120)*u; s+=`<circle cx="${x}" cy="${y}" r="${(e?1.6:2.2)+1.4*alea(j+4)}" fill="${S.eclat[j%S.eclat.length]||'#fff'}" opacity="${0.75*Math.sin(Math.PI*u)}"/>`; }
  return s;
}
function eclat(t,Z){
  let s=''; if(!S.eclat.length) return s; const T=[[T1+(S.entree==='tombe'?0.16:0),S.x]]; if(SURG){ T.push([TP+0.52,S.x],[T2+0.34,S.x2]); if(S.regard) T.push([0.38,S.x]); }
  for(const [t0,x] of T) for(let j=0;j<14;j++){ const u=t-t0, an=-Math.PI*(0.1+0.8*j/13), v=(300+((j*83)%170))/1.6, gx=x+46-92*j/13+v*Math.cos(an)*u*0.9, gy=S.sol+v*Math.sin(an)*u+390*u*u; if(u>0&&gy<S.sol+3) s+=`<circle cx="${gx}" cy="${gy}" r="${2.4+((j*7)%5)*0.55}" fill="${S.eclat[j%S.eclat.length]}"/>`; }
  return s;
}
function scene(t,q){
  const Z=(S.z1*(1+0.025*cl(t/T1)))*(1-q)+S.z2*(1+0.06*cl((t-T1-0.8)/(T3-T1-0.8)))*q, Y=S.ysol*(1-q)+(BANDE-24)*q, r=t>=T1+0.1?1:0;
  const X=270-S.cx*Z, y0=Y-S.sol*Z;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="540" height="960" viewBox="0 0 540 960" style="position:absolute;left:0;top:0;display:block"><defs>
   <linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${S.ciel[0]}"/><stop offset="1" stop-color="${S.ciel[1]}"/></linearGradient>
   <linearGradient id="eau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5FB6DA"/><stop offset=".45" stop-color="#2F86B3"/></linearGradient>
   <filter id="omb"><feColorMatrix values="0 0 0 0 ${S.omb[0]} 0 0 0 0 ${S.omb[1]} 0 0 0 0 ${S.omb[2]} 0 0 0 1 0"/></filter><filter id="bl"><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1 0"/></filter></defs>
   <rect width="540" height="${Math.max(0,Y+8)}" fill="url(#ciel)"/><g transform="translate(${X} ${y0}) scale(${Z})"><rect x="-300" y="175.5" width="1200" height="700" fill="${S.bas}"/>
   ${S.fond}${VIF?VIF(t,r,cl,eo,eio,eb):''}${S.amb==='eau'?'':ambiance(t)}${SURG?'':eclat(t,Z)}${sujet(t,Z)}${S.amb==='eau'?ambiance(t):''}${S.devant}${SURG?eclat(t,Z):''}</g></svg>`;
}
function seek(t){
  const q=eio((t-T1-0.3)/0.5);
  if(t<T3+0.6) $('#riv').innerHTML=scene(t,q);
  op($('#ouv'),1-eo((t-T1+0.02)/0.16)); $('#ohl').style.transform=KLU===0?`scale(${1+0.04*Math.sin(Math.PI*cl((t-0.1)/0.4))})`:`scale(${1+0.05*Math.sin(Math.PI*cl((t-0.4)/0.22))})`; if(KLU!==0) op($('#ohl'),t<0.4?0:1);   // ciel clair : rien au début, puis le surlignage apparaît d'un coup (Simon, 17/12) ;   // ciel prune : lisible dès la première image
  $('#pan').style.transform=`translateY(${(1-q)*(960-BANDE)}px)`;
  op($('#info'),t>=T1+0.3?1:0); op($('#pil'),eo((t-T1-0.75)/0.2)); op($('#src'),eo((t-T1-1.5)/0.4));
  const page=(el,a,b)=>{ const on=t>=a-0.02&&t<b; el.style.display=on?'block':'none'; if(!on) return;
    op(el,1-eo((t-b+0.1)/0.1));
    el.querySelector('.hl').style.transform=`scaleX(${eo((t-a)/0.26)})`; const m=el.querySelector('.mo'); op(m,eo((t-a-0.06)/0.12)); m.style.transform=`translateX(${-10*(1-eo((t-a-0.06)/0.25))}px)`;
    const ws=[...el.querySelectorAll('.w')], st=Math.min(0.075,1.25/ws.length); ws.forEach((w,j)=>{const p=eo((t-a-0.35-j*st)/0.2); op(w,p); w.style.transform=`translateY(${9*(1-p)}px)`;});
    const f=[...el.querySelectorAll('.fo')]; f.forEach((h,j)=>h.style.transform=`scaleX(${eo((t-a-1.5-0.12*j)/0.2)})`); };
  page($('#pg1'),T1+0.6,T2); page($('#pg2'),T2-0.04,T3+0.6);
  const f=1-eo((t-T3)/0.4); $('#fin').style.transform=`translateY(${(f<0.002?0:f)*100}%)`; $('#fin').style.display=t>=T3?'block':'none';   // la page monte du bas, comme les autres changements de page
  const u=t-T3;
  if(t>=T3){
    const lerp=(a,b,p)=>a+(b-a)*p, mix=(A,B,p)=>A.map((a,i)=>lerp(a,B[i],p));
    const box=(el,r)=>{el.style.left=r[0]+'px'; el.style.top=r[1]+'px'; el.style.width=r[2]+'px'; el.style.height=r[3]+'px'; el.style.borderRadius=r[4]+'px';};
    const BARRE=n=>[BX[n],BY,BW,BH,BH/2], barres=$$('.barre');
    const VUE=[L,396,340,110,22], SLOT=[[L,348,262,62,13],[L,424,262,62,13]];   // cartes des 2 autres agrandies d'environ 14 % (Simon, 2/01)
    // 1. la carte de l'info vue se pose, puis vole vers SA barre et s'y écrase
    {const el=$('#mvue'), p=eio((u-0.65)/0.4); box(el, mix(VUE, BARRE(KLU), p)); op(el, u<1.05?1:0);
     el.style.transform=`scale(${u<0.65?1+0.02*eo((u-0.4)/0.25):1})`;
     el.querySelectorAll('.ct').forEach(c=>op(c,1-eo((u-0.65)/0.12))); op(el.querySelector('.fo'), eo((u-0.7)/0.2));
     const sq=u>=1.05&&u<1.2?1.3-0.3*eo((u-1.05)/0.15):1; barres[KLU].querySelector('.plein').style.transform=`scaleX(${u<1.05?0:1})`; barres[KLU].style.transform=`scaleY(${sq})`;}
    // 2. les 2 autres tombent de leur barre (celle du bas d'abord), puis l'étiquette
    [['#m2',1,1.2],['#m1',0,1.35]].forEach(([id,s,a])=>{const el=$(id), p=eio((u-a)/0.3);
      box(el, mix(BARRE(Number(el.dataset.n)), SLOT[s], p)); op(el, u>=a?1:0);
      op(el.querySelector('.fo'), 1-eo((u-a)/0.18)); el.querySelectorAll('.ct').forEach(c=>op(c, eo((u-a-0.12)/0.08)));});
    op($('#f2a'), eo((u-1.65)/0.15)); $('#f2a').style.transform=`translateY(${6*(1-eo((u-1.65)/0.15))}px)`;
    // 3. « Abonne-toi » sur le coup de musique (un seul petit rebond), soulignement, raison
    {const p=Math.min(1,Math.max(0,(u-1.8)/0.3)), q=1-Math.pow(1-p,3), ov=p<1?Math.sin(Math.PI*p)*0.04:0;
     op($('#abo'), eo((u-1.8)/0.15)); $('#abo').style.transform=`translateY(${12*(1-q)}px) scale(${0.96+0.04*q+ov})`;}
    $('#absl').style.transform=`scaleX(${eo((u-1.85)/0.2)})`; op($('#fraison'), eo((u-2.0)/0.2)); $('#fraison').style.transform=`translateY(${6*(1-eo((u-2.0)/0.2))}px)`;
    // le sol monte du bas : on lit le nom du compte et « Suivre » de l'appli, en blanc
    {const ty=193*(1-eo((u-1.95)/0.35)); $('#fdeg').style.transform=`translateY(${ty}px)`;
     $('#chr').setAttribute('height', 868.5+ty); $('#cbr').setAttribute('y', 768.5+ty);}
    // 4. la flèche se trace (fin sur le coup le plus fort), la pointe suit la vraie tangente ; seule la flèche bat ensuite, dans sa direction
    //    Instagram : vers « Suivre », à droite du nom du compte ; TikTok : vers le « + » sous la photo de profil, à droite
    {const fl=$('.fl1'), Lf=fl.getTotalLength(), v=eio((u-2.0)/0.4)*(Lf-12);
     const pb=fl.getPointAtLength(Lf-12), pa=fl.getPointAtLength(Lf-18), ang=Math.atan2(pb.y-pa.y,pb.x-pa.x);
     const hs=u<2.32?0:0.6+0.4*eo((u-2.32)/0.08);
     const c=(u-3.0)%0.9, pas=u>3.0&&c<0.5?0.5*(1-Math.cos(c/0.5*Math.PI*2)):0;
     $$('.fl1').forEach(f=>{f.style.strokeDasharray=`${Math.max(0.01,v)} ${Lf+20}`; op(f, u>2.0?1:0);});
     $$('.fl2').forEach(f=>{op(f, u>2.32?1:0); f.setAttribute('transform',`translate(${pb.x} ${pb.y}) rotate(${ang*180/Math.PI}) scale(${hs})`);});
     $$('.flg').forEach(g=>g.style.transform=`translate(${Math.cos(ang)*6*pas}px, ${Math.sin(ang)*6*pas}px)`);}
  }
}
'''

def spans(texte, fort, k):
    """Un <span> par mot ; les mots du passage fort reçoivent un surlignage continu."""
    ws = reel.sans_veuve(fr(texte)).split(' ')
    marque = set()
    if fort:
        plat, cible = ' '.join(ws).replace(NB, ' ').replace(NNB, ' '), fr(fort).replace(NB, ' ').replace(NNB, ' ')
        i = plat.find(cible)
        assert i >= 0, f'passage fort introuvable dans le texte : « {fort} »'
        pos = 0
        for j, w in enumerate(ws):
            if pos < i + len(cible) and pos + len(w) > i: marque.add(j)
            pos += len(w) + 1
        ws_f = {}
        for j in marque:                                   # un mot lié par une espace insécable peut dépasser le passage : on ne surligne que la partie utile
            deb = sum(len(x) + 1 for x in ws[:j]); a, b = max(0, i - deb), min(len(ws[j]), i + len(cible) - deb)
            while b > a and ws[j][b - 1] in '.,;:': b -= 1
            ws_f[j] = (ws[j][:a], ws[j][a:b], ws[j][b:])
    out = []
    for j, w in enumerate(ws):
        if j in marque:
            av, mi, ap = ws_f[j]; suite = (j + 1) in marque
            w = f'{av}<span style="position: relative; display: inline-block"><span class="fo" style="position: absolute; top: -1px; bottom: -3px; left: {-5 if j - 1 not in marque else -1}px; right: {-10 if suite else -1 if ap else -5}px; background: {FORT[k]}; transform-origin: left center; transform: scaleX(0)"></span><span style="position: relative">{mi}</span></span>{ap}'
        out.append(f'<span class="w" style="display: inline-block{"; position: relative; z-index: " + str(50 - j) if j in marque else ""}">{w}</span>')
    return ' '.join(out)

def charger(date):
    dos = f'{REPO}/editions/{date}'
    e = json.load(open(f'{dos}/actu.json')); v = json.load(open(f'{dos}/videos.json')); sc = [None] * 3
    p = f'{dos}/dessins.py'
    if os.path.exists(p):
        try:
            sp = importlib.util.spec_from_file_location('dessins_du_jour', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
            sc = list(getattr(m, 'SCENES', sc))
        except Exception as err:
            print(f'dessins.py ne se charge pas ({type(err).__name__} : {err}) : dessins fixes animés simplement')
    return dos, e, v, sc

def controler(e, v):
    err = []
    for k, x in enumerate(v):
        n = NOMS[k]
        for c in ('ligne', 'geant', 'mot2', 'texte2', 'type'): 
            if not x.get(c): err.append(f'{n} : « {c} » manque dans videos.json')
        if err: continue
        if any(len(l) > 31 for l in x['ligne'].split('|')) or x['ligne'].count('|') > 1: err.append(f'{n} : accroche trop longue (2 lignes de 31 signes au plus, séparées par |)')
        if len(x['geant']) > 15: err.append(f'{n} : mot géant d’ouverture trop long (15 signes au plus)')
        if len(x['mot2']) > 12: err.append(f'{n} : titre de la deuxième page trop long (12 signes au plus)')
        if len(x['texte2']) > 112: err.append(f'{n} : deuxième page trop longue ({len(x["texte2"])} signes, 112 au plus)')
        if len(re.findall(r'\d+(?:[ .,\u00a0\u202f]\d+)*', x['texte2'])) > 1: err.append(f'{n} : deuxième page, un seul nombre ou une seule date au plus (Simon, 18/12)')
    return err

def page(e, v, sc, k, dos):
    i, x = e['infos'][k], v[k]; bg, fg = C[k]; enc = ENCRE_OUV[k]
    if sc is None:                                               # secours : le dessin fixe, entier, avec un lent mouvement
        brut = open(f'{dos}/dessin-{k + 1}.svg', encoding='utf-8').read(); dans = brut[brut.index('</defs>') + 7:brut.rindex('</svg>')]
        dans = dans[dans.index('/>') + 2:]                       # sans le rectangle du ciel
        from PIL import Image
        sol = '#%02x%02x%02x' % Image.open(f'{dos}/dessin-{k + 1}.jpg').convert('RGB').resize((54, 72)).getpixel((27, 71))   # couleur du bas du dessin
        S = dict(fond='', sujet=f'<g transform="translate(-270 -152)">{dans}</g>', sujet2='', devant='', x=270, y=152, s=1, x2=270, haut=170, bas=sol, entree='grandit', mystere='visible', regard=0,
                 vie='fixe', amb='poussiere', vif='', eclat=['#FFFFFF'], cx=270, sol=152, ysol=690, z1=1.3, z2=0.86, ciel=CIELS['rbj'[k]])
    else:
        S = dict(sc.d)
    S['omb'] = [round(int(fg[a:a + 2], 16) / 255, 3) for a in (1, 3, 5)]
    sz = int(min(fit(i['word'], R - L, 112), fit(x['mot2'], R - L, 112)) * 0.96); yt = YW + round(sz * CAP) + 34
    g = fr(x['geant']); so = min(72, int(fit(g, R - L, 90)))
    def pg(n, mot, t, fort):
        return f'''<div class="pg" id="pg{n}" style="position: absolute; inset: 0">
<div style="position: absolute; left: {L - 10}px; top: {YW - round(sz * HLP[0])}px; padding: {HLP[0]}em 12px {HLP[1]}em; font-family: {AN}; font-size: {sz}px; text-transform: uppercase; white-space: nowrap"><div class="hl" style="position: absolute; inset: 0; background: color-mix(in srgb, {fg} 11%, {bg}); transform-origin: left center"></div><div class="mo" style="position: relative; {TRIM}">{mot}</div></div>
<div class="ph" style="position: absolute; left: {L}px; right: {W - R}px; top: {yt}px; {ID}; font-size: 35px; line-height: 1.17; text-wrap: balance">{spans(t, fort, k)}</div></div>'''
    rond = lambda n, ic: f'<div style="width: 64px; height: 64px; border-radius: 50%; background: {C[n][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(ic, 37, C[n][1], 2.3)}</div>'
    st = min(fit(z['word'], (R - L) - 64 - 16 - 28, 80) for z in e['infos'])
    ics = just3.COMPTES[e['compte']]['icones']; autres = [n for n in range(3) if n != k]
    # --- page de fin (refaite le 31/12) : la carte vue devient sa barre de progression ; les 2 autres sortent de leur barre
    BW, BH, BG = 62, 11, 8; BY = TOP + 17; BX = [W - L - 3 * BW - 2 * BG + n * (BW + BG) for n in range(3)]
    tc = min(fit(e['infos'][n]['word'], 340 - 44, 48) for n in range(3))   # 48 au plus : l'accent d'une capitale (É, Ê) ne touche pas la rubrique
    tp = min(35, min(fit(e['infos'][n]['word'], 262 - 44, 35) for n in autres))   # Simon, 2/01 : cartes un peu plus grandes
    def morph(n, ident):
        z = e['infos'][n]
        if ident == 'mvue':
            ct = f'''<div class="ct" style="position: absolute; left: 22px; top: 14px; display: flex; align-items: center; gap: 7px; opacity: 0.8; white-space: nowrap">{icon(ics[n], 20, C[n][1], 2.2)}<div style="{LAB}; font-size: 12px">{z['rub']}</div></div>
<div class="ct" style="position: absolute; left: 22px; bottom: 17px; font-family: {AN}; font-size: {tc}px; text-transform: uppercase; white-space: nowrap; {TRIM}">{z['word']}</div>'''
        else:
            ct = f'''<div class="ct" style="position: absolute; left: 20px; top: 0; bottom: 0; display: flex; align-items: center; white-space: nowrap"><div style="font-family: {AN}; font-size: {tp}px; text-transform: uppercase; {TRIM}">{z['word']}</div></div>'''
        return f'''<div class="mv" id="{ident}" data-n="{n}" style="position: absolute; overflow: hidden; background: {C[n][0]}; color: {C[n][1]}; box-shadow: {'0 8px 16px -10px rgba(42,26,31,.45)' if ident == 'mvue' else '0 4px 10px rgba(43,26,32,.10)'}; opacity: 0"><div class="fo" style="position: absolute; inset: 0; background: {FORT[n]}; opacity: 0"></div>{ct}</div>'''
    barres = ''.join(f'<div class="barre" style="position: absolute; left: {BX[n]}px; top: {BY}px; width: {BW}px; height: {BH}px; box-sizing: border-box; border-radius: {BH / 2}px; border: 1.5px solid {FORT[n]}; background: {HBG}; transform-origin: left center"><div class="plein" style="position: absolute; inset: -1.5px; border-radius: {BH / 2}px; background: {FORT[n]}; transform-origin: left center; transform: scaleX(0)"></div></div>' for n in range(3))
    mvs = morph(autres[1], 'm2') + morph(autres[0], 'm1') + morph(k, 'mvue')
    TETE = 'M104 790 L 128.5 766.4 L 137.2 797.2 Z'
    lignes = ''.join(f'''<div class="rw" style="transform-origin: left center; display: flex; align-items: center; gap: 16px">{rond(n, 'checkbox' if n == k else z['ic'])}
<div style="padding: {HLP[0]}em 14px {HLP[1]}em; color: {C[n][1]}; background: {C[n][0]}; font-family: {AN}; font-size: {st}px; line-height: 1.08; text-transform: uppercase"><div style="{TRIM}">{z['word']}</div></div></div>''' for n, z in enumerate(e['infos']))
    logo = logo_hdr('', 32, enc).replace('border-radius: 50%; background: conic', f'border-radius: 50%; box-shadow: 0 0 0 3px {HBG}; background: conic')
    ic_rub = just3.COMPTES[e['compte']]['icones'][k]
    t1, t2, t3, fin = rythme(i, x)
    const = dict(T1=t1, T2=t2, T3=t3, FIN=fin, BANDE=BANDE, KLU=k, S=S, L=L, TOP=TOP, BX=BX, BY=BY, BW=BW, BH=BH, FLECHES=FLECHES)
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>body{{margin:0; font-family: Inter, sans-serif}}</style></head><body>
<div id="stage" style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {bg}">
<div id="riv" style="position: absolute; inset: 0"></div>
<div id="ouv" style="position: absolute; inset: 0; color: {enc}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; display: flex; justify-content: space-between; align-items: center">{logo}<div style="{LAB}; font-size: 13px">{date_longue(e['date'])}</div></div>
<div id="oli" style="position: absolute; left: {L}px; right: 54px; top: 284px; {ID}; font-size: 33px; line-height: 1.14; white-space: nowrap">{'<br>'.join(fr(z) for z in x['ligne'].split('|'))}</div>
<div style="position: absolute; left: {L - 10}px; top: 386px; padding: {HLP[0]}em 12px {HLP[1]}em; font-family: {AN}; font-size: {so}px; text-transform: uppercase; white-space: nowrap; color: {fg}"><div id="ohl" style="position: absolute; inset: 0; background: {HBG}; transform-origin: left center"></div><div style="position: relative; {TRIM}">{g}</div></div></div>
<div id="pan" style="position: absolute; left: 0; right: 0; top: {BANDE}px; height: {H - BANDE}px; background: {bg}"></div>
<div id="info" style="position: absolute; inset: 0; isolation: isolate; color: {fg}">
<div id="pil" style="position: absolute; left: {L - 12}px; top: {TOP}px; height: 40px; border-radius: 20px; background: {bg}; display: flex; align-items: center; gap: 8px; padding: 0 17px 0 10px">{icon(ic_rub, 26, fg, 2)}<div style="{LAB}; font-size: 13px">{i['rub']}</div></div>
{pg(1, i['word'], i['s'], x.get('fort'))}{pg(2, fr(x['mot2']), x['texte2'], x.get('fort2'))}
<div id="src" style="position: absolute; left: {L}px; right: {W - R}px; bottom: {H - 738}px"><div style="height: 1px; background: {fg}; opacity: 0.3; margin-bottom: 12px"></div><div style="font-size: 18px; font-weight: 600; text-wrap: pretty"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div></div></div>
<div id="fin" style="position: absolute; z-index: 60; inset: 0; background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; top: {TOP}px">{logo_hdr('', 32)}</div>
{barres}
<div id="f2a" style="position: absolute; left: {L}px; top: 320px; font-size: 13px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #6F665F; opacity: 0">Les 2 autres infos du jour</div>
{mvs}
<div id="abo" style="position: absolute; left: {L}px; top: 564px; {ID}; font-size: 62px; font-weight: 800; letter-spacing: -0.03em; line-height: 1; white-space: nowrap; opacity: 0; transform-origin: left center"><span id="abt" style="position: relative; display: inline-block">Abonne-toi<span id="absl" style="position: absolute; left: 0; right: 0; bottom: -13px; height: 5px; border-radius: 2.5px; overflow: hidden; display: flex; transform-origin: left center; transform: scaleX(0)"><span style="flex: 1; background: #FF9DC4"></span><span style="flex: 1; background: #7FC5F6"></span><span style="flex: 1; background: #FECA38"></span></span></span></div>
<div id="fraison" style="position: absolute; left: {L}px; top: 652px; font-size: 22px; font-weight: 600; color: #6B5A61; white-space: nowrap; opacity: 0">3 infos par jour. Pas plus.</div>
<div id="fdeg" style="position: absolute; left: 0; right: 0; top: 767px; height: 193px; transform: translateY(193px)"><div style="height: 3px; display: flex"><div style="flex: 1; background: #FF9BC3"></div><div style="flex: 1; background: #7FC6F4"></div><div style="flex: 1; background: #FECA39"></div></div><div style="height: 190px; background: {C[k][1]}"></div></div>
<svg id="fleche" style="position: absolute; left: 0; top: 0; overflow: visible" width="{W}" height="{H}"><defs><clipPath id="chaut" clipPathUnits="userSpaceOnUse"><rect id="chr" x="-100" y="-100" width="800" height="868.5"/></clipPath><clipPath id="cbas" clipPathUnits="userSpaceOnUse"><rect id="cbr" x="-100" y="768.5" width="800" height="400"/></clipPath></defs><g clip-path="url(#chaut)"><g class="flg"><path class="fl1" d="{FLECHES['instagram']}" fill="none" stroke="{HINK}" stroke-width="6.5" stroke-linecap="round" opacity="0"/><path class="fl2" d="M 21 0 L 0 -11.5 L 0 11.5 Z" fill="{HINK}" stroke="{HINK}" stroke-width="2.5" stroke-linejoin="round" opacity="0"/></g></g><g clip-path="url(#cbas)"><g class="flg"><path class="fl1" d="{FLECHES['instagram']}" fill="none" stroke="{HBG}" stroke-width="6.5" stroke-linecap="round" opacity="0"/><path class="fl2" d="M 21 0 L 0 -11.5 L 0 11.5 Z" fill="{HBG}" stroke="{HBG}" stroke-width="2.5" stroke-linejoin="round" opacity="0"/></g></g></svg></div>
{GRAIN}</div>
<script>const {', '.join(f'{a}={json.dumps(b, ensure_ascii=False)}' for a, b in const.items())};
{JS}
function reseau(r){{$$('.fl1').forEach(f=>f.setAttribute('d', FLECHES[r]));}}
seek(0);</script></body></html>'''

# Flèche de la page de fin, une par réseau (Simon, 1/01) : repères relevés sur ses captures d'iPhone (1 px de page = 2,466 px d'écran).
# Instagram : bouton « Suivre » à droite de « just3.actu », vers x 197-267, y 829-858 (dans le sol) : la flèche y plonge, crème dans le sol.
# TikTok : « + » sous la photo de profil, colonne de droite, vers x 477, y 487 ; le cœur est juste dessous (y 529-565).
FLECHES = {'instagram': 'M 352 668 C 362 712, 284 722, 258 756 C 244 774, 238 792, 236 806',
           'tiktok': 'M 352 668 C 408 662, 402 566, 446 510'}

async def capturer(html, temps, dossier, bascule=None, dossier2=None):
    from playwright.async_api import async_playwright
    soucis = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--disable-background-networking'])
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        pg.on('pageerror', lambda x: soucis.append(f'erreur JavaScript : {x}'))
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        r = await pg.evaluate('''() => { const src = document.querySelector('#src').getBoundingClientRect().top, P = [...document.querySelectorAll('.pg')]; let fs = 35;
          P.forEach(p => p.style.display = 'block'); const trop = () => P.some(p => src - p.querySelector('.ph').getBoundingClientRect().bottom < 18 || p.querySelector('.ph').scrollWidth > p.querySelector('.ph').clientWidth + 1);
          while (fs > 24 && trop()) { fs -= 0.5; P.forEach(p => p.querySelector('.ph').style.fontSize = fs + 'px'); }
          const o = document.querySelector('#oli'); let fo = 33; while (fo > 24 && o.scrollWidth > o.clientWidth + 1) { fo -= 0.5; o.style.fontSize = fo + 'px'; }
          return {texte: fs, accroche: fo, trop: trop()}; }''')
        if r['trop'] or r['texte'] < 28: soucis.append(f"texte trop long ({r['texte']} px) : raccourcir la phrase ou la deuxième page")
        if r['accroche'] < 29: soucis.append('accroche trop longue : elle rétrécit trop')
        for n, t in enumerate(temps):
            await pg.evaluate(f'seek({t:.4f})')
            await pg.screenshot(path=os.path.join(dossier, f'{n:05d}.jpg'), type='jpeg', quality=93)
        if dossier2:   # version TikTok : mêmes images jusqu'à la flèche, puis la flèche de TikTok
            await pg.evaluate("reseau('tiktok')")
            for n, t in enumerate(temps):
                if t < bascule: os.link(os.path.join(dossier, f'{n:05d}.jpg'), os.path.join(dossier2, f'{n:05d}.jpg')); continue
                await pg.evaluate(f'seek({t:.4f})')
                await pg.screenshot(path=os.path.join(dossier2, f'{n:05d}.jpg'), type='jpeg', quality=93)
        await b.close()
    return r, soucis

def fabriquer(date, k, planche=False):
    dos, e, v, sc = charger(date); html = page(e, v, sc[k], k, dos); pl = plan(date)[k]
    tmp = tempfile.mkdtemp(prefix='solo-'); tmp2 = tempfile.mkdtemp(prefix='solo-tiktok-')
    from PIL import Image
    t1, t2, t3, fin = rythme(e['infos'][k], v[k])
    vues = [0, 0.6, 1.4, t1 - 0.3, t1 + 0.2, t1 + 0.7, t1 + 1.8, (t1 + t2) / 2 + 1, t2 - 0.4, t2 + 0.6, (t2 + t3) / 2 + 0.5, t3 - 0.4, t3 + 0.8, fin - 0.3]
    try:
        n = round(fin * FPS); temps = vues if planche else [f / FPS for f in range(n)]
        r, soucis = asyncio.run(capturer(html, temps, tmp, t3 + 1.95, None if planche else tmp2))
        idx = range(len(vues)) if planche else [min(n - 1, round(t * FPS)) for t in vues]
        ims = [Image.open(f'{tmp}/{f:05d}.jpg').resize((270, 480)) for f in idx]
        pc = Image.new('RGB', (278 * 7, 488 * 2), '#222')
        for j, im in enumerate(ims): pc.paste(im, ((j % 7) * 278, (j // 7) * 488))
        base = f'{REPO}/reels/actu-{date}-{NOMS[k]}'; controle = f'/tmp/planche-{date}-{NOMS[k]}.jpg' if planche else base + '-controle.jpg'
        pc.save(controle, quality=88)
        res = dict(video=NOMS[k], planche=controle, scene='animée' if sc[k] else 'dessin fixe (secours)', **r)
        if not planche:
            cal = json.load(open(f'{REPO}/musiques/calages-solo.json'))[pl['fichier']] + (t1 - BAR)   # calages faits pour une ouverture de 2,4 s
            reel.avec_musique([(0, t1), (t1, t2), (t2, t3), (t3, fin)], fin, tmp + '/son.wav', f"{REPO}/musiques/{pl['fichier']}", cal, boucle=json.load(open(f'{REPO}/musiques/boucles-solo.json')).get(pl['fichier']))
            for src, sortie in ((tmp, base + '.mp4'), (tmp2, base + '-tiktok.mp4')):   # Instagram, puis TikTok (seule la flèche de fin change)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', src + '/%05d.jpg', '-i', tmp + '/son.wav', '-af', 'volume=-0.8dB', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', sortie], check=True)
            res.update(fichier=base + '.mp4', fichier_tiktok=base + '-tiktok.mp4', musique=pl['musique'], heure=pl['heure'], duree_s=round(fin, 1))
        res['soucis'] = soucis
        return res
    finally:
        shutil.rmtree(tmp, ignore_errors=True); shutil.rmtree(tmp2, ignore_errors=True)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if a[0] == 'plan':
        print(json.dumps(plan(a[1]), ensure_ascii=False, indent=1)); sys.exit()
    just3.installer_polices(); date = a[0]; ks = [NOMS.index(x) for x in a[1:]] or [0, 1, 2]
    _, e, v, _ = charger(date); err = controler(e, v)
    if err: sys.exit('À corriger dans videos.json :\n- ' + '\n- '.join(err))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex:
        res = list(ex.map(fabriquer, [date] * len(ks), ks, ['--planche' in sys.argv] * len(ks)))
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(1 if any(r['soucis'] for r in res) else 0)
