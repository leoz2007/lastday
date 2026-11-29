from engine import *  # noqa
from engine import _paint  # noqa

NUM = 103
TITLE = 'DESIGN CONVERSATIONNEL'
FULL_TITLE = 'Design conversationnel'
SLUG = 'design_conversationnel'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def bubble(c, t, at, x, y, w, h, fill, side='left'):
    """Bulle de conversation avec petite pointe."""
    p = card(c, t, at, x, y, w, h, fill, 26, side)
    if p > 0.6:
        path = skia.Path()
        if side == 'left':
            path.moveTo(x + 20, y + h - 30); path.lineTo(x - 14, y + h + 6); path.lineTo(x + 50, y + h - 4)
        else:
            path.moveTo(x + w - 20, y + h - 30); path.lineTo(x + w + 14, y + h + 6)
            path.lineTo(x + w - 50, y + h - 4)
        path.close()
        c.drawPath(path, _paint(fill))
    return p


def s1(c, t, S):
    opening(c, t, S, CAP, 'Même modèle, *deux* assistants.')
    a = S.cue("L'un répond")
    card(c, t, a, 90, 830, 430, 600, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Assistant A', 130, 890, 20, DARK)
        bubble(c, t, a + 0.2, 130, 930, 350, 110, PLL, 'left')
        if t >= a + 0.4:
            plain(c, 'Court et juste.', 160, 997, 30, DARK)
        icon(c, t, a + 0.6, 'check', 305, 1250, 70, RED)
    b = S.cue("L'autre")
    card(c, t, b, 560, 830, 430, 600, WHITE, 32, 'up')
    if prog(t, b, 0.5) > 0.4:
        small(c, 'Assistant B', 600, 890, 20, DARK)
        bubble(c, t, b + 0.2, 600, 930, 350, 460, PLL, 'left')
        for k in range(9):
            w = 290 if k % 3 != 2 else 200
            bar(c, t, b + 0.3 + k * 0.08, 630, 965 + k * 44, w, 18, 1.0, PL, PLL, 0.3)
    dc = S.cue('design conversationnel')
    if t >= dc:
        chip(c, t, dc, 'Design conversationnel', 540, 750, RED, WHITE, 30, align='center')


def s2(c, t, S):
    header(c, t, S, 'Persona et longueur', 'Qui parle, et *combien*')
    p = S.cue('la persona')
    card(c, t, p, 90, 540, 900, 440, LIGHT, 32, 'up')
    if prog(t, p, 0.5) > 0.4:
        small(c, 'Persona · le personnage', 140, 600, 20, DARK)
        c.drawCircle(230, 760, 80, _paint(WHITE))
        icon(c, t, p + 0.1, 'user', 230, 760, 90, RED)
        cb = S.cue('conseiller bancaire')
        if t >= cb:
            reveal_plain(c, t, cb, 'Conseiller posé', 350, 720, 40, DARK)
            chip(c, t, cb + 0.3, 'Sobre', 350, 760, WHITE, DARK, 28)
            chip(c, t, cb + 0.5, 'Vouvoiement', 500, 760, WHITE, DARK, 28)
        an = S.cue('animateur')
        if t >= an:
            icon(c, t, an, 'cross', 380, 900, 36, RED)
            reveal_plain(c, t, an + 0.1, 'Pas un animateur de jeu', 420, 912, 30, DARK)
    lg = S.cue('la longueur')
    card(c, t, lg, 90, 1010, 900, 420, LIGHT, 32, 'up')
    if prog(t, lg, 0.5) > 0.4:
        small(c, 'Longueur sur mobile · exemple', 140, 1070, 20, DARK)
        icon(c, t, lg + 0.1, 'check', 180, 1150, 40, RED)
        plain(c, 'Trois phrases', 230, 1162, 30, DARK)
        bar(c, t, lg + 0.2, 500, 1135, 440, 34, 0.25, RED, WHITE, 0.6)
        pg = S.cue('une page')
        icon(c, t, pg, 'cross', 180, 1240, 36, DARK)
        if t >= pg:
            plain(c, 'Une page', 230, 1252, 30, DARK)
        bar(c, t, pg, 500, 1225, 440, 34, 1.0, PL, WHITE, 0.8)
        ec = S.cue('noir sur blanc')
        if t >= ec:
            icon(c, t, ec, 'doc', 180, 1345, 50, DARK)
            reveal_plain(c, t, ec + 0.1, "Écrit dans les instructions", 230, 1360, 30, DARK)


def s3(c, t, S):
    header(c, t, S, 'Clarifier', 'Demander plutôt que *deviner*')
    u = S.cue('mon contrat')
    card(c, t, u, 90, 540, 900, 520, LIGHT, 32, 'up')
    if prog(t, u, 0.5) > 0.4:
        small(c, 'Exemple', 140, 600, 20, DARK)
        bubble(c, t, u + 0.2, 470, 630, 470, 100, DARK, 'right')
        if t >= u + 0.4:
            plain(c, '« Mon contrat... »', 500, 693, 32, WHITE)
        tr = S.cue('il en a trois')
        if t >= tr:
            small(c, 'Trois contrats possibles', 940, 780, 18, DARK, align='right')
        dm = S.cue('demander lequel')
        bubble(c, t, dm, 140, 810, 560, 100, WHITE, 'left')
        if t >= dm + 0.2:
            plain(c, '« Lequel ? »', 170, 873, 32, DARK)
        x = 140
        for k, s in enumerate(['Auto', 'Habitation', 'Santé']):
            x += chip(c, t, dm + 0.4 + k * 0.15, s, x, 950, RED, WHITE, 30) + 20
    rg = S.cue('Règle utile')
    card(c, t, rg, 90, 1090, 900, 340, LIGHT, 32, 'up')
    if prog(t, rg, 0.5) > 0.4:
        small(c, 'Règle utile', 140, 1150, 20, DARK)
        ec = S.cue('coûterait cher')
        if t >= ec:
            icon(c, t, ec, 'coin', 190, 1225, 50, RED)
            reveal_plain(c, t, ec + 0.1, 'Erreur coûteuse : demander', 250, 1238, 32, DARK)
        hy = S.cue('hypothèse explicite')
        if t >= hy:
            icon(c, t, hy, 'chat', 190, 1340, 50, DARK)
            reveal_plain(c, t, hy + 0.1, 'Sinon : hypothèse annoncée', 250, 1353, 32, DARK)


def s4(c, t, S):
    header(c, t, S, 'Cas difficiles', 'Erreur, hors périmètre, *fin*')
    rows = [('Erreur', "Admettre, proposer une suite", 'Une erreur', 'cross'),
            ('Hors périmètre', 'Refuser poliment, orienter', 'hors périmètre', 'shield'),
            ('Fin', 'Récapituler, sans relancer', 'Et la fin', 'check')]
    for k, (lab, s, kw, ic) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 300
        card(c, t, at, 90, y, 900, 270, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(190, y + 135, 70, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 190, y + 135, 70, RED)
            small(c, lab, 300, y + 110, 22, DARK)
            reveal_plain(c, t, at + 0.2, s, 300, y + 170, 36, DARK)
    md = S.cue('conseil médical')
    if t >= md:
        small(c, 'Ex. conseil médical à un assistant bancaire', 300, 545 + 300 + 225, 16, RED)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Une *charte* des échanges')
    ex = S.cue('bons et de mauvais')
    for k, (s, ic, fill, fg) in enumerate([('Bon échange', 'check', RED, WHITE),
                                           ('Mauvais échange', 'cross', LIGHT, DARK)]):
        at = ex + k * 0.3
        x = 90 + k * 460
        card(c, t, at, x, 540, 440, 300, fill, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, 'chat', x + 110, 650, 70, fg)
            icon(c, t, at + 0.2, ic, x + 330, 650, 56, fg)
            plain(c, s, x + 220, 790, 32, fg, 'Medium', 'center')
    ts = S.cue('servent de tests')
    if t >= ts:
        reveal_plain(c, t, ts, 'Guides pour l\'équipe, et tests', 540, 900, 30, DARK, 'Medium', 'center')
    vu = S.cue('vrais utilisateurs')
    card(c, t, vu, 90, 950, 900, 220, LIGHT, 32, 'up')
    if prog(t, vu, 0.5) > 0.4:
        for k in range(4):
            icon(c, t, vu + 0.1 + k * 0.1, 'user', 170 + k * 100, 1050, 60, DARK)
        reveal_plain(c, t, vu + 0.4, 'De vrais utilisateurs', 580, 1040, 32, DARK)
        au = S.cue('autrement que prévu')
        if t >= au:
            reveal_plain(c, t, au, 'Demandes imprévues', 580, 1095, 30, RED)
    mq = S.cue('la marque')
    card(c, t, mq, 90, 1200, 900, 230, RED, 32, 'up')
    if prog(t, mq, 0.5) > 0.4:
        icon(c, t, mq + 0.1, 'target', 180, 1315, 70, WHITE)
        reveal_plain(c, t, mq + 0.2, 'Cohérent avec la marque', 260, 1300, 36, WHITE)
        reveal_plain(c, t, mq + 0.35, 'sur tous les canaux', 260, 1355, 30, WHITE)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Qui est la persona, et quel *ton* refuse-t-elle ?', 'Qui est la persona'),
        ("Quand l'assistant doit-il *demander* plutôt que deviner ?", "Quand l'assistant"),
        ('Sur quels *vrais échanges* l\'a-t-on testé ?', 'Et sur quels'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Un assistant se conçoit : *persona, règles et limites*.', 'un assistant se conçoit'),
        ("Des exemples d'échanges, et des tests avec de *vrais utilisateurs*.", "Écrivez des exemples"),
    ], "104 · Fixer le prix d'un produit IA")


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Deux assistants peuvent utiliser le même modèle, et offrir deux expériences opposées. "
        "L'un répond court et juste. L'autre noie l'utilisateur sous des paragraphes. "
        "La différence ne vient pas du modèle : elle vient du design conversationnel.")),
    dict(kind='content', draw=s2, name='Persona et longueur des réponses', text=(
        "D'abord, la persona, c'est-à-dire le personnage : qui parle, et avec quel ton. "
        "Un conseiller bancaire posé, pas un animateur de jeu télévisé. "
        "Puis la longueur des réponses : sur mobile, trois phrases valent souvent mieux qu'une page. "
        "Écrivez ces choix noir sur blanc, dans les instructions de l'assistant.")),
    dict(kind='content', draw=s3, name='Clarifier ou deviner', text=(
        "Ensuite, quand poser une question de clarification ? "
        "Si l'utilisateur écrit « mon contrat », et qu'il en a trois, mieux vaut demander lequel que deviner. "
        "Mais trop de questions fatiguent. Règle utile : demandez quand une erreur coûterait cher, "
        "sinon avancez avec une hypothèse explicite.")),
    dict(kind='content', draw=s4, name='Erreurs, hors périmètre et fin', text=(
        "Prévoyez aussi les cas difficiles. Une erreur ? L'assistant l'admet et propose une suite. "
        "Une demande hors périmètre, comme un conseil médical posé à un assistant bancaire ? "
        "Il refuse poliment et oriente. Et la fin : il récapitule, vérifie que le besoin est couvert, "
        "sans relancer à l'infini.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, écrivez des exemples de bons et de mauvais échanges, comme une charte éditoriale. "
        "Ils guident l'équipe et servent de tests. "
        "Puis testez avec de vrais utilisateurs : ils formulent leurs demandes autrement que prévu. "
        "Enfin, vérifiez la cohérence avec la marque, sur tous les canaux.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. Qui est la persona, et quel ton refuse-t-elle ? "
        "Quand l'assistant doit-il demander plutôt que deviner ? "
        "Et sur quels vrais échanges l'avez-vous testé ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un assistant se conçoit comme un produit, avec une persona, des règles et des limites. "
        "Écrivez des exemples d'échanges, et testez avec de vrais utilisateurs. "
        "Prochaine capsule : fixer le prix d'un produit IA, quand chaque usage a un coût.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
