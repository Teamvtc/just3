"""JUST 3 · Reel vertical (prototype).

Fabrique une courte vidéo 9:16 (1080 × 1920, 30 images/s, avec son) à partir d'une édition :
    python3 moteur/reel.py editions/AAAA-MM-JJ/actu.json [sortie.mp4]
Écrit par défaut editions/AAAA-MM-JJ/actu-reel.mp4, et actu-reel-controle.jpg (8 images réparties sur toute la durée).

Principe : une page HTML contient toutes les scènes ; une fonction seek(t) place chaque élément
à l'instant t. Chrome photographie la page image par image, numpy fabrique le son, ffmpeg assemble.
Le texte est celui des slides (la phrase, sans le détail), avec la typographie de fr().
"""
import asyncio, json, math, os, re, shutil, subprocess, sys, tempfile, wave
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from just3 import (C, AN, CAP, HBG, HINK, NB, NNB, LAB, TRIM, HLP, GRAIN, COMPTES, W, H, L, R, TOP,
                   fit, fr, icon, logo_hdr, date_longue, installer_polices)

FPS = 30
BOTR = 730          # bas de la zone utile : la légende des Reels couvre plus de bas d'écran que TikTok
T_COVER, T_FIN, T_SLIDE = 2.2, 3.0, 0.38   # secondes
Y_WORD = TOP + 118  # position fixe du mot géant sur les 3 scènes (comme sur le carrousel)


def duree_info(phrase):
    """Temps de lecture : entrée 0,7 s, 4,3 mots par seconde, 0,2 s de plus par nombre, 0,4 s de marge."""
    n = len(phrase.split())
    nombres = len(re.findall(r'\d[\d  ,.]*', phrase))
    return max(4.4, 0.7 + n / 4.3 + 0.2 * nombres + 0.4)


def plan(e):
    t, out = T_COVER, [(0.0, T_COVER)]
    for i in e['infos']:
        d = duree_info(i['s'])
        out.append((t, t + d)); t += d
    out.append((t, t + T_FIN))
    return out, t + T_FIN


def mots(texte, cls):
    """Une phrase (déjà passée par fr) en mots animables ; les espaces insécables restent dans le mot."""
    return ' '.join(f'<span class="{cls}" style="display: inline-block; opacity: 0">{p}</span>' for p in texte.split(' '))


