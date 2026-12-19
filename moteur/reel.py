"""JUST 3 · Reel vertical (prototype, version 2).

Fabrique une vidéo 9:16 (1080 × 1920, 30 images/s, son AAC 48 kHz) à partir d'une édition :
    python3 moteur/reel.py editions/AAAA-MM-JJ/actu.json [sortie.mp4] [--accent mot|icone|les2] [--son musique|design]
Écrit aussi <sortie>-controle.jpg (8 images réparties sur toute la durée).

Principe : une page HTML contient toutes les scènes ; seek(t) place chaque élément à l'instant t.
Chrome photographie la page image par image, numpy fabrique le son, ffmpeg assemble.
Tout est calé sur une pulsation de 100 battements par minute (une mesure = 2,4 s) :
couverture 1 mesure, chaque info 3 mesures (4 si la phrase est très longue), fin 1,5 mesure.

Mise en avant des rubriques (« voilà ce que tu vas lire : la France, le monde, et l'info qui donne le smile ») :
  - mot   : le nom de la rubrique arrive en grand au centre, puis se range en haut ;
  - icone : l'icône arrive en grand au centre, puis se range en haut ;
  - les2  : l'icône et le nom ensemble.
"""
import argparse, asyncio, json, math, os, shutil, subprocess, sys, tempfile, wave
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from just3 import (C, AN, CAP, HBG, HINK, NB, NNB, LAB, TRIM, HLP, GRAIN, COMPTES, W, H, L, R, TOP,
                   fit, fr, icon, logo_hdr, date_longue, installer_polices)

FPS = 30
BPM = 100
BEAT = 60 / BPM          # 0,6 s
BAR = 4 * BEAT           # 2,4 s
BOTR = 730               # bas de la zone utile (la légende des Reels couvre plus de bas d'écran que TikTok)
T_SLIDE = 0.38
Y_WORD = TOP + 118       # position fixe du mot géant sur les 3 scènes
CX, CY = (L + R) / 2, 450  # point où la rubrique arrive en grand
# avec dessin (Simon, 15/12 ; à partir du 16/12) : bandeau de 144 px, prolongé de ciel sous l'interface de l'appli
DES_HAUT = 158
DES_BAS = DES_HAUT + 144
Y_WORD_DES = DES_BAS + 51


def mesures_info(phrase):
    return 4 if len(phrase.split()) > 24 else 3


def plan(e, fixe=False):
    """fixe=True (musique fournie) : toujours 3 mesures par info, pour rester sur la structure de la musique."""
    t, out = BAR, [(0.0, BAR)]
    for i in e['infos']:
        d = (3 if fixe else mesures_info(i['s'])) * BAR
        out.append((t, t + d)); t += d
    out.append((t, t + 1.5 * BAR))
    return out, t + 1.5 * BAR


def sans_veuve(t):
    """Le dernier mot ne reste jamais seul sur sa ligne : il est attaché au précédent."""
    j = t.rfind(' ')
    if j < 0:
        return t
    k = t.rfind(' ', 0, j)
    return t if len(t) - k - 1 > 22 else t[:j] + NB + t[j + 1:]   # sauf si le bloc final devient trop long pour une ligne


def mots(texte, cls):
    return ' '.join(f'<span class="{cls}" style="display: inline-block; opacity: 0">{p}</span>' for p in texte.split(' '))


