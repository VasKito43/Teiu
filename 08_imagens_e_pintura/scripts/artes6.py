"""Pinturas do Teiu: 1 a 5 sao as opcoes; 6 e a atual, Couro + Bote. Uso: python3 artes6.py 6  -> tubo_6.png (242 x 1178 mm), aleta_6.png, p_6.png (previa)"""
import sys, json
from lib6 import *
from scipy.spatial import Voronoi
from shapely.geometry import Polygon, box

def anel_logos(A, a, b, lu=64, le=None):
    """anel branco com a UTFPR na frente e atras e o emblema da Slipspace nos lados"""
    anel_branco(A, a, b); m = (a + b) / 2; le = le or (b - a) - 5
    for u in (0, C / 2): A.logo('utfpr', u, m, lu)
    for u in (-C / 4, C / 4): A.logo('emb', u, m, le)
def slip(A, m, comp):                                   # nome da equipe, lido de baixo para cima, na frente e atras
    for u in (0, C / 2): A.logo('slip', u, m, comp, 90)

# 1 ---------------------------------------------------------------- COURO: a pele do teiu sobe da cauda e se desfaz em escamas
def v1():
    A = Arte(); rng = np.random.default_rng(4); r = ruido_per(rng, 6, (1, 4), (50, 140)); f = lambda u, s: (s - 815 - 32 * r(u, s)) / 165
    dissolve(A, f, 730, 1004, 8); A.anel(1002, L, PRE); pintas(A, 840, 1131, 3, 40, onde=lambda u, s: np.clip(f(u, s) * 2.6 - 1.75, 0, 1))
    g = lambda u, s: (92 - s - 10 * r(u, s)) / 70                                    # bico escuro
    dissolve(A, g, 34, 118, 9); A.anel(0, 36, PRE)
    anel_logos(A, 274, 318); slip(A, 500, 318)
    def fin(F, k):                                                                    # o couro continua nas aletas
        rg = np.random.default_rng(6); d = skia.Path()
        for a in range(34):
            for b in range(33):
                x, y = a * 3.36, b * 2.91 + 1.68 * (a % 2) * .87; q = np.clip(.42 + .95 * np.sin(2 * np.pi * (x - .30 * y) / 34 + .7 * np.sin(y / 13)) + rg.normal(0, .22), .02, .97)
                if rg.random() < q and x - .725 * y > 4: d.addPoly([skia.Point(float(m), float(n)) for m, n in escama(1.34) + (x, y)], True)
        F.path(d, pt(BRA))
    return A.pronto(), aleta(PRE, fin)

