from engine import *  # noqa
from engine import _paint  # noqa

NUM = 92
TITLE = 'MÉMORISATION'
FULL_TITLE = 'Mémorisation'
SLUG = 'memorisation'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un modèle peut *réciter* par cœur.')
    a = S.cue('mot pour mot')
    card(c, t, a, 90, 830, 900, 300, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, "Vu à l'entraînement", 140, 890, 20, DARK)
        sk = S.cue('une clé secrète')
        for k in range(3):
            y = 920 + k * 62
            at = a + 0.2 + k * 0.12
            if k == 2:
                if t >= sk:
                    rrect(c, 140, y, 800, 46, 14, RED)
                    reveal_plain(c, t, sk, 'cle_api = "x7Q9-A2F8-..."', 170, y + 34, 28, WHITE, 'Medium')
                else:
                    bar(c, t, at, 140, y, 800, 46, 1.0, PL, PLL, 0.6)
            else:
                bar(c, t, at, 140, y, 800 - k * 160, 46, 1.0, PL, PLL, 0.6)
    me = S.cue('la mémorisation')
    arrow(c, t, me - 0.6, 540, 1140, 540, 1200, WHITE, 6, 20)
    card(c, t, me - 0.3, 90, 1215, 900, 200, LIGHT, 36, 'up')
    if prog(t, me - 0.3, 0.5) > 0.4:
        small(c, 'Réponse du modèle', 140, 1270, 20, DARK)
        icon(c, t, me - 0.2, 'chat', 175, 1345, 56, DARK)
        reveal_plain(c, t, me - 0.1, '« cle_api = "x7Q9-A2F8-..." »', 240, 1360, 30, RED, 'Medium')
    if t >= me:
        chip(c, t, me, 'Mémorisation', 990 - chip_width('Mémorisation', 26), 1145, RED, WHITE, 26)


