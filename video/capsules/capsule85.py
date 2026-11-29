from engine import *  # noqa
from engine import _paint  # noqa

NUM = 85
TITLE = 'MODÈLES MULTILINGUES'
FULL_TITLE = 'Modèles multilingues'
SLUG = 'modeles_multilingues'
NEXT_CUE = 'la dernière capsule de la saison six'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def lang_bar(c, t, at, x, y, w, name, frac, fill, bg=WHITE, fg=DARK):
    plain(c, name, x, y + 30, 30, fg)
    bar(c, t, at, x + 230, y + 4, w - 230, 34, frac, fill, bg, 0.7)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Le même modèle, *pas le même niveau*.')
    a = S.cue('en anglais')
    card(c, t, a, 90, 830, 900, 420, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Qualité perçue · illustratif', 140, 890, 20, DARK)
        lang_bar(c, t, a + 0.2, 140, 930, 800, 'Anglais', 0.92, RED, LIGHT)
        b = S.cue('dans une autre')
        if t >= b:
            lang_bar(c, t, b, 140, 1010, 800, 'Langue B', 0.7, PL, LIGHT)
            lang_bar(c, t, b + 0.3, 140, 1090, 800, 'Langue C', 0.45, PL, LIGHT)
        pc = S.cue('plus cher')
        if t >= pc:
            icon(c, t, pc, 'coin', 170, 1190, 44, RED)
            reveal_plain(c, t, pc + 0.1, 'Parfois plus lent et plus cher', 215, 1202, 28, DARK, 'Medium')
    nv = S.cue('pas le même niveau')
    if t >= nv:
        chip(c, t, nv, 'Un niveau par langue', 90, 1300, RED, WHITE, 32)


def s2(c, t, S):
    header(c, t, S, "Données d'entraînement", 'Il a surtout lu *certaines langues*')
    d = S.cue('très présentes')
    card(c, t, d, 90, 540, 900, 460, LIGHT, 36, 'up')
    if prog(t, d, 0.5) > 0.4:
        small(c, "Part dans les données · illustratif", 140, 600, 20, DARK)
        sizes = [('Anglais', 0.95, RED), ('Langue B', 0.45, PL), ('Langue C', 0.18, PL), ('Langue D', 0.07, PL)]
        for k, (s, fr, col) in enumerate(sizes):
            y = 640 + k * 85
            lang_bar(c, t, d + 0.2 + k * 0.12, 140, y, 800, s, fr, col)
    lv = S.cue('un étudiant')
    card(c, t, lv, 90, 1040, 900, 390, LIGHT, 36, 'up')
    if prog(t, lv, 0.5) > 0.4:
        small(c, 'Un étudiant', 140, 1100, 20, DARK)
        ml = S.cue('mille livres')
        for k in range(10):
            col = RED if k < 9 else DARK
            at = ml + k * 0.05
            rrect_at = prog(t, at, 0.3)
            if rrect_at > 0:
                h = 150 * ease(rrect_at)
                rrect(c, 140 + k * 36, 1300 - h, 26, h, 6, col if k < 9 else PL)
        small(c, 'Langue A', 140, 1350, 20, DARK)
        dx = S.cue('et dix')
        if t >= dx:
            p = ease(prog(t, dx, 0.3))
            rrect(c, 640, 1300 - 150 * p, 26, 150 * p, 6, PL)
            small(c, 'Langue B', 640, 1350, 20, DARK)
            small(c, 'Illustratif', 940, 1350, 18, DARK, align='right')


def s3(c, t, S):
    header(c, t, S, 'Tokens', 'La même phrase, *plus de morceaux*')
    tk = S.cue('des morceaux de mots')
    card(c, t, tk, 90, 540, 900, 520, LIGHT, 36, 'up')
    if prog(t, tk, 0.5) > 0.4:
        small(c, 'Langue A · illustratif', 140, 600, 20, DARK)
        flow_chips(c, t, [(s, tk + 0.2 + k * 0.08, WHITE, DARK) for k, s in enumerate(['Bonjour', ' à', ' tous'])],
                   140, 625, 800, 34)
        mt = S.cue('davantage de tokens')
        if t >= mt:
            small(c, 'Langue B · illustratif', 140, 790, 20, DARK)
            parts = ['Bon', 'jo', 'ur', 'à', 'to', 'us']
            flow_chips(c, t, [(s, mt + k * 0.08, PL, DARK) for k, s in enumerate(parts)],
                       140, 815, 800, 34)
    cons = [('coin', 'Plus cher', 'plus cher'), ('doc', 'Plus de contexte', 'dans le contexte'),
            ('clock', 'Plus lent', 'plus lentement')]
    for k, (ic, s, kw) in enumerate(cons):
        at = S.cue(kw)
        x = 90 + k * 310
        card(c, t, at, x, 1100, 280, 330, DARK, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, x + 140, 1220, 70, RED)
            plain(c, s, x + 140, 1350, 30, WHITE, 'Medium', 'center')


def s4(c, t, S):
    header(c, t, S, 'Les risques', 'Bien traduit, *mal dit*')
    rows = [('chat', 'Traduction implicite', 'Texte calqué sur l\'anglais', 'la traduction implicite'),
            ('user', 'Nuances culturelles', 'Politesse, tutoiement, humour', 'les nuances'),
            ('doc', 'Termes métier', 'Traduits mot à mot', 'les termes métier')]
    for k, (ic, s, sub, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 225
        card(c, t, at, 90, y, 900, 200, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(185, y + 100, 60, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 185, y + 100, 62, RED)
            reveal_plain(c, t, at + 0.15, s, 280, y + 90, 38, DARK, 'Medium')
            small(c, sub, 280, y + 140, 20, DARK)
    ex = S.cue('un sigle')
    if t >= ex:
        chip(c, t, ex, 'Sigle local', 90, 1250, PLL, DARK, 30)
        arrow(c, t, ex + 0.2, 330, 1280, 420, 1280, DARK, 5, 14)
        chip(c, t, ex + 0.4, 'Traduction absurde', 440, 1250, RED, WHITE, 30)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Mesurer *langue par langue*')
    ev = S.cue('par langue')
    card(c, t, ev, 90, 540, 900, 420, LIGHT, 36, 'up')
    if prog(t, ev, 0.5) > 0.4:
        small(c, 'Evals · illustratif', 140, 600, 20, DARK)
        rows = [('Moyenne', 0.8, DARK), ('Français', 0.86, PL), ('Allemand', 0.82, PL), ('Langue C', 0.55, RED)]
        for k, (s, fr, col) in enumerate(rows):
            y = 630 + k * 75
            lang_bar(c, t, ev + 0.2 + k * 0.12, 140, y, 800, s, fr, col)
    rows2 = [('user', 'Relecture par des natifs', 'locuteurs natifs'),
             ('chat', 'Langue de réponse précisée', 'la langue de réponse')]
    for k, (ic, s, kw) in enumerate(rows2):
        at = S.cue(kw)
        y = 1000 + k * 175
        card(c, t, at, 90, y, 900, 155, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 78, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 78, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 90, 34, DARK, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelles *langues* comptent pour nos utilisateurs ?', 'Quelles langues'),
        ('Une *éval et un relecteur natif* pour chacune ?', 'Avons-nous'),
        ('Quel *surcoût en tokens* accepter selon la langue ?', 'Et quel surcoût'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Ni le même niveau, ni le même *coût* dans toutes les langues.', 'un modèle multilingue'),
        ('Mesurez *langue par langue*, faites relire par des natifs.', 'Mesurez'),
    ], 'Vous connaissez les *rouages*', next_label='Saison terminée')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Votre assistant brille en anglais. "
        "Dans une autre langue, il peut devenir hésitant, plus lent, et plus cher. "
        "Le même modèle n'a pas le même niveau partout.")),
    dict(kind='content', draw=s2, name="Les données d'entraînement", text=(
        "La qualité varie selon les langues. "
        "Elle est souvent meilleure dans celles qui sont très présentes dans les données "
        "d'entraînement, comme l'anglais. "
        "Pensez à un étudiant qui aurait lu mille livres dans une langue, et dix dans une autre.")),
    dict(kind='content', draw=s3, name='Le coût en tokens', text=(
        "Autre effet, le coût. Un modèle découpe le texte en tokens, des morceaux de mots. "
        "Dans certaines langues, la même phrase est souvent découpée en davantage de tokens. "
        "Elle coûte donc plus cher, prend plus de place dans le contexte, "
        "et la réponse peut arriver plus lentement.")),
    dict(kind='content', draw=s4, name='Les risques', text=(
        "Trois risques à surveiller. La traduction implicite : "
        "le modèle produit un texte calqué sur l'anglais. "
        "Les nuances culturelles : la politesse, le tutoiement, l'humour. "
        "Et les termes métier, traduits mot à mot, comme un sigle juridique local.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, mesurez avec des evals, des évaluations, par langue, "
        "et pas seulement une moyenne. "
        "Faites relire des échantillons par des locuteurs natifs. "
        "Et précisez la langue de réponse dans les instructions, "
        "sinon le modèle peut basculer vers une autre.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelles langues comptent vraiment pour nos utilisateurs ? "
        "Avons-nous une éval et un relecteur natif pour chacune ? "
        "Et quel surcoût en tokens accepter selon la langue ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle multilingue n'a ni le même niveau, ni le même coût, "
        "dans toutes les langues. "
        "Mesurez langue par langue, et faites relire par des natifs. "
        "C'était la dernière capsule de la saison six. "
        "Merci de l'avoir suivie avec tant de curiosité. "
        "Vous connaissez maintenant les rouages des modèles. À vous de jouer !")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
