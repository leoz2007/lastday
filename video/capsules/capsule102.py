from engine import *  # noqa
from engine import _paint  # noqa

NUM = 102
TITLE = 'TRADUIRE, LOCALISER'
FULL_TITLE = 'Traduction et localisation'
SLUG = 'traduction_localisation'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def conv_row(c, t, at, y, lab, src, dst):
    """Ligne « source -> adapté » dans une carte."""
    if t < at:
        return
    small(c, lab, 140, y - 40, 18, DARK)
    chip(c, t, at, src, 140, y, WHITE, DARK, 30)
    arrow(c, t, at + 0.2, 470, y + 26, 560, y + 26, DARK, 5, 14)
    chip(c, t, at + 0.4, dst, 590, y, RED, WHITE, 30)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Juste mot pour mot, *raté* pour le lecteur.')
    a = S.cue('mot pour mot')
    card(c, t, a, 90, 830, 900, 230, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Traduction littérale · exemple', 140, 890, 20, DARK)
        icon(c, t, a + 0.1, 'doc', 180, 975, 56, DARK)
        reveal_plain(c, t, a + 0.2, 'Grammaire correcte', 250, 990, 36, DARK)
        icon(c, t, a + 0.4, 'check', 900, 975, 50, RED)
    items = [('Ton qui sonne faux', 'le ton sonne faux'),
             ('Unité inconnue', "l'unité est inconnue"),
             ('Blague à plat', 'la blague')]
    for k, (s, kw) in enumerate(items):
        at = S.cue(kw)
        y = 1090 + k * 95
        card(c, t, at, 90, y, 900, 80, LIGHT, 24, 'left')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, 'cross', 150, y + 40, 36, RED)
            reveal_plain(c, t, at + 0.15, s, 200, y + 52, 32, DARK)
    lo = S.cue('traduire et localiser')
    if t >= lo:
        reveal_plain(c, t, lo, "Traduire n'est pas localiser", 540, 1420, 34, WHITE,
                     'Medium', 'center')


