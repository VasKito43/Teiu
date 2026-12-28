"""Ferramentas das 5 pinturas do Teiu. Tubo aberto em mm: u = arco (0 = frente, + para a direita de quem olha), s = estacao a partir da ponta (0 a 1178)."""
import sys, os, numpy as np, skia
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQUI, '..', '..', '01_estrutura', 'scripts', 'py')]      # teiu.py: medidas da estrutura
import teiu as T
Image.MAX_IMAGE_PIXELS = None
D = 77.0; C = np.pi * D; L = 1178.0; R = 10.0; W, H = round(C * R), round(L * R)
LAR, PRE, BRA, TEAL, VER = '#F6770A', '#0E0E10', '#F5F3EC', '#00D6C2', '#C8161D'
UP = os.path.join(AQUI, '..', 'logos') + os.sep
LOGOS = dict(slip=UP + 'slipspace_nome.png', utfpr=UP + 'utfpr.png', emb=UP + 'slipspace_emblema.png')
_c = {}
def raio(s): return float(T.r_ogiva(s)) if s < 250 else (38.5 if s < 1128 else float(T.r_cauda(min(s, 1178))))
def cor(h, a=255): h = h.lstrip('#'); return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16), a)
def pt(h, a=255, w=None):
    p = skia.Paint(AntiAlias=True, Color=cor(h, a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def cam(P, fecha=True):
    p = skia.Path(); P = np.asarray(P, float); p.addPoly([skia.Point(float(a), float(b)) for a, b in P], fecha); return p
def suave(P, n=300, fecha=False):
    from scipy.interpolate import CubicSpline, PchipInterpolator
    P = np.asarray(P, float); P = np.vstack([P, P[:1]]) if fecha else P
    t = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T) ** .6)]; return CubicSpline(t, P, bc_type='periodic' if fecha else 'not-a-knot')(np.linspace(0, t[-1], n))
def fita(P, ws, n=300):
    """faixa de largura variavel em volta da curva P"""
    from scipy.interpolate import PchipInterpolator
    q = suave(P, n) if len(P) > 2 else np.linspace(P[0], P[-1], n); l = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; l /= l[-1]; t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); N = np.stack([-t[:, 1], t[:, 0]], 1)
    w = PchipInterpolator([a for a, _ in ws], [b for _, b in ws])(l)[:, None]; return np.vstack([q + N * w, (q - N * w)[::-1]]), q, l, N
