"""Folha 4: defletor, estaca, botao de trilho, sequencia e parafusos"""
import math
import base as B
from comum import *
def folha4(pdf, png):
    S = folha('Defletor, estaca e botão', 'Chapa do jato, ancoragem, botão do foguete, montagem', 4, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - DEFLETOR, ESTACA E BOTÃO DE TRILHO', 4.0, weight='bold', va='top')
    # defletor planificado 1:5
    V = View(S, 78, 135, .2); S.text(15, 276.5, 'ITEM 9: DEFLETOR PLANIFICADO (1:5), aço 3 mm', 2.6, weight='bold')
    L, C, lab, tab = B.DEF_L / 2, B.DEF_COMP, B.DEF_LABIO, B.DEF_ABA
    V.poly([(-L, 0), (L, 0), (L, lab + C), (30, lab + C), (30, lab + C + tab), (-30, lab + C + tab), (-30, lab + C), (-L, lab + C)], fc=C_DEF, lw=.6, z=2)
    V.line([-L, L], [lab, lab], lw=.4, ls=CL); V.line([-30, 30], [lab + C, lab + C], lw=.4, ls=CL)
    for q in B.DEF_FUROS: furo(V, 0, lab + C + q, 8.5)
    S.dim_h(V.X(-L), V.X(L), V.Y(0), V.Y(0), V.Y(0) - 5, '400'); S.dim_v(V.Y(0), V.Y(lab), V.X(-L), V.X(-L), V.X(-L) - 4, '30'); S.dim_v(V.Y(lab), V.Y(lab + C), None, V.X(-L), V.X(-L) - 4, '560'); S.dim_v(V.Y(lab + C), V.Y(lab + C + tab), None, V.X(-30), V.X(-L) - 4, '60')
    S.dim_h(V.X(-30), V.X(30), V.Y(lab + C + tab), V.Y(lab + C + tab), V.Y(lab + C + tab) + 3.5, '60')
    S.dim_v(V.Y(lab + C), V.Y(lab + C + 15), V.X(30), V.X(0), V.X(30) + 6, '15', left=False, h=2.0); S.dim_v(V.Y(lab + C), V.Y(lab + C + 42), None, V.X(0), V.X(30) + 14, '42', left=False, h=2.0)
    S.text(V.X(0), V.Y(lab) + 1.2, 'dobra 60° para baixo', 1.9, ha='center'); S.text(V.X(-34), V.Y(lab + C) - 3.6, 'dobra 60° para cima', 1.9, ha='left') ; S.text(V.X(0), V.Y(330), 'face do jato', 2.1, ha='center'); S.text(V.X(L) + 3, V.Y(lab + C + 30), '2 x ø8,5', 2.0) if False else None
    # montado de lado 1:5
    V = View(S, 243, 198, .2); S.text(140, 276.5, 'DEFLETOR MONTADO, DE LADO (1:5)', 2.6, weight='bold')
    V.line([-560, 60], [0, 0], lw=.8, c='#6d7a4c'); V.rect(-20, 86, 20, 368, fc=C_TB, lw=.5, z=3); V.rect(-60, 80, 60, 86, fc=C_ACO, lw=.4, z=3); V.poly(perfil_defletor(), fc=C_DEF, lw=.5, z=4)
    for q in B.DEF_FUROS: V.rect(-31, 310 + q - 6, -23, 310 + q + 6, fc='#6b7482', lw=.3, z=5); V.rect(20, 310 + q - 6, 29, 310 + q + 6, fc='#6b7482', lw=.3, z=5)
    for el, c in ((85, '#d9822b'), (70, '#e6b98a')):
        t, x, z = B.jato(el); n = B.fog(el, B.X_SAIDA, 0); V.line([x, x + (n[0] - x) * .42], [z, z + (n[1] - z) * .42], lw=1.2, c=c, zorder=6); S.text(V.X(x + (n[0] - x) * .42), V.Y(z + (n[1] - z) * .42) + 1, f'{el}°', 1.9, ha='center')
    S.text(V.X(-330), V.Y(20), 'jato sai para a frente', 1.9, ha='center') if False else S.arrow(V.X(-512), V.Y(70), V.X(-575), V.Y(52), both=False)
    S.dim_h(V.X(B.DEF_X1), V.X(-20), V.Y(0), V.Y(0), V.Y(0) - 5, f_(-20 - B.DEF_X1, 0)); S.dim_v(V.Y(0), V.Y(310), V.X(60), V.X(20), V.X(60) + 5, '310', left=False); S.leader(V.X(26), V.Y(352), V.X(56), V.Y(362), '2 x M8\nx 60'); S.text(V.X(-330), V.Y(150) + 5.5, '30°', 2.1) if False else S.text(V.X(-370), V.Y(40), 'a 30° do chão', 2.1)
    # estaca 1:5
    S.text(140, 171, 'ITEM 10: ESTACA (1:6), 4 peças, vergalhão 12,5 mm (1/2")', 2.6, weight='bold'); V = View(S, 149, 160, 1/6)
    V.rect(0, -6.25, 700, 6.25, fc='#8a8a8a', lw=.4, z=2); V.poly([(700, -6.25), (745, 0), (700, 6.25)], fc='#8a8a8a', lw=.4, z=2); V.rect(-12.5, -80, 0, 6.25, fc='#8a8a8a', lw=.4, z=2)
    S.dim_h(V.X(-12.5), V.X(745), V.Y(-80), V.Y(-6), V.Y(-80) - 2.5, '~750', h=2.0); S.dim_v(V.Y(-80), V.Y(6.25), V.X(-12), V.X(-12), V.X(-12) - 3, '85', h=2.0); S.text(V.X(330), V.Y(-30), 'gancho dobrado a frio, abraça o pé por cima; ponta afiada', 1.9, ha='center', va='top')
    # botao 2:1
    b = BOT; s = 2.0
    S.text(15, 122, 'ITEM 14: BOTÃO DE TRILHO (2:1)', 2.6, weight='bold'); S.text(15, 118, 'PETG-CF, 2 peças + reservas', 2.2)
    V = View(S, 42, 95, s)   # corte transversal ao foguete
    xs = [i * b['D1'] / 2 / 12 for i in range(13)]; topo = lambda x: b['z1'] + 38.5 - math.sqrt(38.5 ** 2 - x * x)
    for sg in (1, -1):
        V.poly([(sg * x, y) for x, y in [(2.15, topo(2.15))] + [(x, topo(x)) for x in xs if x > 2.15] + [(8, b['z0']), (3.8, b['z0']), (3.8, b['z2']), (7, b['z2']), (7, b['z3']), (4.3, b['z3']), (2.15, b['z3'] + 2.15)]], fc='#f0b48c', hatch='////', lw=.5, z=3)
    S.center(V.X(0), V.Y(-12), V.X(0), V.Y(8))
    S.dim_h(V.X(-8), V.X(8), V.Y(4.8), V.Y(4.8), V.Y(4.8) + 5, 'ø16'); S.dim_h(V.X(-7), V.X(7), V.Y(b['z3']), V.Y(b['z3']), V.Y(b['z3']) - 5, 'ø14'); S.dim_h(V.X(-4.3), V.X(4.3), V.Y(b['z3']), V.Y(b['z3']), V.Y(b['z3']) - 11, 'ø8,6 x 90°')
    S.dim_v(V.Y(b['z0']), V.Y(4), V.X(8), V.X(0), V.X(8) + 5, '3,7', left=False, h=2.0); S.dim_v(V.Y(b['z2']), V.Y(b['z0']), V.X(7), None, V.X(8) + 5, '4,8', left=False, h=2.0); S.dim_v(V.Y(b['z3']), V.Y(b['z2']), V.X(7), None, V.X(8) + 5, '4,7', left=False, h=2.0)
    S.leader(V.X(-3.8), V.Y(-2), V.X(-9.5), V.Y(-2), 'ø7,6', ha='right'); S.leader(V.X(-6), V.Y(topo(6)), V.X(-9.5), V.Y(7.5), 'R 38,5', ha='right'); S.leader(V.X(-1.9), V.Y(-5.2), V.X(-9.5), V.Y(-6.5), 'ø4,3', ha='right')
    # encaixe no trilho, 2:1: frente (inserto) e tras (porca)
    def encaixe(ox, tit, tras):
        V = View(S, ox, 92, s); S.text(ox, 59.5, tit, 2.2, ha='center', weight='bold')
        al = dict(fc=C_AL, lw=0, ec='none', z=2)
        for sg in (1, -1):
            V.rect(*sorted((sg * B.BOCA / 2, sg * 20))[:1], -B.ABA, sorted((sg * B.BOCA / 2, sg * 20))[1], 0, **al); V.rect(*sorted((sg * 11, sg * 20))[:1], -B.FUNDO, sorted((sg * 11, sg * 20))[1], -B.ABA + .02, **al)
            V.line([sg * 20, sg * B.BOCA / 2, sg * B.BOCA / 2, sg * 11, sg * 11], [0, 0, -B.ABA, -B.ABA, -B.FUNDO], lw=.4, zorder=4); V.line([sg * 20] * 2, [0, -14], lw=.4, zorder=4)
        V.rect(-20, -14, 20, -B.FUNDO + .02, **al); V.line([-11, 11], [-B.FUNDO] * 2, lw=.4, zorder=4)
        X = [i - 18 for i in range(37)]; arc = lambda R: [(x, b['z1'] + 38.5 - math.sqrt(R * R - x * x)) for x in X]
        V.poly(arc(38.5) + arc(37.55)[::-1], fc='#f6e27a', lw=.4, z=3)
        if tras:
            V.poly(arc(37.4)[6:-6] + arc(28.5)[::-1][6:-6], fc='#f0d9b0', lw=.4, z=2.5); V.rect(-3.5, 8.1, 3.5, 11.3, fc='#6b7482', lw=.4, z=6)
        else:
            V.poly(arc(37.4) + arc(35.4)[::-1], fc='#a9d4f5', lw=.4, z=2.5); V.rect(-4.5, 6.9, 4.5, 11.3, fc='#a9d4f5', lw=.4, z=2.6); V.rect(-2.8, 5.1, 2.8, 11.0, fc='#d4b44a', lw=.4, z=5)
        for sg in (1, -1): V.poly([(sg * x, y) for x, y in [(0, 4)] + [(x, topo(x)) for x in xs] + [(8, b['z0']), (3.8, b['z0']), (3.8, b['z2']), (7, b['z2']), (7, b['z3']), (0, b['z3'])]], fc='#f0b48c', lw=.45, z=4.5)
        V.poly([(-4, b['z3']), (4, b['z3']), (2, b['z3'] + 2.2), (2, b['z3'] + 20), (-2, b['z3'] + 20), (-2, b['z3'] + 2.2)], fc='#4b5563', lw=.3, z=7)
        return V
    V = encaixe(127, 'NO TRILHO, BOTÃO DA FRENTE (x 665)', False); S.leader(V.X(2.4), V.Y(9), V.X(9), V.Y(14.5), 'inserto M4 da luva', h=1.9) if False else S.leader(V.X(2.4), V.Y(9.5), V.X(21), V.Y(9.5), 'inserto M4\nda luva', h=1.9)
    S.leader(V.X(0), V.Y(-7), V.X(21), V.Y(-5), 'M4 x 20\ncabeça chata', h=1.9); S.leader(V.X(-16), V.Y(-2), V.X(-23), V.Y(-8), 'canal 8:\nboca 8,19\naba 3,81\nfundo 10', ha='right', h=1.9)
    V = encaixe(231, 'NO TRILHO, BOTÃO DE TRÁS (x 1122)', True); S.leader(V.X(3.3), V.Y(9.8), V.X(21), V.Y(9.5), 'porca M4\ncativa', h=1.9)
    notes(S, 15, 50, 'Impressão do botão', ['STL botao_trilho_canal8.stl; PETG-CF, 100% de enchimento, suporte só sob a aba maior.', 'Eixo do botão na vertical, aba ø14 na mesa. Conferir que corre livre nos 4 m do canal.', 'A sela (R 38,5) encosta no tubo: a parte alta fica para os lados, não para a frente.', 'Peças do foguete: esta mudança (x 665 e canal 8) ainda depende de aprovação.'], h=2.05, lh=3.7)
    # parafusos
    S.text(285, 280, 'PARAFUSOS E PORCAS (aço zincado, classe 8.8)', 2.8, weight='bold')
    rows = [('Pés na chapa central', 'M8 x 60 + autotravante + 2 arruelas', 8), ('Defletor no mastro', 'M8 x 60 + autotravante + 2 arruelas', 2), ('Orelhas e garra no trilho', 'M8 x 16 + arruela + porca T', 6), ('Entre orelha e trilho', 'arruela M8 (1,6 mm)', 4),
            ('Batente', 'M8 x 12 sem cabeça + porca T', 2), ('Escora na cantoneira C', 'M8 x 50 (2 com autotravante,\n2 com borboleta) + 2 arruelas', 4), ('Cantoneiras A e B na chapa', 'M10 x 30 + autotravante + 2 arruelas', 4), ('Cantoneiras A e B no mastro', 'M10 x 70 + autotravante + 2 arruelas', 2),
            ('Cantoneira C na garra', 'M10 x 30 + autotravante + 2 arruelas', 2), ('Cantoneira C no pé', 'M10 x 70 + autotravante + 2 arruelas', 2), ('Dobradiça', 'M12 x 80 + autotravante + 2 arruelas', 1), ('Niveladores', 'M12 x 120 rosca total + 2 porcas', 4), ('Botões do foguete', 'M4 x 20 cabeça chata (DIN 7991)', 2)]
    if B.EMENDA: rows.insert(3, ('Emenda do trilho', 'M8 x 16 + arruela + porca T', 8))
    y = S.table(285, 277.5, [('Onde', 44), ('Parafuso', 65), ('Qtd.', 11)], rows, h=1.95, row_h=4.6)
    # sequencia
    notes(S, 285, y - 8, 'Montagem no campo', ['Limpar 5 m em volta. Prender os pés na chapa central e nivelar\ncom os M12.', 'Montar o mastro com as cantoneiras A e B e o defletor virado\npara o lado livre.', 'Cravar as 4 estacas até o gancho encostar no pé. Puxar cada uma\ncom 30 kgf na balança de mão.',
          ('Emendar o trilho deitado (folha 5), prender na dobradiça e\ndeitar no cavalete.' if B.EMENDA else 'Prender o trilho na dobradiça e deitar no cavalete.'), 'Passar o foguete pela ponta de cima até o batente.', 'Levantar em duas pessoas, prender as escoras na garra e travar\nno ângulo com o nível digital.', 'Reapertar tudo e sacudir o trilho: não pode ter folga.', 'Eletrônica, ignitor e disparo: procedimento da equipe com o\nprofessor (plano da base, seção "Uso no campo").'], h=2.05, lh=3.7)
    S.save(pdf, png, dpi=150)
