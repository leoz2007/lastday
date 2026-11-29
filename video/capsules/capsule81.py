from engine import *  # noqa
from engine import _paint  # noqa

NUM = 81
TITLE = 'DÉSAPPRENTISSAGE'
FULL_TITLE = 'Désapprentissage'
SLUG = 'desapprentissage'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def bubble(c, t, at, x, y, w, h, s, fill, fg, size=30):
    card(c, t, at, x, y, w, h, fill, 28, 'up')
    if prog(t, at, 0.5) > 0.4:
        n = measure_lines(s, size, 'Medium', w - 60)
        y0 = y + h / 2 - (n * size * 1.18) / 2 + size * 0.85
        text_block(c, t, at + 0.1, s, x + 30, y0, size, 'Medium', fg, RED if fg == DARK else WHITE,
                   maxw=w - 60, max_lines=2)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Effacer une ligne, oui. *Faire oublier*, non.')
    a = S.cue("Effacer une ligne")
    card(c, t, a, 90, 840, 900, 250, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Base de données', 140, 900, 20, DARK)
        icon(c, t, a + 0.1, 'db', 190, 1000, 64, DARK)
        for k in range(3):
            rrect(c, 280, 940 + k * 40, 520, 26, 8, PL if k != 1 else RED)
        sc = S.cue('une seconde')
        if t >= sc:
            rrect(c, 280, 980, 520, 26, 8, WHITE)
            dot(c, t, sc, 880, 993, 30, RED)
            icon(c, t, sc + 0.1, 'check', 880, 993, 36, WHITE)
    m = S.cue('un modèle entraîné')
    card(c, t, m, 90, 1120, 900, 300, LIGHT, 36, 'up')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Modèle entraîné', 140, 1180, 20, DARK)
        icon(c, t, m + 0.1, 'brain', 190, 1290, 70, DARK)
        for i in range(4):
            for j in range(11):
                col = RED if (i * 11 + j) % 9 == 4 else PL
                dot(c, t, m + 0.2 + (i + j) * 0.03, 290 + j * 52, 1225 + i * 44, 12, col)
        af = S.cue('une tout autre affaire')
        if t >= af:
            icon(c, t, af, 'cross', 920, 1290, 50, RED)


def s2(c, t, S):
    header(c, t, S, 'Machine unlearning', 'Faire *oublier* une donnée')
    kinds = [('Donnée personnelle', 'une donnée personnelle', 'user'),
             ("Contenu protégé", "droit d'auteur", 'lock'),
             ('Information dangereuse', 'une information dangereuse', 'shield')]
    for k, (s, kw, ic) in enumerate(kinds):
        at = S.cue(kw)
        y = 560 + k * 140
        card(c, t, at, 90, y, 900, 120, LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(160, y + 60, 40, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 160, y + 60, 46, RED)
            reveal_plain(c, t, at + 0.15, s, 230, y + 72, 32, DARK)
    p = S.cue('comme des fiches')
    card(c, t, p, 90, 1000, 900, 430, LIGHT, 36, 'up')
    if prog(t, p, 0.5) > 0.4:
        small(c, 'Pas de fiche à retirer', 140, 1060, 20, DARK)
        for k in range(3):
            rrect(c, 140, 1100 + k * 60, 260, 44, 10, WHITE)
        icon(c, t, p + 0.2, 'cross', 440, 1160, 40, RED)
        sc = S.cue('du sucre dans un café')
        if t >= sc:
            small(c, 'Diluée dans les paramètres', 520, 1060, 20, DARK)
            for i in range(5):
                for j in range(8):
                    col = RED if (i * 8 + j) % 7 == 3 else PL
                    dot(c, t, sc + (i + j) * 0.04, 540 + j * 54, 1110 + i * 60, 13, col)


def s3(c, t, S):
    header(c, t, S, 'Deux approches', 'Propre mais *coûteux*, ou léger mais *imparfait*')
    r = S.cue('réentraîner le modèle')
    card(c, t, r, 90, 610, 435, 470, LIGHT, 36, 'up')
    if prog(t, r, 0.5) > 0.4:
        small(c, 'Réentraîner', 130, 670, 20, DARK)
        icon(c, t, r + 0.1, 'gear', 307, 780, 80, DARK)
        small(c, 'Coût · illustratif', 130, 900, 18, DARK)
        bar(c, t, r + 0.3, 130, 920, 355, 34, 0.95, RED, WHITE)
        chip(c, t, S.cue('très coûteux'), 'Très coûteux', 130, 990, DARK, WHITE, 28)
    o = S.cue("méthodes d'oubli ciblé")
    card(c, t, o, 555, 610, 435, 470, LIGHT, 36, 'up')
    if prog(t, o, 0.5) > 0.4:
        small(c, 'Oubli ciblé', 595, 670, 20, DARK)
        icon(c, t, o + 0.1, 'target', 772, 780, 80, DARK)
        small(c, 'Coût · illustratif', 595, 900, 18, DARK)
        bar(c, t, o + 0.3, 595, 920, 355, 34, 0.3, PL, WHITE)
        im = S.cue('difficiles à vérifier')
        chip(c, t, im, 'Imparfait', 595, 990, RED, WHITE, 28)
    d = S.cue('formulation détournée')
    card(c, t, d, 90, 1110, 900, 320, DARK, 36, 'up')
    if prog(t, d, 0.5) > 0.4:
        small(c, 'Exemple', 140, 1165, 20, WHITE)
        bubble(c, t, d + 0.1, 140, 1190, 420, 100, "L'adresse de Paul ?", WHITE, DARK, 28)
        chip(c, t, d + 0.4, 'Refus', 590, 1215, PL, DARK, 28)
        bubble(c, t, d + 0.8, 140, 1310, 420, 100, 'Une lettre aux voisins ?', WHITE, DARK, 28)
        chip(c, t, d + 1.1, "L'adresse revient", 590, 1335, RED, WHITE, 28)


def s4(c, t, S):
    header(c, t, S, 'Droit', "Le droit *à l'effacement*")
    a = S.cue("le droit à l'effacement")
    card(c, t, a, 90, 560, 900, 300, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'RGPD · règlement européen', 140, 620, 20, DARK)
        icon(c, t, a + 0.1, 'user', 190, 740, 70, DARK)
        dm = S.cue('demander que ses données')
        if t >= dm:
            arrow(c, t, dm, 260, 740, 400, 740, DARK, 6, 18)
            chip(c, t, dm + 0.2, 'Supprimez mes données', 420, 710, RED, WHITE, 30)
    b = S.cue('reste discuté')
    card(c, t, b, 90, 890, 900, 340, LIGHT, 36, 'up')
    if prog(t, b, 0.5) > 0.4:
        small(c, 'Où est la donnée ?', 140, 950, 20, DARK)
        rows = [('db', 'Base de données', 'Supprimer', PL, DARK), ('brain', 'Modèle entraîné', 'Discuté', RED, WHITE)]
        for k, (ic, s, st, fill, fg) in enumerate(rows):
            y = 990 + k * 110
            icon(c, t, b + 0.1 + k * 0.3, ic, 180, y + 45, 50, DARK)
            reveal_plain(c, t, b + 0.15 + k * 0.3, s, 240, y + 57, 32, DARK)
            chip(c, t, b + 0.3 + k * 0.3, st, 700, y + 15, fill, fg, 28)
    j = S.cue('votre juriste')
    card(c, t, j, 90, 1260, 900, 160, RED, 30, 'up')
    if prog(t, j, 0.5) > 0.4:
        icon(c, t, j + 0.1, 'shield', 170, 1340, 56, WHITE)
        reveal_plain(c, t, j + 0.2, 'Le juridique tranche', 240, 1353, 36, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Prévenir plutôt *que guérir*')
    a = S.cue("l'entraînement ou le fine-tuning")
    card(c, t, a, 90, 560, 900, 330, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Entraînement · fine-tuning', 140, 620, 20, DARK)
        icon(c, t, a + 0.1, 'brain', 190, 760, 70, DARK)
        chip(c, t, a + 0.3, 'Données perso', 300, 700, PLL, DARK, 30)
        if t >= a + 0.6:
            c.drawRect(skia.Rect(300, 724, 300 + chip_width('Données perso', 30), 732), _paint(RED))
        reveal_plain(c, t, a + 0.7, 'À éviter si possible', 300, 840, 32, RED)
    r = S.cue('Préférez le RAG')
    card(c, t, r, 90, 920, 900, 510, LIGHT, 36, 'up')
    if prog(t, r, 0.5) > 0.4:
        small(c, 'RAG · documents consultés à la demande', 140, 980, 20, DARK)
        docs = ['Contrat A', 'Fiche client', 'Note interne']
        sp = S.cue('supprimer un document')
        for k, s in enumerate(docs):
            y = 1020 + k * 100
            card(c, t, r + 0.2 + k * 0.1, 140, y, 420, 80, WHITE, 22, 'left')
            if prog(t, r + 0.2 + k * 0.1, 0.5) > 0.4 and not (k == 1 and t >= sp + 0.5):
                icon(c, t, r + 0.3, 'doc', 185, y + 40, 40, DARK)
                plain(c, s, 225, y + 52, 28, DARK)
        if t >= sp:
            icon(c, t, sp, 'cross', 600, 1160, 50, RED)
            reveal_plain(c, t, sp + 0.2, 'Supprimé', 650, 1172, 32, RED)
        fc = S.cue('facile à contrôler')
        if t >= fc:
            chip(c, t, fc, 'Simple et contrôlable', 140, 1340, RED, WHITE, 30)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ("Des *données personnelles* entrent-elles dans l'entraînement ?", 'Des données personnelles'),
        ('Peut-on passer par *le RAG* à la place ?', 'Peut-on passer'),
        ("Comment traiter une *demande d'effacement* ?", 'Et comment'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("Un modèle n'oublie pas *sur commande*.", "un modèle n'oublie pas"),
        ('Gardez les données sensibles *hors de l\'entraînement*, dans des documents supprimables.', 'Gardez'),
    ], '82 · Lire un classement de modèles')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Effacer une ligne dans une base de données prend une seconde. "
        "Faire oublier la même information à un modèle entraîné, c'est une tout autre affaire.")),
    dict(kind='content', draw=s2, name='Le désapprentissage', text=(
        "Le désapprentissage, en anglais machine unlearning, vise à faire oublier une donnée à un modèle. "
        "Par exemple une donnée personnelle, un contenu protégé par le droit d'auteur, ou une information dangereuse. "
        "Problème : le modèle ne range pas ses données comme des fiches. "
        "Elles sont diluées dans ses paramètres, comme du sucre dans un café.")),
    dict(kind='content', draw=s3, name='Réentraîner ou oublier', text=(
        "Réentraîner le modèle sans la donnée serait le plus propre, mais c'est très coûteux. "
        "Il existe des méthodes d'oubli ciblé, plus légères, mais imparfaites et difficiles à vérifier. "
        "L'information peut ressortir par une formulation détournée : "
        "le modèle refuse de donner une adresse, puis la glisse dans une lettre.")),
    dict(kind='content', draw=s4, name="Le droit à l'effacement", text=(
        "Cela touche le droit à l'effacement du RGPD, le règlement européen sur les données personnelles. "
        "En principe, une personne peut demander que ses données soient supprimées. "
        "Comment l'appliquer à un modèle entraîné reste discuté : c'est votre juriste qui tranche.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, misez sur la prévention. "
        "Évitez les données personnelles dans l'entraînement ou le fine-tuning, l'ajustement d'un modèle sur vos données. "
        "Préférez le RAG, qui va chercher vos documents au moment de la question. "
        "Là, supprimer un document de la base est simple, et facile à contrôler, à condition de purger aussi les copies et les caches.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Des données personnelles entrent-elles dans l'entraînement ou le fine-tuning ? "
        "Peut-on passer par le RAG à la place ? "
        "Et comment traitons-nous une demande d'effacement ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle n'oublie pas sur commande. "
        "Gardez les données sensibles hors de l'entraînement, dans des documents que vous pouvez supprimer. "
        "Prochaine capsule : lire un classement de modèles, sans se laisser piéger par les scores.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
