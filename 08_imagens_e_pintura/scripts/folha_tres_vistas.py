"""Monta a folha de tres vistas a partir dos renders s6_f.png, s6_e.png e s6_d.png (estudio6.py com giro diferente). Usa a fonte Inter"""
from PIL import Image, ImageDraw, ImageFont
import os
O = './'; os.makedirs(O, exist_ok=True)
N = {1: 'Couro', 2: 'Fera', 3: 'Garras', 4: 'Missão', 5: 'Bote', 6: 'Couro + Bote'}; F = '/usr/share/fonts/opentype/inter/InterDisplay-'
ft = lambda n, t: ImageFont.truetype(f'{F}{n}.otf', t)
def fundo(w, h):
    g = Image.linear_gradient('L').resize((w, h)); return Image.composite(Image.new('RGB', (w, h), (216, 220, 226)), Image.new('RGB', (w, h), (244, 245, 247)), g)
N = {6: 'Couro + Bote'}; S = {(v, k): Image.open(f's{v}_{k}.png').convert('RGBA') for v in N for k in 'fed'}; w, h = S[6, 'f'].size; P = 40; TOP = 40; ROD = 250
for v in N:
    im = fundo(3 * w + 2 * P, h + TOP + 190); d = ImageDraw.Draw(im)
    for i, (k, t) in enumerate((('e', 'lado esquerdo'), ('f', 'frente'), ('d', 'lado direito'))): x = P + i * w; im.paste(S[v, k], (x, TOP), S[v, k]); d.text((x + w // 2, TOP + h + 20), t, font=ft('Medium', 40), fill=(95, 99, 106), anchor='mm')
    d.text((im.width // 2, TOP + h + 110), N[v], font=ft('Bold', 76), fill=(20, 20, 22), anchor='mm'); im.save(O + 'couro_bote_tres_vistas.jpg', quality=92, subsampling=0); im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(f'f{v}.png')
