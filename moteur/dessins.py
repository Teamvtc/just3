"""JUST 3 : dessins d'ambiance (bandeau en haut des slides d'info et des pages d'info de la vidéo).
Publiés à partir du 16/12/2026, à la demande de Simon (15/12). Règles et grilles des relecteurs : DESSINS.md.

    python3 moteur/dessins.py AAAA-MM-JJ france monde smile

Les trois noms sont des fonctions f(n) -> SVG, cherchées dans editions/DATE/dessins.py (dessins sur mesure),
puis dans ce fichier (modèles de secours). Écrit editions/DATE/dessin-1.svg à dessin-3.svg, que rendre.py et
reel.py utilisent tout seuls. S'il en manque un seul, ils sortent le design sans dessin."""
import math,random
W,H=540,176          # zone de dessin ; le décor (ciel, sol) déborde de 60 de chaque côté
X0,LARG=-60,660     # largeur totale visible : de x = -60 à x = 600
LB,HB=540,144       # taille du bandeau à l'écran (Simon, 15/12 : bandeau plus fin)
P={'r':dict(a='#7C2450',b='#D9739F',ink='#3A0A22',mid='#B54A7C',soft='#F2A9C6',pale='#FFE9F2'),
   'b':dict(a='#8CCBF2',b='#D6EEFF',ink='#0B2E4A',mid='#2F7FB3',soft='#6AAFD9',pale='#EFF8FF'),
   'j':dict(a='#FFE27A',b='#FFF6C9',ink='#3D3400',mid='#B59A1E',soft='#E3C94F',pale='#FFFBE6')}