# 2 ---------------------------------------------------------------- FERA: o foguete e o proprio teiu, com a cara na coifa e o dorso listrado
def v2():
    A = Arte(); G = lambda g: np.radians(g) * 38.5; esp = lambda P: np.stack([C / 2 - np.asarray(P)[:, 0], np.asarray(P)[:, 1]], 1)      # espelho: mesma cara do outro lado
    def dois(P, paint): A.path(P, paint); A.path(esp(P), paint)
    larg = lambda s: 38.5 / raio(s)                                                  # a coifa afina: compensa a largura do desenho
    # placas da cabeca (celulas laranja com vaos pretos)
    rng = np.random.default_rng(12); pts = []
    for s in np.arange(6, 262, 15.0):
        n = max(3, int(round(raio(s) * np.pi * 1.15 / 15)))
        for k in range(n): pts.append((G(-90 + (k + .5 + .5 * (int(s / 15) % 2)) / n * 150 - 2) + rng.normal(0, 1.2) * larg(s), s + rng.normal(0, 2.0)))
    pts = np.array(pts); P = np.vstack([pts, np.stack([-C / 2 - pts[:, 0], pts[:, 1]], 1), [(-400, -300), (400, -300), (0, 900), (-400, 900), (400, 900)]]); V = Voronoi(P)
    lab_sup = np.array([(200, 22), (178, 9), (150, 3), (118, 1), (84, 4), (56, 9), (30, 20)]); lab_inf = np.array([(200, 22), (176, 33), (148, 43), (116, 48), (84, 47), (56, 41), (30, 20)])
    cv = lambda q: suave([(G(b), a) for a, b in q], 200); sup, inf = cv(lab_sup), cv(lab_inf)
    from shapely.ops import unary_union
    boca = Polygon(np.vstack([sup, inf[::-1]])).buffer(0)
    for i in range(len(pts)):
        reg = V.regions[V.point_region[i]]
        if -1 in reg or not reg: continue
        q = Polygon(V.vertices[reg]); u, s = pts[i]; g = np.degrees(u / 38.5)
        esc_ = np.clip((-8 - g) / 60, 0, 1) * np.clip((268 - s) / 70, 0, 1) * np.clip((s - 2) / 22, .4, 1); gap = .55 + 2.3 * esc_
        if g > 0 or s > 246 or (s > 196 and g > -12 - (s - 196) * .55): continue
        dois(np.array(q.buffer(.6).exterior.coords), pt(PRE)); m = q.buffer(-gap - 1.5).buffer(1.5)
        if m.geom_type == 'Polygon' and not m.is_empty: dois(np.array(m.exterior.coords), pt(LAR if rng.random() > .20 * esc_ + .02 else BRA))
    # boca
    M = np.vstack([sup, inf[::-1]]); dois(M, pt(PRE, w=6.5)); dois(M, pt('#4A060A'))
    ling = lambda q: suave([(G(b), a) for a, b in q], 60); Lg, *_ = fita(ling([(196, 24), (160, 27), (120, 26), (84, 25), (58, 24)]), [(0, 3), (.4, 7.5), (.8, 7), (1, 3.5)]); dois(Lg, pt(VER))
    def dentes(cur, lado, n, alt):
        l = np.r_[0, np.cumsum(np.hypot(*np.diff(cur, axis=0).T))]; l /= l[-1]
        for k in range(n):
            a, b = .07 + .86 * k / n, .07 + .86 * (k + .92) / n; pa, pb = [np.array([np.interp(x, l, cur[:, j]) for j in (0, 1)]) for x in (a, b)]; m = (pa + pb) / 2; h = alt * (.55 + .45 * np.sin(np.pi * (k + .5) / n)); e = larg(m[1])
            ponta = np.array([m[0] + lado * h * e, m[1] + 2.0]); q = np.array([pa - (lado * 1.0 * e, 0), pa * .45 + ponta * .55 + (0, -.9), ponta, pb * .45 + ponta * .55 + (0, .9), pb - (lado * 1.0 * e, 0)]); dois(q, pt(BRA))
    dentes(sup, 1, 15, 8.2); dentes(inf, -1, 14, 7.0); dois(M, pt(PRE, w=1.8))
    # olho e narina
    def oval(g, s, a, b, rot=0): t = np.linspace(0, 2 * np.pi, 60, endpoint=False); x, y = a * np.cos(t), b * np.sin(t); c_, s_ = np.cos(rot), np.sin(rot); return np.stack([G(g) + (x * c_ - y * s_) * larg(s), s + x * s_ + y * c_], 1)
    ge, se = -31, 168; dois(oval(ge, se, 14.5, 17.5, .25), pt(PRE)); dois(oval(ge, se, 11, 12.8, .25), pt('#FFC21A')); dois(oval(ge, se, 6.6, 8.6, .25), pt(PRE)); dois(oval(ge - 5, se - 4.5, 2.4, 2.6), pt('#FFFFFF'))
    dois(np.array([(G(-62), 146), (G(-34), 146), (G(-10), 158), (G(-8), 163), (G(-32), 156), (G(-58), 160)]), pt(PRE))       # sobrancelha
    dois(oval(-30, 44, 2.6, 4.2, .5), pt(PRE))
    # listras do dorso: grossas nas costas (lado esquerdo) e em ponta na direcao da barriga
    pi_ = skia.Path(); rng = np.random.default_rng(7); ss = 272.0; k = 0; S2 = []
    while ss < 1118:
        al = (47 + 5 * (k % 2) + rng.uniform(-3, 3)) * (1 if k % 3 else .84); e = 10.5 + rng.uniform(-1, 1.5); n = 90; x = np.linspace(-1, 1, n); w = e * (1 - np.abs(x) ** 1.35) ** .8; j = np.convolve(rng.normal(0, 1, n + 8), np.ones(5) / 5, 'same')[4:-4] * 1.4 * (1 - np.abs(x)); q = -16 * np.abs(x) ** 1.6
        S2.append(np.vstack([np.stack([-C / 4 + x * al, ss + q - w + j], 1), np.stack([-C / 4 + x * al, ss + q + w + j * .4], 1)[::-1]])); ss += 41.5; k += 1
    for q in S2: A.path(q, pt(PRE))
    uni = unary_union([Polygon(q).buffer(0) for q in S2]).buffer(-2.0); rg2 = np.random.default_rng(3); dd = skia.Path()
    from shapely.prepared import prep; from shapely.geometry import Point; pu = prep(uni)
    for u, s, p in grade(255, 1131, 72):
        uu = (u + C / 4 + C / 2) % C - C / 2 - C / 4
        if pu.contains(Point(uu, s)) and rg2.random() < .72: dd.addPoly([skia.Point(float(a), float(b)) for a, b in escama(p * .37 * rg2.uniform(.8, 1.05)) + (uu, s)], True)
    A.path(dd, pt(BRA)); A.anel(1128, L, PRE)
    for u in (13, C / 2 - 13): A.logo('slip', u, 520, 276, 90)
    for u in (10, C / 2 - 10):                                                    # placa da UTFPR
        rr = lambda e: skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(u - 35 - e, 926 - e, u + 35 + e, 962 + e), 5 + e, 5 + e)); A.path(rr(1.8), pt(PRE)); A.path(rr(0), pt(BRA)); A.logo('utfpr', u, 944, 60)
    def fin(F, k):
        rg = np.random.default_rng(5)
        for i, y in enumerate((-2, 21, 44, 67)):
            x = np.linspace(-5, 118, 60); w = 5.2 + np.convolve(rg.normal(0, 1, 68), np.ones(5) / 5, 'same')[4:-4] * 1.2; m = y + 7 * np.sin(x / 38 + i); q = np.vstack([np.stack([x, m - w], 1), np.stack([x, m + w], 1)[::-1]]); F.path(q, pt(PRE)); pu = prep(Polygon(q).buffer(-1.7)); d = skia.Path()
            for a in range(60):
                for b in range(8):
                    X, Y = a * 3.3 + 1.6 * (b % 2) - 40, y - 10 + b * 2.9
                    if pu.contains(Point(X, Y)) and rg.random() < .7: d.addPoly([skia.Point(float(p), float(q_)) for p, q_ in escama(1.2) + (X, Y)], True)
            F.path(d, pt(BRA))
        F.path(np.array([(60, 86), (130, 90), (130, 130), (60, 130)]), pt(PRE))
    return A.pronto(), aleta(LAR, fin)

