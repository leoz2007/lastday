from engine import *  # noqa
from engine import _paint  # noqa

NUM = 89
TITLE = 'PROVENANCE ET TATOUAGE'
FULL_TITLE = 'Provenance et tatouage'
SLUG = 'provenance_tatouage'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def picture(c, x, y, w, h, frame=WHITE):
    """Petite image stylisée : ciel, soleil, montagne."""
    rrect(c, x, y, w, h, 20, LIGHT if frame == WHITE else WHITE)
    c.drawCircle(x + w * 0.74, y + h * 0.3, h * 0.12, _paint(PL))
    p = skia.Path()
    p.moveTo(x + w * 0.08, y + h * 0.88)
    p.lineTo(x + w * 0.38, y + h * 0.42)
    p.lineTo(x + w * 0.58, y + h * 0.7)
    p.lineTo(x + w * 0.7, y + h * 0.55)
    p.lineTo(x + w * 0.92, y + h * 0.88)
    p.close()
    c.drawPath(p, _paint(DARK))


def marks(c, t, at, x, y, w, h, color=RED, r=6):
    """La marque invisible, révélée par l'outil : une trame de points."""
    for i in range(6):
        for j in range(4):
            dot(c, t, at + (i + j) * 0.04, x + w * (0.12 + i * 0.152), y + h * (0.18 + j * 0.22), r, color)


def wave(c, x, y, w, h, color=DARK):
    """Forme d'onde audio stylisée."""
    hs = [0.3, 0.6, 0.9, 0.5, 0.75, 0.4, 0.95, 0.55, 0.3, 0.7, 0.45, 0.25]
    n = len(hs)
    step = (w - 40) / n
    for k, f in enumerate(hs):
        bh = (h - 40) * f
        rrect(c, x + 20 + k * step + step * 0.2, y + h / 2 - bh / 2, step * 0.6, bh, 6, color)


