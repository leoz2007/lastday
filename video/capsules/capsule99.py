from engine import *  # noqa
from engine import _paint  # noqa

NUM = 99
TITLE = 'RECHERCHE APPROFONDIE'
FULL_TITLE = 'Agents de recherche approfondie'
SLUG = 'agents_recherche_approfondie'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def src_row(c, t, at, x, y, w, name, state):
    """Ligne de source : pictogramme doc + nom + état ('ok', 'warn')."""
    card(c, t, at, x, y, w, 76, WHITE, 22, 'left')
    if prog(t, at, 0.5) <= 0.4:
        return
    icon(c, t, at + 0.05, 'doc', x + 50, y + 38, 36, DARK)
    plain(c, name, x + 95, y + 50, 28, DARK)
    cx = x + w - 50
    if state == 'ok':
        c.drawCircle(cx, y + 38, 24, _paint(DARK))
        icon(c, t, at + 0.2, 'check', cx, y + 38, 30, WHITE)
    else:
        c.drawCircle(cx, y + 38, 24, _paint(RED))
        icon(c, t, at + 0.2, 'cross', cx, y + 38, 30, WHITE)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Il ne répond pas : il *enquête*.')
    q = S.cue('une question')
    card(c, t, q, 90, 830, 900, 150, WHITE, 32, 'up')
    if prog(t, q, 0.5) > 0.4:
        icon(c, t, q + 0.1, 'chat', 170, 905, 56, DARK)
        reveal_plain(c, t, q + 0.2, "« Où en est le marché ? »", 240, 918, 36, DARK)
    m = S.cue("quelques minutes")
    if t >= m:
        icon(c, t, m, 'clock', 160, 1060, 60, WHITE)
        bar(c, t, m + 0.1, 230, 1044, 760, 32, 1.0, RED, PL, 2.0)
    r = S.cue('un rapport de plusieurs pages')
    card(c, t, r, 90, 1130, 900, 290, WHITE, 32, 'up')
    if prog(t, r, 0.5) > 0.4:
        small(c, 'Rapport', 140, 1190, 20, DARK)
        for k in range(3):
            rrect(c, 140, 1220 + k * 44, 500 - k * 80, 20, 10, PLL)
        x = 140
        for k in range(4):
            x += chip(c, t, r + 0.4 + k * 0.15, f'[{k + 1}]', x, 1340, RED, WHITE, 26) + 14
        reveal_plain(c, t, r + 1.0, 'sources', x + 10, 1376, 30, DARK, 'Medium')
        icon(c, t, r + 0.2, 'search', 880, 1260, 90, DARK)


def s2(c, t, S):
    header(c, t, S, 'Le principe', 'Décomposer, chercher, *recouper*')
    steps = [('Décomposer', 'target', 'décompose'), ('Chercher', 'search', 'il cherche'),
             ('Lire', 'eye', 'il lit'), ('Recouper', 'check', 'recoupe'), ('Rédiger', 'doc', 'rédige')]
    for k, (s, ic, kw) in enumerate(steps):
        at = S.cue(kw)
        y = 545 + k * 172
        hot = k == 4
        card(c, t, at, 90, y, 900, 140, RED if hot else LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(170, y + 70, 46, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 170, y + 70, 48, RED)
            reveal_plain(c, t, at + 0.15, s, 250, y + 84, 38, WHITE if hot else DARK, 'Medium')
        if k == 0 and t >= S.cue('sous-questions'):
            sq = S.cue('sous-questions')
            for j in range(3):
                chip(c, t, sq + j * 0.15, f'Q{j + 1}', 640 + j * 110, y + 40, PL, DARK, 26)
        if k == 1 and t >= S.cue('web ou'):
            w = S.cue('web ou')
            chip(c, t, w, 'Web', 640, y + 40, PL, DARK, 26)
            chip(c, t, S.cue('documents internes'), 'Interne', 760, y + 40, PL, DARK, 26)
        if k == 4 and t >= S.cue('renvoie à sa source'):
            chip(c, t, S.cue('renvoie à sa source'), '[1] [2] [3]', 680, y + 40, WHITE, RED, 26)


def s3(c, t, S):
    header(c, t, S, 'Usages', 'Lent, mais *approfondi*')
    m = S.cue('plusieurs minutes')
    card(c, t, m, 90, 540, 900, 390, LIGHT, 36, 'up')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Une session · illustratif', 140, 600, 20, DARK)
        icon(c, t, m + 0.1, 'clock', 180, 700, 70, DARK)
        bar(c, t, m + 0.2, 260, 684, 680, 34, 1.0, RED, WHITE, 3.0)
        nr = S.cue('de nombreuses recherches')
        for k in range(16):
            dot(c, t, nr + k * 0.08, 175 + k * 50, 810, 13, DARK if k % 3 else RED)
        if t >= nr:
            small(c, 'Recherches et lectures', 140, 885, 20, DARK)
    uses = [('Veille', 'eye', 'la veille'), ('Marché', 'coin', 'analyse de marché'),
            ("État de l'art", 'brain', "l'état de l'art")]
    for k, (s, ic, kw) in enumerate(uses):
        at = S.cue(kw)
        x = 90 + k * 310
        card(c, t, at, x, 970, 280, 300, WHITE if k < 2 else RED, 32, 'up')
        if prog(t, at, 0.5) > 0.4:
            col = RED if k < 2 else WHITE
            icon(c, t, at + 0.1, ic, x + 140, 1080, 80, col)
            plain(c, s, x + 140, 1210, 30, DARK if k < 2 else WHITE, 'Medium', 'center')
        if k < 2 and prog(t, at, 0.5) > 0.4:
            outline_card(c, x, 970, 280, 300)
    ea = S.cue('ce qui existe déjà')
    if t >= ea:
        reveal_plain(c, t, ea, 'Faire le point sur un sujet', 540, 1360, 34, DARK, 'Medium', 'center')


def outline_card(c, x, y, w, h):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), 32, 32), _paint(PLL, 4))


