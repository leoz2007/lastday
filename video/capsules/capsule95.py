from engine import *  # noqa
from engine import _paint  # noqa

NUM = 95
TITLE = 'ANNOTATION HUMAINE'
FULL_TITLE = 'Annotation et évaluation humaine'
SLUG = 'annotation_evaluation_humaine'
NEXT_CUE = 'Vous savez maintenant'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def s1(c, t, S):
    opening(c, t, S, CAP, 'Derrière chaque note, des *humains*.')
    hu = S.cue('des humains')
    card(c, t, hu, 90, 830, 900, 330, WHITE, 36, 'up')
    if prog(t, hu, 0.5) > 0.4:
        small(c, 'Relecteurs', 140, 890, 20, DARK)
        un = S.cue('une par une')
        for k, sc in enumerate(['4/5', '2/5', '5/5']):
            x = 230 + k * 310
            icon(c, t, hu + 0.2 + k * 0.15, 'user', x, 970, 70, DARK)
            if t >= un + k * 0.25:
                chip(c, t, un + k * 0.25, sc, x, 1060, RED if k == 1 else PLL, WHITE if k == 1 else DARK,
                     30, align='center')
    rf = S.cue('leurs notes')
    arrow(c, t, rf - 0.4, 540, 1170, 540, 1230, WHITE, 6, 20)
    card(c, t, rf, 90, 1245, 900, 160, RED, 32, 'up')
    if prog(t, rf, 0.5) > 0.4:
        icon(c, t, rf + 0.1, 'target', 175, 1325, 60, WHITE)
        reveal_plain(c, t, rf + 0.2, 'La référence pour juger', 250, 1338, 38, WHITE, 'Medium')


def s2(c, t, S):
    header(c, t, S, "L'annotation", 'Étiqueter, *noter*')
    an = S.cue("L'annotation, c'est")
    card(c, t, an, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, an, 0.5) > 0.4:
        small(c, 'Une réponse à juger', 140, 600, 20, DARK)
        rrect(c, 140, 625, 800, 80, 20, WHITE)
        icon(c, t, an + 0.1, 'chat', 190, 665, 40, DARK)
        plain(c, '« Votre colis arrive jeudi. »', 240, 677, 30, DARK)
        tags = [('Correcte', 'correcte ou non', True), ('Utile', 'utile', True), ('Sourcée', 'sourcée', False)]
        x = 140
        for s, kw, ok in tags:
            at = S.cue(kw)
            w = chip_width(s + '  ', 30) + 50
            card(c, t, at, x, 750, w, 70, RED if ok else WHITE, 20, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at, 'check' if ok else 'cross', x + 38, 785, 30, WHITE if ok else DARK)
                plain(c, s, x + 66, 796, 30, WHITE if ok else DARK)
            x += w + 20
        ev = S.cue('aux evals')
        if t >= ev:
            arrow(c, t, ev, 300, 850, 300, 900, DARK, 5, 16)
            chip(c, t, ev, 'Evals', 330, 860, DARK, WHITE, 26)
        en = S.cue("à l'entraînement")
        if t >= en:
            arrow(c, t, en, 620, 850, 620, 900, DARK, 5, 16)
            chip(c, t, en, 'Entraînement', 650, 860, PL, DARK, 26)
    co = S.cue("correcteurs d'examen")
    card(c, t, co, 90, 980, 900, 430, LIGHT, 36, 'up')
    if prog(t, co, 0.5) > 0.4:
        small(c, "Comme des correcteurs d'examen", 140, 1040, 20, DARK)
        for k in range(3):
            x = 140 + k * 275
            at = co + 0.2 + k * 0.15
            card(c, t, at, x, 1070, 250, 200, WHITE, 24, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at, 'user', x + 125, 1140, 56, DARK)
                plain(c, 'Correcteur ' + 'ABC'[k], x + 125, 1235, 26, DARK, 'Medium', 'center')
        mb = S.cue('le même barème')
        if t >= mb:
            rrect(c, 140, 1300, 800, 70, 20, RED)
            reveal_plain(c, t, mb, 'Un seul barème', 540, 1347, 32, WHITE, 'Medium', 'center')