class Arte:
    def __init__(s, w=C, h=L, u0=C / 2, fundo=LAR, wrap=True):
        s.w, s.h, s.u0, s.wrap = w, h, u0, wrap; s.sf = skia.Surface(round(w * R), round(h * R)); s.c = s.sf.getCanvas(); s.c.clear(cor(fundo)); s.c.scale(R, R); s.c.translate(u0, 0); s.cola = []
    def path(s, p, paint):
        if not isinstance(p, skia.Path): p = cam(p)
        for k in ((-1, 0, 1) if s.wrap else (0,)): s.c.save(); s.c.translate(k * C, 0); s.c.drawPath(p, paint); s.c.restore()
    def anel(s, a, b, h): s.c.drawRect(skia.Rect.MakeLTRB(-s.u0 - 1, a, s.w, b), pt(h))
    def logo(s, nome, u, st, larg, rot=0, esp=False):
        """larg = tamanho do lado comprido em mm; rot em graus (90 = le de baixo para cima)"""
        s.cola.append((nome, u, st, larg, rot, esp))
    def pronto(s, antes=None):                              # antes(im): cola imagens por cima do desenho e por baixo das logos
        im = Image.fromarray(s.sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
        if antes: im = antes(im.convert('RGBA')).convert('RGB')
        for nome, u, st, larg, rot, esp in s.cola:
            if nome not in _c: _c[nome] = Image.open(LOGOS[nome]).convert('RGBA')
            g = _c[nome]; k = larg * R / g.width; g = g.resize((round(g.width * k), round(g.height * k)), Image.LANCZOS)
            if nome == 'emb':
                q = g.width; f = skia.Surface(q, q); f.getCanvas().clear(0); f.getCanvas().drawCircle(q / 2, q / 2, q * .465, pt('#FFFFFF')); b = Image.fromarray(f.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); b.alpha_composite(g); g = b
            if rot: g = g.rotate(rot, expand=True, resample=Image.BICUBIC)
            if esp: g = g.transpose(Image.FLIP_TOP_BOTTOM)
            for d in ((-1, 0, 1) if s.wrap else (0,)):
                x, y = round((u + s.u0 + d * C) * R - g.width / 2), round(st * R - g.height / 2)
                if x < im.width and x + g.width > 0: im.paste(g, (x, y), g)
        return im
# ---------------------------------------------------------------- couro do teiu
def ruido_per(rng, n=7, fu=(1, 6), ls=(25, 90)):
    k = rng.integers(fu[0], fu[1] + 1, n); l = rng.uniform(*ls, n); f = rng.uniform(0, 2 * np.pi, n); sg = rng.choice([-1, 1], n)
    return lambda u, s: sum(np.sin(2 * np.pi * (k[i] * u / C + sg[i] * s / l[i]) + f[i]) for i in range(n)) / np.sqrt(n / 2) / 2
def grade(s0, s1, n=72):
    p = C / n; dy = p * .866; ns = int((s1 - s0) / dy) + 1
    for i in range(ns):
        for k in range(n): yield -C / 2 + (k + .5 * (i % 2) + .25) * p, s0 + i * dy, p
HEX = np.array([[np.cos(a), np.sin(a)] for a in np.radians(np.arange(30, 390, 60))])
def escama(r): return suave(HEX * r * np.array([1, 1]), 24, True) if False else np.array([[np.sign(np.cos(a)) * abs(np.cos(a)) ** .85, np.sign(np.sin(a)) * abs(np.sin(a)) ** .85] for a in np.linspace(0, 2 * np.pi, 18, endpoint=False)]) * r
def pintas(A, s0, s1, seed=3, faixa=40., n=72, onde=None, h=BRA, viva=.0, r=.40):
    """escamas brancas em faixas atravessadas (padrao do Salvator merianae)"""
    rng = np.random.default_rng(seed); r1, r2 = ruido_per(rng, 5, (1, 3), (60, 160)), ruido_per(rng, 8, (2, 9), (14, 50)); p_ = skia.Path()
    for u, s, p in grade(s0, s1, n):
        o = np.sin(2 * np.pi * (s / faixa + .16 * r1(u, s))); q = np.clip(.40 + .95 * o + .55 * r2(u, s) + viva, .03, .97)
        if onde is not None: q *= onde(u, s)
        if rng.random() < q: p_.addPoly([skia.Point(float(a), float(b)) for a, b in escama(p * r * rng.uniform(.85, 1.08)) + (u, s)], True)
    A.path(p_, pt(h))
def dissolve(A, f, s0, s1, seed=5, n=48, h=PRE):
    """escamas pretas que diminuem ate sumir; f(u, s) de 0 (some) a 1 (cheio)"""
    rng = np.random.default_rng(seed); p_ = skia.Path()
    for u, s, p in grade(s0, s1, n):
        k = f(u, s); z = rng.normal(0, .10)
        if k <= .02: continue
        k += z * min(1, 4 * k)
        if k <= .05: continue
        rr = p * (.62 if k > .93 else .16 + .42 * min(k, 1)); p_.addPoly([skia.Point(float(a), float(b)) for a, b in escama(rr) + (u, s)], True)
    A.path(p_, pt(h))
def anel_branco(A, a, b, h=BRA, fio=1.6, gap=1.6, linha=PRE): A.anel(a, b, h); A.anel(a - gap - fio, a - gap, linha); A.anel(b + gap, b + gap + fio, linha)
# ---------------------------------------------------------------- previa rapida (projecao ortografica)
def previa(im, giros=(0, 60, -60), k=2.0):
    t = np.asarray(im.resize((im.width // 2, im.height // 2), Image.BOX)); q = R / 2; hh = int(L * k); r = np.array([raio((i + .5) / k) for i in range(hh)]); y = (np.arange(-45 * k, 45 * k) + .5) / k; Y, RR = np.meshgrid(y, r); ok = np.abs(Y) < RR; th = np.arcsin(np.clip(Y / np.maximum(RR, .1), -1, 1)); out = []
    for g in giros:
        u = ((th + np.radians(g)) * 38.5 + C / 2) % C; X = np.clip((u * q).astype(int), 0, t.shape[1] - 1); S = np.clip(((np.arange(hh) + .5) / k * q).astype(int), 0, t.shape[0] - 1)[:, None]
        p = t[S, X].astype(np.float32); p *= (.35 + .65 * np.cos(th - .35).clip(0, 1) ** .7)[..., None]; p[~ok] = 235; out.append(p.astype(np.uint8))
    return Image.fromarray(np.hstack(out))
# ---------------------------------------------------------------- aletas: x = ao longo da corda (mm), y = altura a partir do tubo
FW, FH = 112.0, 97.0
def aleta(fundo, desenha=None):
    """textura das duas faces, lado a lado; desenha(A, face). A face 1 aparece espelhada no foguete, por isso la as logos levam esp=True"""
    fs = []
    for face in (0, 1):
        A = Arte(FW, FH, 0, fundo, False)
        if desenha: desenha(A, face)
        fs.append(A.pronto())
    o = Image.new('RGB', (fs[0].width * 2, fs[0].height)); o.paste(fs[0], (0, 0)); o.paste(fs[1], (fs[0].width, 0)); return o
