from engine import *  # noqa
from engine import _paint  # noqa

NUM = 86
TITLE = 'SUPPLY CHAIN MODÈLES'
FULL_TITLE = 'Supply chain des modèles'
SLUG = 'supply_chain_modeles'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def model_file(c, t, at, x, y, w, h, name, fill=WHITE, fg=DARK):
    """Carte « fichier de modèle » : picto cerveau + nom de fichier."""
    card(c, t, at, x, y, w, h, fill, 30, 'up')
    if prog(t, at, 0.5) <= 0.4:
        return
    icon(c, t, at + 0.1, 'brain', x + 70, y + h / 2, 56, fg)
    plain(c, name, x + 130, y + h / 2 + 12, 32, fg, 'Medium')


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un modèle téléchargé peut cacher *un piège*.')
    a = S.cue('un modèle téléchargé')
    model_file(c, t, a, 90, 830, 900, 150, 'modele_poids.bin')
    pg = S.cue('contenir un piège')
    if t >= pg:
        chip(c, t, pg, 'Piège ?', 790, 870, RED, WHITE, 30)
    cl = S.cue('une bibliothèque')
    if t >= cl:
        small(c, 'Un composant parmi d\'autres', 90, 1060, 20, WHITE)
        items = [('Bibliothèque', 'code'), ('Modèle', 'brain'), ('Données', 'db')]
        for k, (s, ic) in enumerate(items):
            at = cl + 0.1 + k * 0.15
            x = 90 + k * 310
            card(c, t, at, x, 1090, 280, 150, RED if k == 1 else WHITE, 28, 'pop')
            if prog(t, at, 0.5) > 0.4:
                fg = WHITE if k == 1 else DARK
                icon(c, t, at + 0.1, ic, x + 50, 1165, 40, fg)
                plain(c, s, x + 85, 1175, 26, fg, 'Medium')
    sc = S.cue('supply chain')
    if t >= sc:
        bar(c, t, sc, 90, 1286, 900, 12, 1.0, PL, DARK, 0.8)
        for k in range(3):
            dot(c, t, sc + 0.2 + k * 0.2, 230 + k * 310, 1292, 18, RED if k == 1 else WHITE)
        reveal_plain(c, t, sc + 0.3, "Chaîne d'approvisionnement logicielle", 540, 1400, 34, WHITE, 'Medium', 'center')