T=lambda x,y,t,s,c,f="Anton",a="middle",w=400:f'<text x="{x}" y="{y}" font-family="{f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}">{t}</text>'
R=lambda x,y,w,h,c,r=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
D=lambda d,c,e='':f'<path d="{d}" fill="{c}" {e}/>'
L=lambda d,c,w,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
G=lambda b,x=0,y=0,s=1,r=0,e='':f'<g transform="translate({x} {y}) rotate({r}) scale({s})" {e}>{b}</g>'
def svg(p,b,n):
    """Assemble le dessin. Les décors tracés de x = 0 à x = 540 (sols, collines) sont prolongés tout seuls sur les côtés."""
    import re
    b=re.sub(r'd="M0 (\d+)',r'd="M-60 \1L0 \1',b); b=re.sub(r'540 (\d+)V',r'540 \1L600 \1V',b)
    b=b.replace('H540','H600').replace('V176H0Z','V176H-60Z')
    b=re.sub(r'<rect x="0" y="([\d.]+)" width="540"',r'<rect x="-60" y="\1" width="660"',b)
    q=P[p]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{LB}" height="{HB}" viewBox="{X0} 0 {LARG} {H}" style="display:block"><defs><linearGradient id="g{n}" x1="0" y1="0" x2="{1 if p=="r" else 0}" y2="1"><stop offset="0" stop-color="{q["a"]}"/><stop offset="1" stop-color="{q["b"]}"/></linearGradient></defs><rect x="{X0}" width="{LARG}" height="{H}" fill="url(#g{n})"/>{b}</svg>'

def energie(n):
    q=P['j']
    def t(x,y,s,r):
        bl=''.join(f'<path transform="rotate({r+a})" d="M0 -3C6 -14 6 -30 1.500 -72L-1.500 -72C-3.500 -40 -6 -20 -3.500 -3Z"/>' for a in (0,120,240))
        return f'<g transform="translate({x} {y}) scale({s})" fill="#fff" stroke="{q["mid"]}" stroke-width="{1.6/s:.1f}" stroke-linejoin="round"><path d="M-3 0L-5.500 170H5.500L3 0Z"/>{bl}<circle r="6"/></g>'
    b=C(108,128,38,'#FFC93C')+D('M0 138Q140 108 300 134T540 122V176H0Z','#D9BE45')+t(250,92,.6,18)+t(452,120,.46,40)+t(346,78,.98,6)+D('M0 160Q180 132 340 156T540 150V176H0Z','#8FA63A')
    pv=lambda x:G(D('M-30 0L-18 -28H34L22 0Z','#1F4E79','stroke="#fff" stroke-width="2.500"')+L('M-12 0L0 -28M5 0L17 -28M-24 -14H28','#fff',1.6)+L('M-8 1V12M12 1V12',q['ink'],3),x,160)
    b+=pv(64)+pv(128)+pv(192)
    return svg('j',b,n)
def martin(n):
    q=P['b']
    b=D('M0 150Q200 142 540 148V176H0Z','#7FB58A')+D('M0 164Q240 154 540 162V176H0Z','#5E9B6C')
    c='#C9A877'; f=''
    f+=''.join(D(f'M{x} -50L{x+15} -84L{x+30} -50Z','#2E7D6B') for x in (-152,-70,40,122))
    f+=R(-152,-52,304,54,c)+D('M-156 -50L-146 -64H146L156 -50Z','#2E7D6B')+''.join(R(x,-52,30,54,'#B8955F') for x in (-152,-70,40,122))
    f+=R(-16,-122,32,124,'#B8955F')+D('M-19 -121L0 -152L19 -121Z','#2E7D6B')+C(0,-102,10,'#fff')+L('M0 -102V-109M0 -102H5',q['ink'],2)+D('M-9 2V-18Q0 -30 9 -18V2Z',q['ink'])
    f+=''.join(R(x,-38,8,24,q['ink'],4) for x in (-141,-112,-94,-59,-31,23,51,80,100,133))
    b+=G(f,236,154,.98)
    leaf='M0 -30L6 -19L14 -23L11 -7L20 -14L22 -8L31 -9L27 1L31 4L15 15L17 21L1.5 18.5L2 31H-2L-1.500 18.5L-17 21L-15 15L-31 4L-27 1L-31 -9L-22 -8L-20 -14L-11 -7L-14 -23L-6 -19Z'
    b+=L('M424 166V76',q['ink'],4.5)+C(424,74,4.5,q['ink'])+R(426,80,24,48,'#D52B1E')+R(450,80,48,48,'#fff')+R(498,80,24,48,'#D52B1E')+G(D(leaf,'#D52B1E'),474,104,.62)
    return svg('b',b,n)
def billets(n):
    def note(val,bg,dk,art):
        g=R(-88,-47,176,94,'#fff',6)+R(-82,-41,164,82,bg,3)
        g+=D('M-82 20q14 -9 28 0t28 0t28 0t28 0t28 0t24 -3V38Q82 41 79 41H-79Q-82 41 -82 38Z',dk,'opacity=".22"')+D('M-82 29q14 -8 28 0t28 0t28 0t28 0t28 0t24 -3V38Q82 41 79 41H-79Q-82 41 -82 38Z',dk,'opacity=".3"')
        g+=T(-73,-8,val,34,dk,"Anton","start")+T(-73,9,'EURO',11,dk,"Inter","start",800)+R(-88,-47,176,94,'none',6,f'stroke="{dk}" stroke-width="2.5"')
        return g+art(dk)
    # silhouettes simples
    gl=lambda c:G(D('M0 4Q-12 -20 -44 -26Q-26 -10 -16 8Q-6 14 0 12Q6 14 16 8Q26 -10 44 -26Q12 -20 0 4Z',c)+D('M-5 8Q0 26 5 8Z',c),36,-6,.95)
    ech=lambda c:G(L('M-2 8V38M5 8V38',c,2.4)+D('M-26 -2Q-8 -16 8 -10Q14 -22 10 -32Q8 -44 20 -45Q27 -45 28 -39L48 -34L28 -33Q20 -34 20 -28Q24 -10 12 4Q0 14 -26 -2Z',c),32,0,.92)
    mp=lambda c:G(D('M-40 -14L-8 -21Q-4 -33 10 -33Q26 -32 27 -14Q28 6 14 20L20 38L8 36L4 21Q-8 12 -9 -10Z',c)+C(7,-21,2.800,'#fff')+L('M-12 25H34',c,3.500),34,-4,.95)
    b=G(note('20','#CFE6FB','#0B4F86',gl),108,126,.8,-8)+G(note('50','#FFDDB5','#8A4B12',ech),434,126,.8,8)+G(note('10','#FFCFC6','#9A2B2B',mp),272,100,.98,0)
    return svg('b',b,n)
def censure(n):
    q=P['r']; pts=[]; cx=312
    rows=[(52+i*13.2) for i in range(8)]; s=sum(rows); cnt=[round(577*r/s) for r in rows]; cnt[-1]+=577-sum(cnt)
    for r,c in zip(rows,cnt):
        for k in range(c): pts.append((math.pi*(1-k/(c-1)),r))
    pts.sort(key=lambda t:-t[0]); b=''
    for k,(a,r) in enumerate(pts): b+=C(round(cx+r*math.cos(a),1),round(162-r*math.sin(a),1),2,'#fff' if k<172 else '#F2A9C6','' if k<172 else 'opacity=".5"')
    return svg('r',b+T(cx,161,'172',42,'#fff'),n)
def treves(n):
    k,k2='#3F5566','#2B3D4B'; random.seed(11)
    b=D('M0 112Q90 84 190 104T380 92T540 104V176H0Z','#B9DDF5')+D('M0 130Q150 108 300 126T540 118V176H0Z','#DDF0FC')
    def sapin(x,y,s,c='#6FA3C2'): return G(D('M0 -58L17 -26H9L22 -2H-22L-9 -26H-17Z',c)+D('M0 -58L7 -44Q0 -40 -7 -44Z','#fff')+R(-2.5,-2,5,8,'#4B6C82'),x,y,s)
    b+=''.join(sapin(x,y,s) for x,y,s in [(-34,126,.9),(-8,124,.6),(22,128,.7),(56,126,.95),(88,124,.65),(420,118,.7),(452,120,1),(488,118,.75),(520,119,.9),(552,118,.7),(580,120,1)])
    b+=D('M0 152Q160 138 320 148T540 142V176H0Z','#fff')
    ch=D('M-92 -18Q-92 -36 -74 -36H74Q92 -36 92 -18Q92 -2 74 -2H-74Q-92 -2 -92 -18Z',k2)+''.join(C(x,-18,11,k)+C(x,-18,4,'#9DB3C2') for x in (-70,-42,-14,14,42,70))
    ch+=D('M-96 -38L-70 -58H76L94 -38Z',k)+D('M-46 -57Q-44 -86 -20 -88H24Q46 -86 50 -57Z',k)+L('M44 -74H128',k,9)+R(124,-82,16,16,k,3)
    ch+=D('M-38 -86Q-8 -97 34 -87Q10 -82 -38 -82Z','#fff')+D('M-88 -58Q-66 -66 -47 -59Z','#fff')+D('M54 -59Q66 -65 86 -58Z','#fff')+L('M62 -79H112','#fff',3.5)
    b+=G(ch,262,158,1.0)+D('M130 158Q200 148 270 154T400 152V176H130Z','#fff')
    for _ in range(70):
        x,y=random.randint(4,536),random.randint(4,160)
        if not (160<x<400 and y>62): b+=C(x,y,random.choice([1.4,1.9,2.5]),'#fff')
    return svg('b',b,n)
def gorgees(n):
    q=P['j']; dr,dk='#3E9C93','#1F5F59'
    b=R(0,152,540,24,q['soft'])+L('M0 112H540','#F3D774',6)
    b+=R(172,12,226,142,'#fff',6)+R(180,36,103,118,dr)+R(287,36,103,118,dr)+T(285,30,'BLOC OPÉRATOIRE',14.5,dk,"Inter","middle",800)
    for x in (231,339): b+=C(x,76,19,'#fff')+C(x,76,15,'#CDEDEA')+L(f'M{x-7} 82L{x+6} 69','#fff',3)
    b+=R(272,94,6,26,'#fff',3)+R(292,94,6,26,'#fff',3)+R(180,138,103,16,dk,0,'opacity=".35"')+R(287,138,103,16,dk,0,'opacity=".35"')
    v=D('M-12 -34H12L9.500 0H-9.500Z','#fff')+D('M-11 -22H11L9.500 0H-9.500Z','#4FB3E8')+L('M-12 -34L-9.500 0H9.500L12 -34',q['ink'],2.4)
    b+=R(424,114,88,7,q['ink'],3.5)+L('M434 121V166M502 121V166M434 146H502',q['ink'],4.5)+G(v,468,113,.66)
    return svg('j',b,n)
def economies(n):
    q=P['r']
    b=D('M0 152H540V176H0Z',q['ink'],'opacity=".55"')
    m=D('M0 -100L112 -58H-112Z','#FFE9F2')+D('M0 -90L82 -62H-82Z',q['soft'])+R(-106,-58,212,10,'#fff')+''.join(R(-92+i*33.6,-46,16,52,'#FFE9F2') for i in range(6))+R(-12,-34,24,40,q['ink'])+R(-106,6,212,8,'#fff')+R(-116,14,232,8,'#FFE9F2')
    m+=L('M0 -100V-132','#fff',3)+R(1,-132,11,20,'#2B4FA8')+R(12,-132,11,20,'#fff')+R(23,-132,11,20,'#E2364C')
    b+=G(m,236,134,.94)
    def pile(x,nb):
        o=''
        for i in range(nb):
            y=152-i*9; o+=D(f'M{x-21} {y-6}V{y}Q{x} {y+8} {x+21} {y}V{y-6}Z','#D99A1C')+f'<ellipse cx="{x}" cy="{y-6}" rx="21" ry="5.5" fill="#FFC93C"/>'
        return o
    b+=pile(380,7)+pile(426,4)+pile(472,2)
    return svg('r',b,n)
def puigdemont(n):
    # Barcelone : la basilique en silhouette, la ville et la mer
    b=C(392,92,34,'#FFE9A8')
    random.seed(3); x=-60
    while x<600: w=random.randint(16,34); hh=random.randint(18,48); b+=R(x,150-hh,w+1,hh,'#8DBFE0'); x+=w
    c,d='#1B4D78','#2F6E9E'
    def tour(x,h,w,col):
        t=D(f'M{x-w} 152V{152-h*.45:.0f}Q{x-w*.95:.1f} {152-h*.85:.0f} {x} {152-h}Q{x+w*.95:.1f} {152-h*.85:.0f} {x+w} {152-h*.45:.0f}V152Z',col)
        t+=''.join(R(x-1.3,152-h+14+i*9,2.6,5,'#BFE0F5',1.3) for i in range(int((h*.5)//9)))
        return t+L(f'M{x} {152-h}V{152-h-5}M{x-3.5} {152-h-3}H{x+3.5}',col,2.2)
    b+=tour(268,134,13,d)+tour(240,106,9,d)+tour(296,106,9,d)
    for x,h in ((208,98),(225,114),(311,114),(328,98)): b+=tour(x,h,7.5,c)
    b+=D('M196 152V116L232 100L268 78L304 100L340 116V152Z',c)+D('M258 152V128Q268 112 278 128V152ZM228 152V134Q235 122 242 134V152ZM294 152V134Q301 122 308 134V152Z','#BFE0F5')+C(268,104,6.5,'#BFE0F5')
    for x,s in ((-18,.9),(62,1),(104,.8),(452,.85),(500,1.05),(560,.8)):
        b+=G(L('M0 0Q4 -26 0 -50','#16405F',4)+''.join(L(f'M0 -50Q{dx*.5} {-62+abs(dy)*.1} {dx} {dy-50}','#16405F',4.2) for dx,dy in ((-20,4),(20,4),(-15,-9),(15,-9),(-9,10),(9,10))),x,154,s)
    b+=R(0,151,540,25,'#2F7FB3')+L('M30 163q10 -4 20 0t20 0M190 167q10 -4 20 0t20 0M340 162q10 -4 20 0t20 0M470 167q10 -4 20 0t20 0','#BFE0F5',2.4)
    return svg('b',b,n)
def genetique(n):
    # double hélice en relief, d'un bord à l'autre
    cy,am,per=122,42,214; N=260; seg=[]
    f=lambda x,ph:(cy+am*math.sin(2*math.pi*x/per+ph), math.cos(2*math.pi*x/per+ph))
    b=''
    for j in range(36):
        x=-70+j*19.5; y1,z1=f(x,0); y2,z2=f(x,math.pi); m=(y1+y2)/2
        if abs(y1-y2)<20: continue
        for y,z,c in ((y1,z1,'#F08A3C'),(y2,z2,'#2F9C8F')): seg.append((-.2+z*.1,L(f'M{x:.1f} {m:.1f}V{y:.1f}',c,6.5)))
    for ph,av,ar in ((0,'#5B4B00','#A8912A'),(math.pi,'#E0A800','#C9AE3F')):
        X=[-80+i*700/N for i in range(N+1)]
        for a,c in zip(X,X[1:]):
            y1,z=f(a,ph); y2,_=f(c,ph); t=(z+1)/2
            seg.append((z,L(f'M{a:.1f} {y1:.1f}L{c:.1f} {y2:.1f}',av if z>-.05 else ar,round(8+6*t,1))))
    b+=''.join(s for z,s in sorted(seg,key=lambda s:s[0]))
    return svg('j',b,n)
def peages(n):
    q=P['r']
    b=D('M0 100Q130 70 270 92T540 78V176H0Z','#8E3560','opacity=".6"')+D('M0 146H540V176H0Z',q['ink'],'opacity=".85"')
    b+=D('M66 70H486L506 94H46Z','#fff')+R(46,94,460,8,q['mid'])
    for x in (60,190,332,462): b+=R(x,102,30,48,'#FFE9F2',3)+R(x+6,109,18,15,q['ink'],3)
    for x in (276,): b+=R(x-30,74,60,15,q['ink'],4)+T(x,86,'PÉAGE',12,'#fff',"Inter","middle",800)
    b+=''.join(R(226+i*15,122,15,7,'#E2364C' if i%2==0 else '#fff') for i in range(7))+R(221,116,9,34,q['ink'],3)
    def car(c): return D('M-27 -24Q-23 -46 -14 -46H14Q23 -46 27 -24Z',c)+D('M-20 -26Q-17 -40 -11 -40H11Q17 -40 20 -26Z',q['ink'])+R(-35,-26,70,27,c,9)+R(-31,-18,12,8,'#E2364C',3)+R(19,-18,12,8,'#E2364C',3)+R(-12,-13,24,8,'#fff',2)+R(-30,-1,13,9,q['ink'],3)+R(17,-1,13,9,q['ink'],3)
    b+=G(car('#8CCBF2'),140,158,.94)+G(car('#FFC93C'),412,158,.94)
    return svg('r',b,n)
def albatros(n):
    q=P['j']; O='#33363B'
    b=C(118,108,30,'#FFC93C')+C(118,108,46,'#FFC93C','opacity=".25"')+R(0,122,540,54,'#4FA9CF')+R(0,122,540,12,'#8CCDE6','opacity=".6"')
    b+=D('M318 134Q372 124 420 124H540V142H410Q352 142 318 134Z','#F1DC97')+D('M398 126Q452 108 540 112V128H404Z','#8FA63A')
    b+=L('M36 146q12 -5 24 0t24 0M180 160q12 -5 24 0t24 0M440 160q12 -5 24 0t24 0','#fff',2.8,'opacity=".8"')
    al=D('M-96 -20Q-58 -34 -26 -14Q-12 -5 -4 -4L10 -7Q20 -34 62 -50Q84 -57 104 -50Q70 -38 50 -18Q36 -3 26 3Q16 12 -6 10Q-20 6 -34 0Q-62 -16 -96 -20Z',O)
    al+=D('M-34 10L-18 2Q4 -6 26 -8Q36 -10 40 -2Q42 6 32 9Q8 18 -20 13Z','#fff')+D('M39 -5L54 0Q57 3 55 7L50 4L40 4Z','#F08A3C')+C(34,-3,1.9,O)
    b+=G(al,278,92,1.0,-2)
    return svg('j',b,n)
def reseaux(n):
    q=P['r']
    coeur=lambda c:D('M0 12C-16 2 -17 -13 -7 -14C-3 -14 -1 -11 0 -9C1 -11 3 -14 7 -14C17 -13 16 2 0 12Z',c)
    pub=lambda y,k:R(-52,y,104,66,'#fff',9)+C(-39,y+13,6.5,q['mid'])+R(-28,y+9,46,7,q['soft'],3.5)+R(-43,y+26,86,30,(q['soft'],'#F7C3D8')[k],5)
    b=G(R(-66,-96,132,250,q['ink'],21)+R(-58,-88,116,234,'#FFE9F2',14)+R(-18,-86,36,8,q['ink'],4)+pub(-70,0)+pub(4,1)+D('M-8 -42L10 -32L-8 -22Z','#fff')+G(coeur('#E2364C'),0,44,.95),290,102)
    b+=G(R(-25,-21,50,42,'#E2557F',13)+D('M8 18l14 16 1-18z','#E2557F')+coeur('#fff'),172,116,1.15,-8)
    b+=G(R(-27,-20,54,40,'#fff',13)+D('M-8 18l-14 15 0-18z','#fff')+''.join(C(x,0,4,q['mid']) for x in(-13,0,13)),414,112,1.15,7)
    b+=G(coeur('#fff'),108,148,.8,-12,'opacity=".55"')+G(coeur('#fff'),196,62,.55,10,'opacity=".55"')+G(coeur('#fff'),478,142,.9,12,'opacity=".55"')
    return svg('r',b,n)


# ---------- modèles neutres, un par rubrique : utilisables pour n'importe quel sujet ----------
def france(n):
    """Village français au pied des collines, drapeau sur la mairie."""
    q=P['r']; c='#FFE9F2'
    b=D('M0 112Q130 78 270 100T540 88V176H0Z','#8E3560','opacity=".55"')+D('M0 150Q180 132 330 146T540 140V176H0Z',q['ink'],'opacity=".7"')
    m=lambda x,w,h,t:R(x,148-h,w,h,c)+D(f'M{x-5} {148-h}L{x+w/2} {148-h-t}L{x+w+5} {148-h}Z',q['mid'])+R(x+w/2-4,134,8,14,q['ink'])
    b+=m(160,34,30,16)+m(392,36,28,17)+m(352,32,38,17)+m(202,36,42,18)
    b+=R(244,82,96,66,'#fff')+D('M238 82L292 54L346 82Z',q['mid'])+''.join(R(x,y,11,15,q['ink'],2) for x in (256,322) for y in (92,120))+R(283,118,18,30,q['ink'],2)+C(292,71,6,'#fff')+''.join(R(x,92,11,15,q['ink'],2) for x in (286.5,))
    b+=L('M292 54V14','#fff',3)+R(293.5,15,13,24,'#2B4FA8')+R(306.5,15,13,24,'#fff')+R(319.5,15,13,24,'#E2364C')
    return svg('r',b,n)

def monde(n):
    """Globe et méridiens, sans pays mis en avant."""
    q=P['b']
    b=''.join(C(x,y,2,'#fff') for x,y in ((206,34),(176,96),(392,40),(420,104),(228,140),(372,150),(-20,120),(60,140),(500,130),(570,96),(470,80)))
    b+=f'<circle cx="300" cy="90" r="66" fill="{q["mid"]}"/>'+''.join(f'<ellipse cx="300" cy="90" rx="{a}" ry="66" fill="none" stroke="#D6EEFF" stroke-width="3.5"/>' for a in (24,50))+L('M300 24V156M234 90H366M243 57H357M243 123H357','#D6EEFF',3.5)+f'<circle cx="300" cy="90" r="66" fill="none" stroke="{q["ink"]}" stroke-width="5"/>'
    b+=f'<ellipse cx="300" cy="90" rx="104" ry="26" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" transform="rotate(-18 300 90)"/>'
    return svg('b',b,n)

def sourire(n):
    """Lever de soleil sur les collines fleuries."""
    q=P['j']
    b=''.join(L(f'M{300+78*math.cos(a):.1f} {118-78*math.sin(a):.1f}L{300+94*math.cos(a):.1f} {118-94*math.sin(a):.1f}','#FFC93C',7) for a in [math.pi*k/8 for k in range(0,9)])+C(300,118,62,'#FFC93C')
    b+=D('M0 128Q120 96 260 124T540 108V176H0Z','#A9BF52')+D('M0 152Q170 126 330 150T540 140V176H0Z','#8FA63A')
    f=lambda x,y,c:L(f'M{x} {y}v14','#5F7326',2.5)+''.join(C(x+5*math.cos(t),y+5*math.sin(t),3.6,c) for t in [k*1.2566 for k in range(5)])+C(x,y,2.8,'#FFC93C')
    b+=''.join(f(x,y,c) for x,y,c in ((-30,146,'#fff'),(40,150,'#E5679A'),(96,140,'#fff'),(160,150,'#fff'),(214,142,'#E5679A'),(402,150,'#fff'),(452,142,'#E5679A'),(512,148,'#fff'),(570,146,'#E5679A')))
    return svg('j',b,n)

def charger(dossier):
    """Les 3 dessins de l'édition, ou None s'il en manque un (le moteur garde alors le design sans dessin)."""
    import os
    f = [os.path.join(dossier, f'dessin-{k}.svg') for k in (1, 2, 3)]
    return [open(x, encoding='utf-8').read() for x in f] if all(os.path.exists(x) for x in f) else None

def prolonger(im, haut):
    """Ajoute `haut` pixels de ciel au-dessus du dessin (TikTok et vidéo : le haut de l'écran est couvert par l'interface)."""
    a = f'height="{HB}" viewBox="{X0} 0 {LARG} {H}"'; r = f'<rect x="{X0}" width="{LARG}" height="{H}" fill="url(#g'
    assert im.count(a) == 1 and im.count(r) == 1, 'dessin non conforme : utiliser la fonction svg()'
    u = round(haut * LARG / LB, 1)
    return im.replace(a, f'height="{HB + haut}" viewBox="{X0} {-u} {LARG} {H + u}"').replace(r, f'<rect x="{X0}" y="{-u}" width="{LARG}" height="{H + u}" fill="url(#g')

def main(date, noms):
    import os, sys, importlib.util
    ici = os.path.dirname(os.path.abspath(__file__)); dos = os.path.join(os.path.dirname(ici), 'editions', date)
    sys.path.insert(0, ici); sys.dont_write_bytecode = True
    mod, p = None, os.path.join(dos, 'dessins.py')
    if os.path.exists(p):
        try:
            sp = importlib.util.spec_from_file_location('dessins_du_jour', p); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
        except Exception as err:   # un fichier du jour (ou la banque) cassé ne doit pas empêcher les modèles de secours
            print(f'editions/{date}/dessins.py ne se charge pas ({type(err).__name__} : {err}) : seuls les modèles de secours sont disponibles')
            mod = None
    for k, n in enumerate(noms, 1):
        mesure = mod is not None and getattr(getattr(mod, n, None), '__module__', '') == 'dessins_du_jour'
        im = (getattr(mod, n) if mesure else globals()[n])(f'{date.replace("-", "")}{k}')
        prolonger(im, 10)   # vérifie la conformité
        open(os.path.join(dos, f'dessin-{k}.svg'), 'w', encoding='utf-8').write(im)
        print(f'dessin-{k}.svg : {n} ({"sur mesure" if mesure else "modèle de secours"})')
    # les mêmes en images (1620 × 432), pour le site
    import just3
    from playwright.sync_api import sync_playwright
    just3.installer_polices()
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': LB, 'height': HB}, device_scale_factor=3)
        for k, im in enumerate(charger(dos), 1):
            pg.set_content(just3.plain(im)); pg.evaluate('document.fonts.ready')
            pg.screenshot(path=os.path.join(dos, f'dessin-{k}.jpg'), type='jpeg', quality=90)
        b.close()

if __name__ == '__main__':
    import sys
    assert len(sys.argv) == 5, 'usage : dessins.py AAAA-MM-JJ france monde smile'
    main(sys.argv[1], sys.argv[2:])
