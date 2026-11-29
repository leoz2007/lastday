from engine import *  # noqa
from engine import _paint  # noqa

NUM = 91
TITLE = 'CONFIDENTIALITÉ DIFF.'
FULL_TITLE = 'Confidentialité différentielle'
SLUG = 'confidentialite_differentielle'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def table(c, t, at, x, y, w, cols, rows, hide_first=True, hot=None, size=26):
    """Petit tableau : en-têtes puis lignes. hot = index de ligne surlignée."""
    rh = 62
    cw = w / len(cols)
    for j, s in enumerate(cols):
        small(c, s, x + j * cw + 16, y + 30, 18, DARK)
    for i, r in enumerate(rows):
        a = at + 0.1 * i
        if t < a:
            continue
        yy = y + 50 + i * rh
        rrect(c, x, yy, w, rh - 10, 12, RED if hot == i else WHITE)
        for j, s in enumerate(r):
            col = WHITE if hot == i else DARK
            if hide_first and j == 0:
                rrect(c, x + j * cw + 16, yy + 16, cw - 40, 20, 8, PL if hot != i else WHITE)
            else:
                plain(c, s, x + j * cw + 16, yy + 36, size, col)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Sans les noms, *pas toujours* anonyme')
    a = S.cue("retirer les noms")
    card(c, t, a, 90, 830, 900, 330, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        cr = S.cue('croisés avec')
        table(c, t, a + 0.2, 130, 850, 820,
              ['Nom', 'Code postal', 'Naissance', 'Genre'],
              [('', '75011', '1984', 'F'), ('', '69003', '1990', 'H'), ('', '33000', '1979', 'F'), ('', '75011', '1962', 'H')],
              hot=2 if t >= cr + 0.6 else None)
    cr = S.cue('croisés avec')
    card(c, t, cr, 90, 1200, 900, 200, RED, 32, 'up')
    if prog(t, cr, 0.5) > 0.4:
        icon(c, t, cr + 0.1, 'search', 170, 1300, 60, WHITE)
        rq = S.cue('retrouver quelqu')
        if t >= rq:
            icon(c, t, rq, 'user', 900, 1300, 70, WHITE)
        reveal_plain(c, t, cr + 0.2, 'Croisement : une personne', 240, 1290, 34, WHITE)
        reveal_plain(c, t, cr + 0.3, 'retrouvée', 240, 1340, 34, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Réidentification', 'Deux fichiers, *une personne*')
    m = S.cue('un fichier médical')
    card(c, t, m, 90, 540, 430, 470, LIGHT, 32, 'left')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Fichier médical', 130, 600, 20, DARK)
        small(c, 'Sans noms', 130, 630, 18, RED)
        for i in range(5):
            y = 660 + i * 66
            rrect(c, 130, y, 350, 52, 12, WHITE)
            rrect(c, 150, y + 18, 80, 16, 8, PL)
            rrect(c, 250, y + 18, 60, 16, 8, PLL)
            icon(c, t, m + 0.2 + i * 0.05, 'doc', 450, y + 26, 30, DARK)
    p = S.cue('une liste électorale')
    card(c, t, p, 560, 540, 430, 470, LIGHT, 32, 'right')
    if prog(t, p, 0.5) > 0.4:
        small(c, 'Liste publique', 600, 600, 20, DARK)
        small(c, 'Avec noms', 600, 630, 18, RED)
        for i in range(5):
            y = 660 + i * 66
            rrect(c, 600, y, 350, 52, 12, WHITE)
            rrect(c, 620, y + 18, 80, 16, 8, PL)
            rrect(c, 720, y + 18, 60, 16, 8, PLL)
            icon(c, t, p + 0.2 + i * 0.05, 'user', 920, y + 26, 30, DARK)
    cr = S.cue('en croisant les deux')
    if t >= cr:
        k = 2
        y = 660 + k * 66
        rrect(c, 130, y, 350, 52, 12, RED)
        rrect(c, 600, y, 350, 52, 12, RED)
        arrow(c, t, cr, 480, y + 26, 600, y + 26, RED, 7, 20)
        small(c, 'Mêmes attributs', 540, 1050, 20, DARK, align='center')
    an = S.cue('semblait anonyme')
    card(c, t, an, 90, 1100, 900, 310, DARK, 32, 'up')
    if prog(t, an, 0.5) > 0.4:
        icon(c, t, an + 0.1, 'cross', 170, 1200, 56, RED)
        reveal_plain(c, t, an + 0.2, 'Semblait anonyme...', 240, 1213, 36, WHITE)
        ne = S.cue("il ne l'était pas")
        if t >= ne:
            icon(c, t, ne, 'user', 170, 1320, 56, WHITE)
            reveal_plain(c, t, ne + 0.1, '...une ligne, un visage', 240, 1333, 36, RED)


def s3(c, t, S):
    header(c, t, S, 'Differential privacy', 'Un *bruit calibré*')
    import math
    b = S.cue('un bruit calibré')
    card(c, t, b, 90, 540, 900, 460, LIGHT, 32, 'up')
    if prog(t, b, 0.5) > 0.4:
        small(c, 'Une statistique publiée · illustratif', 140, 600, 20, DARK)
        rrect(c, 140, 940, 800, 4, 2, DARK)
        vals = [0.35, 0.55, 0.8, 0.6, 0.45, 0.7, 0.5]
        noise = [0.05, -0.04, 0.06, -0.05, 0.04, -0.03, 0.05]
        nz = clamp((t - b - 0.6) / 0.8)
        for k, v in enumerate(vals):
            h = 280 * (v + noise[k] * nz)
            x = 170 + k * 108
            rrect(c, x, 940 - h, 64, h, 10, PL)
            if nz > 0:
                rrect(c, x, 940 - h - 6, 64, 12, 6, RED)
        if nz > 0:
            small(c, 'Barres + bruit', 940, 640, 18, RED, align='right')
    pp = S.cue('une personne précise')
    card(c, t, pp, 90, 1030, 900, 170, LIGHT, 32, 'left')
    if prog(t, pp, 0.5) > 0.4:
        icon(c, t, pp + 0.1, 'user', 170, 1115, 56, DARK)
        reveal_plain(c, t, pp + 0.2, 'Présente ou pas ?', 240, 1105, 34, DARK)
        reveal_plain(c, t, pp + 0.3, 'Impossible de le savoir', 240, 1155, 34, RED)
    fo = S.cue('une photo de foule')
    card(c, t, fo, 90, 1230, 900, 190, RED, 32, 'up')
    if prog(t, fo, 0.5) > 0.4:
        for k in range(9):
            x = 140 + k * 46
            c.drawCircle(x, 1295 + (k % 2) * 30, 18, _paint(WHITE))
        reveal_plain(c, t, fo + 0.2, 'La foule, pas', 590, 1310, 34, WHITE)
        reveal_plain(c, t, fo + 0.3, 'les visages', 590, 1360, 34, WHITE)


def s4(c, t, S):
    header(c, t, S, 'Le réglage', 'Un *budget* de confidentialité')
    b = S.cue('budget de confidentialité')
    card(c, t, b, 90, 540, 900, 440, LIGHT, 32, 'up')
    if prog(t, b, 0.5) > 0.4:
        small(c, 'Un curseur', 140, 600, 20, DARK)
        cu = S.cue("C'est un curseur")
        se = S.cue('plus il est serré')
        u = clamp((t - se) / 1.5) if t >= se else 0
        pos = lerp(0.75, 0.2, ease(u))
        rrect(c, 140, 700, 800, 14, 7, PLL)
        x = 140 + 800 * pos
        c.drawCircle(x, 707, 30, _paint(RED))
        small(c, 'Budget serré', 140, 770, 18, DARK)
        small(c, 'Budget large', 940, 770, 18, DARK, align='right')
        plain(c, 'Protection', 140, 850, 28, DARK)
        bar(c, t, b + 0.3, 400, 826, 540, 32, 1 - pos * 0.8, RED, WHITE, 0.01)
        plain(c, 'Précision', 140, 925, 28, DARK)
        bar(c, t, b + 0.3, 400, 901, 540, 32, 0.2 + pos * 0.8, PL, WHITE, 0.01)
        if t >= cu:
            pass
    us = S.cue('des statistiques publiées')
    card(c, t, us, 90, 1010, 900, 200, LIGHT, 32, 'left')
    if prog(t, us, 0.5) > 0.4:
        small(c, 'Usages', 140, 1070, 20, DARK)
        w = chip(c, t, us + 0.1, 'Statistiques publiées', 140, 1100, RED, WHITE, 30)
        en = S.cue("l'entraînement")
        chip(c, t, en, 'Parfois, entraînement', 140 + w + 20, 1100, PLL, DARK, 30)
    co = S.cue('Le coût')
    card(c, t, co, 90, 1240, 900, 180, DARK, 32, 'up')
    if prog(t, co, 0.5) > 0.4:
        icon(c, t, co + 0.1, 'coin', 170, 1330, 56, RED)
        reveal_plain(c, t, co + 0.2, 'Coût : des résultats moins précis', 240, 1343, 34, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Pseudonymiser ou *anonymiser*')
    ps = S.cue('La pseudonymisation')
    card(c, t, ps, 90, 540, 900, 370, LIGHT, 32, 'left')
    if prog(t, ps, 0.5) > 0.4:
        small(c, 'Pseudonymisation', 140, 600, 20, DARK)
        chip(c, t, ps + 0.1, 'M. Durand', 140, 640, WHITE, DARK, 32)
        arrow(c, t, ps + 0.3, 400, 668, 520, 668, DARK, 6, 20)
        chip(c, t, ps + 0.4, 'ID-4821', 550, 640, PLL, DARK, 32)
        rv = S.cue("c'est réversible")
        if t >= rv:
            arrow(c, t, rv, 550, 760, 400, 760, RED, 6, 20)
            small(c, 'Réversible', 760, 770, 20, RED)
        dp = S.cue('données personnelles')
        if t >= dp:
            label(c, t, dp, 'Toujours des données personnelles', 140, 810, RED, WHITE, 24)
    an = S.cue("L'anonymisation")
    card(c, t, an, 90, 940, 900, 230, LIGHT, 32, 'left')
    if prog(t, an, 0.5) > 0.4:
        small(c, 'Anonymisation', 140, 1000, 20, DARK)
        icon(c, t, an + 0.1, 'lock', 180, 1090, 56, RED)
        reveal_plain(c, t, an + 0.2, 'Réidentification empêchée', 240, 1080, 34, DARK)
        reveal_plain(c, t, an + 0.3, 'par des moyens raisonnables', 240, 1130, 34, DARK)
    jd = S.cue('Le juridique et le DPO')
    card(c, t, jd, 90, 1200, 900, 220, RED, 32, 'up')
    if prog(t, jd, 0.5) > 0.4:
        icon(c, t, jd + 0.1, 'shield', 170, 1310, 60, WHITE)
        reveal_plain(c, t, jd + 0.2, 'Juridique et DPO tranchent', 240, 1300, 36, WHITE)
        small(c, 'DPO · délégué à la protection des données', 240, 1350, 18, WHITE)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Données *pseudonymisées*, ou vraiment anonymisées ?', 'Nos données'),
        ('Quels *croisements* permettraient de réidentifier ?', 'Quels croisements'),
        ('Quelle *précision* accepter de perdre ?', 'Et quelle précision'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Retirer les noms *ne suffit pas* toujours.', 'retirer les noms'),
        ('Le bruit calibré protège, au prix d\'un peu de *précision*.', 'le bruit calibré'),
        ('Faites *valider* par le juridique et le DPO.', 'faites valider'),
    ], '92 · Mémorisation')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Retirer les noms ne suffit pas toujours à l'anonymiser. "
        "Un code postal, une date de naissance et un genre, croisés avec une autre source, "
        "peuvent suffire à retrouver quelqu'un.")),
    dict(kind='content', draw=s2, name='La réidentification', text=(
        "C'est la réidentification. "
        "Imaginez un fichier médical sans noms, et une liste électorale publique. "
        "En croisant les deux sur quelques attributs, on relie une ligne à une personne. "
        "Le fichier semblait anonyme : il ne l'était pas.")),
    dict(kind='content', draw=s3, name='Le principe du bruit calibré', text=(
        "La confidentialité différentielle, en anglais differential privacy, part d'une autre idée. "
        "On ajoute un bruit calibré aux résultats, par exemple à une statistique. "
        "Assez de bruit pour qu'on ne puisse pas savoir si une personne précise était dans les données. "
        "Assez peu pour garder la tendance. "
        "Comme une photo de foule floutée : on voit la foule, pas les visages.")),
    dict(kind='content', draw=s4, name='Le budget de confidentialité', text=(
        "Le réglage s'appelle le budget de confidentialité. C'est un curseur. "
        "Plus il est serré, plus le bruit est fort : la protection monte, la précision baisse. "
        "On l'utilise pour des statistiques publiées, et parfois pour l'entraînement des modèles. "
        "Le coût : des résultats moins précis.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, distinguez deux mots. "
        "La pseudonymisation remplace le nom par un code : c'est réversible, "
        "et ce sont toujours des données personnelles au sens du RGPD, le règlement européen sur les données. "
        "L'anonymisation, elle, doit empêcher toute réidentification par des moyens raisonnables. "
        "Le juridique et le DPO, délégué à la protection des données, tranchent.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Nos données sont-elles pseudonymisées, ou vraiment anonymisées ? "
        "Quels croisements permettraient de réidentifier quelqu'un ? "
        "Et quelle précision sommes-nous prêts à perdre ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : retirer les noms ne suffit pas toujours. "
        "Le bruit calibré protège, au prix d'un peu de précision. "
        "Faites valider vos choix par le juridique et le DPO. "
        "Prochaine capsule : la mémorisation, quand un modèle retient ses données d'entraînement.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
