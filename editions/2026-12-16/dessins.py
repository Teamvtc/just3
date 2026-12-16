"""Dessins de l'édition du 16/12/2026."""
from dessins import *
import random


def serveurs(n):
    # salle de serveurs la nuit, un gros cadenas fermé devant
    q = P['r']; random.seed(5)
    b = R(0, 150, 540, 26, q['ink'], 0, 'opacity=".75"')
    def baie(x):
        o = R(x, 28, 62, 124, q['ink'], 5)
        for i in range(7):
            y = 37 + i * 16
            o += R(x + 7, y, 48, 10, '#5B1A3C', 2.5)
            if x in (235, 303) and y > 76:   # caché par le cadenas
                continue
            v = x + 27 if x == 303 else x
            o += C(v + 14, y + 5, 2.2, random.choice(['#FFC93C', '#8CCBF2', '#FFE9F2']))
            o += C(v + 21, y + 5, 2.2, random.choice(['#8CCBF2', '#FFE9F2', '#D9739F']))
        return o
    b += ''.join(baie(x) for x in (167, 235, 303, 371))
    b += L('M271 92V70A29 29 0 0 1 329 70V92', '#FFE9F2', 11)
    b += R(252, 88, 96, 70, '#FFC93C', 11) + C(300, 117, 9, q['ink']) + D('M295 119H305L308 140H292Z', q['ink'])
    return svg('r', b, n)


def station(n):
    # une voiture à l'arrêt devant une pompe à essence, au bord de la route
    q = P['b']; k = q['ink']
    b = D('M-60 122Q110 92 280 110T600 96V176H-60Z', '#9CCBA6') + D('M-60 140Q200 124 600 136V176H-60Z', '#7FB58A') + R(0, 152, 540, 24, '#3F5566')
    b += L('M-40 165H10M50 165H100M140 165H190M230 165H280M320 165H370M410 165H460M500 165H550M590 165H640', '#fff', 3)
    car = D('M-74 -18Q-76 -36 -56 -39L-38 -41Q-20 -66 4 -66H24Q44 -66 58 -41Q78 -38 78 -18Z', '#E2364C')
    car += D('M-26 -41Q-13 -58 2 -58H8V-41Z', '#EFF8FF') + D('M14 -41V-58H24Q36 -58 46 -41Z', '#EFF8FF')
    car += R(-76, -24, 156, 12, '#B5202F', 5) + C(-70, -29, 4, '#FFC93C')
    car += ''.join(C(x, -11, 15, k) + C(x, -11, 6.5, '#D6EEFF') for x in (-42, 46))
    b += G(car, 246, 156, 1.0)
    p = R(-25, -84, 50, 84, '#fff', 6) + R(-25, -84, 50, 12, q['mid'], 6) + R(-17, -64, 34, 22, k, 3) + R(-30, -5, 60, 8, k, 3)
    p += L('M25 -18H33Q42 -18 42 -28V-52L30 -60', k, 4.5) + R(24, -66, 12, 12, k, 3)
    b += G(p, 380, 149, 1.0)
    return svg('b', b, n)


def loutre(n):
    # une loutre qui nage, la tête hors de l'eau, dans une rivière au soleil levant
    q = P['j']; br, cl, k = '#7A4E2D', '#E9CFA6', '#33241A'
    b = C(394, 98, 23, '#FFC93C') + C(394, 98, 35, '#FFC93C', 'opacity=".25"')
    b += D('M-60 92Q60 64 230 94T600 78V176H-60Z', '#A9BF52') + D('M-60 108Q160 94 330 108T600 98V176H-60Z', '#8FA63A')
    b += R(0, 118, 540, 58, '#4FA9CF') + R(0, 118, 540, 9, '#8CCDE6', 0, 'opacity=".7"')
    # corps et queue au ras de l'eau
    b += D('M150 148Q170 124 192 148Z', br) + D('M186 148Q224 102 272 148Z', br)
    # tête
    t = C(-28, -18, 5.5, br) + C(28, -18, 5.5, br) + D('M-34 14V4Q-40 -31 0 -32Q40 -31 34 4V14Z', br)
    t += f'<ellipse cx="0" cy="-6" rx="21" ry="12" fill="{cl}"/>' + f'<ellipse cx="0" cy="-13" rx="7.5" ry="4.5" fill="{k}"/>'
    t += C(-18, -20, 3, k) + C(18, -20, 3, k) + L('M0 -8V-4M-6 -2Q-3 1 0 -4Q3 1 6 -2', k, 1.8)
    t += L('M-20 -6L-42 -10M-20 -2L-42 -1M20 -6L42 -10M20 -2L42 -1', k, 1.5)
    b += G(t, 300, 137, 1.25)
    # roseaux
    for x, h in ((486, 48), (502, 62), (518, 42), (84, 40), (98, 52)):
        b += L(f'M{x} 160V{152-h}', '#5F7326', 3.5) + R(x - 4, 152 - h - 8, 8, 22, '#7A4E2D', 4)
    b += R(0, 143, 540, 33, '#4FA9CF')   # l'eau passe devant
    b += L('M244 148q14 -7 28 0t28 0t28 0t28 0M138 149q10 -5 20 0t20 0M40 160q12 -5 24 0t24 0M430 158q12 -5 24 0t24 0M200 166q12 -5 24 0t24 0', '#fff', 2.8)
    return svg('j', b, n)
