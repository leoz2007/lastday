from engine import *  # noqa
from engine import _paint  # noqa

NUM = 104
TITLE = "PRIX D'UN PRODUIT IA"
FULL_TITLE = "Fixer le prix d'un produit IA"
SLUG = 'prix_produit_ia'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def coins(c, t, at, x, y, n, color=DARK, step=58, s=44):
    for k in range(n):
        icon(c, t, at + k * 0.08, 'coin', x + k * step, y, s, color)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Votre meilleur client peut vous *coûter* cher.')
    a = S.cue('logiciel classique')
    card(c, t, a, 90, 860, 900, 260, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Coût par client · illustratif', 140, 920, 20, DARK)
        plain(c, 'Logiciel classique', 140, 990, 30, DARK)
        bar(c, t, a + 0.2, 480, 965, 460, 34, 0.08, PL, LIGHT, 0.5)
        ia = S.cue("Avec l'IA")
        if t >= ia:
            plain(c, 'Produit IA', 140, 1070, 30, DARK)
        bar(c, t, ia, 480, 1045, 460, 34, 0.55, RED, LIGHT, 0.8)
    fd = S.cue('le plus fidèle')
    card(c, t, fd, 90, 1160, 900, 250, RED, 32, 'up')
    if prog(t, fd, 0.5) > 0.4:
        icon(c, t, fd + 0.1, 'user', 190, 1285, 80, WHITE)
        reveal_plain(c, t, fd + 0.2, 'Le client le plus actif', 290, 1265, 36, WHITE)
        rt = S.cue('le moins rentable')
        if t >= rt:
            reveal_plain(c, t, rt, 'peut être le moins rentable', 290, 1325, 32, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Un coût variable', 'Chaque réponse *se paie*')
    tk = S.cue('des tokens')
    card(c, t, tk, 90, 540, 900, 260, LIGHT, 32, 'up')
    if prog(t, tk, 0.5) > 0.4:
        small(c, 'Tokens · des morceaux de texte', 140, 600, 20, DARK)
        x = 140
        for k, s in enumerate(['Fix', 'er', ' le', ' prix', ' d', "'un", ' produit']):
            x += chip(c, t, tk + 0.2 + k * 0.08, s.strip(), x, 640, PLL if k % 2 else PL, DARK, 30) + 10
        ot = S.cue("appels d'outils")
        if t >= ot:
            icon(c, t, ot, 'gear', 180, 750, 40, RED)
            reveal_plain(c, t, ot + 0.1, "+ des appels d'outils", 220, 762, 28, DARK)
    tx = S.cue('un taxi')
    if t >= tx:
        icon(c, t, tx, 'clock', 140, 860, 44, DARK)
        reveal_plain(c, t, tx + 0.1, 'Comme un taxi au compteur', 180, 872, 30, DARK)
    rows = [('Question courte', 'une question courte', 1),
            ('Long document', 'un long document', 4),
            ('Agent en plusieurs étapes', 'un agent', 8)]
    lo = S.cue('Un long document')
    card(c, t, lo, 90, 920, 900, 510, LIGHT, 32, 'up')
    if prog(t, lo, 0.5) > 0.4:
        small(c, 'Coût par demande · illustratif', 140, 980, 20, DARK)
        for k, (s, kw, n) in enumerate(rows):
            at = S.cue(kw)
            y = 1020 + k * 130
            if t >= at:
                reveal_plain(c, t, at, s, 140, y + 40, 30, DARK)
                coins(c, t, at + 0.2, 170, y + 85, n, RED if n > 4 else DARK, 52, 40)


def s3(c, t, S):
    header(c, t, S, 'Modèles de prix', 'Vendre un accès, un usage, *un résultat*')
    cols = [('Par siège', 'abonnement par siège', 'user', 'Prix par utilisateur', 'Simple à vendre'),
            ("À l'usage", "À l'usage", 'coin', 'Des crédits consommés', 'Payé selon la conso'),
            ('Au résultat', 'Au résultat', 'check', 'Par dossier traité', 'Parle au métier')]
    for k, (s, kw, ic, l1, l2) in enumerate(cols):
        at = S.cue(kw)
        x = 90 + k * 310
        hot = k == 2
        card(c, t, at, x, 560, 280, 600, RED if hot else LIGHT, 32, 'up')
        if prog(t, at, 0.5) > 0.4:
            fg = WHITE if hot else DARK
            c.drawCircle(x + 140, 700, 80, _paint(WHITE if not hot else DARK))
            icon(c, t, at + 0.1, ic, x + 140, 700, 80, RED if not hot else WHITE)
            plain(c, s, x + 140, 860, 34, fg, 'Medium', 'center')
            small(c, l1, x + 140, 930, 16, fg, align='center')
            text_block(c, t, at + 0.3, l2, x + 140, 1040, 28, 'Medium', fg, RED,
                       maxw=230, align='center', max_lines=2)
    df = S.cue('bien définir')
    card(c, t, df, 90, 1200, 900, 220, DARK, 32, 'up')
    if prog(t, df, 0.5) > 0.4:
        icon(c, t, df + 0.1, 'target', 180, 1310, 70, RED)
        reveal_plain(c, t, df + 0.2, "Mais qu'est-ce qu'un résultat ?", 260, 1295, 36, WHITE)
        reveal_plain(c, t, df + 0.35, 'À définir avec le client', 260, 1350, 28, WHITE)


def s4(c, t, S):
    header(c, t, S, 'Deux risques', 'La marge, ou *la facture*')
    gu = S.cue('gros utilisateurs')
    card(c, t, gu, 90, 540, 900, 430, LIGHT, 32, 'up')
    if prog(t, gu, 0.5) > 0.4:
        small(c, 'Au siège · coût par utilisateur · illustratif', 140, 600, 20, DARK)
        hs = [0.12, 0.18, 0.1, 0.15, 0.95, 0.14, 0.2, 0.85]
        base = 900
        for k, h in enumerate(hs):
            x = 160 + k * 96
            hh = h * 230
            p = ease(prog(t, gu + 0.2 + k * 0.06, 0.5))
            if p > 0:
                rrect(c, x, base - hh * p, 60, hh * p, 12, RED if h > 0.5 else PL)
        mg = S.cue('la marge')
        if t >= mg:
            c.drawLine(140, 760, 940, 760, _paint(DARK, 4))
            small(c, 'Prix du siège', 940, 745, 18, DARK, align='right')
        rrect(c, 140, base, 800, 4, 2, DARK)
    fc = S.cue('imprévisible')
    card(c, t, fc, 90, 1000, 900, 430, LIGHT, 32, 'up')
    if prog(t, fc, 0.5) > 0.4:
        small(c, "À l'usage · facture mensuelle du client", 140, 1060, 20, DARK)
        hs = [0.3, 0.55, 0.25, 0.9, 0.4, 0.7]
        base = 1360
        for k, h in enumerate(hs):
            x = 160 + k * 110
            hh = h * 230
            p = ease(prog(t, fc + 0.1 + k * 0.06, 0.5))
            if p > 0:
                rrect(c, x, base - hh * p, 70, hh * p, 12, PL)
        rrect(c, 140, base, 660, 4, 2, DARK)
        he = S.cue('il hésite')
        if t >= he:
            c.drawCircle(880, 1250, 60, _paint(RED))
            plain(c, '?', 880, 1275, 70, WHITE, 'Medium', 'center')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Les *leviers*')
    rows = [('target', 'Quotas et paliers d\'offre', 'Des quotas'),
            ('gear', 'Petit modèle pour trier', 'un petit modèle'),
            ('brain', 'Modèle puissant si besoin', 'plus puissant'),
            ('coin', 'Coût suivi par client', 'suivez le coût')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 190
        hot = k == 3
        card(c, t, at, 90, y, 900, 170, RED if hot else LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 85, 52, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 85, 54, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 98, 36, WHITE if hot else DARK)
    pj = S.cue('premier jour')
    if t >= pj:
        reveal_plain(c, t, pj, 'Dès le premier jour', 540, 1330, 34, RED, 'Medium', 'center')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Le client paie *un accès*, un usage ou un résultat ?', 'Que paie'),
        ('Et si un client consomme *dix fois plus* que prévu ?', 'Que se passe'),
        ('Suivez-vous le *coût de chaque client* ?', 'Et suivez-vous'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('En IA, *chaque usage coûte* : le prix doit protéger la marge.', 'en IA'),
        ('Un modèle de prix, des limites, et le *coût par client* suivi.', 'Choisissez'),
    ], '105 · Product discovery avec l\'IA')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Dans un logiciel classique, un client de plus ne coûte presque rien. "
        "Avec l'IA, chaque question posée a un coût. "
        "Résultat : votre client le plus fidèle peut devenir le moins rentable.")),
    dict(kind='content', draw=s2, name='Un coût variable à chaque usage', text=(
        "Pourquoi ? Chaque réponse consomme des tokens, ces morceaux de texte que le modèle lit et écrit, "
        "et parfois des appels d'outils. Comme un taxi au compteur : plus la course est longue, plus elle coûte. "
        "Un long document, ou un agent qui enchaîne les étapes, coûte bien plus qu'une question courte.")),
    dict(kind='content', draw=s3, name='Trois modèles de prix', text=(
        "Trois modèles de prix existent. L'abonnement par siège : un prix par utilisateur, simple à vendre. "
        "À l'usage, avec des crédits : le client paie ce qu'il consomme. "
        "Au résultat : par dossier traité, par exemple. "
        "Ce dernier parle au métier, mais exige de bien définir ce qu'est un résultat.")),
    dict(kind='content', draw=s4, name='Marge et facture imprévisible', text=(
        "Chaque modèle a ses risques. Au siège, quelques gros utilisateurs peuvent manger la marge. "
        "À l'usage, c'est le client qui subit : sa facture devient imprévisible, et il hésite à utiliser l'outil. "
        "Le prix répartit ce risque entre vous et lui.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, plusieurs leviers. Des quotas, et des paliers d'offre. "
        "Le choix du modèle par tâche : un petit modèle pour trier, un plus puissant seulement quand il le faut. "
        "Et surtout, suivez le coût par client dès le premier jour, pour voir qui est rentable.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. Que paie vraiment le client : un accès, une consommation, ou un résultat ? "
        "Que se passe-t-il si un client consomme dix fois plus que prévu ? "
        "Et suivez-vous le coût de chaque client ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : en IA, chaque usage coûte, donc le prix doit suivre la valeur sans laisser filer la marge. "
        "Choisissez un modèle de prix, posez des limites, et mesurez le coût par client. "
        "Prochaine capsule : la product discovery avec l'IA, pour prototyper et tester plus vite.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
