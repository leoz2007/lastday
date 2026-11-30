from engine import *  # noqa
from engine import _paint  # noqa

NUM = 84
TITLE = 'EXÉCUTION DE CODE'
FULL_TITLE = 'Le modèle qui exécute du code'
SLUG = 'modele_execute_code'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def step_box(c, t, at, x, y, w, ic, s, hot=False):
    """Étape de la boucle : carte, pictogramme, libellé."""
    card(c, t, at, x, y, w, 200, RED if hot else LIGHT, 30, 'pop')
    if prog(t, at, 0.5) > 0.4:
        icon(c, t, at + 0.1, ic, x + w / 2, y + 80, 60, WHITE if hot else DARK)
        plain(c, s, x + w / 2, y + 165, 30, WHITE if hot else DARK, 'Medium', 'center')


def s1(c, t, S):
    opening(c, t, S, CAP, 'Il devine les chiffres, *sauf* avec du code.')
    a = S.cue('de tête')
    card(c, t, a, 90, 830, 900, 270, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'De tête · illustratif', 140, 890, 20, DARK)
        plain(c, '4 827 x 3 619 =', 140, 960, 40, DARK)
        ap = S.cue('avec aplomb')
        if t >= ap:
            reveal_plain(c, t, ap, '17 486 913', 500, 960, 40, RED, 'Medium')
            icon(c, t, ap + 0.2, 'cross', 900, 945, 50, RED)
            small(c, 'Faux, mais affirmé', 140, 1050, 20, RED)
    cd = S.cue('exécuter du code')
    card(c, t, cd, 90, 1140, 900, 270, WHITE, 36, 'up')
    if prog(t, cd, 0.5) > 0.4:
        small(c, 'Avec du code', 140, 1200, 20, DARK)
        plain(c, 'print(4827 * 3619)', 140, 1270, 36, DARK)
        cj = S.cue('il calcule juste')
        if t >= cj:
            reveal_plain(c, t, cj, '17 468 913', 140, 1350, 40, RED, 'Medium')
            icon(c, t, cj + 0.2, 'check', 900, 1335, 50, RED)


