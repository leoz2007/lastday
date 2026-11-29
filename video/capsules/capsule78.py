from engine import *  # noqa
from engine import _paint  # noqa

NUM = 78
TITLE = 'FUSION DE MODÈLES'
FULL_TITLE = 'Fusion de modèles'
SLUG = 'fusion_modeles'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def model_card(c, t, at, x, y, w, h, s, ic, fill=LIGHT, fg=DARK):
    card(c, t, at, x, y, w, h, fill, 28, 'pop')
    if prog(t, at, 0.5) > 0.4:
        icon(c, t, at + 0.1, ic, x + w / 2, y + h / 2 - 22, 56, fg)
        plain(c, s, x + w / 2, y + h - 26, 26, fg, 'Medium', 'center')


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un nouveau modèle, *sans entraînement*.')
    ex = S.cue('modèles existants')
    for k, s in enumerate(['Modèle A', 'Modèle B']):
        model_card(c, t, ex + k * 0.2, 90 + k * 560, 860, 340, 220, s, 'brain', WHITE, DARK)
    me = S.cue('en mélangeant les poids')
    arrow(c, t, me, 260, 1090, 470, 1190, WHITE, 6, 20)
    arrow(c, t, me, 820, 1090, 610, 1190, WHITE, 6, 20)
    fu = S.cue('la fusion de modèles')
    card(c, t, fu, 290, 1200, 500, 200, RED, 32, 'pop')
    if prog(t, fu, 0.5) > 0.4:
        icon(c, t, fu + 0.1, 'brain', 540, 1270, 70, WHITE)
        plain(c, 'Modèle fusionné', 540, 1370, 32, WHITE, 'Medium', 'center')


def s2(c, t, S):
    header(c, t, S, 'Le principe', 'Combiner *les poids*')
    ba = S.cue('un modèle de base')
    card(c, t, ba, 90, 540, 900, 520, LIGHT, 36, 'up')
    if prog(t, ba, 0.5) > 0.4:
        model_card(c, t, ba + 0.1, 390, 570, 300, 150, 'Base', 'brain', WHITE)
        ju = S.cue('pour le juridique')
        co = S.cue('pour le code')
        arrow(c, t, ju, 470, 725, 330, 785, DARK, 5, 16)
        model_card(c, t, ju + 0.2, 130, 790, 300, 150, 'Juridique', 'doc', WHITE)
        arrow(c, t, co, 610, 725, 750, 785, DARK, 5, 16)
        model_card(c, t, co + 0.2, 650, 790, 300, 150, 'Code', 'code', WHITE)
        cb = S.cue('La fusion combine')
        arrow(c, t, cb, 435, 880, 515, 990, RED, 6, 18)
        arrow(c, t, cb, 645, 880, 565, 990, RED, 6, 18)
        if t >= cb + 0.3:
            chip(c, t, cb + 0.3, 'Fusionné', 540, 975, RED, WHITE, 28, align='center')
    mo = S.cue('une moyenne')
    card(c, t, mo, 90, 1090, 900, 340, LIGHT, 36, 'up')
    if prog(t, mo, 0.5) > 0.4:
        small(c, 'Poids · illustratif', 140, 1150, 20, DARK)
        ha = [40, 70, 30, 60, 50, 20, 65, 35]
        hb = [60, 30, 50, 20, 70, 60, 25, 45]
        for r, (nm, col) in enumerate([('A', PL), ('B', DARK), ('Moyenne', RED)]):
            x0 = 140 + r * 280
            if t >= mo + 0.2 + r * 0.3:
                small(c, nm, x0, 1400, 18, DARK)
            for k in range(8):
                h = ha[k] if r == 0 else hb[k] if r == 1 else (ha[k] + hb[k]) / 2
                p = ease(prog(t, mo + 0.2 + r * 0.3 + k * 0.03, 0.4))
                if p > 0:
                    rrect(c, x0 + k * 30, 1360 - h * 2 * p, 22, h * 2 * p, 6, col)


def dough(c, t, at, cx, cy, r, col):
    p = back(prog(t, at, 0.4))
    if p > 0:
        c.drawCircle(cx, cy, r * p, _paint(col))


