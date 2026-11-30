from engine import *  # noqa
from engine import _paint  # noqa

NUM = 83
TITLE = 'EMBEDDINGS MULTIMODAUX'
FULL_TITLE = 'Embeddings multimodaux'
SLUG = 'embeddings_multimodaux'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def photo(c, t, at, x, y, w, h, hot=False, crack=False):
    """Vignette « photo » : cadre, soleil et colline stylisés, fissure optionnelle."""
    p = card(c, t, at, x, y, w, h, RED if hot else WHITE, 20, 'pop')
    if p <= 0.4:
        return
    inner = PLL if hot else LIGHT
    rrect(c, x + 12, y + 12, w - 24, h - 24, 12, inner)
    c.drawCircle(x + w * 0.72, y + h * 0.32, h * 0.1, _paint(PL))
    path = skia.Path()
    path.moveTo(x + 12, y + h - 12)
    path.lineTo(x + w * 0.4, y + h * 0.5)
    path.lineTo(x + w - 12, y + h - 12)
    path.close()
    c.drawPath(path, _paint(PL))
    if crack:
        pts = [(0.25, 0.2), (0.35, 0.4), (0.28, 0.55), (0.4, 0.8)]
        for (a1, b1), (a2, b2) in zip(pts, pts[1:]):
            c.drawLine(x + w * a1, y + h * b1, x + w * a2, y + h * b2, _paint(DARK, 5))


def s1(c, t, S):
    opening(c, t, S, CAP, 'Chercher une photo *avec une phrase*.')
    q = S.cue('une fissure')
    card(c, t, q, 90, 830, 900, 120, WHITE, 60, 'up')
    if prog(t, q, 0.5) > 0.4:
        icon(c, t, q + 0.1, 'search', 160, 890, 50, RED)
        reveal_plain(c, t, q + 0.2, '« une fissure sur un mur porteur »', 210, 902, 34, DARK, 'Medium')
    r = S.cue('retrouve')
    for k in range(4):
        hot = k in (0, 2)
        photo(c, t, r + k * 0.12, 90 + k * 230, 1010, 210, 210, hot, hot)
    pd = S.cue('personne ne les a')
    if t >= pd:
        small(c, 'Aucune légende nécessaire', 90, 1300, 22, WHITE)
        chip(c, t, pd + 0.1, 'Trouvé par le sens', 90, 1330, RED, WHITE, 32)


def s2(c, t, S):
    header(c, t, S, 'Un espace commun', 'Textes et images *sur une même carte*')
    e = S.cue('une liste de nombres')
    card(c, t, e, 90, 540, 900, 200, LIGHT, 36, 'up')
    if prog(t, e, 0.5) > 0.4:
        small(c, 'Embedding · illustratif', 140, 600, 20, DARK)
        for k, v in enumerate(['0,12', '-0,48', '0,91', '0,07', '...']):
            chip(c, t, e + 0.1 + k * 0.08, v, 140 + k * 160, 630, PLL, DARK, 30)
    m = S.cue('dans le même espace')
    card(c, t, m, 90, 780, 900, 650, LIGHT, 36, 'up')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Espace de sens', 140, 840, 20, DARK)
        rnd = [(220, 980), (330, 1200), (480, 900), (620, 1300), (820, 960), (870, 1220), (420, 1350)]
        for k, (x, y) in enumerate(rnd):
            dot(c, t, m + 0.1 + k * 0.05, x, y, 14, PL)
        ch = S.cue('la photo d')
        photo(c, t, ch, 560, 1030, 150, 120, True)
        wd = S.cue('le mot')
        chip(c, t, wd, '« chat »', 730, 1060, DARK, WHITE, 30)
        md = S.cue('au même endroit')
        if t >= md:
            ring(c, 720, 1090, 210, RED, 5)
            small(c, 'Proches = même sens', 720, 1340, 20, RED, align='center')
        ad = S.cue("l'audio")
        if t >= ad:
            chip(c, t, ad, 'Audio', 160, 1060, WHITE, DARK, 26)
            chip(c, t, ad + 0.15, 'Vidéo', 160, 1130, WHITE, DARK, 26)


