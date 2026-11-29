from engine import *  # noqa
from engine import _paint  # noqa

NUM = 96
TITLE = 'CODE LEGACY'
FULL_TITLE = 'Moderniser du code legacy'
SLUG = 'code_legacy'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def code_lines(c, t, at, x, y, lines, size=30, step=50, color=WHITE, hot=None):
    """Lignes de code qui apparaissent une à une ; `hot` = indices en rouge."""
    for k, s in enumerate(lines):
        if t >= at + k * 0.12:
            col = RED if hot and k in hot else color
            plain(c, s, x, y + k * step, size, col)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Ce code marche. *Personne* ne sait pourquoi.')
    a = S.cue('des systèmes critiques')
    card(c, t, a, 90, 830, 900, 250, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Programme de facturation · exemple', 140, 885, 20, DARK)
        code_lines(c, t, a + 0.2, 140, 945, ['PERFORM CALC-PEN', 'IF ANC > 10 MOVE 0 TO PEN',
                                             'GO TO FIN-CALC'], 28, 44, DARK)
        icon(c, t, a + 0.5, 'gear', 900, 990, 70, DARK)
    items = [('Langage ancien', 'langage ancien'), ('Sans documentation', 'aucune documentation'),
             ('Experts partis', 'à la retraite')]
    x = 90
    for k, (s, kw) in enumerate(items):
        at = S.cue(kw)
        chip(c, t, at, s, x, 1120, PLL, DARK, 28)
        x += chip_width(s, 28) + 16
    lg = S.cue('le code legacy')
    card(c, t, lg, 90, 1260, 900, 150, RED, 30, 'up')
    if prog(t, lg, 0.5) > 0.4:
        icon(c, t, lg + 0.1, 'lock', 170, 1335, 56, WHITE)
        reveal_plain(c, t, lg + 0.2, "Legacy : du code hérité, qu'on n'ose plus toucher", 240, 1348, 30, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Comprendre', "L'IA *explique* et documente")
    a = S.cue('deux mille lignes')
    card(c, t, a, 90, 560, 410, 480, DARK, 32, 'left')
    if prog(t, a, 0.5) > 0.4:
        small(c, '2 000 lignes · exemple', 130, 620, 18, WHITE)
        for k in range(9):
            w = [300, 220, 260, 180, 310, 240, 200, 280, 150][k]
            if t >= a + 0.1 + k * 0.08:
                rrect(c, 130, 660 + k * 38, w, 16, 8, PL)
    ex = S.cue('en langage clair')
    arrow(c, t, ex, 515, 800, 575, 800, DARK, 6, 18)
    card(c, t, ex, 590, 560, 400, 480, LIGHT, 32, 'right')
    if prog(t, ex, 0.5) > 0.4:
        icon(c, t, ex + 0.1, 'doc', 650, 630, 50, RED)
        plain(c, 'Explication', 700, 642, 28, DARK, 'Medium')
        rows = ['calcul_penalite', 'envoi_facture', 'relance_client']
        for k, s in enumerate(rows):
            at = ex + 0.3 + k * 0.25
            if t >= at:
                dot(c, t, at, 645, 732 + k * 80, 10, RED)
                reveal_plain(c, t, at, s, 670, 742 + k * 80, 26, DARK)
        dc = S.cue('la documentation')
        if t >= dc:
            chip(c, t, dc, 'Doc rédigée', 630, 950, RED, WHITE, 26)
    it = S.cue('un interprète')
    if t >= it:
        reveal_plain(c, t, it, "Comme l'interprète d'un vieux manuscrit", 540, 1110, 30, DARK, 'Medium', 'center')
    ep = S.cue('un expert relit')
    card(c, t, ep, 90, 1180, 900, 150, LIGHT, 30, 'left')
    if prog(t, ep, 0.5) > 0.4:
        icon(c, t, ep + 0.1, 'eye', 170, 1255, 56, RED)
        reveal_plain(c, t, ep + 0.2, "Elle peut se tromper : un expert relit", 240, 1268, 32, DARK)


def s3(c, t, S):
    header(c, t, S, 'Règles métier', 'Extraire la règle *enfouie*')
    a = S.cue('par exemple')
    card(c, t, a, 90, 540, 900, 250, DARK, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Dans le code', 140, 600, 20, WHITE)
        code_lines(c, t, a + 0.2, 140, 665, ['IF ANC > 10', '   MOVE 0 TO PENALITE'], 32, 56, WHITE, {1})
    rp = S.cue("L'IA la repère")
    arrow(c, t, rp, 540, 805, 540, 865, DARK, 6, 18)
    card(c, t, rp, 90, 880, 900, 200, LIGHT, 32, 'up')
    if prog(t, rp, 0.5) > 0.4:
        small(c, 'Règle formulée', 140, 940, 20, DARK)
        text_block(c, t, rp + 0.2, 'Plus de *dix ans* d\'ancienneté : pas de pénalité', 140, 1010, 32,
                   'Medium', DARK, RED, maxw=800, max_lines=2)
    vm = S.cue('validée par le métier')
    card(c, t, vm, 90, 1120, 900, 300, WHITE, 32, 'up')
    if prog(t, vm, 0.5) > 0.4:
        c.drawCircle(185, 1210, 50, _paint(LIGHT))
        icon(c, t, vm + 0.1, 'user', 185, 1210, 56, DARK)
        reveal_plain(c, t, vm + 0.2, 'Validation par le métier', 265, 1225, 34, DARK, 'Medium')
        er = S.cue('une erreur')
        if t >= er:
            icon(c, t, er, 'cross', 185, 1340, 44, RED)
            reveal_plain(c, t, er + 0.1, 'Une erreur, peut-être, depuis 20 ans', 265, 1352, 30, RED)


def s4(c, t, S):
    header(c, t, S, 'Migrer', 'Morceau par *morceau*')
    a = S.cue('morceau par morceau')
    card(c, t, a, 90, 540, 900, 330, LIGHT, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Huit modules · illustratif', 140, 600, 20, DARK)
        n = int(clamp((t - a - 0.5) / 0.6, 0, 5)) if t >= a + 0.5 else 0
        for k in range(8):
            x = 140 + k * 100
            col = RED if k < n else DARK
            rrect(c, x, 640, 82, 110, 16, col)
        small(c, 'Nouveau', 140, 800, 18, RED)
        small(c, 'Ancien', 940, 800, 18, DARK, align='right')
    nr = S.cue("ne réécrivez pas tout")
    if t >= nr:
        chip(c, t, nr, "Pas de réécriture d'un coup", 90, 900, RED, WHITE, 28)
    tn = S.cue('des tests de non-régression')
    card(c, t, tn, 90, 1010, 900, 410, LIGHT, 32, 'up')
    if prog(t, tn, 0.5) > 0.4:
        small(c, 'Test de non-régression', 140, 1070, 20, DARK)
        me = S.cue('mêmes entrées')
        box(c, t, me, 140, 1110, 200, 110, 'Entrée', WHITE, DARK, 30)
        arrow(c, t, me + 0.2, 350, 1165, 440, 1135, DARK, 5, 16)
        arrow(c, t, me + 0.2, 350, 1165, 440, 1300, DARK, 5, 16)
        box(c, t, me + 0.3, 450, 1090, 230, 90, 'Ancien', DARK, WHITE, 30)
        box(c, t, me + 0.4, 450, 1255, 230, 90, 'Nouveau', RED, WHITE, 30)
        ms = S.cue('mêmes sorties')
        if t >= ms:
            plain(c, '42,50', 720, 1148, 32, DARK)
            plain(c, '42,50', 720, 1313, 32, DARK)
            c.drawCircle(890, 1218, 40, _paint(RED))
            icon(c, t, ms + 0.2, 'check', 890, 1218, 44, WHITE)
    rl = S.cue('les rails')
    if t >= rl:
        small(c, 'Comme des rails changés tronçon par tronçon', 140, 1395, 18, DARK)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Un projet de *transformation*')
    rows = [('clock', 'Migration progressive', 'une migration progressive'),
            ('gear', 'Ancien et nouveau en parallèle', 'en parallèle'),
            ('eye', 'Des experts pour la revue', 'des experts'),
            ('doc', 'Règles validées : un livrable', 'un livrable')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 560 + k * 215
        card(c, t, at, 90, y, 900, 185, RED if k == 3 else LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(180, y + 92, 52, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 180, y + 92, 54, RED)
            reveal_plain(c, t, at + 0.15, s, 270, y + 105, 34, WHITE if k == 3 else DARK, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Qui, côté métier, *valide* les règles extraites ?', 'Qui, côté métier'),
        ("Comment *compare-t-on* l'ancien et le nouveau ?", 'Comment compare'),
        ('Quel est le *premier* petit morceau à migrer ?', 'le premier petit morceau'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("L'IA aide à *comprendre*, documenter et migrer.", "l'IA aide"),
        ('Garde-fous : tests de *non-régression*, progressivité, experts.', 'garde-fous'),
    ], '97 · Tests et revue de code par l\'IA')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Souvent, des systèmes critiques tournent sur du code que plus personne ne comprend. "
        "Un langage ancien, aucune documentation, et des experts partis à la retraite. "
        "C'est le code legacy, le code hérité : il marche, mais on n'ose plus y toucher.")),
    dict(kind='content', draw=s2, name="Comprendre et documenter le code", text=(
        "Première aide de l'IA : comprendre. Donnez-lui un programme de deux mille lignes. "
        "Elle l'explique en langage clair, fonction par fonction, et rédige la documentation qui manquait. "
        "Comme un interprète devant un vieux manuscrit. "
        "Mais elle peut se tromper : un expert relit.")),
    dict(kind='content', draw=s3, name="Extraire les règles métier", text=(
        "Deuxième aide : extraire les règles métier enfouies dans le code. "
        "Par exemple : au-delà de dix ans d'ancienneté, pas de pénalité de retard. "
        "L'IA la repère et la formule. "
        "Mais la règle extraite doit être validée par le métier : "
        "le code applique peut-être une erreur depuis vingt ans.")),
    dict(kind='content', draw=s4, name="Migrer par petits morceaux", text=(
        "Troisième aide : migrer vers un langage moderne, morceau par morceau. "
        "Surtout, ne réécrivez pas tout d'un coup. "
        "Pour chaque morceau, des tests de non-régression comparent l'ancien et le nouveau : "
        "mêmes entrées, mêmes sorties. "
        "Comme on change les rails d'une ligne tronçon par tronçon, sans arrêter les trains.")),
    dict(kind='content', draw=s5, name="Ce que ça change côté produit", text=(
        "Côté produit, c'est un projet de transformation, pas un simple chantier technique. "
        "Prévoyez une migration progressive, avec l'ancien et le nouveau système en parallèle, un temps. "
        "Gardez des experts pour la revue. "
        "Et faites des règles métier validées un livrable à part entière.")),
    dict(kind='content', draw=s6, name="Questions à poser au cadrage", text=(
        "Au cadrage, posez trois questions. "
        "Qui, côté métier, valide les règles extraites ? "
        "Comment compare-t-on l'ancien et le nouveau comportement ? "
        "Et quel est le premier petit morceau à migrer ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : l'IA aide à comprendre, documenter et migrer le code legacy. "
        "Mais la sécurité vient des garde-fous : tests de non-régression, migration progressive, revue par des experts. "
        "Prochaine capsule : les tests et la revue de code par l'IA.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