def s1(c, t, S):
    opening(c, t, S, CAP, "Une *signature* que l'œil ne voit pas")
    a = S.cue('une image générée')
    card(c, t, a, 90, 830, 420, 340, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        picture(c, 120, 860, 360, 280)
        ou = S.cue('un outil, lui')
        if t >= ou:
            marks(c, t, ou, 120, 860, 360, 280)
    oe = S.cue("l'œil ne voit pas")
    card(c, t, oe, 550, 830, 440, 155, WHITE, 30, 'left')
    if prog(t, oe, 0.5) > 0.4:
        icon(c, t, oe + 0.1, 'eye', 620, 907, 54, DARK)
        reveal_plain(c, t, oe + 0.2, "L'œil : rien", 680, 920, 32, DARK)
    ou = S.cue('un outil, lui')
    card(c, t, ou, 550, 1015, 440, 155, RED, 30, 'left')
    if prog(t, ou, 0.5) > 0.4:
        icon(c, t, ou + 0.1, 'search', 620, 1092, 54, WHITE)
        reveal_plain(c, t, ou + 0.2, "L'outil : la lit", 680, 1105, 32, WHITE)
    da = S.cue('deux approches')
    if t >= da:
        small(c, 'Deux approches', 90, 1250, 22, WHITE)
    ta = S.cue('le tatouage')
    w = chip(c, t, ta, 'Tatouage', 90, 1280, RED, WHITE, 34)
    me = S.cue('les métadonnées')
    chip(c, t, me, 'Métadonnées de provenance', 90 + w + 20, 1280, WHITE, DARK, 34)


def s2(c, t, S):
    header(c, t, S, 'Tatouage', 'Une marque *invisible*, détectable')
    ins = S.cue('y insère')
    card(c, t, ins, 90, 550, 900, 330, LIGHT, 32, 'up')
    if prog(t, ins, 0.5) > 0.4:
        small(c, 'À la génération', 140, 605, 20, DARK)
        icon(c, t, ins + 0.1, 'gear', 185, 740, 70, DARK)
        arrow(c, t, ins + 0.3, 245, 740, 320, 740, DARK, 6, 20)
        px = S.cue('les pixels')
        card(c, t, px, 340, 630, 290, 220, WHITE, 24, 'pop')
        if prog(t, px, 0.5) > 0.4:
            picture(c, 355, 645, 260, 190)
            marks(c, t, px + 0.3, 355, 645, 260, 190, PL, 5)
        so = S.cue('le son')
        card(c, t, so, 660, 630, 290, 220, WHITE, 24, 'pop')
        if prog(t, so, 0.5) > 0.4:
            wave(c, 675, 645, 260, 190, DARK)
            for k in range(5):
                dot(c, t, so + 0.3 + k * 0.06, 715 + k * 45, 820, 5, PL)
    fi = S.cue('le filigrane')
    card(c, t, fi, 90, 910, 900, 220, LIGHT, 32, 'up')
    if prog(t, fi, 0.5) > 0.4:
        rrect(c, 140, 950, 260, 140, 18, PLL)
        rrect(c, 160, 970, 120, 16, 8, PL)
        rrect(c, 160, 1000, 80, 16, 8, PL)
        c.drawCircle(340, 1020, 40, _paint(WHITE))
        reveal_plain(c, t, fi + 0.2, "Comme le filigrane", 440, 1005, 34, DARK)
        reveal_plain(c, t, fi + 0.3, "d'un billet, mais caché", 440, 1055, 34, DARK)
    de = S.cue('outil de détection')
    card(c, t, de, 90, 1160, 900, 260, RED, 32, 'up')
    if prog(t, de, 0.5) > 0.4:
        small(c, 'À la vérification', 140, 1215, 20, WHITE)
        icon(c, t, de + 0.1, 'search', 190, 1320, 70, WHITE)
        reveal_plain(c, t, de + 0.2, 'Détecteur', 250, 1333, 36, WHITE)
        cg = S.cue('contenu généré.')
        arrow(c, t, cg, 470, 1320, 560, 1320, WHITE, 6, 20)
        chip(c, t, cg + 0.2, 'Contenu généré', 590, 1290, WHITE, RED, 34)


def s3(c, t, S):
    header(c, t, S, 'Métadonnées signées', "Le *carnet d'origine* du fichier")
    a = S.cue('jointes au fichier')
    card(c, t, a, 90, 540, 900, 540, LIGHT, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Historique joint au fichier', 140, 600, 20, DARK)
        steps = [('Créé par un générateur', 'son origine'),
                 ('Recadré', 'recadré'),
                 ('Retouché', 'retouché')]
        for k, (s, kw) in enumerate(steps):
            at = S.cue(kw)
            y = 680 + k * 110
            if k > 0 and t >= at:
                rrect(c, 177, y - 90, 6, 90, 3, PL)
            dot(c, t, at, 180, y, 22, RED if k == 0 else DARK)
            if t >= at:
                reveal_plain(c, t, at, s, 230, y + 12, 34, DARK)
        sg = S.cue('et signées')
        card(c, t, sg, 740, 640, 210, 230, WHITE, 28, 'pop')
        if prog(t, sg, 0.5) > 0.4:
            icon(c, t, sg + 0.1, 'shield', 845, 730, 80, RED)
            small(c, 'Signé', 845, 835, 22, DARK, align='center')
        ce = S.cue("carnet d'entretien")
        if t >= ce:
            icon(c, t, ce, 'doc', 175, 1010, 48, DARK)
            reveal_plain(c, t, ce + 0.1, "Comme le carnet d'entretien d'une voiture", 225, 1022, 30, DARK)
    cp = S.cue('C2PA')
    card(c, t, cp, 90, 1110, 900, 140, LIGHT, 32, 'left')
    if prog(t, cp, 0.5) > 0.4:
        chip(c, t, cp + 0.1, 'C2PA', 130, 1150, RED, WHITE, 34)
        small(c, 'Standard ouvert · exemple à date', 300, 1192, 20, DARK)
    fa = S.cue('La signature révèle')
    card(c, t, fa, 90, 1280, 900, 150, DARK, 32, 'up')
    if prog(t, fa, 0.5) > 0.4:
        icon(c, t, fa + 0.1, 'lock', 170, 1355, 54, WHITE)
        reveal_plain(c, t, fa + 0.2, 'Carnet modifié :', 235, 1368, 32, WHITE)
        reveal_plain(c, t, fa + 0.3, 'signature invalide', 505, 1368, 32, RED)


def s4(c, t, S):
    header(c, t, S, 'Limites', "Rien n'est *infaillible*")
    rows = [('eye', 'Marque dégradée, voire retirée', 'dégradée', LIGHT, DARK),
            ('doc', 'Métadonnées supprimées', 'supprimées', LIGHT, DARK),
            ('chat', 'Texte : difficile à tatouer', 'le texte', LIGHT, DARK),
            ('cross', "Pas de marque : pas une preuve", "l'absence de marque", RED, WHITE)]
    for k, (ic, s, kw, bg, fg) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 222
        card(c, t, at, 90, y, 900, 196, bg, 32, 'left')
        if prog(t, at, 0.5) <= 0.4:
            continue
        c.drawCircle(175, y + 98, 50, _paint(WHITE))
        icon(c, t, at + 0.1, ic, 175, y + 98, 52, RED)
        reveal_plain(c, t, at + 0.15, s, 260, y + 88, 34, fg, 'Medium')
        if k == 0:
            for i in range(10):
                gone = i in (3, 4, 7, 8, 9)
                col = WHITE if (gone and t >= at + 0.8) else PL
                dot(c, t, at + 0.2 + i * 0.04, 280 + i * 40, y + 145, 10, col)
        elif k == 1:
            for i in range(3):
                x = 280 + i * 130
                rrect(c, x, y + 128, 110, 30, 10, PL if t < at + 0.8 else WHITE)
            if t >= at + 0.8:
                icon(c, t, at + 0.8, 'cross', 690, y + 143, 36, RED)
        elif k == 2:
            small(c, 'Peu fiable à ce jour', 260, y + 152, 20, DARK)
        else:
            small(c, 'Contenu humain ? Rien ne le prouve', 260, y + 152, 20, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Marquer, *afficher*, rester prudent')
    rows = [('shield', 'Combiner les deux approches', 'combinez'),
            ('eye', 'Afficher « contenu généré »', 'affichez'),
            ('cross', 'Jamais de détecteur « infaillible »', 'promettez')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 178
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 34, DARK, 'Medium')
    aa = S.cue("l'AI Act")
    card(c, t, aa, 90, 1090, 900, 340, RED, 32, 'up')
    if prog(t, aa, 0.5) > 0.4:
        small(c, 'AI Act · règlement européen sur l\'IA', 140, 1150, 20, WHITE)
        icon(c, t, aa + 0.1, 'doc', 180, 1240, 60, WHITE)
        reveal_plain(c, t, aa + 0.2, 'En principe : transparence', 240, 1235, 34, WHITE)
        reveal_plain(c, t, aa + 0.3, 'sur certains contenus générés', 240, 1285, 34, WHITE)
        jt = S.cue('le juridique tranche')
        chip(c, t, jt, 'Le juridique tranche', 140, 1330, WHITE, RED, 30)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quels contenus générés devons-nous *marquer* ?', 'Quels contenus'),
        ('Que se passe-t-il si la marque *disparaît* ?', 'Que se passe-t-il'),
        ('Quelle *transparence* attend notre juridique ?', "Et qu'en dit"),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Tatouage et métadonnées *se complètent*, sans preuve absolue.', 'tatouage et métadonnées'),
        ('Une marque absente *ne prouve rien*.', 'une marque absente'),
    ], '90 · Deepfakes et ingénierie sociale')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Une image générée peut porter une signature que l'œil ne voit pas. "
        "Un outil, lui, sait la lire. "
        "Deux approches aident à savoir d'où vient un contenu : le tatouage, et les métadonnées de provenance.")),
    dict(kind='content', draw=s2, name='Le tatouage', text=(
        "Premier outil : le tatouage, en anglais watermarking. "
        "Le système qui génère le contenu y insère une marque invisible, "
        "dans les pixels d'une image ou dans le son d'un audio. "
        "Comme le filigrane d'un billet, mais caché. "
        "Un outil de détection la retrouve et signale : contenu généré.")),
    dict(kind='content', draw=s3, name='Les métadonnées de provenance', text=(
        "Deuxième outil : les métadonnées de provenance, des informations jointes au fichier, et signées. "
        "Elles décrivent son origine et ses modifications : créé par un générateur, recadré, puis retouché. "
        "Comme le carnet d'entretien d'une voiture. "
        "Exemple à date : C2PA, un standard ouvert. "
        "La signature révèle si le carnet a été falsifié.")),
    dict(kind='content', draw=s4, name='Les limites', text=(
        "Mais rien n'est infaillible. "
        "Une marque peut être dégradée, par une compression ou un recadrage, voire retirée. "
        "Les métadonnées peuvent être supprimées, par une simple capture d'écran. "
        "Le texte, lui, reste difficile à tatouer de façon fiable. "
        "Surtout, l'absence de marque ne prouve pas qu'un contenu est humain.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, si vous générez des images ou du son, combinez les deux approches. "
        "Affichez clairement qu'un contenu est généré. "
        "Ne promettez jamais un détecteur infaillible. "
        "Côté droit, l'AI Act, le règlement européen sur l'IA, prévoit en principe une obligation de transparence "
        "pour certains contenus générés. Le juridique tranche.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quels contenus générons-nous, et lesquels devons-nous marquer ? "
        "Que se passe-t-il si la marque disparaît ? "
        "Et qu'en dit notre juridique, sur la transparence attendue ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : tatouage et métadonnées signées se complètent, sans être infaillibles. "
        "Et une marque absente ne prouve rien. "
        "Prochaine capsule : deepfakes et ingénierie sociale, quand l'IA imite une voix ou un visage.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