def page(e, accent, effet='surligne', fixe=False, aligne='centre'):
    """aligne : 'centre' (tout centré), 'phrase' (phrase et sources à gauche), 'gauche' (toute la page d'info à gauche)."""
    g_ph = aligne in ('phrase', 'gauche'); g_tout = aligne == 'gauche'
    a = COMPTES[e['compte']]
    infos = e['infos']
    des = e.get('dessins')
    if des:
        from dessins import prolonger
    y_word, y_head, y_fin = (Y_WORD_DES, TOP, 736) if des else (Y_WORD, TOP + 26, BOTR)
    size_cover = min(fit(i['word'], (R - L) - 62 - 14 - 28, 86) for i in infos)
    size_word = int(min(fit(i['word'], R - L, 120 if des else 160) for i in infos) * (0.9 if effet == 'surligne' else 0.96))

    rows = '\n'.join(f'''<div class="crow" style="display: flex; align-items: center; gap: 16px">
<div class="cpas" style="width: 64px; height: 64px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none; opacity: 0">{icon(i["ic"], 36, C[k][1], 2.2)}</div>
<div style="display: flex; flex-direction: column; align-items: flex-start; gap: 9px">
<div class="clab" style="{LAB}; font-size: 15px; color: {HINK}; transform-origin: left center; opacity: 0">{i['rub']}</div>
<div style="position: relative; padding: {HLP[0]}em 14px {HLP[1]}em; color: {C[k][1]}; font-family: {AN}; font-size: {size_cover}px; line-height: 1.08; text-transform: uppercase">
<div class="chl" style="position: absolute; inset: 0; background: {C[k][0]}; transform-origin: left center; transform: scaleX(0)"></div>
<div class="cw" style="position: relative; {TRIM}; opacity: 0">{i['word']}</div></div></div>
</div>''' for k, i in enumerate(infos))
    cover = f'''<div class="scene" id="s0" style="background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; display: flex; justify-content: space-between; align-items: center">
{logo_hdr(a['suffixe'], 32)}<div style="{LAB}; font-size: 13px">{date_longue(e['date'])}</div></div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 66}px; font-family: 'Inter Display', Inter, sans-serif; font-size: 34px; font-weight: 700; letter-spacing: -0.015em">3 infos. Pas plus.</div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 140}px; bottom: {H - BOTR}px; display: flex; flex-direction: column; justify-content: center; gap: 20px">{rows}</div>
{GRAIN}</div>'''

    scenes = []
    for k, i in enumerate(infos):
        bg, fg = C[k]
        y_txt = y_word + round(size_word * CAP) + (30 if des else 36)
        fond = f'''<div class="ides" style="position: absolute; left: 0; top: 0; width: {W}px; height: {DES_BAS}px; overflow: hidden"><div class="idin" style="transform-origin: 50% 100%">{prolonger(des[k], DES_HAUT)}</div></div>
<div class="ipil" style="position: absolute; left: {L - 8}px; top: {y_head}px; height: 40px; border-radius: 20px; background: {bg}; opacity: 0"></div>''' if des else ''
        dh = 30 if des else 58
        scenes.append(f'''<div class="scene" id="s{k + 1}" style="background: {bg}; color: {fg}; text-align: {'left' if g_tout else 'center'}">
{fond}<div class="ihead" style="position: absolute; left: {L}px; right: {W - R}px; top: {y_head + (5 if des else 0)}px; height: {dh}px; display: flex; justify-content: {'flex-start' if g_tout else 'center'}; align-items: center; gap: {6 if des else 12}px">
<div class="hico" style="width: {dh}px; height: {dh}px; border-radius: 50%; background: color-mix(in srgb, {fg} 13%, {bg if des else 'transparent'}); display: flex; align-items: center; justify-content: center; opacity: 0">{icon(i["ic"], 23 if des else 36, fg, 2)}</div>
<div class="hlab" style="{LAB}; font-size: {13 if des else 15}px; white-space: nowrap; opacity: 0">{i['rub']}</div></div>
<div class="iword" style="position: absolute; left: {L}px; right: {W - R}px; top: {y_word - round(size_word * HLP[0])}px; opacity: 0">
<span class="iwbox" style="position: relative; display: inline-block; padding: {HLP[0]}em 0.1em {HLP[1]}em; margin-left: {'-0.1em' if g_tout else '0'}; font-size: {size_word}px; font-family: {AN}; {TRIM}; clip-path: {'inset(-60% -20% 0 -20%)' if effet == 'lettres' else 'none'}">
<span class="iwhl" style="position: absolute; inset: 0; background: color-mix(in srgb, {fg} 11%, {bg}); transform-origin: left center; transform: scaleX(0)"></span>
<span style="position: relative; display: inline-block; font-family: {AN}; text-transform: uppercase; {TRIM}">{''.join(f'<span class="iwl" style="display: inline-block; {TRIM}">{c}</span>' for c in i['word'])}</span></span></div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {y_txt}px; font-family: 'Inter Display', Inter, sans-serif; font-size: 35px; font-weight: 700; line-height: 1.17; letter-spacing: -0.015em; text-align: {'left' if g_ph else 'center'}; text-wrap: balance">{mots(sans_veuve(fr(i['s'])), 'iw' + str(k))}</div>
<div class="ifoot" style="position: absolute; left: {L}px; right: {W - R}px; bottom: {H - y_fin}px; opacity: 0; text-align: {'left' if g_ph else 'center'}">
<div style="height: 1px; background: {fg}; opacity: 0.3; margin: {'0 0 14px' if g_ph else '0 60px 14px'}"></div>
<div style="font-size: 18px; font-weight: 600; line-height: 1.3; text-wrap: {'pretty' if g_ph else 'balance'}"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div></div>
{GRAIN}</div>''')

    # fin au modèle de la dernière slide (version B, Simon, 15/12 au soir) ; en vidéo seulement, « Pas plus. » se surligne en bleu à la toute fin
    t_fin = min(82, int(fit('Tu es à jour', R - L - 28, 82)))
    rond = 44 if L <= 40 else 40
    rubs = ''.join(f'''<div class="frub" style="display: flex; align-items: center; gap: {12 if L <= 40 else 9}px; opacity: 0"><div style="width: {rond}px; height: {rond}px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none">{icon(ic, round(rond * 0.58), C[k][1], 2)}</div>
<div style="font-size: 13px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; opacity: 0.72; white-space: nowrap">{lab}</div></div>''' for k, (ic, lab) in enumerate(zip(a['icones'], a['labels'])))
    fin = f'''<div class="scene" id="s4" style="background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; bottom: {H - BOTR}px; display: flex; flex-direction: column; justify-content: space-between">
<div>{logo_hdr(a['suffixe'], 32)}</div>
<div style="display: flex; flex-direction: column; align-items: flex-start; gap: {round(t_fin * 0.23)}px">
<div id="fbravo" style="font-family: {AN}; font-size: {t_fin}px; text-transform: uppercase; {TRIM}; transform-origin: left center; opacity: 0">Bravo{NNB}!</div>
<div style="position: relative; font-family: {AN}; font-size: {t_fin}px; text-transform: uppercase; white-space: nowrap; color: {C[1][1]}; padding: {HLP[0]}em 14px {HLP[1]}em">
<div id="fhl" style="position: absolute; inset: 0; background: {C[1][0]}; transform-origin: left center; transform: scaleX(0)"></div>
<div id="fjour" style="position: relative; {TRIM}; opacity: 0">Tu es à jour</div></div></div>
<div><div id="ffoot" style="font-family: 'Inter Display', Inter, sans-serif; font-size: 29px; font-weight: 700; letter-spacing: -0.015em; margin-bottom: 20px; white-space: nowrap; opacity: 0">Demain, 3 autres. <span id="fpp" style="position: relative; display: inline-block; margin-left: 4px"><span id="fpphl" style="position: absolute; inset: -3px -7px -4px -6px; background: {C[1][0]}; transform-origin: left center; transform: scaleX(0)"></span><span id="fppt" style="position: relative">Pas plus.</span></span></div>
<div style="display: flex; gap: {17 if L <= 40 else 12}px">{rubs}</div></div>
<div id="fsite" style="opacity: 0"><div style="height: 1px; background: {HINK}; opacity: 0.18; margin-bottom: 14px"></div>
<div style="font-size: 18px; font-weight: 600"><span style="opacity: 0.6">Pour creuser{NNB}: </span>just3.fr</div></div>
</div>
{GRAIN}</div>'''

    sc, total = plan(e, fixe)
    prog = ''.join('<div style="flex: 1; height: 5px; border-radius: 3px; background: color-mix(in srgb, currentColor 22%, transparent); position: relative; overflow: hidden">'
                   '<div class="pf" style="position: absolute; inset: 0; background: currentColor; transform-origin: left center; transform: scaleX(0)"></div></div>' for _ in range(3))
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
body{{margin:0; font-family: Inter, sans-serif}}
.scene{{position: absolute; inset: 0; overflow: hidden}}
</style></head><body>
<div id="stage" style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {HBG}">
{cover}
{''.join(scenes)}
{fin}
<div id="prog" style="position: absolute; z-index: 10; left: {L if g_tout else L + 40}px; right: {W - R if g_tout else W - R + 40}px; top: {DES_BAS + 12 if des else TOP}px; display: flex; gap: 8px; opacity: 0">{prog}</div>
</div>
<script>
const P = {json.dumps(sc)}, S = {T_SLIDE}, ACC = {json.dumps(accent)}, EFF = {json.dumps(effet)}, CX = {CX}, CY = {540 if des else CY}, G1 = {4 if des else 2.2}, G2 = {5 if des else 4.4};
const cl = (x) => Math.max(0, Math.min(1, x));
const eo = (x) => 1 - Math.pow(1 - cl(x), 3);
const eio = (x) => {{ x = cl(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }};
const eb = (x) => {{ x = cl(x); const c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }};
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const FG = {json.dumps([c[1] for c in C])}, DES = {json.dumps(bool(des))};
const op = (el, v) => {{ el.style.opacity = v; }};
// centre naturel de chaque élément qui arrive en grand (mesuré une fois, scènes au repos)
const CENT = new Map();
function centre(el) {{
  if (!CENT.has(el)) {{ const r = el.getBoundingClientRect(); CENT.set(el, [r.left + r.width / 2, r.top + r.height / 2]); }}
  return CENT.get(el);
}}
// un élément arrive en grand au centre (t0), y reste, puis se range à sa place (t1 → t1 + 0.3)
function grand(el, t, t0, t1, s0, tx = CX, ty = CY, ds = 0, enL = false) {{
  const [x, y] = centre(el), dx = tx - x, dy = ty - y;
  if (t < t1) {{
    const p = eb((t - t0) / 0.32);
    el.style.transform = `translate(${{dx}}px, ${{dy}}px) scale(${{s0 * (0.55 + 0.45 * p)}})`;
    op(el, eo((t - t0) / 0.12));
  }} else {{
    const u = cl((t - t1) / 0.3), q = eio(u), qs = ds ? eo((t - t1) / ds) : q;
    const qx = enL ? eio(u / 0.45) : q, qy = enL ? eio((u - 0.3) / 0.7) : q;
    el.style.transform = `translate(${{dx * (1 - qx)}}px, ${{dy * (1 - qy)}}px) scale(${{s0 + (1 - s0) * qs}})`;
    op(el, 1);
  }}
}}
function seek(t) {{
  for (let n = 0; n < 5; n++) {{
    const s = $('#s' + n), a = P[n][0];
    let x = n > 0 ? 1 - eo((t - a) / S) : 0;
    if (x < 0.02) x = 0;
    if (n < 4 && t >= P[n + 1][0]) x = -0.28 * eo((t - P[n + 1][0]) / S);
    const vis = (n === 0 || t >= a) && (n === 4 || 1 - eo((t - P[n + 1][0]) / S) >= 0.02);
    s.style.display = vis ? 'block' : 'none';
    s.style.transform = `translateX(${{x * 100}}%)`;
    s.style.zIndex = n;
  }}
  // couverture : une rubrique par temps (0,1 / 0,7 / 1,3 s)
  $$('.crow').forEach((r, k) => {{
    const t0 = {BEAT} * k;
    const p = r.querySelector('.cpas'), lab = r.querySelector('.clab');
    if (ACC !== 'mot') {{
      op(p, eo((t - t0) / 0.1));
      const sc = 0.35 + 0.65 * eb((t - t0) / 0.36);
      const rot = 14 * Math.sin(cl((t - t0) / 0.45) * Math.PI * 2) * (1 - cl((t - t0) / 0.45));
      p.style.transform = `scale(${{sc}}) rotate(${{rot}}deg)`;
    }} else {{ op(p, eo((t - t0 - 0.15) / 0.2)); p.style.transform = 'none'; }}
    if (ACC !== 'icone') {{
      op(lab, eo((t - t0) / 0.1)); lab.style.transform = `scale(${{1.9 - 0.9 * eb((t - t0) / 0.36)}})`;
    }} else {{ op(lab, eo((t - t0 - 0.15) / 0.2)); lab.style.transform = 'none'; }}
    const w0 = t0 + 0.16;
    r.querySelector('.chl').style.transform = `scaleX(${{eo((t - w0) / 0.24)}})`;
    const w = r.querySelector('.cw'); op(w, eo((t - w0) / 0.12)); w.style.transform = `translateX(${{-10 * (1 - eo((t - w0) / 0.25))}}px)`;
  }});
  // infos : la rubrique arrive en grand (temps 1 et demi), se range (temps 2 et demi), le mot tombe sur le temps 3
  for (let k = 0; k < 3; k++) {{
    const a = P[k + 1][0], s = $('#s' + (k + 1));
    const ic = s.querySelector('.hico'), lab = s.querySelector('.hlab'), hd = s.querySelector('.ihead');
    const t0 = a + 0.15, t1 = a + 0.9;   // la rubrique arrive pendant que la page entre (pas de page vide)
    // l'icône se range d'abord, le nom 0,1 s après (jamais sous l'icône encore grande), et tout est en place avant le surlignage du mot
    if (ACC === 'les2') {{ grand(ic, t, t0, t1 - 0.15, G1, CX, CY - 78); grand(lab, t, t0 + 0.06, t1 - 0.05, G2, CX, CY + 52, 0.17, true); }}
    else if (ACC === 'icone') {{ grand(ic, t, t0, t1, 3.4); op(lab, eo((t - t1 - 0.2) / 0.2)); }}
    else {{ grand(lab, t, t0, t1, 4.4); op(ic, eo((t - t1 - 0.2) / 0.2)); }}
    const w = s.querySelector('.iword'), tw = a + 2 * {BEAT};
    const lent = 1;
    const bx = w.querySelector('.iwbox'), hl = w.querySelector('.iwhl'), ls = [...w.querySelectorAll('.iwl')];
    if (EFF === 'pop') {{
      op(w, eo((t - tw) / 0.1)); bx.style.transform = `scale(${{(1.12 - 0.12 * eb((t - tw) / 0.38)) * lent}})`;
    }} else if (EFF === 'lettres') {{
      // les lettres montent une à une depuis la ligne de base
      op(w, t >= tw - 0.02 ? 1 : 0); bx.style.transform = `scale(${{lent}})`;
      ls.forEach((l, j) => {{ const p = eb((t - tw - 0.028 * j) / 0.34); l.style.transform = `translateY(${{125 * (1 - p)}}%)`; }});
    }} else {{
      // un surlignage balaie derrière le mot, comme sur la couverture
      op(w, t >= tw - 0.06 ? 1 : 0); const pu = cl((t - tw - 0.2) / 0.14); bx.style.transform = `scale(${{t < tw + 0.2 ? 1 : 1 + 0.03 * Math.sin(Math.PI * pu)}})`;
      hl.style.transform = `scaleX(${{eo((t - tw + 0.06) / 0.26)}})`;
      ls.forEach((l, j) => {{ const p = eo((t - tw - 0.012 * j) / 0.16); l.style.opacity = p; l.style.transform = `translateX(${{-8 * (1 - p)}}px)`; }});
    }}
    const ws = $$('.iw' + k), r0 = a + 1.45, step = Math.min(0.075, 1.25 / ws.length);
    ws.forEach((el, j) => {{ const p = eo((t - r0 - j * step) / 0.2); op(el, p); el.style.transform = `translateY(${{9 * (1 - p)}}px)`; }});
    op(s.querySelector('.ifoot'), eo((t - r0 - 0.5) / 0.4));
  }}
  const pr = $('#prog');
  op(pr, Math.min(eo((t - P[1][0] - 0.25) / 0.3), 1 - eo((t - P[3][1] + 0.14) / 0.12)));
  let cur = 0; for (let k = 1; k < 3; k++) if (t >= P[k + 1][0] + S / 2) cur = k;
  pr.style.color = FG[cur];
  if (DES) {{
    // le dessin avance très lentement pendant la page ; l'étiquette de la rubrique se pose dessus une fois rangée
    $$('.idin').forEach((d, k) => {{ const [a, b] = P[k + 1]; d.style.transform = `scale(${{1 + 0.035 * cl((t - a) / (b - a))}})`; }});
    $$('.ipil').forEach((d, k) => {{ const lab = $('#s' + (k + 1) + ' .hlab'), x = lab.offsetLeft + lab.offsetWidth; d.style.width = (x + 20) + 'px'; op(d, eo((t - P[k + 1][0] - 1.05) / 0.2)); }});
  }}
  $$('.pf').forEach((f, k) => {{ const [a, b] = P[k + 1]; f.style.transform = `scaleX(${{cl((t - a) / (b - a))}})`; }});
  const f0 = P[4][0];
  op($('#fbravo'), eo((t - f0 - 0.2) / 0.22)); $('#fbravo').style.transform = `scale(${{0.7 + 0.3 * eb((t - f0 - 0.2) / 0.32)}})`;
  $('#fhl').style.transform = `scaleX(${{eo((t - f0 - 0.4) / 0.26)}})`;
  op($('#fjour'), eo((t - f0 - 0.4) / 0.12));
  op($('#ffoot'), eo((t - f0 - 0.75) / 0.25));
  $$('.frub').forEach((r, k) => {{ const p = eo((t - f0 - 0.9 - 0.1 * k) / 0.22); op(r, p); r.style.transform = `translateY(${{8 * (1 - p)}}px)`; }});
  op($('#fsite'), eo((t - f0 - 1.2) / 0.25));
  // le clin d'œil : « Pas plus. » se surligne en bleu tout à la fin, sur un temps (25,8 s), avec une petite pulsation ; même police que le reste
  const pp = f0 + 1.8;
  $('#fpphl').style.transform = `scaleX(${{eo((t - pp) / 0.24)}})`;
  $('#fppt').style.color = t >= pp + 0.08 ? '{C[1][1]}' : 'inherit';
  const pu = Math.max(0, Math.min(1, (t - pp - 0.2) / 0.3));
  $('#fpp').style.transform = `scale(${{1 + 0.05 * Math.sin(Math.PI * pu)}})`;
}}
// mesurer les centres naturels avant toute animation
$$('.scene').forEach((s) => {{ s.style.display = 'block'; s.style.transform = 'none'; }});
$$('.ihead, .hico, .hlab').forEach(centre);
seek(0);
</script></body></html>''', sc, total


# ======================= son (fabriqué, aucune musique sous droits) =======================
from scipy.signal import butter, sosfilt, resample_poly, lfilter

SR = 48000
NOTES = {'C5': 523.25, 'E5': 659.25, 'G5': 783.99, 'C6': 1046.5, 'E6': 1318.5, 'G6': 1567.98, 'C7': 2093.0}


def _t(d):
    return np.arange(int(d * SR)) / SR


def _ma(x, n):
    return np.convolve(x, np.ones(n) / n, mode='same')


def _bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)


def pluck(f, d=0.9, dec=6.5):
    t = _t(d)
    env = np.minimum(1, t / 0.004) * np.exp(-t * dec)
    return env * (np.sin(2 * np.pi * f * t) + 0.32 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4) + 0.1 * np.sin(6 * np.pi * f * t))


def cloche(f, d=1.4):
    """Timbre de célesta : partiels harmoniques seulement (rien qui frotte avec les accords)."""
    t = _t(d)
    a = np.minimum(1, t / 0.002)
    return a * (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6)
                + 0.12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9) + 0.05 * np.sin(8 * np.pi * f * t) * np.exp(-t * 12))


def epiano(f, d, dec=1.5):
    t = _t(d + 0.25)
    sig = np.sin(2 * np.pi * f * t + 2.3 * np.exp(-t * 3.5) * np.sin(2 * np.pi * f * t)) + 0.12 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 14)
    env = (1 - np.exp(-t * 500)) * np.exp(-t * dec) * np.clip((d + 0.25 - t) / 0.25, 0, 1)
    return sig * env


def bass(f, d, dec=8, tenue=0.7):
    t = _t(d)
    sig = np.sin(2 * np.pi * f * t) + 0.65 * np.sin(4 * np.pi * f * t) + 0.4 * np.sin(6 * np.pi * f * t) + 0.18 * np.sin(8 * np.pi * f * t)
    env = np.minimum(1, t / 0.006) * (tenue + (1 - tenue) * np.exp(-t * dec)) * np.clip((d - t) / 0.04, 0, 1)
    return np.tanh(2.6 * sig * env) / np.tanh(2.6)     # saturation : la basse s'entend aussi dans les médiums


def kick(rng):
    t = _t(0.35)
    f = 48 + 95 * np.exp(-t * 32)
    corps = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * (1 - np.exp(-t * 900))
    attaque = _bp(rng.standard_normal(len(t)), 2000, 4500) * np.exp(-t * 220) * 0.9   # le « clic » audible sur un téléphone
    return corps + attaque


def clap(rng):
    t = _t(0.22)
    y = _bp(rng.standard_normal(len(t)), 900, 4000)
    env = np.zeros(len(t))
    for d0 in (0, 0.011, 0.022):
        env += np.where(t >= d0, np.exp(-(t - d0) * 280), 0) * 0.6
    env += np.where(t >= 0.03, np.exp(-(t - 0.03) * 20), 0) * 0.5
    return y * env * 2.2


def hat(rng):
    t = _t(0.06)
    x = rng.standard_normal(len(t))
    return (x - _ma(x, 3)) * np.exp(-t * 85) * 0.6


def toc(f=1250):
    """Petit coup sec quand un mot surligné tombe (bloc de bois)."""
    t = _t(0.09)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.01 * f * t)) * np.exp(-t * 55)


def whoosh(rng, d=0.34):
    t = _t(d)
    x = rng.standard_normal(len(t))
    y = _ma(x, 24) * 0.6 + _ma(x, 6) * 0.4 * (t / d)
    return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2


def thump():
    t = _t(0.22)
    f = 110 * np.exp(-t * 9) + 48
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16)


def tick(f):
    t = _t(0.03)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 180)


def _ir(seed, d=1.1):
    rng = np.random.default_rng(seed)
    t = _t(d)
    ir = rng.standard_normal(len(t)) * np.exp(-t * 4.5)
    return ir / np.sqrt(np.sum(ir ** 2))


def _conv(x, ir):
    n = len(x) + len(ir)
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]


def lufs(st):
    """Volume perçu (ITU BS.1770, filtre K, sans portillonnage : suffisant pour une vidéo courte et dense)."""
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
    z = sum(np.mean(lfilter(b2, a2, lfilter(b1, a1, c)) ** 2) for c in st)
    return -0.691 + 10 * np.log10(max(z, 1e-12))


def lufs_porte(st):
    """Volume intégré avec portillonnage (blocs de 400 ms, seuils −70 LUFS puis −10 LU), comme les plateformes."""
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
    k = [lfilter(b2, a2, lfilter(b1, a1, c)) ** 2 for c in st]
    n, h = int(0.4 * SR), int(0.1 * SR)
    z = np.array([sum(np.mean(c[i:i + n]) for c in k) for i in range(0, len(k[0]) - n, h)])
    l = -0.691 + 10 * np.log10(np.maximum(z, 1e-12))
    z = z[l > -70]; l = l[l > -70]
    if not len(z):
        return -70.0
    z = z[l > -0.691 + 10 * np.log10(z.mean()) - 10]
    return -0.691 + 10 * np.log10(z.mean())


def crete_vraie(st):
    return max(np.max(np.abs(resample_poly(c, 4, 1))) for c in st)


def son(sc, total, chemin, mode):
    n = int((total + 0.3) * SR)
    rng = np.random.default_rng(3)
    bus = {k: np.zeros(n) for k in ('drums', 'bass', 'keys', 'brill', 'fx', 'hatg', 'hatd')}

    def add(b, sig, t0, vol):
        i = int(round(t0 * SR))
        j = min(n, i + len(sig))
        if 0 <= i < n:
            bus[b][i:j] += vol * sig[:j - i]

    notes = ['C5', 'E5', 'G5']
    rows = [BEAT * k for k in range(3)]
    f0 = sc[4][0]

    if mode == 'sons':
        def fin_douce(x, ms=60):
            n2 = int(ms / 1000 * SR)
            x = x.copy(); x[-n2:] *= np.cos(np.linspace(0, np.pi / 2, n2)) ** 2
            return x
        def pop(f0=720, f1=480, d=0.4):
            t = _t(d)
            f = f1 + (f0 - f1) * np.exp(-t * 40)
            ph = 2 * np.pi * np.cumsum(f) / SR
            corps = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * np.exp(-t * 26)
            papier = _bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 120) * 0.35
            return fin_douce((corps + papier) * np.minimum(1, t / 0.002))
        def coup(d=0.5):
            t = _t(d)
            corps = np.sin(2 * np.pi * np.cumsum(95 + 70 * np.exp(-t * 30)) / SR) * np.exp(-t * 12)
            bois = (np.sin(2 * np.pi * 820 * t) + 0.5 * np.sin(2 * np.pi * 1650 * t)) * np.exp(-t * 38)
            grain = _bp(rng.standard_normal(len(t)), 300, 3000) * np.exp(-t * 60) * 0.6
            return fin_douce(0.8 * corps + 0.55 * bois + grain)
        def feutre(d=0.26):
            t = _t(d)
            x = _bp(rng.standard_normal(len(t)), 2500, 7000)
            env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 38 * t))
            return fin_douce(x * env, 30)
        def glisse(d=0.45):
            t = _t(d)
            x = rng.standard_normal(len(t))
            y = _bp(x, 400, 5000) * 0.7 + _ma(x, 30) * 0.5
            return fin_douce(y * (1 - np.exp(-t * 70)) * np.exp(-t * 6.5))
        for k in range(3):
            add('keys', pop(760 + 60 * k, 520 + 40 * k), rows[k], 0.42)          # une rubrique arrive sur la couverture
            add('fx', feutre(0.24), rows[k] + 0.16, 0.16)                        # son mot est surligné
            a = sc[k + 1][0]
            add('fx', glisse(), a, 0.55)                                         # on passe à l'info suivante
            add('keys', pop(640, 430), a + 0.3, 0.45)                            # la rubrique arrive en grand
            add('fx', feutre(), a + 2 * BEAT - 0.06, 0.2)                        # la bande passe derrière le mot
            add('drums', coup(), a + 2 * BEAT + 0.17, 0.5)                       # le mot est en place
        add('fx', glisse(), f0, 0.5)
        add('keys', pop(760, 520), f0 + 0.2, 0.45)
        add('fx', feutre(0.3), f0 + 0.4, 0.18)
        add('drums', coup(), f0 + 0.62, 0.5)
        L = Rr = bus['drums'] + bus['keys'] + bus['fx']
        st = [np.array(L, dtype=float), np.array(Rr, dtype=float)]
        m = max(np.max(np.abs(c)) for c in st)
        st = [c / m * 10 ** (-4 / 20) for c in st]                              # bruitages seuls : crête à −4 dB, pas de compression
        pcm = np.stack([(np.clip(c, -1, 1) * 32767).astype(np.int16) for c in st], axis=1)
        with wave.open(chemin, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes(pcm.tobytes())
        return
    if mode == 'musique':
        # couverture en do, chaque info la mineur → fa → sol, fin en do ; tout est calé sur la mesure
        mes = [(0.0, 'C')]
        for k in range(3):
            a, b = sc[k + 1]
            for m in range(int(round((b - a) / BAR))):
                mes.append((a + m * BAR, ['Am', 'F', 'G'][m] if m < 3 else 'G'))
        ACC = {'C': (65.41, (261.63, 329.63, 392.0, 523.25)), 'Am': (110.0, (261.63, 329.63, 440.0)),
               'F': (87.31, (261.63, 349.23, 440.0)), 'G': (98.0, (246.94, 293.66, 392.0))}
        for (m0, ch) in mes:
            fb, keys = ACC[ch]
            for bt in (0, 2, 2.5):
                add('drums', kick(rng), m0 + bt * BEAT, 0.36)
            for bt in (1, 3):
                add('brill', clap(rng), m0 + bt * BEAT, 0.5)
            for h in range(8):
                add('hatg' if h % 2 == 0 else 'hatd', hat(rng), m0 + h * BEAT / 2, 0.36 if h % 2 == 0 else 0.22)
            for (bt, d, ff) in ((0, 0.9, fb), (1.5, 0.4, fb), (2, 0.9, fb), (3.5, 0.4, fb * 1.5)):
                add('bass', bass(ff, d * BEAT), m0 + bt * BEAT, 0.26)
            for (bt, d) in ((0, 1.4), (1.5, 0.9), (3, 0.8)):
                for f in keys:
                    add('keys', epiano(f, d * BEAT), m0 + bt * BEAT, 0.17)
        # fin : un dernier temps, puis tout s'éteint doucement (rien de tenu à plat)
        add('drums', kick(rng), f0, 0.36)
        add('brill', clap(rng), f0 + BEAT, 0.3)
        add('bass', bass(65.41, 3.3, dec=1.1, tenue=0.0), f0, 0.3)
        for f in (261.63, 329.63, 392.0, 523.25):
            add('keys', epiano(f, 3.2, dec=1.05), f0, 0.17)
        for j, nm in enumerate(['C6', 'E6', 'G6', 'C7']):        # arpège de la marque, une octave plus haut
            add('keys', cloche(NOTES[nm], 3.0), f0 + 0.2 + 0.09 * j, 0.22)
        for k in range(3):
            add('keys', cloche(NOTES[notes[k]]), rows[k], 0.36)          # une note par rubrique, pile sur le temps
            add('brill', toc(), rows[k] + 0.16, 0.22)                    # le mot surligné tombe
            add('keys', cloche(NOTES[notes[k]]), sc[k + 1][0] + 0.3, 0.32)
            add('fx', whoosh(rng), sc[k + 1][0] - 0.05, 0.16)
        add('fx', whoosh(rng), f0 - 0.05, 0.12)
        # présence : +3 dB vers 3 kHz sur ce qui doit percer (piano, claps, charleston)
        for b in ('keys', 'brill', 'hatg', 'hatd'):
            bus[b] = bus[b] + 0.6 * _bp(bus[b], 2200, 4500)
        g = bus['drums'] + bus['bass'] + bus['fx'] + bus['brill']
        L = g + bus['keys'] + 0.24 * _conv(bus['keys'], _ir(11)) + 1.2 * bus['hatg'] + 0.8 * bus['hatd']
        Rr = g + bus['keys'] + 0.24 * _conv(bus['keys'], _ir(29)) + 0.8 * bus['hatg'] + 1.2 * bus['hatd']
        # graves de 60 à 120 Hz baissés d'environ 4 dB (ils ne passent pas sur un téléphone et mangent le volume)
        sos = butter(2, 120, btype='low', fs=SR, output='sos')
        L, Rr = L - 0.37 * sosfilt(sos, L), Rr - 0.37 * sosfilt(sos, Rr)
        fin_fondu = 0.5
    else:
        tt = np.arange(n) / SR
        accords = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (261.63, 329.63, 392.0)]
        nappe = np.zeros(n)
        for j, (a, b) in enumerate(sc):
            a0, b0 = max(0, a - 0.15), b + 0.25
            env = np.clip((tt - a0) / 0.35, 0, 1) * np.clip((b0 - tt) / 0.35, 0, 1)
            if j == 0:
                env = np.clip((b0 - tt) / 0.35, 0, 1) * np.clip(tt / 0.05, 0, 1)
            for f in accords[j]:
                for dt in (-0.6, 0.6):
                    nappe += env * (np.sin(2 * np.pi * (f + dt) * tt) + 0.25 * np.sin(4 * np.pi * (f + dt) * tt))
        bus['bass'] += 0.022 * nappe * (0.85 + 0.15 * np.sin(2 * np.pi * 0.5 * tt))
        for k in range(3):
            add('keys', pluck(NOTES[notes[k]]), rows[k], 0.32)
            a = sc[k + 1][0]
            add('fx', whoosh(rng), a - 0.05, 0.16)
            add('keys', pluck(NOTES[notes[k]], 0.7, 7), a + 0.3, 0.2)
            add('fx', thump(), a + 2 * BEAT, 0.34)
            add('keys', pluck(NOTES[notes[k]] / 2, 1.2, 4.5), a + 2 * BEAT, 0.2)
        t, k = sc[1][0], 0
        while t < sc[3][1] - 0.1:
            add('fx', tick(2400 if k % 2 == 0 else 1900), t, 0.045)
            t += BEAT; k += 1
        add('fx', whoosh(rng), f0 - 0.05, 0.14)
        for j, nm in enumerate(['C5', 'E5', 'G5', 'C6']):
            add('keys', pluck(NOTES[nm], 1.6, 3.2), f0 + 0.2 + 0.09 * j, 0.135)
        L = Rr = bus['bass'] + bus['keys'] + bus['fx']
        fin_fondu = 1.2

    st = [np.array(L, dtype=float), np.array(Rr, dtype=float)]
    fade = int(fin_fondu * SR)
    for c in st:
        c[-fade:] *= np.linspace(1, 0, fade) ** 1.5
    # volume : −14 LUFS visés, compression légère, crête vraie sous −1 dB
    m = max(np.max(np.abs(c)) for c in st)
    st = [np.tanh(1.3 * c / m) / np.tanh(1.3) for c in st]
    gain = 10 ** ((-14 - lufs(st)) / 20)
    st = [c * gain for c in st]
    cv = crete_vraie(st)
    if cv > 10 ** (-1.2 / 20):
        st = [c * 10 ** (-1.2 / 20) / cv for c in st]
    pcm = np.stack([(np.clip(c, -1, 1) * 32767).astype(np.int16) for c in st], axis=1)
    with wave.open(chemin, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ======================= ambiances sonores « naturelles » (10/12, à la demande de Simon) =======================
# Quatre thèmes, sans musique : papier, bois (marimba), kalimba, piano feutré.
# Mêmes repères que l'image : rubriques de la couverture (0 / 0,6 / 1,2 s), glissement de chaque scène,
# rubrique en grand (+0,3 s), surlignage du mot (+1,14 s → +1,4 s), mot en place (+1,37 s), fin.

def _fin(x, ms=60):
    n2 = min(len(x), int(ms / 1000 * SR))
    x = x.copy(); x[-n2:] *= np.cos(np.linspace(0, np.pi / 2, n2)) ** 2
    return x


def _modal(f, partiels, amps, decs, d, attaque_ms=2, maillet=0.0, rng=None):
    t = _t(d)
    s = np.zeros(len(t))
    for r, a, k in zip(partiels, amps, decs):
        s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k)
    s *= np.minimum(1, t / (attaque_ms / 1000))
    if maillet and rng is not None:
        m = _bp(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t * 400) * maillet
        s += m
    return _fin(s)


def marimba(f, rng, d=1.4):
    return _modal(f, (1, 3.93, 9.24), (1, 0.22, 0.06), (3.0, 11, 28), d, 1.5, 0.35, rng)


def kalimba(f, rng, d=1.6):
    t = _t(d)
    s = _modal(f, (1, 5.9, 11.4), (1, 0.18, 0.05), (2.4, 13, 30), d, 1.0, 0.0)
    buzz = _bp(rng.standard_normal(len(t)), 1500, 5000) * np.exp(-t * 300) * 0.12
    return _fin(s + buzz)


def piano_feutre(f, rng, d=2.6, dur=1.0):
    """Piano au feutre : partiels un peu inharmoniques, aigus atténués, deux cordes légèrement désaccordées."""
    t = _t(d)
    s = np.zeros(len(t))
    B = 0.0004
    for n in range(1, 9):
        fn = n * f * np.sqrt(1 + B * n * n)
        a = (1 / n ** 1.5) * np.exp(-0.45 * (n - 1))
        k = (1.1 + 0.55 * n) / dur
        for dt in (-0.5, 0.5):
            s += a * np.sin(2 * np.pi * (fn + dt) * t) * np.exp(-t * k)
    s *= np.minimum(1, t / 0.006)
    marteau = sosfilt(butter(2, 900, 'low', fs=SR, output='sos'), rng.standard_normal(len(t))) * np.exp(-t * 180) * 0.6
    return _fin(s * 0.5 + marteau)


def page_tournee(rng, d=0.42):
    """Une page qu'on tourne : souffle de papier irrégulier."""
    t = _t(d)
    x = _bp(rng.standard_normal(len(t)), 500, 6500)
    froiss = np.abs(_ma(rng.standard_normal(len(t)), 600)) * 25
    env = (1 - np.exp(-t * 45)) * np.exp(-t * 7) * (0.55 + np.clip(froiss, 0, 0.9))
    return _fin(_doux(x * env))


def tape(rng, grave=1.0, d=0.12):
    """Un doigt tape sur du papier."""
    t = _t(d)
    x = sosfilt(butter(2, [180, 1600], 'band', fs=SR, output='sos'), rng.standard_normal(len(t))) * np.exp(-t * 70)
    corps = np.sin(2 * np.pi * 170 * t) * np.exp(-t * 55) * 0.6 * grave
    toc_m = (np.sin(2 * np.pi * 950 * t) + 0.4 * np.sin(2 * np.pi * 1180 * t)) * np.exp(-t * 85) * 0.75
    return _fin(x * 1.4 + corps + toc_m, 25)


def feutre_trait(rng, d=0.26):
    """Un trait de feutre ou de crayon : frottement par petits coups."""
    t = _t(d)
    x = _bp(rng.standard_normal(len(t)), 2200, 7000)
    traits = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * (21 + 6 * rng.random()) * t))
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.6
    return _fin(_doux(x * traits * env), 30)


def souffle(rng, d=0.45, lo=250, hi=2600, vif=False):
    t = _t(d)
    x = _bp(rng.standard_normal(len(t)), lo, hi)
    env = (1 - np.exp(-t * 120)) * np.exp(-t * 9) if vif else np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    return _fin(x * env)


def _doux(x):
    x = x - 0.33 * _bp(x, 3200, 4500)
    return sosfilt(butter(2, 7500, 'low', fs=SR, output='sos'), x)


def shaker(rng, d=0.2):
    t = _t(d)
    x = _bp(rng.standard_normal(len(t)), 3500, 9000)
    env = (1 - np.exp(-t * 90)) * np.exp(-t * 16)
    return _fin(x * env)


def bloc(rng, f=620, d=0.25):
    return _modal(f, (1, 2.57, 4.1), (1, 0.35, 0.1), (32, 50, 70), d, 0.8, 0.25, rng)


def bulle(d=0.22):
    t = _t(d)
    f = 300 + 320 * (1 - np.exp(-t * 45))
    return _fin(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * np.minimum(1, t / 0.003))


def ambiance(sc, total, chemin, theme):
    n = int((total + 0.3) * SR)
    rng = np.random.default_rng(7)
    G, D = np.zeros(n), np.zeros(n)          # deux voies (stéréo)
    sec = np.zeros(n)                        # envoi vers la réverbération

    def add(sig, t0, vol, pan=0.0, pan2=None, rev=0.15):
        i = int(round(t0 * SR))
        j = min(n, i + len(sig))
        if i >= n:
            return
        x = vol * sig[:j - i]
        p = np.linspace(pan, pan if pan2 is None else pan2, len(x))
        th = (p + 1) * np.pi / 4
        G[i:j] += x * np.cos(th)
        D[i:j] += x * np.sin(th)
        sec[i:j] += x * rev

    rows = [BEAT * k for k in range(3)]
    f0 = sc[4][0]
    C4, E4, G4, C5, E5, G5, C6 = 261.63, 329.63, 392.0, 523.25, 659.25, 783.99, 1046.5

    # niveaux visés (dB RMS sur les 250 premières ms) : chaque type de son a sa place, quel que soit le thème
    NV = {'note': -17, 'glisse': -21, 'trait': -25, 'mot': -20, 'tape': -19, 'fin': -18}

    def put(sig, t0, cat, pan=0.0, pan2=None, rev=0.15, delta=0.0):
        w = sig[:int(0.25 * SR)]
        r = np.sqrt(np.mean(w ** 2)) + 1e-9
        add(sig, t0, 10 ** ((NV[cat] + delta) / 20) / r, pan, pan2, rev)

    for k in range(3):
        a = sc[k + 1][0]
        tw = a + 2 * BEAT
        pk = -0.2 + 0.2 * k
        if theme == 'papier':
            put(tape(rng), rows[k], 'tape', pk)
            put(feutre_trait(rng, 0.22), rows[k] + 0.16, 'trait', pk)
            put(page_tournee(rng), a, 'glisse', 0.7, -0.7)
            put(tape(rng, 0.6), a + 0.3, 'tape')
            put(feutre_trait(rng), tw - 0.06, 'trait')
            put(tape(rng, 1.4), tw + 0.17, 'mot')
        elif theme == 'bois':
            put(marimba((C5, E5, G5)[k], rng), rows[k], 'note', pk, rev=0.2)
            put(shaker(rng), rows[k] + 0.16, 'trait', delta=-3)
            put(souffle(rng, 0.42, 300, 3000, True), a, 'glisse', 0.7, -0.7)
            put(marimba((C5, E5, G5)[k], rng), a + 0.3, 'note', rev=0.25)
            put(shaker(rng, 0.26), tw - 0.06, 'trait')
            put(bloc(rng), tw + 0.17, 'mot')
        elif theme == 'kalimba':
            put(kalimba((C5, E5, G5)[k], rng), rows[k], 'note', pk, rev=0.25)
            put(souffle(rng, 0.25, 800, 4000), rows[k] + 0.16, 'trait', delta=-3)
            put(souffle(rng, 0.45, 300, 2600, True), a, 'glisse', 0.7, -0.7)
            put(kalimba((C5, E5, G5)[k], rng), a + 0.3, 'note', rev=0.3)
            put(souffle(rng, 0.28, 900, 4500), tw - 0.06, 'trait', delta=3)
            put(bulle(), tw + 0.17, 'mot', rev=0.2)
        else:  # piano feutré, une octave plus haut pour rester audible sur un téléphone
            put(piano_feutre((C5, E5, G5)[k], rng), rows[k], 'note', pk, rev=0.3)
            put(souffle(rng, 0.24, 800, 4000), rows[k] + 0.16, 'trait', pk, delta=-1)
            put(souffle(rng, 0.45, 250, 2000, True), a, 'glisse', 0.7, -0.7)
            put(piano_feutre((C5, E5, G5)[k], rng, 2.4, 0.9), a + 0.3, 'note', rev=0.35)
            put(souffle(rng, 0.26, 700, 3500), tw - 0.06, 'trait', delta=2)
            put(piano_feutre((C5, E5, G5)[k] * 1.5, rng, 1.2, 0.45), tw + 0.17, 'mot', rev=0.3, delta=-2)
    # fin
    if theme == 'papier':
        put(page_tournee(rng), f0, 'glisse', 0.7, -0.7); put(tape(rng), f0 + 0.2, 'tape')
        put(feutre_trait(rng, 0.3), f0 + 0.4, 'trait'); put(tape(rng, 1.4), f0 + 0.68, 'mot')
    elif theme == 'bois':
        put(souffle(rng, 0.42, 300, 3000, True), f0, 'glisse', 0.7, -0.7)
        for j, f in enumerate((C5, E5, G5, C6)):
            put(marimba(f, rng, 1.8), f0 + 0.2 + 0.11 * j, 'fin', -0.3 + 0.2 * j, rev=0.3, delta=-2)
    elif theme == 'kalimba':
        put(souffle(rng, 0.45, 300, 2600, True), f0, 'glisse', 0.7, -0.7)
        for j, f in enumerate((C5, E5, G5, C6)):
            put(kalimba(f, rng, 2.0), f0 + 0.2 + 0.11 * j, 'fin', -0.3 + 0.2 * j, rev=0.35, delta=-2)
        put(bulle(), f0 + 0.68, 'mot', delta=-3)
    else:
        put(souffle(rng, 0.45, 250, 2000, True), f0, 'glisse', 0.7, -0.7)
        for j, f in enumerate((C5, E5, G5, C6)):
            put(piano_feutre(f, rng, 3.2, 1.3), f0 + 0.2 + 0.13 * j, 'fin', -0.3 + 0.2 * j, rev=0.4, delta=-2)
    # réverbération de petite pièce (deux réponses différentes à gauche et à droite)
    dur_rev = {'papier': 0.35, 'bois': 0.6, 'kalimba': 0.8, 'piano': 1.0}[theme]
    G += _conv(sec, _ir(13, dur_rev)); D += _conv(sec, _ir(31, dur_rev))
    st = [G, D]
    fin = int((total - 0.2) * SR); fade = int(0.4 * SR)
    for c in st:
        c[fin - fade:fin] *= np.linspace(1, 0, fade) ** 1.5
        c[fin:] = 0
    l0 = lufs(st)
    if l0 < -25:                              # sons très brefs (papier) : on rapproche les crêtes du reste
        g = 10 ** ((-25 - l0) / 20)
        st = [np.tanh(g * c / 0.6) * 0.6 for c in st]
    m = max(np.max(np.abs(c)) for c in st)
    if m > 10 ** (-3 / 20):
        st = [c / m * 10 ** (-3 / 20) for c in st]
    pcm = np.stack([(np.clip(c, -1, 1) * 32767).astype(np.int16) for c in st], axis=1)
    with wave.open(chemin, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ======================= musique fournie (signature Suno, etc.) =======================
def lire_audio(chemin, af=None):
    """N'importe quel fichier audio → tableau (n, 2) en 48 kHz (af : filtre ffmpeg facultatif)."""
    cmd = ['ffmpeg', '-v', 'error', '-i', chemin] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    brut = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(brut, np.float32).reshape(-1, 2).astype(float)


def tempo_precis(x):
    """Tempo du morceau (bpm, au 1/20 près), cherché entre 90 et 110 : là où les attaques tombent le mieux sur une grille régulière."""
    from scipy.signal import stft
    m = x.mean(1); hop = 480; fr = SR / hop
    _, _, Z = stft(m, SR, nperseg=2048, noverlap=2048 - hop)
    M = np.log1p(100 * np.abs(Z))
    fl = np.r_[0, np.maximum(np.diff(M, axis=1), 0).sum(0)]
    fl = (fl - fl.mean()) / (fl.std() + 1e-9)
    dur = len(m) / SR; idx = np.arange(len(fl))
    def force(bpm):
        per = 60 / bpm
        return max(np.interp(np.arange(q, dur - 0.1, per) * fr, idx, fl).mean() for q in np.arange(0, per, 0.01))
    gros = max(np.arange(90, 110.01, 0.25), key=force)
    return round(float(max(np.arange(gros - 0.3, gros + 0.31, 0.05), key=force)), 2)


def lire_musique(chemin):
    """Lit la musique et la remet à 100 bpm si elle en est proche (92 à 108) : l'étirement garde la hauteur des notes."""
    x = lire_audio(chemin)
    bpm = tempo_precis(x); info = {'tempo_origine': bpm}
    if 92 <= bpm <= 108 and abs(bpm - 100) > 0.25:
        x = lire_audio(chemin, f'rubberband=tempo={100 / bpm:.5f}:transients=mixed:channels=together')
        info['etiree'] = f'×{100 / bpm:.4f}'
    elif not 92 <= bpm <= 108:
        info['alerte'] = 'tempo loin de 100 bpm : calage peu fiable'
    return x, info


def calage(x, sc):
    """Décalage (s) à donner à la musique pour que ses temps tombent sur ceux de la vidéo (100 bpm)
    et que ses changements de partie tombent sur les changements de scène.
    > 0 : la musique démarre plus tard ; < 0 : on saute le début de la musique."""
    from scipy.signal import stft
    m = x.mean(1); hop = 480; fr = SR / hop
    _, _, Z = stft(m, SR, nperseg=2048, noverlap=2048 - hop)
    M = np.log1p(100 * np.abs(Z))
    fl = np.r_[0, np.maximum(np.diff(M, axis=1), 0).sum(0)]
    fl = (fl - fl.mean()) / (fl.std() + 1e-9)
    F = lambda ts: np.interp(np.asarray(ts, float) * fr, np.arange(len(fl)), fl, left=0, right=0)
    dur = len(m) / SR
    total = sc[-1][1]
    # morceau court : on part du début ; morceau long (> 35 s) : on pose sa fin sur la fin de la vidéo (vraie fin, pas une coupe)
    an = 0.0 if dur <= 35 else total - 0.05 - dur
    t0, t1 = max(0, -an - 1.3), min(dur, -an + total + 1.3)
    ph = np.arange(0, BEAT, 0.005)
    o = t0 + ph[int(np.argmax([F(np.arange(t0 + q, t1, BEAT)).mean() for q in ph]))]   # un temps de la musique dans la zone utilisée
    cands = sorted({round(c, 3) for c in (-o + BEAT * k for k in range(int((an - 1.3 + o) // BEAT) - 1, int((an + 1.3 + o) // BEAT) + 2))
                    if abs(c - an) <= 1.3})
    ancres = [an]
    coupes = [a for a, _ in sc[1:]]
    e05 = np.array([np.sqrt(np.mean(m[int(q * SR):int((q + 0.5) * SR)] ** 2)) + 1e-9 for q in np.arange(0, dur - 0.5, 0.25)])
    db = 20 * np.log10(e05); haut = np.where(db > np.median(db) - 6)[0]
    fin_m = (haut[-1] + 1) * 0.25 if len(haut) else dur          # instant où la musique commence à s'éteindre
    mes = np.arange(BAR, coupes[-1] + 0.01, BAR)            # débuts de mesure de la vidéo (les coupes en font partie)
    def note(d):
        t = mes - d; t = t[(t > 0) & (t < dur)]
        loin = min(abs(d - an) for an in ancres)
        return (5 * F(t).mean() if len(t) else -9) + F([c - d for c in coupes]).mean() - 0.8 * loin - (6 if fin_m + d < coupes[-1] else 0)
    notes = sorted((note(c) for c in cands), reverse=True)
    d = max(cands, key=note)
    conf = 'faible' if len(notes) > 1 and notes[1] > 0 and notes[0] - notes[1] < 0.15 * notes[0] else 'bonne'
    return round(float(d), 3), {'confiance': conf, 'duree_musique_s': round(dur, 2),'phase_temps_musique': round(float(o % BEAT), 3),
                                'force_aux_coupes': [round(float(v), 1) for v in F([c - d for c in coupes])],
                                'candidats': {round(float(c), 2): round(float(note(c)), 1) for c in cands}}


def prolonger(x, i0, t, mesures):
    """Prolonge un morceau à tempo fixe : à `t` secondes de la vidéo (début de musique i0, en échantillons), on revient `mesures`
    mesures en arrière. Raccord ajusté à 30 ms près sur la ressemblance du son, fondu de 60 ms. Simon, 19/12."""
    s, J, m = i0 + int(t * SR), int(round(mesures * BAR * SR)), x.mean(1); w = int(0.12 * SR); ref = m[s - w:s + w]
    def ressemble(d):
        y = m[s - J + d - w:s - J + d + w]; return float(np.dot(ref, y)) / (1e-9 + np.linalg.norm(y))
    r = s - J + max(range(-int(0.03 * SR), int(0.03 * SR), 8), key=ressemble)
    n = int(0.06 * SR); u = np.linspace(0, np.pi / 2, n)[:, None]
    return np.concatenate([x[:s], x[s:s + n] * np.cos(u) + x[r:r + n] * np.sin(u), x[r + n:]])

def avec_musique(sc, total, chemin, musique, decalage=None, bruitages=None, niveau_bruitages=-9.0, boucle=None):
    """Pose la musique calée sur la vidéo (fondu propre à la fin), éventuellement avec de petits bruitages dessous."""
    x, tinfo = lire_musique(musique)
    infos = {}
    if decalage is None:   # calage décidé une fois pour toutes pour ce morceau (musiques/calages.json), sinon calcul automatique
        try:
            fixes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(musique)), 'calages.json')))
        except (OSError, ValueError):
            fixes = {}
        if os.path.basename(musique) in fixes:
            decalage = float(fixes[os.path.basename(musique)]); infos = {'confiance': 'fixée (calages.json)'}
    if decalage is None:
        decalage, infos = calage(x, sc)
    infos.update(tinfo)
    if boucle and decalage < 0:                              # morceau trop court pour la vidéo : on le prolonge (sinon on n'y touche pas)
        son = np.where(np.abs(x).max(1) > 10 ** (-40 / 20))[0][-1]; i1 = -int(round(decalage * SR))
        if son - i1 < int(total * SR): x = prolonger(x, i1, *boucle); infos['boucle'] = boucle
    n = int(round(total * SR)); out = np.zeros((n, 2)); i0 = int(round(decalage * SR))
    if i0 >= 0:
        seg = x[:max(0, n - i0)]; out[i0:i0 + len(seg)] = seg
    else:
        seg = x[-i0:-i0 + n]; out[:len(seg)] = seg
        k = int(0.01 * SR); out[:k] *= np.linspace(0, 1, k)[:, None]
    fin_m = (i0 + len(seg)) if i0 >= 0 else len(seg)          # là où le morceau s'arrête de lui-même dans la vidéo
    if fin_m < int((total - 0.05) * SR):                     # morceau plus court que la vidéo : jamais d'arrêt net
        f3 = min(int(0.3 * SR), fin_m)
        out[fin_m - f3:fin_m] *= (np.linspace(1, 0, f3) ** 1.5)[:, None]
    fin = int((total - 0.05) * SR); fade = int(0.8 * SR)
    if np.abs(out[fin:]).max() > 10 ** (-40 / 20):          # la musique dépasse : fondu terminé 0,05 s avant la fin
        out[fin - fade:fin] *= (np.linspace(1, 0, fade) ** 1.5)[:, None]
    out[fin:] = 0
    st = [out[:, 0].copy(), out[:, 1].copy()]
    lm = lufs_porte(st)
    if bruitages:
        tmp = chemin + '.bruitages.wav'
        ambiance(sc, total, tmp, bruitages)
        with wave.open(tmp) as w:
            b = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, 2) / 32768
        os.remove(tmp)
        b = np.pad(b, ((0, max(0, n - len(b))), (0, 0)))[:n]
        g = 10 ** ((lm + niveau_bruitages - lufs_porte([b[:, 0], b[:, 1]])) / 20)
        st = [st[0] + g * b[:, 0], st[1] + g * b[:, 1]]
    g = 10 ** ((-14 - lufs_porte(st)) / 20)                        # −14 LUFS, comme le reste du compte
    st = [c * g for c in st]
    Cc = 10 ** (-2.0 / 20); T = 0.7 * Cc                       # écrêtage doux au-dessus de 70 % du plafond seulement
    st = [np.sign(c) * np.where(np.abs(c) < T, np.abs(c), T + (Cc - T) * np.tanh((np.abs(c) - T) / (Cc - T))) for c in st]
    pcm = np.stack([(np.clip(c, -1, 1) * 32767).astype(np.int16) for c in st], axis=1)
    with wave.open(chemin, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    infos['decalage_s'] = decalage
    return infos


# ======================= images, puis assemblage =======================
async def images(html, total, dossier):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        await pg.set_content(html)
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(300)
        await pg.evaluate("""() => { document.querySelectorAll('.scene').forEach((s) => { s.style.display = 'block'; });
          document.querySelectorAll('.ifoot').forEach((f) => { const ph = f.previousElementSibling; let fs = 35;
            while (fs > 24 && (f.getBoundingClientRect().top - ph.getBoundingClientRect().bottom < 22 || ph.scrollWidth > ph.clientWidth + 1)) { fs -= 1; ph.style.fontSize = fs + 'px'; } }); }""")
        await pg.evaluate("CENT.clear(); $$('.scene').forEach((s) => { s.style.display = 'block'; s.style.transform = 'none'; }); $$('.ihead, .hico, .hlab').forEach((el) => { el.style.transform = 'none'; }); $$('.ihead, .hico, .hlab').forEach(centre)")
        n = int(math.ceil(total * FPS))
        for i in range(n):
            await pg.evaluate(f'seek({i / FPS:.4f})')
            await pg.screenshot(path=os.path.join(dossier, f'{i:05d}.jpg'), type='jpeg', quality=93)
        await b.close()
    return n


def fabriquer(chemin_json, sortie=None, accent='les2', mode_son='sons', effet='surligne', musique=None, decalage=None, aligne='centre', dessin=True):
    installer_polices()
    e = json.load(open(chemin_json))
    if dessin:
        import dessins
        e['dessins'] = dessins.charger(os.path.dirname(os.path.abspath(chemin_json)))   # None s'il en manque un : vidéo sans dessin
    html, sc, total = page(e, accent, effet, fixe=bool(musique), aligne=aligne)
    sortie = sortie or os.path.join(os.path.dirname(os.path.abspath(chemin_json)), f"{e['compte']}-reel.mp4")
    tmp = tempfile.mkdtemp(prefix='reel-')
    try:
        n = asyncio.run(images(html, total, tmp))
        cal = {}
        if musique:   # musique fournie ; --son papier/bois/kalimba/piano ajoute alors de petits bruitages dessous, --son aucun n'en met pas
            cal = avec_musique(sc, total, os.path.join(tmp, 'son.wav'), musique, decalage,
                               mode_son if mode_son in ('papier', 'bois', 'kalimba', 'piano') else None)
        elif mode_son in ('papier', 'bois', 'kalimba', 'piano'):
            ambiance(sc, total, os.path.join(tmp, 'son.wav'), mode_son)
        elif mode_son == 'aucun':
            with wave.open(os.path.join(tmp, 'son.wav'), 'wb') as w:
                w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(4 * int(total * SR)))
        else:
            son(sc, total, os.path.join(tmp, 'son.wav'), mode_son)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%05d.jpg'),
                        '-i', os.path.join(tmp, 'son.wav'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', sortie], check=True)
        from PIL import Image
        idx = [int(n * x) for x in (0.03, 0.1, 0.2, 0.33, 0.47, 0.62, 0.8, 0.97)]
        ims = [Image.open(os.path.join(tmp, f'{i:05d}.jpg')).resize((270, 480)) for i in idx]
        planche = Image.new('RGB', (270 * 8 + 70, 480), 'white')
        for j, im in enumerate(ims):
            planche.paste(im, (j * 280, 0))
        planche.save(sortie.replace('.mp4', '-controle.jpg'), quality=88)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return sortie, total, sc, cal


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('edition')
    ap.add_argument('sortie', nargs='?')
    ap.add_argument('--accent', default='les2', choices=['mot', 'icone', 'les2'])
    ap.add_argument('--son', default='aucun', choices=['sons', 'papier', 'bois', 'kalimba', 'piano', 'musique', 'design', 'aucun'])
    ap.add_argument('--musique', default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'musiques', 'essai-3.mp3'),
                    help='fichier audio à poser sur la vidéo (calé automatiquement sur les temps et les scènes) ; par défaut la musique choisie par Simon')
    ap.add_argument('--sans-musique', action='store_true', help='ne pas poser de musique')
    ap.add_argument('--decalage', type=float, help='forcer le décalage de la musique, en secondes')
    ap.add_argument('--marge', type=int, default=L, help="marge gauche en px CSS (1 px CSS = 2 px vidéo) ; 60 (120 px) pour Instagram et TikTok depuis le 17/12 (Simon : texte trop collé à gauche sur les deux)")
    ap.add_argument('--aligne', default='gauche', choices=['centre', 'phrase', 'gauche'], help='alignement du texte des pages d\'info')
    ap.add_argument('--effet', default='surligne', choices=['pop', 'lettres', 'surligne'])
    ap.add_argument('--sans-dessin', action='store_true', help='ignorer les dessins de l\'édition')
    a = ap.parse_args()
    L = a.marge   # marge gauche de toute la vidéo (variable globale du module)
    if a.sans_musique or not os.path.exists(a.musique or ''):
        a.musique = None
    s, total, sc, cal = fabriquer(a.edition, a.sortie, a.accent, a.son, a.effet, a.musique, a.decalage, a.aligne, not a.sans_dessin)
    print(json.dumps({'video': s, 'duree_s': round(total, 2), 'scenes': [[round(x, 2), round(y, 2)] for x, y in sc], 'musique': cal}, ensure_ascii=False))