def s3(c, t, S):
    header(c, t, S, 'Consignes et accord', 'Juger *pareil*')
    cs = S.cue('écrivez des consignes')
    card(c, t, cs, 90, 540, 900, 330, LIGHT, 36, 'up')
    if prog(t, cs, 0.5) > 0.4:
        icon(c, t, cs + 0.1, 'doc', 160, 610, 52, DARK)
        reveal_plain(c, t, cs + 0.15, "Consigne d'annotation", 220, 625, 34, DARK, 'Medium')
        ex = S.cue('des exemples')
        for k, (ic, s, col) in enumerate([('check', 'Bon exemple : exact et sourcé', RED),
                                          ('cross', 'Mauvais exemple : vague', DARK)]):
            y = 680 + k * 90
            at = ex + k * 0.3
            card(c, t, at, 130, y, 820, 75, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, ic, 180, y + 38, 34, col)
                plain(c, s, 225, y + 49, 28, DARK)
    ac = S.cue("l'accord entre relecteurs")
    card(c, t, ac, 90, 910, 900, 510, LIGHT, 36, 'up')
    if prog(t, ac, 0.5) > 0.4:
        small(c, 'Mêmes réponses, deux relecteurs', 140, 970, 20, DARK)
        a = [1, 1, 0, 1, 0, 1, 1, 0]
        b = [1, 0, 0, 1, 1, 1, 0, 0]
        dp = S.cue('deux personnes')
        for r, (lab, row) in enumerate([('A', a), ('B', b)]):
            y = 1040 + r * 90
            plain(c, lab, 160, y + 12, 32, DARK, 'Medium', 'center')
            for k, v in enumerate(row):
                dot(c, t, dp + 0.1 * k + 0.2 * r, 260 + k * 90, y, 26, DARK if v else PL)
        pd = S.cue("pas d'accord")
        if t >= pd:
            for k in range(8):
                if a[k] != b[k]:
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(220 + k * 90, 1002, 300 + k * 90, 1170), 26, 26),
                                _paint(RED, 6))
            reveal_plain(c, t, pd, 'Désaccords', 140, 1240, 32, RED, 'Medium')
        fl = S.cue('la consigne qui est floue')
        if t >= fl:
            rrect(c, 140, 1290, 800, 90, 22, RED)
            reveal_plain(c, t, fl, 'Signal : la consigne est floue', 540, 1348, 34, WHITE, 'Medium', 'center')