# 3 ---------------------------------------------------------------- GARRAS: quatro rasgos na pintura mostram o couro por baixo
def v3():
    A = Arte(); B = Arte(fundo=PRE); pintas(B, 250, 720, 5, 34, viva=.10); couro = B.sf.makeImageSnapshot()
    rng = np.random.default_rng(9)
    def rasgo(u0, s0, du, ds, w, seed):
        rg = np.random.default_rng(seed); n = 420; t = np.linspace(0, 1, n); x = u0 + du * t + 7 * np.sin(np.pi * t); y = s0 + ds * t; q = np.stack([x, y], 1); T_ = np.gradient(q, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); N = np.stack([-T_[:, 1], T_[:, 0]], 1)
        env = w * (np.clip(t / .16, 0, 1) ** .75) * np.clip((1 - t) / .62, 0, 1) ** .8
        def jag(am):                                                                  # borda rasgada em dentes irregulares
            z = np.zeros(n); i = 0
            while i < n: m = rg.integers(16, 70); h = rg.uniform(.1, 1) ** 1.6 * am; e = min(i + m, n); z[i:e] = h * np.linspace(0, 1, m)[:e - i]; i = e
            return z
        a, b = env * (1 + jag(.30) - .1), env * (1 + jag(.30) - .1); lip = np.clip(env / w * 4, 0, 1)
        P = lambda e1, e2: np.vstack([q + N * (a + e1 * lip)[:, None], (q - N * (b + e2 * lip)[:, None])[::-1]])
        return P(0, 0), P(1.0 + jag(2.6), 1.0 + jag(2.6))
    cort = [rasgo(-62, 300, 62, 300, 7.0, 1), rasgo(-34, 268, 66, 395, 9.6, 2), rasgo(-4, 262, 66, 405, 9.6, 3), rasgo(28, 292, 62, 320, 7.4, 4)]
    for sh in (0, C / 2):                                                             # o mesmo golpe atras
        for m, lab in cort:
            o = np.array([sh, 0]); A.path(lab + o + (1.6, 2.4), pt('#7A2E00', 150)); A.path(lab + o, pt('#FFE9D2')); A.path(lab + o, pt('#B5520A', w=.35)); p = cam(m + o)
            for k in (-1, 0, 1):
                A.c.save(); A.c.translate(k * C, 0); A.c.clipPath(p, True); A.c.translate(-k * C, 0); A.c.drawImageRect(couro, skia.Rect.MakeLTRB(-C / 2, 0, C / 2, L)); A.c.restore()
            A.path(m + o, pt('#000000', 200, w=.9))
    anel_logos(A, 942, 984, 62); slip(A, 824, 200); A.anel(1128, L, PRE); A.anel(0, 30, PRE)
    def fin(F, k):
        for i, (x, l) in enumerate(((36, 40), (54, 56), (72, 50))): P, *_ = fita([(x + 22, 92 - 6 * i), (x + 12, 70 - 3 * i), (x - 2, 92 - l - 14)], [(0, .2), (.25, 3.4), (.6, 2.6), (1, .1)]); F.path(P, pt(LAR))
    return A.pronto(), aleta(PRE, fin)