def s3(c, t, S):
    header(c, t, S, 'Analogie', 'La même *pâte de base*')
    pa = S.cue('la même pâte de base')
    card(c, t, pa, 90, 540, 440, 600, LIGHT, 36, 'up')
    if prog(t, pa, 0.5) > 0.4:
        small(c, 'Même pâte', 130, 600, 20, DARK)
        dough(c, t, pa + 0.1, 310, 700, 60, PL)
        su = S.cue('une version sucrée')
        dough(c, t, su, 210, 870, 50, PL)
        dot(c, t, su + 0.2, 210, 870, 18, RED)
        he = S.cue('aux herbes')
        dough(c, t, he, 410, 870, 50, PL)
        dot(c, t, he + 0.2, 410, 870, 18, DARK)
        arrow(c, t, su, 280, 765, 230, 810, DARK, 4, 14)
        arrow(c, t, he, 340, 765, 390, 810, DARK, 4, 14)
        ma = S.cue('les marier')
        if t >= ma:
            c.drawCircle(310, 1040, 46, _paint(RED))
            icon(c, t, ma, 'check', 310, 1040, 50, WHITE)
    dp = S.cue('deux pâtes différentes')
    card(c, t, dp, 550, 540, 440, 600, LIGHT, 36, 'up')
    if prog(t, dp, 0.5) > 0.4:
        small(c, 'Pâtes différentes', 590, 600, 20, DARK)
        dough(c, t, dp + 0.1, 680, 780, 60, PL)
        p = back(prog(t, dp + 0.2, 0.4))
        if p > 0:
            rrect(c, 840 - 55 * p, 780 - 55 * p, 110 * p, 110 * p, 16, DARK)
        if t >= dp + 0.5:
            c.drawCircle(770, 1040, 46, _paint(DARK))
            icon(c, t, dp + 0.5, 'cross', 770, 1040, 50, WHITE)
    ar = S.cue('même architecture')
    card(c, t, ar, 90, 1170, 900, 260, RED, 36, 'up')
    if prog(t, ar, 0.5) > 0.4:
        small(c, 'En général', 140, 1230, 20, WHITE)
        reveal_plain(c, t, ar + 0.1, 'Même architecture,', 140, 1310, 40, WHITE, 'Medium')
        reveal_plain(c, t, ar + 0.3, 'même modèle d\'origine', 140, 1370, 40, WHITE, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Ne pas confondre', 'Voter, aiguiller, *fusionner*')
    rows = [('Ensemble', 'Un ensemble de modèles', 'Plusieurs modèles votent', 'vote'),
            ('Routage', 'Le routage', 'Un modèle par question', 'route'),
            ('Fusion', 'La fusion, elle', 'Un seul modèle produit', 'merge')]
    for k, (s, kw, sub, kind) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 300
        hot = kind == 'merge'
        card(c, t, at, 90, y, 900, 270, RED if hot else LIGHT, 36, 'left')
        if prog(t, at, 0.5) <= 0.4:
            continue
        fg = WHITE if hot else DARK
        plain(c, s, 140, y + 90, 40, fg, 'Medium')
        reveal_plain(c, t, at + 0.2, sub, 140, y + 150, 28, fg, 'Medium')
        # mini-schéma à droite
        for j in range(3):
            dot(c, t, at + 0.2 + j * 0.1, 640, y + 70 + j * 65, 24, WHITE if hot else PL)
        if kind == 'vote':
            for j in range(3):
                arrow(c, t, at + 0.5, 670, y + 70 + j * 65, 830, y + 135, DARK, 4, 14)
            chip(c, t, at + 0.8, 'Vote', 840, y + 108, DARK, WHITE, 26)
        elif kind == 'route':
            icon(c, t, at + 0.2, 'chat', 870, y + 135, 56, DARK)
            arrow(c, t, at + 0.5, 830, y + 135, 670, y + 70, RED, 5, 16)
        else:
            for j in range(3):
                arrow(c, t, at + 0.5, 670, y + 70 + j * 65, 830, y + 135, WHITE, 4, 14)
            icon(c, t, at + 0.8, 'brain', 880, y + 135, 70, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Évaluer, et *vérifier les licences*')
    ev = S.cue('évaluez systématiquement')
    card(c, t, ev, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, ev, 0.5) > 0.4:
        small(c, 'Avant et après fusion · illustratif', 140, 600, 20, DARK)
        sk = [('Juridique', 0.6, 0.7), ('Code', 0.7, 0.75), ('Rédaction', 0.65, 0.4)]
        ga = S.cue('des gains possibles')
        pe = S.cue('des pertes')
        for k, (s, b, a) in enumerate(sk):
            y = 650 + k * 140
            plain(c, s, 140, y + 40, 30, DARK, 'Medium')
            bar(c, t, ev + 0.2 + k * 0.1, 400, y + 10, 540, 30, b, PL, WHITE, 0.5)
            at = ga if a > b else pe
            bar(c, t, at, 400, y + 55, 540, 30, a, RED if a < b else DARK, WHITE, 0.6)
            if a < b and t >= pe + 0.5:
                small(c, 'Perte', 940, y + 120, 18, RED, align='right')
        rrect(c, 140, 1060, 28, 20, 8, PL)
        small(c, 'Avant', 180, 1078, 18, DARK)
        rrect(c, 320, 1060, 28, 20, 8, DARK)
        small(c, 'Après', 360, 1078, 18, DARK)
    li = S.cue('vérifiez les licences')
    card(c, t, li, 90, 1130, 900, 300, LIGHT, 36, 'up')
    if prog(t, li, 0.5) > 0.4:
        for k in range(3):
            icon(c, t, li + 0.1 + k * 0.1, 'doc', 170 + k * 80, 1230, 56, DARK)
        reveal_plain(c, t, li + 0.4, 'Une licence par modèle', 430, 1245, 34, DARK, 'Medium')
        jt = S.cue('le juridique tranche')
        if t >= jt:
            icon(c, t, jt, 'shield', 180, 1350, 56, RED)
            reveal_plain(c, t, jt + 0.1, 'Le juridique tranche', 250, 1365, 34, RED, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Nos modèles partagent-ils *la même base* ?', 'Nos modèles'),
        ("Quelles compétences d'origine *retester* ?", 'Quelles compétences'),
        ('Les *licences* sont-elles compatibles avec notre usage ?', 'Et les licences'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Fusionner des modèles *d\'une même base*, sans réentraîner.', 'la fusion combine'),
        ('Résultat imprévisible : *évaluez tout*, vérifiez les licences.', 'Le résultat est imprévisible'),
    ], '79 · Récompenses vérifiables')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "On peut obtenir un nouveau modèle sans l'entraîner, en mélangeant les poids "
        "de plusieurs modèles existants. "
        "Cela s'appelle la fusion de modèles, en anglais model merging. L'idée surprend, mais elle fonctionne parfois très bien.")),
    dict(kind='content', draw=s2, name='Le principe', text=(
        "Les poids, ce sont les très nombreux réglages internes d'un modèle. "
        "Partez d'un modèle de base, ajusté une fois pour le juridique, une autre fois pour le code. "
        "La fusion combine leurs poids, par exemple en faisant une moyenne. "
        "Le modèle obtenu garde une partie des deux compétences, sans réentraînement complet.")),
    dict(kind='content', draw=s3, name='La même pâte de base', text=(
        "Pensez à des recettes issues de la même pâte de base : une version sucrée, une version aux herbes. "
        "On peut les marier, car elles partagent la même pâte. Avec deux pâtes différentes, ça ne marche pas. "
        "De même, la fusion fonctionne en général entre modèles de même architecture et de même origine.")),
    dict(kind='content', draw=s4, name='Ensemble, routage et fusion', text=(
        "Ne confondez pas trois idées voisines. "
        "Un ensemble de modèles fait travailler plusieurs modèles, puis les fait voter. "
        "Le routage envoie chaque question au modèle le plus adapté. "
        "La fusion, elle, produit un seul modèle.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, évaluez systématiquement : le résultat est imprévisible, "
        "avec des gains possibles, mais aussi des pertes. "
        "Testez chaque compétence d'origine, pas seulement la nouvelle. "
        "Et vérifiez les licences : chaque modèle fusionné apporte les siennes. "
        "Sur ce point, le juridique tranche.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Nos modèles partagent-ils la même base ? "
        "Quelles compétences d'origine devons-nous retester ? "
        "Et les licences des modèles fusionnés sont-elles compatibles avec notre usage ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : la fusion combine les poids de modèles issus d'une même base, "
        "sans réentraînement complet. "
        "Le résultat est imprévisible : évaluez tout, et vérifiez les licences. "
        "Prochaine capsule : les récompenses vérifiables, entraîner un modèle sur des réponses qu'on peut contrôler.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