def s4(c, t, S):
    header(c, t, S, 'Organiser', 'Experts, *échantillon*, fatigue')
    xp = S.cue('des experts métier')
    card(c, t, xp, 90, 540, 900, 250, LIGHT, 36, 'left')
    if prog(t, xp, 0.5) > 0.4:
        c.drawCircle(185, 665, 60, _paint(WHITE))
        icon(c, t, xp + 0.1, 'user', 185, 665, 60, RED)
        reveal_plain(c, t, xp + 0.15, 'Experts métier', 290, 640, 36, DARK, 'Medium')
        chip(c, t, S.cue('un avis juridique') + 0.2, 'Juridique', 290, 675, WHITE, DARK, 28)
        chip(c, t, S.cue('ou médical'), 'Médical', 290 + chip_width('Juridique', 28) + 16, 675, WHITE, DARK, 28)
    ec = S.cue('un échantillon')
    card(c, t, ec, 90, 820, 900, 290, LIGHT, 36, 'left')
    if prog(t, ec, 0.5) > 0.4:
        small(c, 'Échantillon · illustratif', 140, 880, 20, DARK)
        pick = {2, 9, 13, 20, 27, 31, 38}
        for k in range(40):
            r, col = divmod(k, 20)
            hot = k in pick
            dot(c, t, ec + 0.2 + k * 0.02, 160 + col * 40, 940 + r * 50, 14, RED if hot else PL)
        if t >= ec + 0.8:
            reveal_plain(c, t, ec + 0.8, 'Quelques réponses relues, bien choisies', 140, 1075, 28, DARK, 'Medium')
    fa = S.cue('la fatigue')
    card(c, t, fa, 90, 1140, 900, 280, LIGHT, 36, 'left')
    if prog(t, fa, 0.5) > 0.4:
        small(c, 'Qualité au fil des heures · illustratif', 140, 1200, 20, DARK)
        icon(c, t, fa + 0.1, 'coin', 185, 1320, 56, DARK)
        for k, h in enumerate([150, 140, 120, 95, 70, 50]):
            x = 320 + k * 105
            p = ease(prog(t, fa + 0.2 + k * 0.12, 0.5))
            if p > 0:
                rrect(c, x, 1390 - h * p, 70, h * p, 12, RED if k >= 4 else PL)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Calibrer *le juge*')
    ju = S.cue('un juge automatique')
    card(c, t, ju, 90, 540, 900, 520, LIGHT, 36, 'up')
    if prog(t, ju, 0.5) > 0.4:
        small(c, 'Mêmes réponses, deux notes', 140, 600, 20, DARK)
        hum = [4, 2, 5, 3, 4, 1]
        jud = [4, 2, 4, 3, 4, 1]
        cp = S.cue('Comparez ses notes')
        for r, (ic, lab, row, at) in enumerate([('user', 'Humains', hum, ju + 0.3),
                                                ('brain', 'Juge', jud, cp)]):
            y = 680 + r * 150
            icon(c, t, at, ic, 160, y + 40, 50, DARK)
            if t >= at:
                plain(c, lab, 160, y + 110, 22, DARK, 'Medium', 'center')
            for k, v in enumerate(row):
                x = 260 + k * 115
                p = ease(prog(t, at + 0.1 * k, 0.4))
                if p > 0:
                    rrect(c, x, y + 70 - 16 * v * p, 80, 16 * v * p, 10, RED if r == 1 else PL)
        ok = S.cue("S'ils sont d'accord")
        if t >= ok:
            rrect(c, 140, 960, 800, 70, 20, WHITE)
            reveal_plain(c, t, ok, 'Accord élevé : il peut prendre le relais', 540, 1007, 30, DARK, 'Medium', 'center')
    vo = S.cue('gros volumes')
    card(c, t, vo, 90, 1090, 900, 150, DARK, 32, 'up')
    if prog(t, vo, 0.5) > 0.4:
        icon(c, t, vo + 0.1, 'bolt', 170, 1165, 52, WHITE)
        reveal_plain(c, t, vo + 0.2, 'Gros volumes, contrôles réguliers', 240, 1178, 34, WHITE, 'Medium')
    rv = S.cue('revoyez ses consignes')
    card(c, t, rv, 90, 1270, 900, 150, RED, 32, 'up')
    if prog(t, rv, 0.5) > 0.4:
        icon(c, t, rv + 0.1, 'gear', 170, 1345, 52, WHITE)
        reveal_plain(c, t, rv + 0.2, 'Sinon : revoir ses consignes', 240, 1358, 34, WHITE, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ("Qui rédige les *consignes*, avec quels exemples ?", 'Qui rédige'),
        ("Comment mesurons-nous l'*accord* entre relecteurs ?", 'Comment mesurons'),
        ('Notre juge est-il *calibré* sur des notes humaines ?', 'notre juge'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Consignes claires, *accord mesuré* : des notes fiables.', 'des consignes claires'),
        ('Ces notes humaines *calibrent* vos juges automatiques.', 'Ces notes humaines'),
    ], 'Vous savez *bâtir la confiance*', next_label='Saison terminée')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Derrière beaucoup d'évaluations automatiques, il y a d'abord des humains. "
        "Ils lisent des réponses et les notent, une par une. "
        "Et ce sont leurs notes qui servent de référence.")),
    dict(kind='content', draw=s2, name="Étiqueter et noter", text=(
        "L'annotation, c'est étiqueter des données ou noter des réponses : correcte ou non, utile, sourcée. "
        "Ces notes servent aux evals, les évaluations, et parfois à l'entraînement. "
        "Pensez à des correcteurs d'examen qui partagent le même barème.")),
    dict(kind='content', draw=s3, name='Consignes et accord entre relecteurs', text=(
        "Pour que tout le monde juge pareil, écrivez des consignes, avec des exemples de bonnes et de mauvaises réponses. "
        "Puis mesurez l'accord entre relecteurs : confiez les mêmes réponses à deux personnes. "
        "Si elles ne sont pas d'accord, c'est souvent la consigne qui est floue.")),
    dict(kind='content', draw=s4, name='Experts, échantillon et fatigue', text=(
        "Pour les cas pointus, comme un avis juridique ou médical, faites appel à des experts métier. "
        "Inutile de tout relire : un échantillon bien choisi suffit souvent. "
        "Car l'annotation coûte cher, et la fatigue fait baisser la qualité au fil des heures. "
        "Prévoyez des pauses, et variez les tâches.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, ces annotations servent aussi à calibrer un juge automatique, "
        "c'est-à-dire un modèle qui note les réponses. "
        "Comparez ses notes à celles des humains. "
        "S'ils sont d'accord, il peut prendre le relais sur de gros volumes, avec des contrôles réguliers. "
        "Sinon, revoyez ses consignes.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Qui rédige les consignes d'annotation, avec quels exemples ? "
        "Comment mesurons-nous l'accord entre relecteurs ? "
        "Et notre juge automatique est-il calibré sur des notes humaines ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : des consignes claires et un accord mesuré donnent des notes fiables. "
        "Ces notes humaines calibrent ensuite vos juges automatiques. "
        "C'était la dernière capsule de la saison sept. "
        "Merci de l'avoir suivie avec autant d'attention. "
        "Vous savez maintenant bâtir la confiance autour de l'IA générative. À vous de jouer !")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