# 4 ---------------------------------------------------------------- MISSAO: visual limpo, nome TEIU grande e brasao do teiu no estilo do emblema da Slipspace
def letras(A, u, s, alt, esp, h, borda, bw):
    """TEIU com o mesmo traco do nome da Slipspace; le de baixo para cima; (u, s) = centro"""
    a, e = alt, esp; m = e / 2; x = 0; tr = []
    def add(P): tr.append(np.array(P, float))
    lw = a * .80
    add([(x, m), (x + lw, m)]); add([(x + lw / 2, m), (x + lw / 2, a - m)]); x += lw + e * 1.15                                 # T
    lw = a * .70; arc = lambda cx, cy, r, g0, g1: [(cx + r * np.cos(np.radians(g)), cy + r * np.sin(np.radians(g))) for g in np.linspace(g0, g1, 14)]
    rr = a * .24; add([(x + lw, m)] + arc(x + m + rr, m + rr, rr, 270, 180) + arc(x + m + rr, a - m - rr, rr, 180, 90) + [(x + lw, a - m)]); add([(x + m, a / 2), (x + lw * .94, a / 2)]); x += lw + e * 1.15          # E
    add([(x + m, m), (x + m, a - m)]); x += e + e * 1.15                                                                         # I
    lw = a * .80; rr = a * .34; add([(x + m, m)] + arc(x + m + rr, a - m - rr, rr, 180, 90) + arc(x + lw - m - rr, a - m - rr, rr, 90, 0) + [(x + lw - m, m)]); xa = x + lw / 2; ac = np.array([(xa - 3.5, -6.0), (xa + 8.5, -14.0)]); x += lw     # U com acento
    def des(w, hh):
        p = pt(hh, w=w); p.setStrokeCap(skia.Paint.kButt_Cap if w == e else skia.Paint.kSquare_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
        for P in tr: Q = np.stack([u + P[:, 1] - a / 2, s - (P[:, 0] - x / 2)], 1); A.path(cam(Q, False), p)
    p = pt(borda, w=e + 2 * bw); p.setStrokeCap(skia.Paint.kButt_Cap)
    for P in tr:                                                                      # contorno: traco mais largo com as pontas esticadas
        d0, d1 = P[0] - P[1], P[-1] - P[-2]; Q = np.vstack([P[0] + d0 / np.linalg.norm(d0) * bw, P, P[-1] + d1 / np.linalg.norm(d1) * bw]); A.path(cam(np.stack([u + Q[:, 1] - a / 2, s - (Q[:, 0] - x / 2)], 1), False), p)
    des(e, h)
    for w, hh, z in ((7.5 + 2 * bw, borda, bw), (7.5, h, 0)): v = (ac[1] - ac[0]) / np.linalg.norm(ac[1] - ac[0]); Q = np.vstack([ac[0] - v * z, ac[1] + v * z]); p = pt(hh, w=w); p.setStrokeCap(skia.Paint.kButt_Cap); A.path(cam(np.stack([u + Q[:, 1] - a / 2, s - (Q[:, 0] - x / 2)], 1), False), p)
    return x
def brasao(A, u, s, r):
    """teiu visto de cima, com o rabo acompanhando o anel; desenhado num circulo de raio 30"""
    k = r / 30; o = np.array([u, s]); t = np.linspace(0, 2 * np.pi, 120, endpoint=False); ci = lambda q: np.stack([q * np.cos(t), q * np.sin(t)], 1); d = lambda P, h, w=None: A.path(np.asarray(P) * k + o, pt(h, w=w and w * k))
    d(ci(30), PRE); d(ci(27), TEAL); d(ci(24), '#FFFFFF')
    corpo = [(-2.5, -13), (-3.4, -8), (-1.8, -2), (.2, 4), (-1.6, 10), (-5.5, 15.5), (-3.5, 19.8), (4, 20.2), (13, 16.2), (18.8, 8.5), (20.3, -1), (17.6, -9.5)]
    P, q, l, N = fita(corpo, [(0, 2.5), (.05, 2.9), (.12, 4.0), (.2, 4.5), (.28, 3.7), (.36, 2.9), (.5, 2.2), (.75, 1.3), (1, .15)], 500)
    def perna(pts, dedos, ang):
        F, *_ = fita(pts, [(0, 1.9), (.5, 1.5), (1, 1.0)], 80); d(F, PRE); p = np.array(pts[-1], float)
        for g in dedos: v = np.array([np.sin(np.radians(ang + g)), -np.cos(np.radians(ang + g))]); F, *_ = fita([p, p + v * 2.2, p + v * 4.3], [(0, .75), (.6, .55), (1, .08)], 20); d(F, PRE)
        d(np.stack([p[0] + 1.35 * np.cos(t), p[1] + 1.35 * np.sin(t)], 1), PRE)
    ds = (-62, -30, 0, 30, 62)
    perna([(-3.5, -7), (-9, -4.5), (-12.6, -9.5)], ds, -12); perna([(-2, -6.5), (4.5, -5), (8.2, -11)], ds, 14); perna([(0, 4), (-7.5, 2), (-11.5, 7.6)], ds, 195); perna([(1, 4.5), (7.5, 2.5), (10.3, 8.6)], ds, 165)
    d(P, PRE)
    cab = suave([(-2.6, -22.6), (-.9, -21.3), (.6, -17.8), (.4, -14.2), (-.3, -12), (-4.7, -12), (-5.6, -14.4), (-5.6, -17.8), (-4.3, -21.3)], 120, True); d(cab, PRE)
    for a in np.r_[np.arange(.055, .34, .043), np.arange(.38, .93, .047)]:            # faixas claras
        i = int(a * 499); w = np.linalg.norm(P[i] - q[i]) * .80; n = N[i]; T_ = np.array([n[1], -n[0]]); g = .62 if a < .36 else .5; x = np.linspace(-1, 1, 9)
        for sg in ((-1, 0), (0, 1)) if a < .36 else ((-1, 1),): m = np.linspace(sg[0], sg[1], 7); of = (.45 if sg[0] == -1 and a < .36 else 0); e1 = q[i] + np.outer(m * w, n) + np.outer(-g * (1 - .3 * m * m) + of, T_); e2 = q[i] + np.outer(m * w, n) + np.outer(g * (1 - .3 * m * m) + of, T_); d(np.vstack([e1, e2[::-1]]), '#FFFFFF')
    for x in (-4.4, -.8): d(np.stack([x + .62 * np.cos(t), -16.9 + .75 * np.sin(t)], 1), TEAL)
    F, *_ = fita([(-2.6, -22), (-2.4, -23.6)], [(0, .3), (1, .3)], 8)
def v4():
    A = Arte(); A.anel(0, 52, PRE); A.anel(55, 58, PRE)
    for u in (-C / 4, C / 4): A.path(np.array([(u - 5, 262), (u + 5, 262), (u + 5, 992), (u - 5, 992)]), pt(BRA)); A.path(np.array([(u - 7.4, 262), (u - 6, 262), (u - 6, 992), (u - 7.4, 992)]), pt(PRE)); A.path(np.array([(u + 6, 262), (u + 7.4, 262), (u + 7.4, 992), (u + 6, 992)]), pt(PRE))
    A.anel(236, 262, BRA); A.anel(233, 236, PRE); A.anel(262, 265, PRE)
    for u in (0, C / 2): brasao(A, u, 316, 36); letras(A, u + 6, 512, 50, 11.5, BRA, PRE, 2.4)
    A.anel(690, 710, PRE); A.anel(684, 687, PRE); A.anel(713, 716, PRE)
    slip(A, 846, 226); A.anel(992, 1000, BRA); A.anel(989, 992, PRE); A.anel(1000, 1003, PRE); A.anel(1120, L, PRE)
    def fin(F, k):
        F.c.drawPath(cam([(0, 0), (65.3, 90.1), (109.7, 93.9), (108.9, 0)]), pt(PRE, w=7)); F.c.drawRect(skia.Rect.MakeLTRB(-5, -5, 120, 7), pt(PRE))
        if k == 0: F.logo('utfpr', 76, 40, 58, 90)
        else: F.logo('emb', 72, 41, 54, 90, True)
    return A.pronto(), aleta(BRA, fin)

# 5 ---------------------------------------------------------------- BOTE: so a cabeca do teiu, grande, com o pescoco virando escamas
def bote(A):
    """pescoco em escamas, desenhado em A; devolve a funcao que cola a cabeca (da foto) por cima, na frente e atras"""
    rng = np.random.default_rng(14); r = ruido_per(rng, 6, (1, 4), (40, 120)); KP = .60; PSI = np.radians(7)
    J = json.load(open(os.path.join(AQUI, 'cabeca4.json'))); cab = Image.open(os.path.join(AQUI, 'cabeca4.png')).convert('RGBA'); K = J['K']; PIV = np.array([255., 152.]); P0 = np.array([-4., 434.])
    e1 = np.array([np.sin(PSI), -np.cos(PSI)]); e2 = np.array([np.cos(PSI), np.sin(PSI)]); foto = lambda x, y: P0 + e1 * (x - PIV[0]) * KP + e2 * (y - PIV[1]) * KP
    for sh in (0, C / 2):
        def f(u, s):
            x = (u - sh - 2 + 5 * r(u, s) + C / 2) % C - C / 2; la = np.interp(s, [405, 440, 480, 540, 660], [34, 42, 45, 38, 12]); return np.clip((la - abs(x)) / 20, 0, 1.2) * np.clip((672 - s + 30 * r(u, s)) / 150, 0, 1.2) * np.clip((s - 405) / 25, 0, 1)
        dissolve(A, f, 405, 700, 6); P, *_ = fita([foto(275, 150), foto(250, 152), foto(225, 151), foto(205, 150)], [(0, 14), (.35, 18), (.7, 18), (1, 12)]); A.path(P + (sh, 0), pt(PRE))
        pintas(A, 425, 620, 11 + int(sh > 0), 34, onde=lambda u, s: np.clip(f(u, s) * 2.6 - 1.75, 0, 1), viva=.1)
    def cabeca(im):
        M = np.array([e1, e2]) / KP; Am = M / R * K
        for sh in (-C / 2, 0, C / 2):
            o = np.array([-C / 2 - sh, 0]) - P0; b = (M @ o + PIV - np.array([J['X0'], J['Y0']])) * K; im.alpha_composite(cab.transform((W, H), Image.AFFINE, (Am[0, 0], Am[0, 1], b[0], Am[1, 0], Am[1, 1], b[1]), Image.BICUBIC))
        return im
    return cabeca
def v5():
    A = Arte(); cab = bote(A); A.anel(1128, L, PRE); anel_logos(A, 728, 772); slip(A, 890, 206)
    return A.pronto(cab), aleta(PRE, lambda F, k: F.logo('emb', 71, 40, 52, 90, k == 1))

# 6 ---------------------------------------------------------------- COURO + BOTE: a pele sobe da cauda e abre em volta do nome; cabeca e logos do Bote (sem o emblema nas aletas)
def v6():
    A = Arte(); rng = np.random.default_rng(4); r = ruido_per(rng, 6, (1, 4), (50, 140)); r2 = ruido_per(np.random.default_rng(2), 6, (2, 6), (40, 90))
    def f(u, s):
        a = abs((u + C / 4) % (C / 2) - C / 4) + 2.5 * r2(u, s); k = np.clip((a - 19) / 34, 0, 1); k = k * k * (3 - 2 * k)          # a = distancia do eixo do nome; k = 0 em cima dele, 1 nos lados
        return (s - (1000 - 175 * k) - 24 * k * r(u, s)) / (52 + 100 * k)
    dissolve(A, f, 760, 1070, 8); A.anel(1066, L, PRE); pintas(A, 860, 1131, 3, 40, onde=lambda u, s: np.clip(f(u, s) * 2.6 - 1.75, 0, 1))
    g = lambda u, s: (92 - s - 10 * r(u, s)) / 70; dissolve(A, g, 34, 118, 9); A.anel(0, 36, PRE)
    cab = bote(A); anel_logos(A, 728, 772); slip(A, 890, 206)
    def fin(F, k):
        rg = np.random.default_rng(6); d = skia.Path()
        for a in range(34):
            for b in range(33):
                x, y = a * 3.36, b * 2.91 + 1.68 * (a % 2) * .87; q = np.clip(.42 + .95 * np.sin(2 * np.pi * (x - .30 * y) / 34 + .7 * np.sin(y / 13)) + rg.normal(0, .22), .02, .97)
                if rg.random() < q and x - .725 * y > 4: d.addPoly([skia.Point(float(m), float(n)) for m, n in escama(1.34) + (x, y)], True)
        F.path(d, pt(BRA))                                                            # sem logo nas aletas (decisao de 25/12)
    return A.pronto(cab), aleta(PRE, fin)

for a in sys.argv[1:]:
    t, f = globals()['v' + a](); t.save(f'tubo_{a}.png', compress_level=2); f.save(f'aleta_{a}.png', compress_level=2); previa(t).save(f'p_{a}.png')
    q = np.asarray(t.resize((484, 2356), Image.BOX)).astype(int); q = q[: 2 * 1178]; o = (abs(q - np.array([246, 119, 10])).sum(2) < 60); rr = np.array([raio((i + .5) / 2) for i in range(q.shape[0])]); print(a, 'laranja %.0f%% do corpo' % (100 * (o.mean(1) * rr).sum() / rr.sum()))
