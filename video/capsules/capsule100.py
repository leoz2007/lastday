from engine import *  # noqa
from engine import _paint  # noqa

NUM = 100
TITLE = 'ANALYSE DE DONNÉES'
FULL_TITLE = "Agents d'analyse de données"
SLUG = 'agents_analyse_donnees'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def mini_chart(c, t, at, x, y, w, h, vals, hot=None, col=PL):
    """Petit histogramme qui pousse : vals entre 0 et 1, base en y + h."""
    n = len(vals)
    bw = w / n * 0.62
    for k, v in enumerate(vals):
        p = ease(prog(t, at + k * 0.08, 0.5))
        if p <= 0:
            continue
        bh = max(8, h * v * p)
        rrect(c, x + k * w / n, y + h - bh, bw, bh, 8, RED if k == hot else col)


def step_card(c, t, at, x, y, w, h, ic, s, hot=False):
    card(c, t, at, x, y, w, h, RED if hot else LIGHT, 32, 'pop')
    if prog(t, at, 0.5) > 0.4:
        c.drawCircle(x + w / 2, y + 80, 50, _paint(WHITE))
        icon(c, t, at + 0.1, ic, x + w / 2, y + 80, 52, RED)
        plain(c, s, x + w / 2, y + h - 40, 32, WHITE if hot else DARK, 'Medium', 'center')


def s1(c, t, S):
    opening(c, t, S, CAP, 'Centième : de la question au *graphique*.')
    a = S.t0 + 0.6
    card(c, t, a, 90, 830, 280, 280, RED, 140, 'pop')
    if prog(t, a, 0.5) > 0.4:
        plain(c, '100', 230, 1000, 96, WHITE, 'Medium', 'center')
    mc = S.cue('merci')
    if t >= mc:
        reveal_plain(c, t, mc, 'Merci de nous suivre !', 410, 990, 40, WHITE, 'Medium')
    q = S.cue('combien de clients')
    card(c, t, q, 90, 1150, 520, 270, WHITE, 32, 'up')
    if prog(t, q, 0.5) > 0.4:
        icon(c, t, q + 0.1, 'chat', 160, 1220, 50, DARK)
        small(c, 'Question métier', 210, 1228, 20, DARK)
        text_block(c, t, q + 0.2, 'Clients perdus ce *trimestre* : pourquoi ?', 130, 1300, 32,
                   'Medium', DARK, RED, maxw=440, max_lines=2)
    g = S.cue("jusqu'au graphique")
    arrow(c, t, g, 625, 1285, 680, 1285, WHITE, 6, 18)
    card(c, t, g + 0.1, 700, 1150, 290, 270, WHITE, 32, 'up')
    if prog(t, g + 0.1, 0.5) > 0.4:
        mini_chart(c, t, g + 0.3, 740, 1200, 220, 180, [0.4, 0.55, 0.5, 0.9], hot=3)


def s2(c, t, S):
    header(c, t, S, 'Le principe', 'Comprendre, coder, *montrer*')
    steps = [(90, 560, 'chat', 'Comprendre', 'il comprend'),
             (550, 560, 'db', 'Trouver', 'trouve les tables'),
             (550, 880, 'code', 'Exécuter', 'il écrit du code'),
             (90, 880, 'eye', 'Montrer', 'produit tableaux')]
    for k, (x, y, ic, s, kw) in enumerate(steps):
        step_card(c, t, S.cue(kw), x, y, 440, 280, ic, s, hot=(k == 3))
    arrow(c, t, S.cue('trouve les tables') - 0.2, 535, 700, 548, 700, DARK, 6, 16)
    arrow(c, t, S.cue('il écrit du code') - 0.2, 770, 845, 770, 878, DARK, 6, 16)
    arrow(c, t, S.cue('produit tableaux') - 0.2, 548, 1020, 535, 1020, DARK, 6, 16)
    sq = S.cue('requête SQL')
    card(c, t, sq, 90, 1190, 900, 240, DARK, 32, 'up')
    if prog(t, sq, 0.5) > 0.4:
        small(c, 'Requête SQL · exemple', 140, 1245, 20, WHITE)
        reveal_plain(c, t, sq + 0.2, 'SELECT mois, COUNT(client)', 140, 1310, 32, WHITE, 'Medium')
        reveal_plain(c, t, sq + 0.4, 'FROM resiliations GROUP BY mois', 140, 1365, 32, RED, 'Medium')
    cm = S.cue('les commente')
    if t >= cm:
        chip(c, t, cm, 'Commenté', 370, 900, WHITE, DARK, 20)


