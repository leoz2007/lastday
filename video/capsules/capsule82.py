from engine import *  # noqa
from engine import _paint  # noqa

NUM = 82
TITLE = 'LIRE UN CLASSEMENT'
FULL_TITLE = 'Lire un classement de modèles'
SLUG = 'lire_un_classement'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def rank_row(c, t, at, x, y, w, rank, name, frac, hot, fill=WHITE):
    """Ligne de classement : rang, nom, barre de score."""
    card(c, t, at, x, y, w, 90, fill, 24, 'left')
    if prog(t, at, 0.5) <= 0.4:
        return
    c.drawCircle(x + 50, y + 45, 28, _paint(RED if hot else DARK))
    plain(c, str(rank), x + 50, y + 56, 30, WHITE, 'Bold', 'center')
    plain(c, name, x + 100, y + 56, 30, DARK)
    bar(c, t, at + 0.15, x + 330, y + 30, w - 370, 30, frac, RED if hot else PL, PLL, 0.7)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Premier du classement, pas *premier chez vous*.')
    a = S.cue('en tête')
    card(c, t, a, 90, 830, 900, 440, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Classement public · illustratif', 140, 890, 20, DARK)
        rows = [('Modèle A', 0.92, True), ('Modèle B', 0.9, False),
                ('Modèle C', 0.86, False)]
        for k, (nm, fr, hot) in enumerate(rows):
            rank_row(c, t, a + 0.2 + k * 0.15, 130, 920 + k * 110, 820, k + 1, nm, fr, hot, LIGHT)
    vp = S.cue('votre produit')
    if t >= vp:
        icon(c, t, vp, 'target', 140, 1360, 56, RED)
        reveal_plain(c, t, vp + 0.1, 'Et pour votre cas ?', 200, 1375, 36, WHITE, 'Medium')
    ip = S.cue('un indice')
    if t >= ip:
        chip(c, t, ip, 'Un indice', 720, 1330, RED, WHITE, 32)


def s2(c, t, S):
    header(c, t, S, 'Contamination', "Il a déjà vu *les questions*")
    b = S.cue('un banc')
    card(c, t, b, 90, 540, 900, 380, LIGHT, 36, 'up')
    if prog(t, b, 0.5) > 0.4:
        small(c, "Benchmark : banc d'essai commun", 140, 600, 20, DARK)
        for k in range(3):
            x = 140 + k * 280
            icon(c, t, b + 0.2 + k * 0.1, 'doc', x + 60, 720, 60, DARK)
            plain(c, f'Q{k + 1}', x + 110, 735, 30, DARK)
        sc = S.cue('un score')
        if t >= sc:
            chip(c, t, sc, 'Un score par modèle', 140, 810, PL, DARK, 30)
    co = S.cue('la contamination')
    card(c, t, co, 90, 960, 900, 470, LIGHT, 36, 'up')
    if prog(t, co, 0.5) > 0.4:
        small(c, "Données d'entraînement", 140, 1020, 20, DARK)
        icon(c, t, co + 0.1, 'db', 220, 1150, 90, DARK)
        dn = S.cue('se retrouver')
        if t >= dn:
            for k in range(3):
                chip(c, t, dn + k * 0.12, f'Q{k + 1}', 300 + k * 110, 1120, RED, WHITE, 28)
        rc = S.cue('récite')
        if t >= rc:
            icon(c, t, rc, 'brain', 220, 1330, 70, RED)
            reveal_plain(c, t, rc + 0.1, 'Il récite au lieu de raisonner', 290, 1345, 34, DARK, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Saturation', 'Tout le monde *au plafond*')
    a = S.cue('proche du maximum')
    card(c, t, a, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Scores sur un vieux benchmark · illustratif', 140, 600, 20, DARK)
        rrect(c, 140, 652, 800, 4, 2, RED)
        small(c, 'Maximum', 940, 640, 18, RED, align='right')
        vals = [0.97, 0.96, 0.98, 0.97, 0.96]
        for k, v in enumerate(vals):
            x = 180 + k * 150
            h = 380 * v
            p = ease(prog(t, a + 0.2 + k * 0.1, 0.7))
            if p > 0:
                rrect(c, x, 1050 - h * p, 90, h * p, 14, PL)
            plain(c, chr(65 + k), x + 45, 1085, 26, DARK, 'Medium', 'center')
    cs = S.cue('une course')
    card(c, t, cs, 90, 1140, 900, 290, LIGHT, 36, 'up')
    if prog(t, cs, 0.5) > 0.4:
        icon(c, t, cs + 0.1, 'clock', 200, 1240, 70, DARK)
        reveal_plain(c, t, cs + 0.2, 'Tous à la même seconde', 270, 1255, 34, DARK, 'Medium')
        dp = S.cue('ne départage plus')
        if t >= dp:
            icon(c, t, dp, 'cross', 200, 1355, 50, RED)
            reveal_plain(c, t, dp + 0.1, 'Plus de vainqueur', 270, 1368, 34, RED, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Votes et tâches', 'Ce qui *plaît* n\'est pas ce qui est juste')
    v = S.cue("votes d'utilisateurs")
    card(c, t, v, 90, 540, 900, 520, LIGHT, 36, 'up')
    if prog(t, v, 0.5) > 0.4:
        small(c, "Duel à l'aveugle", 140, 600, 20, DARK)
        card(c, t, v + 0.2, 130, 630, 400, 250, WHITE, 28, 'pop')
        card(c, t, v + 0.3, 550, 630, 400, 250, WHITE, 28, 'pop')
        if prog(t, v + 0.3, 0.5) > 0.4:
            small(c, 'Réponse 1', 160, 680, 18, DARK)
            text_block(c, t, v + 0.4, 'Courte, *exacte*', 160, 740, 30, 'Medium', DARK, RED, maxw=340, max_lines=2)
            small(c, 'Réponse 2', 580, 680, 18, DARK)
            text_block(c, t, v + 0.5, 'Longue, assurée, *fausse*', 580, 740, 30, 'Medium', DARK, RED, maxw=340, max_lines=2)
        pf = S.cue('peut plaire')
        if t >= pf:
            icon(c, t, pf, 'user', 750, 960, 60, RED)
            chip(c, t, pf + 0.1, 'Préférée', 800, 935, RED, WHITE, 26)
            icon(c, t, pf, 'user', 330, 960, 60, DARK)
    vt = S.cue('Et surtout')
    card(c, t, vt, 90, 1100, 900, 330, DARK, 36, 'up')
    if prog(t, vt, 0.5) > 0.4:
        small(c, 'Mesuré par le benchmark', 140, 1160, 20, WHITE)
        chip(c, t, vt + 0.1, 'Quiz de culture générale', 140, 1185, PLL, DARK, 30)
        small(c, 'Votre besoin', 140, 1320, 20, WHITE)
        chip(c, t, vt + 0.3, 'Analyser des contrats', 140, 1345, RED, WHITE, 30)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Filtrer, puis *décider chez vous*')
    f = S.cue('premier filtre')
    card(c, t, f, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, f, 0.5) > 0.4:
        small(c, 'Étape 1 · Classements', 140, 600, 20, DARK)
        for k in range(6):
            cand = k in (0, 2, 3)
            at = S.cue('deux ou trois') if cand else f + 0.2
            dot(c, t, f + 0.2 + k * 0.06, 190 + k * 140, 720, 40, PL)
            if cand and t >= at:
                dot(c, t, at + k * 0.05, 190 + k * 140, 720, 40, RED)
        tr = S.cue('deux ou trois')
        if t >= tr:
            reveal_plain(c, t, tr + 0.2, 'Deux ou trois candidats', 140, 850, 34, DARK, 'Medium')
    ev = S.cue('vos propres evals')
    arrow(c, t, ev, 540, 950, 540, 1010, RED, 6, 18)
    card(c, t, ev, 90, 1020, 900, 410, RED, 36, 'up')
    if prog(t, ev, 0.5) > 0.4:
        small(c, 'Étape 2 · Vos evals', 140, 1080, 20, WHITE)
        items = [('Vos cas réels', 'vos cas réels'), ('Vos critères', 'vos critères'),
                 ('Coût et délai', 'de coût')]
        for k, (s, kw) in enumerate(items):
            at = S.cue(kw)
            icon(c, t, at, 'check', 170, 1150 + k * 90, 40, WHITE)
            reveal_plain(c, t, at + 0.05, s, 220, 1163 + k * 90, 34, WHITE, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Ce benchmark ressemble-t-il à *notre tâche* ?', 'Ce benchmark'),
        ('Ses questions ont-elles pu être *vues à l\'entraînement* ?', 'Les questions'),
        ('Avons-nous *nos propres tests* pour trancher ?', 'Et avons-nous'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Un classement mesure *une autre tâche*, avec ses pièges.', 'un classement public'),
        ('Filtrez avec, puis décidez sur *vos propres evals*.', 'Servez-vous'),
    ], '83 · Embeddings multimodaux')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un modèle arrive en tête d'un classement public. "
        "Ça ne prouve pas qu'il sera le meilleur pour votre produit. "
        "Un classement est un indice, pas un verdict.")),
    dict(kind='content', draw=s2, name='Benchmarks et contamination', text=(
        "Un benchmark, c'est un banc d'essai : un jeu de questions fixes, posées à tous les modèles, "
        "avec un score à la clé. Comme un examen commun. "
        "Premier piège, la contamination : les questions ont pu se retrouver dans les données d'entraînement. "
        "Le modèle récite alors au lieu de raisonner, comme un élève qui connaît le sujet d'avance.")),
    dict(kind='content', draw=s3, name='La saturation', text=(
        "Deuxième piège, la saturation. "
        "Quand tous les modèles obtiennent un score proche du maximum, les écarts deviennent minuscules. "
        "C'est une course où tout le monde franchit la ligne en même temps : "
        "le classement ne départage plus personne.")),
    dict(kind='content', draw=s4, name='Votes et tâches', text=(
        "Troisième piège : certains classements reposent sur des votes d'utilisateurs, "
        "qui comparent deux réponses à l'aveugle. "
        "Ils mesurent la préférence plus que la justesse : une réponse longue et assurée peut plaire, "
        "même fausse. Et surtout, un benchmark mesure une tâche qui n'est pas votre tâche.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, lisez les classements comme un premier filtre, "
        "pour retenir deux ou trois candidats. "
        "Puis décidez sur vos propres evals, c'est-à-dire vos évaluations : "
        "vos cas réels, vos critères, et vos contraintes de coût et de délai.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Ce benchmark ressemble-t-il vraiment à notre tâche ? "
        "Les questions étaient-elles publiques, donc peut-être vues à l'entraînement ? "
        "Et avons-nous notre propre jeu de tests pour trancher ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un classement public mesure une tâche qui n'est pas la vôtre, "
        "avec ses pièges : contamination, saturation, préférence. "
        "Servez-vous-en pour filtrer, puis décidez sur vos propres evals. "
        "Prochaine capsule : les embeddings multimodaux, ou comment chercher une image avec une phrase.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