def page(e):
    a = COMPTES[e['compte']]
    infos = e['infos']
    size_cover = min(fit(i['word'], (R - L) - 62 - 14 - 28, 100) for i in infos)
    size_word = int(min(fit(i['word'], R - L, 160) for i in infos) * 0.96)

    rows = '\n'.join(f'''<div class="crow" style="display: flex; align-items: center; gap: 14px">
<div class="cpas" style="width: 62px; height: 62px; border-radius: 50%; background: {C[k][0]}; display: flex; align-items: center; justify-content: center; flex: none; opacity: 0">{icon(i["ic"], 35, C[k][1], 2.2)}</div>
<div style="position: relative; padding: {HLP[0]}em 14px {HLP[1]}em; color: {C[k][1]}">
<div class="chl" style="position: absolute; inset: 0; background: {C[k][0]}; transform-origin: left center; transform: scaleX(0)"></div>
<div class="cw" style="position: relative; {TRIM}; opacity: 0">{i['word']}</div></div>
</div>''' for k, i in enumerate(infos))
    cover = f'''<div class="scene" id="s0" style="background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP}px; display: flex; justify-content: space-between; align-items: center">
{logo_hdr(a['suffixe'], 32)}<div style="{LAB}; font-size: 13px">{date_longue(e['date'])}</div></div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 66}px; font-family: 'Inter Display', Inter, sans-serif; font-size: 34px; font-weight: 700; letter-spacing: -0.015em">3 infos. Pas plus.</div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 150}px; bottom: {H - BOTR}px; display: flex; flex-direction: column; justify-content: center">
<div style="font-family: {AN}; font-size: {size_cover}px; line-height: 1.08; text-transform: uppercase; display: flex; flex-direction: column; gap: 22px">{rows}</div></div>
{GRAIN}</div>'''

    scenes = []
    for k, i in enumerate(infos):
        bg, fg = C[k]
        hico = f'<div style="width: 58px; height: 58px; border-radius: 50%; background: color-mix(in srgb, {fg} 13%, transparent); display: flex; align-items: center; justify-content: center">{icon(i["ic"], 36, fg, 2)}</div>'
        y_txt = Y_WORD + round(size_word * CAP) + 36
        scenes.append(f'''<div class="scene" id="s{k + 1}" style="background: {bg}; color: {fg}; text-align: center">
<div class="ihead" style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 26}px; height: 58px; display: flex; justify-content: center; align-items: center; gap: 12px; opacity: 0">{hico}<div style="{LAB}; font-size: 15px">{i['rub']}</div></div>
<div class="iword" style="position: absolute; left: {L}px; right: {W - R}px; top: {Y_WORD}px; font-family: {AN}; font-size: {size_word}px; text-transform: uppercase; {TRIM}; opacity: 0">{i['word']}</div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {y_txt}px; font-family: 'Inter Display', Inter, sans-serif; font-size: 35px; font-weight: 700; line-height: 1.17; letter-spacing: -0.015em; text-wrap: balance">{mots(fr(i['s']), 'iw' + str(k))}</div>
<div class="ifoot" style="position: absolute; left: {L}px; right: {W - R}px; bottom: {H - BOTR}px; opacity: 0">
<div style="height: 1px; background: {fg}; opacity: 0.22; margin: 0 60px 14px"></div>
<div style="font-size: 13px; font-weight: 600"><span style="letter-spacing: 0.08em; font-weight: 700">SOURCES</span>{NB}{NB}{fr(i['src'])}</div></div>
{GRAIN}</div>''')

    fin = f'''<div class="scene" id="s4" style="background: {HBG}; color: {HINK}">
<div style="position: absolute; left: {L}px; top: {TOP}px">{logo_hdr(a['suffixe'], 32)}</div>
<div style="position: absolute; left: {L}px; right: {W - R}px; top: {TOP + 60}px; bottom: {H - BOTR}px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center">
<div id="fbravo" style="font-family: {AN}; font-size: 38px; line-height: 1; letter-spacing: 0.08em; text-transform: uppercase; opacity: 0">Bravo{NNB}!</div>
<div style="position: relative; margin-top: 20px; font-family: {AN}; font-size: 78px; text-transform: uppercase; white-space: nowrap; color: {C[1][1]}; padding: {HLP[0]}em 14px {HLP[1]}em">
<div id="fhl" style="position: absolute; inset: 0; background: {C[1][0]}; transform-origin: left center; transform: scaleX(0)"></div>
<div id="fjour" style="position: relative; {TRIM}; opacity: 0">Tu es à jour</div></div>
<div id="fcar" style="margin-top: 34px; font-size: 21px; font-weight: 600; line-height: 1.35; opacity: 0">Le détail et les sources<br>dans le carrousel du jour</div>
<div id="ffoot" style="margin-top: 58px; opacity: 0"><div style="font-size: 23px; font-weight: 700">Demain, 3 autres. Pas plus.</div>
<div style="font-family: 'Inter Display', Inter, sans-serif; font-size: 30px; font-weight: 700; margin-top: 10px; letter-spacing: -0.01em">{a['compte']}</div></div>
</div>
{GRAIN}</div>'''

    sc, total = plan(e)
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
<div id="prog" style="position: absolute; z-index: 10; left: {L + 40}px; right: {W - R + 40}px; top: {TOP}px; display: flex; gap: 8px; opacity: 0">{prog}</div>
</div>
<script>
const P = {json.dumps(sc)};
const S = {T_SLIDE};
const cl = (x) => Math.max(0, Math.min(1, x));
const eo = (x) => 1 - Math.pow(1 - cl(x), 3);
const eb = (x) => {{ x = cl(x); const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }};
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const FG = {json.dumps([c[1] for c in C])};
const op = (el, v) => {{ el.style.opacity = v; }};
function seek(t) {{
  // glissement entre scènes, comme un balayage de carrousel
  for (let n = 0; n < 5; n++) {{
    const s = $('#s' + n), a = P[n][0];
    let x = n > 0 ? 1 - eo((t - a) / S) : 0;
    if (n < 4 && t >= P[n + 1][0]) x = -0.28 * eo((t - P[n + 1][0]) / S);
    const vis = (n === 0 || t >= a) && (n === 4 || t < P[n + 1][0] + S);
    s.style.display = vis ? 'block' : 'none';
    s.style.transform = `translateX(${{x * 100}}%)`;
    s.style.zIndex = n;
  }}
  // couverture : logo, date et accroche dès la première image ; les 3 mots à 0,1, 0,5 et 0,9 s
  $$('.crow').forEach((r, k) => {{
    const t0 = 0.1 + 0.4 * k;
    const p = r.querySelector('.cpas'); op(p, eo((t - t0) / 0.15)); p.style.transform = `scale(${{0.6 + 0.4 * eb((t - t0) / 0.3)}})`;
    r.querySelector('.chl').style.transform = `scaleX(${{eo((t - t0) / 0.24)}})`;
    const w = r.querySelector('.cw'); op(w, eo((t - t0) / 0.12)); w.style.transform = `translateX(${{-10 * (1 - eo((t - t0) / 0.25))}}px)`;
  }});
  // infos
  for (let k = 0; k < 3; k++) {{
    const a = P[k + 1][0], s = $('#s' + (k + 1));
    const h = s.querySelector('.ihead'); op(h, eo((t - a - 0.22) / 0.25)); h.style.transform = `translateY(${{-12 * (1 - eo((t - a - 0.22) / 0.3))}}px)`;
    const w = s.querySelector('.iword'); op(w, eo((t - a - 0.3) / 0.18)); w.style.transform = `scale(${{1.22 - 0.22 * eb((t - a - 0.3) / 0.38)}})`;
    const ws = $$('.iw' + k), r0 = a + 0.62, step = Math.min(0.075, 1.25 / ws.length);
    ws.forEach((el, j) => {{ const p = eo((t - r0 - j * step) / 0.2); op(el, p); el.style.transform = `translateY(${{9 * (1 - p)}}px)`; }});
    op(s.querySelector('.ifoot'), eo((t - r0 - ws.length * step - 0.1) / 0.35));
  }}
  // barre de progression : une part par info, aux couleurs de la scène (changement à mi-glissement)
  const pr = $('#prog');
  op(pr, Math.min(eo((t - P[1][0] - 0.25) / 0.3), 1 - eo((t - P[3][1]) / 0.25)));
  let cur = 0; for (let k = 1; k < 3; k++) if (t >= P[k + 1][0] + S / 2) cur = k;
  pr.style.color = FG[cur];
  $$('.pf').forEach((f, k) => {{ const [a, b] = P[k + 1]; f.style.transform = `scaleX(${{cl((t - a) / (b - a))}})`; }});
  // fin : tout est affiché avant la dernière seconde
  const f0 = P[4][0];
  op($('#fbravo'), eo((t - f0 - 0.2) / 0.22)); $('#fbravo').style.transform = `scale(${{0.7 + 0.3 * eb((t - f0 - 0.2) / 0.32)}})`;
  $('#fhl').style.transform = `scaleX(${{eo((t - f0 - 0.4) / 0.26)}})`;
  op($('#fjour'), eo((t - f0 - 0.4) / 0.12));
  op($('#fcar'), eo((t - f0 - 0.7) / 0.25));
  op($('#ffoot'), eo((t - f0 - 0.85) / 0.25));
}}
seek(0);
</script></body></html>''', sc, total


# ======================= son (fabriqué, aucune musique sous droits) =======================
SR = 44100
NOTES = {'C4': 261.63, 'E4': 329.63, 'G4': 392.0, 'C5': 523.25, 'E5': 659.25, 'G5': 783.99, 'C6': 1046.5}


def son(sc, total, chemin):
    n = int((total + 0.3) * SR)
    out = np.zeros(n)
    tt = np.arange(n) / SR

    def add(sig, t0, vol):
        i = int(t0 * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            out[i:j] += vol * sig[:j - i]

    def pluck(f, d=0.9, dec=6.5):
        t = np.arange(int(d * SR)) / SR
        env = np.minimum(1, t / 0.004) * np.exp(-t * dec)
        return env * (np.sin(2 * np.pi * f * t) + 0.32 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4) + 0.1 * np.sin(6 * np.pi * f * t))

    def whoosh(d=0.32):
        rng = np.random.default_rng(3)
        t = np.arange(int(d * SR)) / SR
        x = rng.standard_normal(len(t))
        y = np.convolve(x, np.ones(24) / 24, mode='same') * 0.6 + np.convolve(x, np.ones(6) / 6, mode='same') * 0.4 * (t / d)
        return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2

    def tick(f=2200, d=0.03):
        t = np.arange(int(d * SR)) / SR
        return np.sin(2 * np.pi * f * t) * np.exp(-t * 180)

    def thump(d=0.22):
        t = np.arange(int(d * SR)) / SR
        f = 110 * np.exp(-t * 9) + 48
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16)

    # nappe douce : une harmonie par scène (do, do, la mineur, fa, puis sol)
    accords = [(261.63, 329.63, 392.0), (261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    nappe = np.zeros(n)
    for j, (a, b) in enumerate(sc):
        a0, b0 = max(0, a - 0.15), b + 0.25
        env = np.clip((tt - a0) / 0.35, 0, 1) * np.clip((b0 - tt) / 0.35, 0, 1)
        if j == 0:
            env = np.clip((b0 - tt) / 0.35, 0, 1) * np.clip(tt / 0.05, 0, 1)   # présente dès le début
        for f in accords[j]:
            for dt in (-0.6, 0.6):
                nappe += env * (np.sin(2 * np.pi * (f + dt) * tt) + 0.25 * np.sin(4 * np.pi * (f + dt) * tt))
    out += 0.022 * nappe * (0.85 + 0.15 * np.sin(2 * np.pi * 0.5 * tt))

    notes = ['C5', 'E5', 'G5']
    for k in range(3):                                    # couverture : une note par mot
        add(pluck(NOTES[notes[k]]), 0.1 + 0.4 * k, 0.32)
    t, k = sc[1][0], 0                                    # tic-tac très discret pendant les infos
    while t < sc[3][1] - 0.1:
        add(tick(2400 if k % 2 == 0 else 1900), t, 0.045)
        t += 0.5; k += 1
    for k in range(3):                                    # chaque info : glissement + mot géant
        a = sc[k + 1][0]
        add(whoosh(), a - 0.05, 0.16)
        add(thump(), a + 0.3, 0.34)
        add(pluck(NOTES[notes[k]] / 2, 1.2, 4.5), a + 0.3, 0.2)
    f0 = sc[4][0]                                         # fin : arpège montant, plus doux
    add(whoosh(), f0 - 0.05, 0.14)
    for j, nm in enumerate(['C5', 'E5', 'G5', 'C6']):
        add(pluck(NOTES[nm], 1.6, 3.2), f0 + 0.2 + 0.09 * j, 0.135)
    fade = int(0.25 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    out = out / max(1e-9, np.max(np.abs(out)))
    out = np.tanh(2.4 * out) / np.tanh(2.4) * 0.78       # compression douce, crête sous −2 dB
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    with wave.open(chemin, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.repeat(pcm[:, None], 2, axis=1).tobytes())


# ======================= images, puis assemblage =======================
async def images(html, total, dossier):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        await pg.set_content(html)
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(300)
        n = int(math.ceil(total * FPS))
        for i in range(n):
            await pg.evaluate(f'seek({i / FPS:.4f})')
            await pg.screenshot(path=os.path.join(dossier, f'{i:05d}.jpg'), type='jpeg', quality=93)
        await b.close()
    return n


def fabriquer(chemin_json, sortie=None):
    installer_polices()
    e = json.load(open(chemin_json))
    html, sc, total = page(e)
    sortie = sortie or os.path.join(os.path.dirname(os.path.abspath(chemin_json)), f"{e['compte']}-reel.mp4")
    tmp = tempfile.mkdtemp(prefix='reel-')
    try:
        n = asyncio.run(images(html, total, tmp))
        son(sc, total, os.path.join(tmp, 'son.wav'))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%05d.jpg'),
                        '-i', os.path.join(tmp, 'son.wav'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', sortie], check=True)
        from PIL import Image
        idx = [int(n * x) for x in (0.04, 0.1, 0.2, 0.33, 0.47, 0.62, 0.8, 0.97)]
        ims = [Image.open(os.path.join(tmp, f'{i:05d}.jpg')).resize((270, 480)) for i in idx]
        planche = Image.new('RGB', (270 * 8 + 70, 480), 'white')
        for j, im in enumerate(ims):
            planche.paste(im, (j * 280, 0))
        planche.save(sortie.replace('.mp4', '-controle.jpg'), quality=88)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return sortie, total, sc


if __name__ == '__main__':
    s, total, sc = fabriquer(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps({'video': s, 'duree_s': round(total, 2), 'scenes': [[round(a, 2), round(b, 2)] for a, b in sc]}, ensure_ascii=False))