def s3(c, t, S):
    header(c, t, S, 'La boucle', 'Il se trompe, *il corrige*')
    e = S.cue('la requête échoue')
    card(c, t, e, 90, 540, 900, 300, DARK, 32, 'up')
    if prog(t, e, 0.5) > 0.4:
        small(c, 'Exécution', 140, 600, 20, WHITE)
        fixd = S.cue('la corrige')
        if t < fixd:
            icon(c, t, e + 0.2, 'cross', 170, 700, 46, RED)
            reveal_plain(c, t, e + 0.2, 'Erreur : colonne inconnue', 220, 712, 34, WHITE, 'Medium')
        else:
            icon(c, t, fixd, 'check', 170, 700, 46, RED)
            reveal_plain(c, t, fixd, 'Requête corrigée, relancée', 220, 712, 34, WHITE, 'Medium')
        ng = S.cue("chiffre d'affaires négatif")
        if t >= ng:
            chip(c, t, ng, 'Total : -12 000 € ?', 140, 760, RED, WHITE, 28)
            vr = S.cue('vérifie')
            if t >= vr:
                chip(c, t, vr, 'Vérification', 440, 760, WHITE, DARK, 28)
    nodes = [(540, 960, 'Essayer', 'essayer'), (820, 1260, 'Observer', 'observer'),
             (260, 1260, 'Corriger', 'corriger')]
    for k, (cx, cy, s, kw) in enumerate(nodes):
        at = S.cue(kw)
        box(c, t, at, cx - 150, cy - 60, 300, 120, s, RED if k == 0 else LIGHT,
            WHITE if k == 0 else DARK, 36, 'Medium', 60, 'pop')
    eo = S.cue('observer')
    arrow(c, t, eo, 660, 1030, 760, 1190, DARK, 6, 18)
    co = S.cue('corriger')
    arrow(c, t, co, 665, 1260, 420, 1260, DARK, 6, 18)
    bo = S.cue("c'est une boucle")
    arrow(c, t, bo, 300, 1190, 420, 1030, RED, 6, 18)


def risk(c, t, at, x, y, w, h, title):
    card(c, t, at, x, y, w, h, LIGHT, 32, 'up')
    ok = prog(t, at, 0.5) > 0.4
    if ok:
        small(c, title, x + 30, y + 55, 20, DARK)
    return ok