def s2(c, t, S):
    header(c, t, S, 'Premier piège', 'Du *code* dans le fichier')
    p = S.cue('des poids')
    card(c, t, p, 90, 540, 900, 470, LIGHT, 36, 'up')
    if prog(t, p, 0.5) > 0.4:
        small(c, 'Fichier de modèle · schéma', 140, 600, 20, DARK)
        nums = ['0.12', '-0.87', '0.45', '1.03', '-0.21', '0.66', '-0.09', '0.38']
        for k, s in enumerate(nums):
            x = 140 + (k % 4) * 200
            y = 630 + (k // 4) * 90
            chip(c, t, p + 0.2 + k * 0.06, s, x, y, PLL, DARK, 28)
        fm = S.cue('selon le format')
        if t >= fm:
            card(c, t, fm, 140, 830, 800, 140, DARK, 24, 'left')
            if prog(t, fm, 0.5) > 0.4:
                icon(c, t, fm + 0.1, 'code', 210, 900, 50, WHITE)
                ch = S.cue('dès le chargement')
                reveal_plain(c, t, fm + 0.2, 'Code', 270, 912, 34, WHITE, 'Medium')
                if t >= ch:
                    icon(c, t, ch, 'bolt', 880, 900, 50, RED)
                    reveal_plain(c, t, ch + 0.1, 'Exécuté au chargement', 840, 912, 30, WHITE, 'Medium', 'right')
    pj = S.cue('une pièce jointe')
    card(c, t, pj, 90, 1050, 900, 380, LIGHT, 36, 'up')
    if prog(t, pj, 0.5) > 0.4:
        small(c, 'Analogie', 140, 1110, 20, DARK)
        icon(c, t, pj + 0.1, 'doc', 250, 1250, 90, DARK)
        reveal_plain(c, t, pj + 0.2, 'On croit ouvrir', 250, 1375, 28, DARK, 'Medium', 'center')
        lp = S.cue('on lance un programme')
        arrow(c, t, lp, 380, 1250, 640, 1250, DARK, 6, 20)
        if t >= lp:
            icon(c, t, lp + 0.2, 'gear', 800, 1250, 90, RED)
            reveal_plain(c, t, lp + 0.3, 'On exécute', 800, 1375, 28, RED, 'Medium', 'center')


def route(c, t, at, y, inp, out, hot):
    """Entrée, flèche vers le modèle, sortie."""
    box(c, t, at, 90, y, 280, 120, inp, RED if hot else WHITE, WHITE if hot else DARK, 28)
    arrow(c, t, at + 0.2, 380, y + 60, 450, y + 60, DARK, 5, 16)
    arrow(c, t, at + 0.4, 630, y + 60, 700, y + 60, DARK, 5, 16)
    box(c, t, at + 0.5, 710, y, 280, 120, out, RED if hot else WHITE, WHITE if hot else DARK, 28)


def s3(c, t, S):
    header(c, t, S, 'Deuxième piège', 'Un modèle *modifié*')
    m = S.cue('a été modifié')
    card(c, t, m, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Même modèle, deux entrées · schéma', 140, 600, 20, DARK)
        card(c, t, m + 0.2, 460, 650, 160, 400, DARK, 30, 'pop')
        if prog(t, m + 0.2, 0.5) > 0.4:
            icon(c, t, m + 0.3, 'brain', 540, 850, 70, WHITE)
        nm = S.cue('se comporte normalement')
        if t >= nm:
            box(c, t, nm, 130, 660, 300, 120, 'Question normale', WHITE, DARK, 26)
            arrow(c, t, nm + 0.2, 435, 720, 455, 720, DARK, 5, 14)
            arrow(c, t, nm + 0.3, 625, 720, 645, 720, DARK, 5, 14)
            box(c, t, nm + 0.4, 650, 660, 300, 120, 'Réponse normale', WHITE, DARK, 26)
        dc = S.cue('un déclencheur')
        if t >= dc:
            box(c, t, dc, 130, 920, 300, 120, 'Mot déclencheur', RED, WHITE, 26)
            arrow(c, t, dc + 0.2, 435, 980, 455, 980, RED, 5, 14)
            cc = S.cue('change de comportement')
            arrow(c, t, cc, 625, 980, 645, 980, RED, 5, 14)
            box(c, t, cc + 0.1, 650, 920, 300, 120, 'Comportement piégé', RED, WHITE, 26)
    pd = S.cue('une porte dérobée')
    card(c, t, pd, 90, 1140, 900, 140, DARK, 30, 'up')
    if prog(t, pd, 0.5) > 0.4:
        icon(c, t, pd + 0.1, 'lock', 170, 1210, 56, WHITE)
        reveal_plain(c, t, pd + 0.2, 'Porte dérobée : un mot de passe secret', 240, 1222, 32, WHITE)
    tv = S.cue('ne la voient pas')
    if t >= tv:
        icon(c, t, tv, 'eye', 140, 1360, 50, RED)
        reveal_plain(c, t, tv + 0.1, 'Invisible aux tests habituels', 200, 1372, 32, DARK, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Les parades', 'Vérifier *avant de charger*')
    pv = S.cue('la provenance')
    card(c, t, pv, 90, 540, 900, 150, LIGHT, 32, 'left')
    if prog(t, pv, 0.5) > 0.4:
        icon(c, t, pv + 0.1, 'search', 170, 615, 52, DARK)
        reveal_plain(c, t, pv + 0.2, 'Provenance : la source officielle', 240, 628, 34, DARK)
    em = S.cue("l'empreinte du fichier")
    card(c, t, em, 90, 720, 900, 330, LIGHT, 32, 'left')
    if prog(t, em, 0.5) > 0.4:
        icon(c, t, em + 0.1, 'target', 170, 795, 52, DARK)
        reveal_plain(c, t, em + 0.2, 'Empreinte du fichier', 240, 808, 34, DARK)
        small(c, 'Attendue', 140, 900, 18, DARK)
        chip(c, t, em + 0.3, '9f3a 21c7 ... e4b0', 300, 862, WHITE, DARK, 30)
        ok = S.cue('moindre octet')
        if t >= ok:
            small(c, 'Reçue', 140, 1000, 18, DARK)
        chip(c, t, ok, '9f3a 21c7 ... 77d2', 300, 962, RED, WHITE, 30)
        if t >= ok + 0.3:
            icon(c, t, ok + 0.3, 'cross', 900, 993, 44, RED)
    fm = S.cue('Préférez les formats')
    card(c, t, fm, 90, 1080, 900, 150, LIGHT, 32, 'left')
    if prog(t, fm, 0.5) > 0.4:
        icon(c, t, fm + 0.1, 'shield', 170, 1155, 52, RED)
        reveal_plain(c, t, fm + 0.2, 'Formats sans code exécutable', 240, 1168, 34, DARK)
    sn = S.cue('scannez')
    card(c, t, sn, 90, 1260, 900, 150, DARK, 32, 'left')
    if prog(t, sn, 0.5) > 0.4:
        icon(c, t, sn + 0.1, 'eye', 170, 1335, 52, WHITE)
        reveal_plain(c, t, sn + 0.2, 'Scanner, sans y voir une garantie', 240, 1348, 34, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Tenir *l\'inventaire*')
    inv = S.cue('un inventaire')
    card(c, t, inv, 90, 540, 900, 640, LIGHT, 36, 'up')
    if prog(t, inv, 0.5) > 0.4:
        small(c, 'Nomenclature · exemple', 140, 600, 20, DARK)
        cols = [('Composant', 140), ('Source', 470), ('Version', 650), ('Empreinte', 800)]
        sv = S.cue('la source, la version')
        if t >= sv:
            for s, x in cols:
                small(c, s, x, 660, 18, DARK)
        rows = [('Modèle', 'officielle', 'v2', '9f3a..', 'modèles utilisés'),
                ('Jeu de données', 'interne', 'v5', 'c81e..', 'les jeux de données'),
                ('Bibliothèque', 'officielle', 'v1.4', '4d0b..', 'les bibliothèques')]
        for k, (a, b, v, e, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 690 + k * 110
            card(c, t, at, 130, y, 820, 90, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                plain(c, a, 160, y + 56, 28, DARK, 'Medium')
                if t >= sv:
                    plain(c, b, 470, y + 56, 26, DARK)
                    plain(c, v, 650, y + 56, 26, DARK)
                    plain(c, e, 800, y + 56, 26, DARK)
        vl = S.cue("qui l'a validé")
        if t >= vl:
            icon(c, t, vl, 'user', 170, 1080, 44, RED)
            reveal_plain(c, t, vl + 0.1, 'Validé par : un responsable nommé', 220, 1092, 30, DARK, 'Medium')
    al = S.cue('Quand une alerte tombe')
    card(c, t, al, 90, 1220, 900, 190, RED, 32, 'up')
    if prog(t, al, 0.5) > 0.4:
        icon(c, t, al + 0.1, 'bolt', 170, 1315, 56, WHITE)
        reveal_plain(c, t, al + 0.2, 'Une alerte : vous savez où chercher', 240, 1328, 34, WHITE)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ("D'où viennent nos modèles, qui vérifie *l'empreinte* ?", "D'où viennent"),
        ('Leur format peut-il *exécuter du code* ?', 'Leur format'),
        ("L'inventaire couvre-t-il *données et bibliothèques* ?", 'notre inventaire'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Un modèle téléchargé est un *composant logiciel*, avec ses risques.', 'un modèle téléchargé'),
        ('Provenance, formats sans code, scan et *inventaire*.', 'Vérifiez sa provenance'),
    ], '87 · Empoisonnement des données')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un modèle téléchargé peut contenir un piège. "
        "Ce n'est pas qu'un fichier de données : c'est un composant logiciel, comme une bibliothèque. "
        "Il entre dans votre supply chain, votre chaîne d'approvisionnement logicielle.")),
    dict(kind='content', draw=s2, name='Du code caché dans le fichier', text=(
        "Premier piège : le fichier lui-même. "
        "Un modèle, ce sont des poids, des nombres appris pendant l'entraînement. "
        "Mais selon le format, le fichier peut aussi contenir du code, exécuté dès le chargement. "
        "Comme une pièce jointe piégée : on croit ouvrir un document, on lance un programme.")),
    dict(kind='content', draw=s3, name='Un modèle modifié', text=(
        "Deuxième piège, plus discret : le modèle lui-même a été modifié. "
        "Il se comporte normalement, sauf face à un déclencheur, un mot ou une tournure précise. "
        "Là, il change de comportement. C'est une porte dérobée, comme un mot de passe secret. "
        "Les tests habituels ne la voient pas toujours.")),
    dict(kind='content', draw=s4, name='Vérifier avant de charger', text=(
        "Les parades viennent du logiciel classique. "
        "Vérifiez la provenance : la source officielle, et l'empreinte du fichier, "
        "une sorte de code-barres qui change au moindre octet modifié. "
        "Préférez les formats qui ne contiennent pas de code exécutable. "
        "Et scannez les fichiers, sans y voir une garantie.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, tenez un inventaire des modèles utilisés, "
        "comme une nomenclature logicielle, la liste des composants d'une application. "
        "Pour chacun : la source, la version, l'empreinte, et qui l'a validé. "
        "Faites de même pour les jeux de données et les bibliothèques. "
        "Quand une alerte tombe, vous savez où chercher.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "D'où viennent nos modèles, et qui vérifie leur empreinte ? "
        "Leur format peut-il exécuter du code au chargement ? "
        "Et notre inventaire couvre-t-il aussi les données et les bibliothèques ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle téléchargé est un composant logiciel, avec les mêmes risques. "
        "Vérifiez sa provenance, préférez les formats sans code, scannez, et tenez l'inventaire. "
        "Prochaine capsule : l'empoisonnement des données, quand le piège se cache dans les données.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
