from engine import *  # noqa
from engine import _paint  # noqa

NUM = 94
TITLE = 'RESPONSABILITÉ IA'
FULL_TITLE = "Responsabilité et erreurs de l'IA"
SLUG = 'responsabilite_erreurs_ia'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def s1(c, t, S):
    opening(c, t, S, CAP, 'Le modèle se trompe, *vous* répondez.')
    pr = S.cue('promet à un client')
    card(c, t, pr, 90, 830, 900, 280, WHITE, 36, 'up')
    if prog(t, pr, 0.5) > 0.4:
        small(c, 'Votre assistant', 140, 890, 20, DARK)
        icon(c, t, pr + 0.1, 'chat', 175, 975, 56, DARK)
        reveal_plain(c, t, pr + 0.2, '« Remboursement intégral,', 240, 965, 34, DARK, 'Medium')
        reveal_plain(c, t, pr + 0.3, 'sans conditions. »', 240, 1015, 34, DARK, 'Medium')
        ne = S.cue("qui n'existe pas")
        if t >= ne:
            chip(c, t, ne, "N'existe pas", 990 - 40 - chip_width("N'existe pas", 26), 870, RED, WHITE, 26)
    vr = S.cue('votre entreprise')
    arrow(c, t, vr - 0.3, 540, 1120, 540, 1185, WHITE, 6, 20)
    card(c, t, vr, 90, 1200, 900, 200, RED, 36, 'up')
    if prog(t, vr, 0.5) > 0.4:
        icon(c, t, vr + 0.1, 'shield', 175, 1300, 60, WHITE)
        reveal_plain(c, t, vr + 0.2, 'Votre entreprise en répond', 250, 1295, 38, WHITE, 'Medium')
        small(c, 'En général', 250, 1350, 20, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Le principe', "L'exploitant *répond*")
    nodes = [('gear', 'Fournisseur', 'fabricant', 90, LIGHT),
             ('shield', 'Votre entreprise', "l'entreprise qui l'exploite", 390, RED),
             ('user', 'Client', 'le client se tourne', 720, LIGHT)]
    for ic, s, kw, x, col in nodes:
        at = S.cue(kw)
        w = 300 if x == 390 else 270
        card(c, t, at, x, 560, w, 260, col, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            fg = WHITE if col == RED else DARK
            icon(c, t, at + 0.1, ic, x + w / 2, 650, 64, fg)
            plain(c, s, x + w / 2, 770, 28, fg, 'Medium', 'center')
    ct = S.cue('le client se tourne')
    arrow(c, t, ct + 0.3, 700, 880, 540, 880, RED, 7, 24)
    if t >= ct + 0.3:
        reveal_plain(c, t, ct + 0.4, 'Réclamation', 620, 950, 30, RED, 'Medium', 'center')
    gu = S.cue('au guichet')
    card(c, t, gu, 90, 1010, 900, 400, LIGHT, 36, 'up')
    if prog(t, gu, 0.5) > 0.4:
        small(c, 'Comme au guichet', 140, 1070, 20, DARK)
        icon(c, t, gu + 0.1, 'user', 190, 1180, 70, DARK)
        reveal_plain(c, t, gu + 0.2, "L'employé se trompe", 270, 1195, 36, DARK, 'Medium')
        er = S.cue("c'est l'entreprise qui répond")
        if t >= er:
            icon(c, t, er, 'check', 190, 1320, 60, RED)
            reveal_plain(c, t, er + 0.1, "L'entreprise répond", 270, 1335, 36, RED, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Le contrat', 'Qui *répare* quoi')
    ct = S.cue('le contrat répartit')
    card(c, t, ct, 90, 540, 900, 660, LIGHT, 36, 'up')
    if prog(t, ct, 0.5) > 0.4:
        icon(c, t, ct + 0.1, 'doc', 160, 615, 56, DARK)
        reveal_plain(c, t, ct + 0.15, 'Contrat avec le fournisseur', 220, 630, 36, DARK, 'Medium')
        rows = [('Usage autorisé', 'usage autorisé'), ('Sécurité', 'sécurité'),
                ('Données', 'données, garanties'), ('Garanties', 'garanties')]
        for k, (s, kw) in enumerate(rows):
            at = S.cue(kw) + (0.4 if k == 3 else 0)
            y = 690 + k * 95
            card(c, t, at, 130, y, 820, 80, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'check', 180, y + 40, 36, DARK)
                plain(c, s, 230, y + 51, 30, DARK)
        nc = S.cue('pas tout')
        card(c, t, nc, 130, 1080, 820, 80, RED, 22, 'left')
        if prog(t, nc, 0.5) > 0.4:
            icon(c, t, nc + 0.1, 'cross', 180, 1120, 36, WHITE)
            plain(c, 'Tout le reste ? Pas forcément', 230, 1131, 30, WHITE)
    bl = S.cue('comme un bail')
    card(c, t, bl, 90, 1240, 900, 170, DARK, 32, 'up')
    if prog(t, bl, 0.5) > 0.4:
        icon(c, t, bl + 0.1, 'search', 170, 1325, 56, WHITE)
        reveal_plain(c, t, bl + 0.2, 'Lisez-le comme un bail', 240, 1338, 36, WHITE, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Quatre réflexes', 'Réduire *le risque*')
    rows = [('chat', 'Informer les utilisateurs', 'Informer les utilisateurs'),
            ('user', 'Un humain pour trancher', 'Garder un humain'),
            ('doc', 'Des traces pour reconstituer', 'Conserver des traces'),
            ('bolt', "Une procédure d'incident", "gestion d'incident")]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 220
        card(c, t, at, 90, y, 900, 195, RED if k == 1 else LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            hot = k == 1
            c.drawCircle(185, y + 97, 60, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 185, y + 97, 60, RED)
            reveal_plain(c, t, at + 0.15, s, 280, y + 110, 36, WHITE if hot else DARK, 'Medium')
            if hot:
                cr = S.cue('un refus de crédit')
                if t >= cr:
                    small(c, 'Ex. : un refus de crédit', 280, y + 160, 18, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Une erreur, *un incident*')
    inc = S.cue('un incident de production')
    card(c, t, inc, 90, 540, 900, 330, LIGHT, 36, 'up')
    if prog(t, inc, 0.5) > 0.4:
        steps = [('bolt', 'Alerter', 'qui est alerté'), ('gear', 'Corriger', 'qui corrige'),
                 ('chat', 'Prévenir', 'qui prévient')]
        for k, (ic, s, kw) in enumerate(steps):
            at = S.cue(kw)
            x = 220 + k * 320
            hot = k == 2
            c.drawCircle(x, 680, 70, _paint(RED if hot else WHITE)) if t >= at else None
            icon(c, t, at, ic, x, 680, 64, WHITE if hot else DARK)
            if t >= at:
                plain(c, s, x, 810, 30, DARK, 'Medium', 'center')
            if k < 2:
                arrow(c, t, at + 0.2, x + 85, 680, x + 235, 680, DARK, 5, 18)
    pa = S.cue('varient selon les pays')
    card(c, t, pa, 90, 910, 900, 330, LIGHT, 36, 'up')
    if prog(t, pa, 0.5) > 0.4:
        small(c, 'Règles · illustratif', 140, 970, 20, DARK)
        for k, (s, f) in enumerate([('Pays A', 0.7), ('Pays B', 0.45), ('Pays C', 0.85)]):
            y = 1000 + k * 72
            plain(c, s, 140, y + 44, 28, DARK)
            bar(c, t, pa + 0.2 + k * 0.2, 340, y + 16, 600, 40, f, RED if k == 2 else PL, WHITE, 0.7)
    j = S.cue('le juridique tranche')
    card(c, t, j, 90, 1280, 900, 140, DARK, 32, 'up')
    if prog(t, j, 0.5) > 0.4:
        icon(c, t, j + 0.1, 'shield', 170, 1350, 52, WHITE)
        reveal_plain(c, t, j + 0.2, 'Principes généraux : le juridique tranche', 240, 1362, 32, WHITE, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelles décisions exigent une *validation humaine* ?', 'Quelles décisions'),
        ('Nos *traces* permettent-elles de reconstituer une erreur ?', 'Nos traces'),
        ('Que prévoit le *contrat* avec le fournisseur ?', 'que prévoit'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("L'entreprise reste en général *responsable* de son IA.", 'votre entreprise reste'),
        ("Informez, supervisez, *tracez*, préparez l'incident.", 'Informez'),
    ], '95 · Annotation et évaluation humaine')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Votre assistant promet à un client un remboursement qui n'existe pas. "
        "Le modèle s'est trompé. "
        "Mais c'est en général votre entreprise qui en répond, pas le modèle. "
        "Pour le client, peu importe qui a rédigé la réponse : il s'adresse à vous.")),
    dict(kind='content', draw=s2, name="L'entreprise qui exploite l'IA répond", text=(
        "Quand l'assistant donne une mauvaise information, ou qu'un agent fait une mauvaise action, "
        "le client se tourne vers l'entreprise qui l'exploite. "
        "C'est comme au guichet : si l'employé se trompe, c'est l'entreprise qui répond, "
        "pas le fabricant de son ordinateur.")),
    dict(kind='content', draw=s3, name='Le contrat avec le fournisseur', text=(
        "Entre vous et le fournisseur du modèle, le contrat répartit certaines responsabilités : "
        "usage autorisé, sécurité, données, garanties. "
        "Mais il ne couvre en général pas tout. "
        "Lisez-le comme un bail : qui répare quoi, et dans quelles limites.")),
    dict(kind='content', draw=s4, name='Quatre réflexes', text=(
        "Quatre réflexes réduisent le risque. "
        "Informer les utilisateurs qu'ils échangent avec une IA, et de ses limites. "
        "Garder un humain dans la boucle pour les décisions importantes, comme un refus de crédit. "
        "Conserver des traces, pour reconstituer ce qui s'est passé. "
        "Et prévoir une procédure de gestion d'incident.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, traitez une erreur de l'IA comme un incident de production : "
        "qui est alerté, qui corrige, qui prévient le client ? "
        "Écrivez cette procédure avant le lancement, pas après. "
        "Et gardez en tête que les règles évoluent, et varient selon les pays. "
        "Ce sont des principes généraux : le juridique tranche.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelles décisions exigent une validation humaine ? "
        "Nos traces permettent-elles de reconstituer une erreur, étape par étape ? "
        "Et que prévoit le contrat avec le fournisseur ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : votre entreprise reste en général responsable de ce que fait son IA, "
        "face à ses clients. "
        "Informez, supervisez les décisions importantes, tracez, et préparez la gestion d'incident. "
        "Prochaine capsule : l'annotation et l'évaluation humaine.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