def s4(c, t, S):
    header(c, t, S, 'Limites', 'Sourcé ne veut pas dire *vrai*')
    a = S.cue('peu fiable')
    card(c, t, a, 90, 540, 900, 450, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Sources du rapport', 140, 600, 20, DARK)
        src_row(c, t, a + 0.1, 140, 630, 800, 'Étude sectorielle', 'ok')
        src_row(c, t, a + 0.3, 140, 726, 800, 'Forum anonyme', 'warn')
        ci = S.cue('une citation')
        src_row(c, t, ci, 140, 822, 800, 'Citation hors contexte', 'warn')
        vf = S.cue('vérifiez-la')
        if t >= vf:
            chip(c, t, vf, 'À vérifier', 140, 916, RED, WHITE, 24)
    sd = S.cue('plus sûre')
    card(c, t, sd, 90, 1030, 435, 400, LIGHT, 36, 'up')
    if prog(t, sd, 0.5) > 0.4:
        small(c, 'Ton du rapport', 130, 1090, 20, DARK)
        text_block(c, t, sd + 0.1, '« C\'est *certain*. »', 130, 1180, 36, 'Medium', DARK, RED,
                   maxw=360, max_lines=2)
        plain(c, 'Assurance du texte', 130, 1245, 24, DARK)
        bar(c, t, sd + 0.3, 130, 1262, 355, 26, 0.95, RED, WHITE)
        plain(c, 'Solidité des sources', 130, 1340, 24, DARK)
        bar(c, t, sd + 0.5, 130, 1357, 355, 26, 0.45, PL, WHITE)
    co = S.cue('un coût')
    card(c, t, co, 555, 1030, 435, 400, DARK, 36, 'up')
    if prog(t, co, 0.5) > 0.4:
        icon(c, t, co + 0.1, 'coin', 772, 1180, 100, WHITE)
        plain(c, 'Calcul intensif', 772, 1320, 32, WHITE, 'Medium', 'center')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Cadrer *la demande*')
    rows = [('target', 'Question et périmètre', 'le périmètre'),
            ('doc', 'Sources exigées', 'exigez les sources'),
            ('user', 'Relecture des points clés', 'par un expert'),
            ('lock', 'Droits respectés en interne', 'sources internes')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 180
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 36, DARK, 'Medium')
    pe = S.cue('période')
    if t >= pe:
        small(c, 'Périmètre · exemple', 90, 1300, 20, DARK)
        x = 90
        for k, s in enumerate(['Période', 'Pays', 'Types de sources']):
            x += chip(c, t, pe + k * 0.2, s, x, 1330, PLL, DARK, 28) + 14


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelle question précise, sur quel *périmètre* ?', 'Quelle question'),
        ('Quelles sources sont *acceptées*, lesquelles exclues ?', 'Quelles sources'),
        ('Qui *relit* le rapport avant la décision ?', 'Qui relit'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Il décompose, cherche, recoupe et rédige un rapport *sourcé*.', 'un agent de recherche'),
        ('Il fait gagner du temps ; la *vérification* reste la vôtre.', 'gagner du temps'),
    ], "100 · Agents d'analyse de données")


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Une question, quelques minutes d'attente, et un rapport de plusieurs pages, avec ses sources. "
        "C'est le travail d'un agent de recherche approfondie, en anglais deep research. "
        "Il ne répond pas du premier coup : il enquête.")),
    dict(kind='content', draw=s2, name='Comment il travaille', text=(
        "D'abord, il décompose la question en sous-questions. "
        "Puis il cherche dans de nombreuses sources, sur le web ou dans vos documents internes. "
        "Il lit, il recoupe les informations, puis il rédige un rapport où chaque affirmation renvoie à sa source. "
        "Comme un documentaliste qui monte un dossier.")),
    dict(kind='content', draw=s3, name='Le temps et les usages', text=(
        "Ce travail prend plusieurs minutes, parfois davantage. "
        "C'est normal : l'agent enchaîne de nombreuses recherches et lectures. "
        "Il est utile pour la veille, l'analyse de marché ou l'état de l'art, "
        "c'est-à-dire faire le point sur ce qui existe déjà sur un sujet.")),
    dict(kind='content', draw=s4, name='Les limites', text=(
        "Mais il a ses limites. Une source peu fiable peut se glisser dans le rapport. "
        "Une citation peut ne pas dire ce que l'agent lui fait dire : vérifiez-la. "
        "La synthèse paraît parfois plus sûre d'elle que ses sources. "
        "Et chaque rapport a un coût, car il demande beaucoup de calcul.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, cadrez la demande. Précisez la question et le périmètre : période, pays, types de sources. "
        "Exigez les sources pour chaque point important. "
        "Faites relire les points clés par un expert. "
        "Et pour les sources internes, l'agent ne doit voir que les documents auxquels l'utilisateur a droit.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelle question précise, et sur quel périmètre ? "
        "Quelles sources sont acceptées, et lesquelles sont exclues ? "
        "Et qui relit le rapport avant qu'il serve à décider ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un agent de recherche approfondie décompose, cherche, lit et recoupe, puis rédige un rapport sourcé. "
        "Il fait gagner du temps, mais la vérification reste la vôtre. "
        "Prochaine capsule : les agents d'analyse de données, de la question métier jusqu'au graphique.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