def s2(c, t, S):
    header(c, t, S, 'Le principe', 'Apprendre *par cœur*')
    rg = S.cue('des régularités')
    pc = S.cue('appris par cœur')
    for k, (ic, s, sub, at, hot) in enumerate([
            ('brain', 'Des règles', 'grammaire, style', rg, False),
            ('doc', 'Des passages', 'mot pour mot', pc, True)]):
        x = 90 + k * 460
        card(c, t, at, x, 540, 440, 300, RED if hot else LIGHT, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            col = WHITE if hot else DARK
            icon(c, t, at + 0.1, ic, x + 80, 640, 64, col)
            plain(c, s, x + 40, 750, 36, col, 'Medium')
            small(c, sub, x + 40, 800, 18, col)
    ch = S.cue('une chanson')
    if t >= ch:
        reveal_plain(c, t, ch, 'Comme une chanson entendue en boucle', 540, 905, 30, DARK, 'Medium', 'center')
    rp = S.cue('Plus un texte est répété')
    card(c, t, rp, 90, 960, 900, 470, LIGHT, 36, 'up')
    if prog(t, rp, 0.5) > 0.4:
        small(c, 'Risque de restitution · illustratif', 140, 1020, 20, DARK)
        rows = [('Vu 1 fois', 0.12, PL), ('Vu 10 fois', 0.4, PL), ('Vu 1 000 fois', 0.92, RED)]
        for k, (s, f, col) in enumerate(rows):
            y = 1070 + k * 110
            plain(c, s, 140, y + 48, 28, DARK)
            bar(c, t, rp + 0.3 + k * 0.3, 400, y + 16, 540, 44, f, col, WHITE, 0.8)


def risk_row(c, t, at, y, ic, title, sample):
    card(c, t, at, 90, y, 900, 270, LIGHT, 32, 'left')
    if prog(t, at, 0.5) <= 0.4:
        return
    c.drawCircle(175, y + 90, 52, _paint(WHITE))
    icon(c, t, at + 0.1, ic, 175, y + 90, 54, RED)
    reveal_plain(c, t, at + 0.15, title, 260, y + 105, 38, DARK, 'Medium')
    rrect(c, 140, y + 170, 800, 66, 18, WHITE)
    reveal_plain(c, t, at + 0.35, sample, 170, y + 214, 28, DARK, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Ce qui ressort', 'Trois passages *à risque*')
    risk_row(c, t, S.cue('Un texte protégé'), 545, 'doc', 'Texte protégé',
             "Le chapitre d'un roman, en entier")
    risk_row(c, t, S.cue('Une donnée personnelle'), 845, 'user', 'Donnée personnelle',
             'J. Martin · 06 00 00 00 00')
    risk_row(c, t, S.cue('Et un secret'), 1145, 'lock', 'Secret dans du code public',
             'password = "Ete2024!"')


def s4(c, t, S):
    header(c, t, S, 'Fine-tuning', 'Vos données, *plus exposées*')
    tk = S.cue('tickets de support')
    card(c, t, tk, 90, 540, 900, 300, LIGHT, 36, 'up')
    if prog(t, tk, 0.5) > 0.4:
        small(c, 'Vos tickets de support', 140, 600, 20, DARK)
        for k, s in enumerate(['M. Durand', 'Mme Petit', 'M. Roux']):
            x = 140 + k * 275
            at = tk + 0.2 + k * 0.15
            card(c, t, at, x, 630, 250, 170, WHITE, 24, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at, 'doc', x + 50, 690, 44, DARK)
                plain(c, s, x + 30, 770, 28, DARK)
    pf = S.cue('plusieurs fois')
    arrow(c, t, pf - 0.4, 540, 850, 540, 905, DARK, 6, 20)
    card(c, t, pf - 0.3, 90, 915, 900, 190, DARK, 36, 'up')
    if prog(t, pf - 0.3, 0.5) > 0.4:
        icon(c, t, pf - 0.2, 'brain', 175, 1010, 64, WHITE)
        reveal_plain(c, t, pf - 0.1, 'Modèle ajusté', 250, 1025, 36, WHITE, 'Medium')
        for k in range(3):
            if t >= pf + k * 0.2:
                chip(c, t, pf + k * 0.2, 'x' + str(k + 1), 640 + k * 100, 980, RED, WHITE, 28)
    au = S.cue('un autre utilisateur')
    arrow(c, t, au - 0.3, 540, 1115, 540, 1170, DARK, 6, 20)
    card(c, t, au, 90, 1180, 900, 240, LIGHT, 36, 'up')
    if prog(t, au, 0.5) > 0.4:
        small(c, 'Un autre utilisateur', 140, 1240, 20, DARK)
        icon(c, t, au + 0.1, 'chat', 175, 1325, 56, DARK)
        reveal_plain(c, t, au + 0.2, '« Comme pour M. Durand, au 12 rue... »', 240, 1340, 30, RED, 'Medium')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Avant et *après*')
    rows = [('search', 'Nettoyer, dédoublonner', 'dédoublonnez', 'Avant'),
            ('lock', 'Retirer secrets et données', 'retirez les secrets', 'Avant'),
            ('target', "Tester l'extraction", "testez l'extraction", 'Après'),
            ('shield', 'Filtrer les sorties', 'des filtres en sortie', 'Après'),
            ('eye', 'Vérifier le fournisseur', 'vérifiez ce que', 'Service')]
    for k, (ic, s, kw, tag) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 178
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 34, DARK, 'Medium')
            small(c, tag, 950, y + 88, 18, RED if tag == 'Après' else DARK, align='right')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Nos données contiennent-elles des *secrets* ou des données personnelles ?', 'Nos données'),
        ("Qui teste l'*extraction* avant la mise en production ?", 'Qui teste'),
        ('Le fournisseur *réutilise-t-il* nos données ?', 'notre fournisseur'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("Un modèle peut restituer *mot pour mot* ce qu'il a vu souvent.", 'un modèle peut restituer'),
        ("Nettoyez avant, *testez l'extraction*, filtrez après.", 'Nettoyez vos données'),
    ], "93 · Documenter un système d'IA")


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un modèle peut réciter mot pour mot une phrase lue pendant son entraînement. "
        "Un paragraphe de livre, un numéro de téléphone, ou une clé secrète oubliée dans du code public. "
        "C'est la mémorisation, et elle peut fuiter.")),
    dict(kind='content', draw=s2, name='Apprendre des règles, ou par cœur', text=(
        "Un modèle apprend surtout des régularités, comme un élève qui comprend la grammaire. "
        "Mais certains passages finissent appris par cœur, "
        "comme une chanson entendue en boucle à la radio. "
        "Plus un texte est répété dans les données, plus le risque augmente.")),
    dict(kind='content', draw=s3, name='Trois passages à risque', text=(
        "Trois types de passages posent problème. "
        "Un texte protégé par le droit d'auteur, restitué presque à l'identique. "
        "Une donnée personnelle, comme un nom associé à un numéro de téléphone. "
        "Et un secret, par exemple un mot de passe, laissé par erreur dans un dépôt de code public.")),
    dict(kind='content', draw=s4, name='Le risque du fine-tuning', text=(
        "Le risque grandit avec le fine-tuning, c'est-à-dire un entraînement complémentaire sur vos propres données. "
        "Par exemple, des tickets de support qui contiennent des noms de clients. "
        "Le jeu est petit, chaque exemple est vu plusieurs fois : "
        "le modèle peut les ressortir devant un autre utilisateur.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, agissez avant et après l'entraînement. "
        "Avant : nettoyez et dédoublonnez les données, puis retirez les secrets et les données personnelles. "
        "Après : testez l'extraction, en essayant de faire réciter au modèle des passages connus, "
        "et ajoutez des filtres en sortie. "
        "Avec un service externe, vérifiez ce que le fournisseur fait de vos données.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Nos données d'entraînement contiennent-elles des secrets ou des données personnelles ? "
        "Qui teste l'extraction avant la mise en production ? "
        "Et notre fournisseur réutilise-t-il nos données pour entraîner ses modèles ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle peut restituer mot pour mot ce qu'il a vu souvent. "
        "Nettoyez vos données avant l'entraînement, testez l'extraction, et filtrez les sorties. "
        "Prochaine capsule : documenter un système d'IA.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