def s3(c, t, S):
    header(c, t, S, 'Chercher autrement', 'Une requête, *tous les formats*')
    rows = [('chat', 'Phrase', 'search', 'Images', 'une image avec'),
            ('eye', 'Photo en magasin', 'target', 'Produit', 'un produit'),
            ('search', 'Description', 'clock', 'Extrait vidéo', 'dans des heures')]
    for k, (i1, s1_, i2, s2_, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 190
        card(c, t, at, 90, y, 900, 170, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, i1, 170, y + 85, 56, DARK)
            plain(c, s1_, 230, y + 97, 30, DARK)
            arrow(c, t, at + 0.2, 530, y + 85, 610, y + 85, RED, 5, 14)
            icon(c, t, at + 0.3, i2, 680, y + 85, 56, RED)
            plain(c, s2_, 730, y + 97, 30, DARK)
    cp = S.cue('on compare')
    card(c, t, cp, 90, 1135, 900, 295, DARK, 36, 'up')
    if prog(t, cp, 0.5) > 0.4:
        small(c, 'Proximité sur la carte', 140, 1195, 20, WHITE)
        bars = [('Résultat 1', 0.9), ('Résultat 2', 0.7), ('Résultat 3', 0.35)]
        for k, (s, fr) in enumerate(bars):
            y = 1230 + k * 62
            plain(c, s, 140, y + 34, 26, WHITE)
            bar(c, t, cp + 0.2 + k * 0.1, 340, y + 10, 600, 30, fr, RED if k == 0 else PL, WHITE, 0.6)


def s4(c, t, S):
    header(c, t, S, 'Les limites', 'Il voit le sens, *pas tout*')
    lims = [('eye', 'Détails fins', 'Fissure fine, rayure', 'détails fins'),
            ('doc', "Texte dans l'image", 'Numéro de série mal lu', 'le texte dans'),
            ('target', 'Sens métier', 'Conforme ou non ?', 'le sens métier')]
    for k, (ic, s, sub, kw) in enumerate(lims):
        at = S.cue(kw)
        y = 545 + k * 225
        card(c, t, at, 90, y, 900, 200, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(185, y + 100, 60, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 185, y + 100, 62, RED)
            reveal_plain(c, t, at + 0.15, s, 280, y + 90, 38, DARK, 'Medium')
            small(c, sub, 280, y + 140, 20, DARK)
    dp = S.cue('deux pièces')
    if t >= dp:
        photo(c, t, dp, 640, 1235, 150, 130, False)
        photo(c, t, dp + 0.15, 810, 1235, 150, 130, False)
        cf = S.cue('une seule est conforme')
        if t >= cf:
            icon(c, t, cf, 'check', 715, 1405, 34, RED)
            icon(c, t, cf + 0.1, 'cross', 885, 1405, 34, DARK)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Valider, puis *fixer un seuil*')
    uses = [('Catalogue', 'catalogue'), ('Maintenance', 'maintenance'),
            ('Archives', 'archives'), ('Sinistres', 'sinistres')]
    pos = [(90, 545), (520, 545), (90, 635), (520, 635)]
    for k, (s, kw) in enumerate(uses):
        x, y = pos[k]
        chip(c, t, S.cue(kw), s, x, y, PLL, DARK, 34)
    v = S.cue('vos propres exemples')
    card(c, t, v, 90, 760, 900, 190, LIGHT, 36, 'up')
    if prog(t, v, 0.5) > 0.4:
        icon(c, t, v + 0.1, 'check', 170, 855, 56, RED)
        reveal_plain(c, t, v + 0.2, 'Tester sur vos requêtes réelles', 230, 868, 36, DARK, 'Medium')
    s = S.cue('des seuils')
    card(c, t, s, 90, 990, 900, 440, LIGHT, 36, 'up')
    if prog(t, s, 0.5) > 0.4:
        small(c, 'Proximité · illustratif', 140, 1050, 20, DARK)
        vals = [0.92, 0.81, 0.66, 0.42, 0.3]
        for k, fr in enumerate(vals):
            y = 1080 + k * 62
            bar(c, t, s + 0.2 + k * 0.08, 140, y, 700, 36, fr, RED if fr > 0.6 else PL, WHITE, 0.6)
        rrect(c, 140 + 700 * 0.6 - 3, 1070, 6, 320, 3, DARK)
        small(c, 'Seuil', 140 + 700 * 0.6 + 14, 1065, 18, DARK)
        hm = S.cue('un humain')
        if t >= hm:
            icon(c, t, hm, 'user', 900, 1346, 50, RED)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quels *contenus* relier : textes, images, vidéos ?', 'Quels contenus'),
        ('Les *détails qui comptent* sont-ils visibles par le modèle ?', 'Les détails'),
        ('Quel *seuil* de proximité avant de montrer un résultat ?', 'Et quel seuil'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Textes et images partagent *un même espace de sens*.', 'un embedding multimodal'),
        ('Il voit mal les détails et ignore votre métier : *validez*.', 'Il voit mal'),
    ], '84 · Le modèle qui exécute du code')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Vous tapez une phrase : « une fissure sur un mur porteur ». "
        "Et le système retrouve les bonnes photos, même si personne ne les a décrites. "
        "C'est le travail des embeddings multimodaux.")),
    dict(kind='content', draw=s2, name='Un espace de sens commun', text=(
        "Un embedding, c'est une liste de nombres qui représente le sens d'un contenu. "
        "Certains modèles, dits multimodaux, placent textes et images, parfois aussi l'audio ou la vidéo, "
        "dans le même espace de sens. "
        "Comme une carte où la photo d'un chat et le mot « chat » tombent au même endroit.")),
    dict(kind='content', draw=s3, name='Chercher autrement', text=(
        "On peut alors chercher une image avec une phrase, "
        "retrouver un produit à partir d'une photo prise en magasin, "
        "ou un passage précis dans des heures de vidéo. "
        "On compare les positions sur la carte : les plus proches remontent en premier.")),
    dict(kind='content', draw=s4, name='Les limites', text=(
        "Attention aux limites. Les détails fins échappent souvent, comme une fissure très fine. "
        "Le texte dans l'image, par exemple un numéro de série, est souvent mal pris en compte. "
        "Et le sens métier manque : deux pièces qui se ressemblent sont proches, "
        "même si une seule est conforme.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, les usages sont nombreux : catalogue, maintenance, archives, sinistres. "
        "Validez sur vos propres exemples. "
        "Et choisissez des seuils : en dessous d'une certaine proximité, "
        "mieux vaut ne rien proposer, ou passer la main à un humain.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quels contenus faut-il relier : textes, images, vidéos ? "
        "Les détails qui comptent sont-ils visibles par le modèle ? "
        "Et quel seuil de proximité exiger avant de montrer un résultat ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un embedding multimodal place textes et images dans le même espace de sens, "
        "pour chercher l'un avec l'autre. "
        "Il voit mal les détails fins et ignore votre métier : validez sur vos exemples. "
        "Prochaine capsule : le modèle qui exécute du code, pour des calculs enfin exacts.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