def s2(c, t, S):
    header(c, t, S, 'Pourquoi', 'Il prédit, *il ne calcule pas*')
    p = S.cue('morceau par morceau')
    card(c, t, p, 90, 540, 900, 440, LIGHT, 36, 'up')
    if prog(t, p, 0.5) > 0.4:
        small(c, 'Le modèle écrit le résultat', 140, 600, 20, DARK)
        toks = ['17', '468', '9', '?']
        x = 140
        for k, s in enumerate(toks):
            hot = k == 3
            w = chip(c, t, p + 0.2 + k * 0.25, s, x, 640, RED if hot else PLL, WHITE if hot else DARK, 44)
            x += w + 18
        pb = S.cue('le plus probable')
        if t >= pb:
            for k, (s, fr) in enumerate([('1', 0.6), ('3', 0.45), ('7', 0.3)]):
                y = 780 + k * 60
                plain(c, s, 160, y + 32, 30, DARK)
                bar(c, t, pb + k * 0.1, 210, y + 8, 380, 30, fr, RED if k == 0 else PL, WHITE, 0.6)
            small(c, 'Chiffre suivant', 630, 815, 18, DARK)
            small(c, 'le plus probable', 630, 845, 18, RED)
    j = S.cue('au jugé')
    card(c, t, j, 90, 1020, 900, 410, DARK, 36, 'up')
    if prog(t, j, 0.5) > 0.4:
        icon(c, t, j + 0.1, 'brain', 200, 1140, 80, WHITE)
        reveal_plain(c, t, j + 0.2, 'Une réponse au jugé', 290, 1155, 36, WHITE, 'Medium')
        ps = S.cue('sur papier')
        if t >= ps:
            icon(c, t, ps, 'doc', 200, 1310, 80, RED)
            reveal_plain(c, t, ps + 0.1, "Pas d'opération posée", 290, 1325, 36, RED, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Le principe', 'Écrire, exécuter, *lire*')
    steps = [('code', 'Écrit', 'écrit un petit'), ('lock', 'Exécute', "l'exécute"),
             ('eye', 'Lit', 'lit le résultat')]
    for k, (ic, s, kw) in enumerate(steps):
        at = S.cue(kw)
        x = 90 + k * 315
        step_box(c, t, at, x, 545, 270, ic, s, k == 1)
        if k < 2:
            arrow(c, t, S.cue(steps[k + 1][2]) - 0.2, x + 275, 645, x + 310, 645, DARK, 5, 12)
    bs = S.cue('bac à sable')
    if t >= bs:
        chip(c, t, bs, 'Bac à sable isolé', 540, 775, RED, WHITE, 28, align='center')
    uses = [('target', 'Calculs exacts', 'calculs exacts'), ('doc', 'Analyse de fichiers', "analyse d'un fichier"),
            ('bolt', 'Graphiques', 'graphiques'), ('db', 'Transformation de données', 'transformation')]
    for k, (ic, s, kw) in enumerate(uses):
        at = S.cue(kw)
        y = 870 + k * 140
        card(c, t, at, 90, y, 900, 120, LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, 160, y + 60, 50, RED)
            reveal_plain(c, t, at + 0.15, s, 220, y + 72, 34, DARK, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Il se corrige', 'Une erreur ? *Il relance.*')
    e = S.cue('le code échoue')
    card(c, t, e, 90, 540, 900, 300, DARK, 36, 'up')
    if prog(t, e, 0.5) > 0.4:
        small(c, 'Sortie', 140, 600, 20, WHITE)
        plain(c, 'pd.to_datetime(df["date"])', 140, 665, 32, WHITE)
        me = S.cue("message d'erreur")
        if t >= me:
            reveal_plain(c, t, me, 'Erreur : format "31/12/2025"', 140, 735, 30, RED, 'Medium')
            reveal_plain(c, t, me + 0.15, 'non reconnu', 140, 785, 30, RED, 'Medium')
    loop = [('eye', 'Lit l\'erreur', "message d'erreur"), ('code', 'Corrige', 'corrige son'),
            ('bolt', 'Relance', 'et relance')]
    for k, (ic, s, kw) in enumerate(loop):
        at = S.cue(kw)
        x = 90 + k * 315
        step_box(c, t, at + 0.3, x, 900, 270, ic, s, k == 2)
        if k < 2:
            arrow(c, t, S.cue(loop[k + 1][2]), x + 275, 1000, x + 310, 1000, DARK, 5, 12)
    rc = S.cue('puis recalcule')
    card(c, t, rc, 90, 1160, 900, 260, LIGHT, 36, 'up')
    if prog(t, rc, 0.5) > 0.4:
        icon(c, t, rc + 0.1, 'check', 170, 1290, 60, RED)
        reveal_plain(c, t, rc + 0.2, 'Dates converties, total recalculé', 240, 1303, 34, DARK, 'Medium')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Trois *garde-fous*')
    rows = [('lock', 'Isoler : pas de réseau, pas de secrets', 'isolez'),
            ('doc', 'Journaliser le code exécuté', 'journalisez'),
            ('eye', 'Vérifier les résultats', 'vérifiez')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 200
        card(c, t, at, 90, y, 900, 175, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 88, 55, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 88, 56, RED)
            text_block(c, t, at + 0.15, s, 260, y + 100, 34, 'Medium', DARK, RED, maxw=700, max_lines=1)
    mq = S.cue('une mauvaise question')
    card(c, t, mq, 90, 1170, 900, 250, RED, 36, 'up')
    if prog(t, mq, 0.5) > 0.4:
        icon(c, t, mq + 0.1, 'target', 180, 1295, 70, WHITE)
        reveal_plain(c, t, mq + 0.2, 'Code juste,', 260, 1280, 38, WHITE)
        reveal_plain(c, t, mq + 0.35, 'mauvaise question ?', 260, 1340, 38, WHITE)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quels *calculs ou fichiers* doivent passer par du code ?', 'Quels calculs'),
        ('Environnement *isolé*, sans réseau ni secrets ?', 'Notre environnement'),
        ('Qui *vérifie les chiffres* avant diffusion ?', 'Et qui vérifie'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Pour les chiffres, un modèle qui *calcule avec du code*.', 'pour les chiffres'),
        ('Isolez, journalisez, *vérifiez*.', 'Isolez'),
    ], '85 · Modèles multilingues')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Demandez à un modèle de multiplier deux grands nombres de tête : "
        "il peut se tromper, avec aplomb. "
        "Donnez-lui un outil pour exécuter du code : il calcule juste.")),
    dict(kind='content', draw=s2, name='Pourquoi il calcule mal', text=(
        "Un LLM, un grand modèle de langage, produit le texte morceau par morceau. "
        "Il ne pose pas l'opération : il choisit le chiffre suivant le plus probable. "
        "Comme quelqu'un qui répond au jugé, "
        "sans poser la multiplication sur papier. "
        "Et en général, plus le nombre est long, plus le risque d'erreur grandit.")),
    dict(kind='content', draw=s3, name='Écrire, exécuter, lire', text=(
        "Avec un outil d'exécution de code, le modèle écrit un petit programme, "
        "l'exécute dans un environnement isolé, appelé bac à sable, puis lit le résultat. "
        "Calculs exacts, analyse d'un fichier de ventes, graphiques, "
        "transformation de données : tout passe par le code. "
        "Le calcul est fait par la machine, pas deviné.")),
    dict(kind='content', draw=s4, name='Il corrige son code', text=(
        "Et si le code échoue ? L'agent lit le message d'erreur, corrige son programme "
        "et relance. Par exemple, une colonne de dates au mauvais format : "
        "il le détecte, convertit les dates, puis recalcule. "
        "C'est une boucle : écrire, exécuter, lire, corriger.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, trois garde-fous. Isolez l'environnement : pas d'accès au réseau, "
        "aucun secret, comme des mots de passe ou des clés. "
        "Journalisez le code exécuté, pour pouvoir le relire. "
        "Et vérifiez les résultats : un code juste peut répondre à une mauvaise question.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quels calculs ou quels fichiers doivent passer par du code ? "
        "Notre environnement est-il vraiment isolé, sans réseau ni secrets ? "
        "Et qui vérifie les chiffres avant qu'ils ne partent ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : pour les chiffres, préférez un modèle qui calcule avec du code "
        "à un modèle qui devine. Isolez, journalisez, vérifiez. "
        "Prochaine capsule : les modèles multilingues, "
        "et pourquoi la qualité varie d'une langue à l'autre.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