def s4(c, t, S):
    header(c, t, S, 'Risques', 'Rapide, pas *infaillible*')
    w, h = 435, 420
    a = S.cue('client actif')
    if risk(c, t, a, 90, 540, w, h, 'Définition ambiguë'):
        plain(c, '« Client actif » ?', 120, 640, 32, DARK)
        chip(c, t, a + 0.3, 'Connecté', 120, 690, WHITE, DARK, 28)
        chip(c, t, a + 0.5, 'A acheté', 120, 770, WHITE, DARK, 28)
        ch = S.cue('en choisit une')
        if t >= ch:
            chip(c, t, ch, 'Choix implicite', 120, 860, RED, WHITE, 28)
    j = S.cue('une jointure fausse')
    if risk(c, t, j, 555, 540, w, h, 'Jointure fausse'):
        for k in range(2):
            rrect(c, 590 + k * 190, 600 + 20, 160, 110, 16, WHITE)
            for r in range(3):
                rrect(c, 605 + k * 190, 640 + r * 30, 130, 16, 8, PL)
        dp = S.cue('dupliquer des lignes')
        arrow(c, t, dp, 772, 745, 772, 790, DARK, 6, 16)
        for r in range(4):
            col = RED if (r % 2 and t >= dp + 0.4) else PL
            if t >= dp:
                rrect(c, 640, 805 + r * 34, 270, 22, 10, col)
    cc = S.cue('corrélation')
    if risk(c, t, cc, 90, 1000, w, h, 'Corrélation, pas causalité'):
        pts = [(0.1, 0.2), (0.2, 0.3), (0.3, 0.25), (0.4, 0.45), (0.5, 0.5),
               (0.6, 0.55), (0.7, 0.7), (0.8, 0.65), (0.9, 0.85)]
        for k, (px, py) in enumerate(pts):
            dot(c, t, cc + 0.2 + k * 0.06, 140 + px * 340, 1360 - py * 260, 12, DARK)
        hc = S.cue('conclusions hâtives')
        if t >= cc + 0.8:
            chip(c, t, max(hc, cc + 0.8), 'Cause ?', 140, 1080, RED, WHITE, 26)
    sn = S.cue('certaines données')
    card(c, t, sn, 555, 1000, w, h, DARK, 32, 'up')
    if prog(t, sn, 0.5) > 0.4:
        icon(c, t, sn + 0.1, 'lock', 772, 1170, 100, WHITE)
        plain(c, 'Données sensibles', 772, 1320, 32, WHITE, 'Medium', 'center')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Quatre *parades*')
    rows = [('doc', 'Définitions validées', 'couche sémantique'),
            ('code', 'Code et étapes visibles', 'le code et les étapes'),
            ('lock', 'Droits en lecture seule', 'lecture seule'),
            ('user', 'Validation par un analyste', "la validation d'un analyste")]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 180
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 36, DARK, 'Medium')
    dc = S.cue('un dictionnaire')
    if t >= dc:
        small(c, 'Couche sémantique · exemple', 90, 1300, 20, DARK)
        x = 90
        for k, s in enumerate(['Client actif', 'Marge', "Taux d'attrition"]):
            x += chip(c, t, dc + k * 0.2, s, x, 1330, PLL, DARK, 28) + 14


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Nos indicateurs clés ont-ils une *définition validée* ?', 'Nos indicateurs'),
        ("Qui *relit* le code et les étapes de l'agent ?", 'Qui relit'),
        ('Quelles données lui sont *interdites* ou masquées ?', 'Quelles données'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("De la question au graphique, l'agent *se corrige* en route.", "l'agent va de la question"),
        ('Fiabilisez-le : *définitions validées*, code visible, droits limités.', 'Fiabilisez-le'),
    ], '101 · Agents asynchrones')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Centième capsule ! Merci de nous suivre jusqu'ici. "
        "Pour fêter ça, une question métier : combien de clients avons-nous perdus ce trimestre, et pourquoi ? "
        "Un agent d'analyse de données peut aller de cette question jusqu'au graphique.")),
    dict(kind='content', draw=s2, name='Comment il travaille', text=(
        "Voici comment il procède. Il comprend la question, puis trouve les tables utiles dans vos données. "
        "Il écrit du code ou une requête SQL, c'est-à-dire une instruction pour interroger une base, et l'exécute. "
        "Puis il produit tableaux et graphiques, et les commente.")),
    dict(kind='content', draw=s3, name="Il itère quand il se trompe", text=(
        "Sa force : il itère. Si la requête échoue, il lit le message d'erreur et la corrige. "
        "Si le résultat paraît absurde, par exemple un chiffre d'affaires négatif, il revient en arrière et vérifie. "
        "Essayer, observer, corriger : c'est une boucle, comme un analyste qui tâtonne.")),
    dict(kind='content', draw=s4, name='Les risques', text=(
        "Mais les risques sont réels. Que veut dire « client actif » ? "
        "Si la définition métier est ambiguë, l'agent en choisit une, sans forcément le dire. "
        "Une jointure fausse, c'est-à-dire un mauvais croisement de deux tables, peut dupliquer des lignes. "
        "Attention aussi aux conclusions hâtives : corrélation n'est pas causalité. "
        "Et certaines données sont sensibles.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, prévoyez quatre parades. "
        "Une couche sémantique, c'est-à-dire un dictionnaire de définitions validées par le métier. "
        "Le code et les étapes affichés, pour pouvoir vérifier. "
        "Des droits en lecture seule sur les données. "
        "Et, pour toute décision importante, la validation d'un analyste.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Nos indicateurs clés ont-ils une définition validée ? "
        "Qui relit le code et les étapes de l'agent ? "
        "Quelles données lui sont interdites, ou masquées ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : l'agent va de la question métier au graphique, et se corrige en route. "
        "Fiabilisez-le avec des définitions validées, un code visible et des droits limités. "
        "Prochaine capsule : les agents asynchrones, qui travaillent pendant que vous faites autre chose.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