def s2(c, t, S):
    header(c, t, S, 'Localiser', 'Adapter à *un marché*')
    a = S.cue('les LLM')
    card(c, t, a, 90, 540, 900, 160, LIGHT, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        icon(c, t, a + 0.1, 'brain', 170, 620, 60, DARK)
        reveal_plain(c, t, a + 0.2, 'Textes courants : souvent bien traduits', 240, 635, 32, DARK)
    lo = S.cue('va plus loin')
    card(c, t, lo, 90, 730, 900, 700, LIGHT, 32, 'up')
    if prog(t, lo, 0.5) > 0.4:
        small(c, 'Localiser · exemples', 140, 790, 20, DARK)
        conv_row(c, t, S.cue('les unités'), 870, 'Unités', '5 miles', '8 km')
        conv_row(c, t, S.cue('les formats'), 1020, 'Dates et nombres', '03/04 · 1,000.50', '4 mars · 1 000,50')
        rf = S.cue('références culturelles')
        if t >= rf:
            small(c, 'Références culturelles', 140, 1130, 18, DARK)
            card(c, t, rf, 140, 1160, 800, 220, WHITE, 26, 'pop')
            if prog(t, rf, 0.5) > 0.4:
                icon(c, t, rf + 0.1, 'chat', 210, 1250, 56, DARK)
                reveal_plain(c, t, rf + 0.2, 'Expression sportive locale', 280, 1250, 30, DARK)
                ss = S.cue('aucun sens')
                if t >= ss:
                    icon(c, t, ss, 'cross', 210, 1330, 36, RED)
                    reveal_plain(c, t, ss + 0.1, 'Ailleurs : aucun sens', 280, 1342, 30, RED)


def s3(c, t, S):
    header(c, t, S, 'Ton et glossaire', 'Les *termes imposés*')
    tn = S.cue('le ton de marque')
    card(c, t, tn, 90, 540, 900, 200, LIGHT, 32, 'up')
    if prog(t, tn, 0.5) > 0.4:
        small(c, 'Ton de marque', 140, 600, 20, DARK)
        chip(c, t, S.cue('tutoiement'), 'Tu ou vous', 140, 630, WHITE, DARK, 30)
        chip(c, t, S.cue('registre'), 'Chaleureux', 400, 630, RED, WHITE, 30)
        chip(c, t, S.cue('ou sobre'), 'Sobre', 660, 630, WHITE, DARK, 30)
    gl = S.cue('Et le glossaire')
    card(c, t, gl, 90, 770, 900, 330, LIGHT, 32, 'up')
    if prog(t, gl, 0.5) > 0.4:
        small(c, 'Glossaire · exemple', 140, 830, 20, DARK)
        rows = [("Nom de l'offre", 'Ne jamais traduire', "le nom d'une offre"),
                ('Terme juridique', 'Traduction validée', 'un terme juridique'),
                ('Espace client', 'Customer area', 'jamais')]
        for k, (src, dst, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 860 + k * 76
            if t >= at:
                rrect(c, 140, y, 800, 64, 18, WHITE)
                reveal_plain(c, t, at, src, 170, y + 43, 28, DARK)
                reveal_plain(c, t, at + 0.15, dst, 910, y + 43, 28, RED, 'Medium', 'right')
    cx = S.cue('dans le contexte')
    card(c, t, cx, 90, 1130, 900, 300, DARK, 32, 'up')
    if prog(t, cx, 0.5) > 0.4:
        small(c, 'Le contexte du modèle', 140, 1190, 20, WHITE)
        parts = [('Glossaire', 140), ('Exemples', 410), ('Texte', 680)]
        for k, (s, x) in enumerate(parts):
            box(c, t, cx + 0.2 + k * 0.2, x, 1215, 240, 84, s, RED if k < 2 else WHITE,
                WHITE if k < 2 else DARK, 30)
        arrow(c, t, cx + 0.9, 540, 1310, 540, 1345, WHITE, 5, 12)
        if t >= cx + 1.0:
            reveal_plain(c, t, cx + 1.0, 'Une traduction cohérente', 540, 1392, 28, WHITE, 'Medium', 'center')


def s4(c, t, S):
    header(c, t, S, 'Relire et mesurer', 'Un faux sens reste *fluide*')
    se = S.cue('contenus sensibles')
    card(c, t, se, 90, 540, 900, 400, LIGHT, 32, 'up')
    if prog(t, se, 0.5) > 0.4:
        small(c, 'Contenus sensibles', 140, 600, 20, DARK)
        for k, (s, kw) in enumerate([('Juridique', 'juridique'), ('Médical', 'médical'),
                                      ('Marketing', 'marketing')]):
            chip(c, t, S.cue(kw), s, 140 + k * 270, 630, WHITE, DARK, 30)
        ln = S.cue('locuteurs natifs')
        arrow(c, t, ln, 540, 730, 540, 790, DARK, 5, 14)
        card(c, t, ln + 0.2, 140, 800, 800, 110, RED, 26, 'pop')
        if prog(t, ln + 0.2, 0.5) > 0.4:
            icon(c, t, ln + 0.3, 'user', 210, 850, 50, WHITE)
            reveal_plain(c, t, ln + 0.4, 'Relecture par un locuteur natif', 270, 870, 32, WHITE)
    me = S.cue('langue par langue')
    card(c, t, me, 90, 970, 900, 460, LIGHT, 32, 'up')
    if prog(t, me, 0.5) > 0.4:
        small(c, 'Qualité par langue · illustratif', 140, 1030, 20, DARK)
        vals = [0.9, 0.85, 0.6, 0.4]
        for k, v in enumerate(vals):
            y = 1070 + k * 85
            plain(c, f'Langue {"ABCD"[k]}', 140, y + 42, 28, DARK)
            weak = v < 0.5
            bar(c, t, me + 0.2 + k * 0.15, 340, y + 14, 600, 36, v, RED if weak else PL, WHITE, 0.8)
        pf = S.cue('faiblir')
        if t >= pf:
            small(c, 'À surveiller', 940, 1405, 18, RED, align='right')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Traduire *en volume*')
    lt = S.cue('par lots')
    card(c, t, lt, 90, 540, 900, 260, LIGHT, 32, 'up')
    if prog(t, lt, 0.5) > 0.4:
        small(c, 'Traitement par lots', 140, 600, 20, DARK)
        for k in range(6):
            icon(c, t, lt + 0.1 + k * 0.06, 'doc', 170 + k * 60, 690, 44, DARK)
        arrow(c, t, S.cue('tâche de fond'), 530, 690, 640, 690, DARK, 5, 16)
        ml = S.cue('même glossaire')
        icon(c, t, ml - 0.3, 'brain', 720, 690, 60, RED)
        if t >= ml:
            small(c, '+ glossaire', 790, 700, 20, DARK)
        if t >= lt + 0.3:
            small(c, 'Fiches produit', 140, 770, 18, DARK)
    ct = S.cue('contrôles automatiques')
    card(c, t, ct, 90, 830, 900, 400, LIGHT, 32, 'up')
    if prog(t, ct, 0.5) > 0.4:
        small(c, 'Contrôles automatiques', 140, 890, 20, DARK)
        rows = [('Termes imposés respectés', 'termes imposés'),
                ('Balises intactes', 'balises'),
                ("Longueur adaptée à l'écran", 'longueur')]
        for k, (s, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 920 + k * 95
            card(c, t, at, 140, y, 800, 80, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'check', 190, y + 40, 34, RED)
                reveal_plain(c, t, at + 0.15, s, 240, y + 52, 30, DARK)
    ec = S.cue('un échantillon')
    card(c, t, ec, 90, 1260, 900, 160, RED, 32, 'up')
    if prog(t, ec, 0.5) > 0.4:
        icon(c, t, ec + 0.1, 'eye', 170, 1340, 60, WHITE)
        reveal_plain(c, t, ec + 0.2, 'Un échantillon relu par un humain', 240, 1353, 34, WHITE)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quels contenus exigent un *locuteur natif* ?', 'Quels contenus'),
        ('Qui maintient le *glossaire* et les exemples ?', 'Qui maintient'),
        ('Comment mesurer la qualité *par langue* ?', 'Et comment'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Localiser, c\'est adapter *ton, termes, formats et culture*.', 'localiser'),
        ('Glossaire et exemples au contexte, *relecture* du sensible.', 'Donnez-lui'),
    ], '103 · Design conversationnel')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Une traduction peut être juste, mot pour mot, et pourtant rater sa cible. "
        "La grammaire est bonne, mais le ton sonne faux, l'unité est inconnue, et la blague tombe à plat. "
        "C'est toute la différence entre traduire et localiser.")),
    dict(kind='content', draw=s2, name='Traduire ou localiser', text=(
        "Les grands modèles de langue, les LLM, traduisent en général bien. "
        "La localisation va plus loin : adapter le contenu à un marché. "
        "Les unités, miles ou kilomètres. Les formats de date et de nombre. "
        "Et les références culturelles : une expression sportive locale n'a souvent aucun sens ailleurs.")),
    dict(kind='content', draw=s3, name='Ton de marque et glossaire', text=(
        "Ensuite, le ton de marque : tutoiement ou vouvoiement, registre chaleureux ou sobre. "
        "Et le glossaire, la liste des termes imposés : le nom d'une offre, un terme juridique, "
        "ce qu'on ne traduit jamais. "
        "Fournissez ce glossaire et quelques exemples validés dans le contexte du modèle.")),
    dict(kind='content', draw=s4, name='Relire et mesurer par langue', text=(
        "Un faux sens reste fluide : il passe inaperçu. "
        "Pour les contenus sensibles, juridique, médical, marketing, faites relire par des locuteurs natifs. "
        "Et mesurez la qualité langue par langue : un modèle peut exceller dans une langue, "
        "et faiblir dans une autre.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, pour traduire en volume, traitez par lots : des milliers de fiches "
        "en tâche de fond, avec le même glossaire. "
        "Chaque lot passe des contrôles automatiques : termes imposés respectés, balises de mise en forme intactes, "
        "longueur adaptée à l'écran. Puis un échantillon part en relecture humaine.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. Quels contenus exigent une relecture par un locuteur natif ? "
        "Qui maintient le glossaire et les exemples ? "
        "Et comment mesurez-vous la qualité, langue par langue ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle traduit bien, mais localiser, c'est adapter le ton, les termes, "
        "les formats et la culture. "
        "Donnez-lui un glossaire, des exemples, et faites relire le sensible. "
        "Prochaine capsule : le design conversationnel, concevoir le comportement d'un assistant.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
