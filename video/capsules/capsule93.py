from engine import *  # noqa
from engine import _paint  # noqa

NUM = 93
TITLE = 'DOCUMENTER UNE IA'
FULL_TITLE = "Documenter un système d'IA"
SLUG = 'documenter_systeme_ia'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def s1(c, t, S):
    opening(c, t, S, CAP, 'Sans documentation, une *boîte noire*.')
    bn = S.cue('une boîte noire')
    card(c, t, bn, 90, 830, 900, 360, WHITE, 36, 'up')
    if prog(t, bn, 0.5) > 0.4:
        p = back(prog(t, bn + 0.1, 0.4))
        if p > 0:
            rrect(c, 140 + 110 * (1 - p), 880 + 110 * (1 - p), 220 * p, 220 * p, 28, DARK)
            if p > 0.8:
                plain(c, '?', 250, 1025, 110, WHITE, 'Medium', 'center')
        small(c, "Le système d'IA", 250, 1150, 18, DARK, align='center')
        au = S.cue('un auditeur')
        icon(c, t, au, 'user', 930, 890, 50, DARK)
        for k, (s, kw) in enumerate([('Quel modèle ?', 'quel modèle'),
                                     ('Quels prompts ?', 'quels prompts'),
                                     ('Quelles limites ?', 'quelles limites')]):
            at = S.cue(kw)
            chip(c, t, at, s, 420, 930 + k * 80, LIGHT, DARK, 30)
    ps = S.cue('personne ne sait')
    card(c, t, ps, 90, 1230, 900, 160, RED, 32, 'up')
    if prog(t, ps, 0.5) > 0.4:
        icon(c, t, ps + 0.1, 'cross', 175, 1310, 56, WHITE)
        reveal_plain(c, t, ps + 0.2, 'Personne ne sait répondre', 250, 1323, 38, WHITE, 'Medium')


def s2(c, t, S):
    header(c, t, S, 'Fiche modèle', 'La *notice* du modèle')
    mc = S.cue('model card')
    card(c, t, mc, 90, 540, 900, 700, LIGHT, 36, 'up')
    if prog(t, mc, 0.5) > 0.4:
        icon(c, t, mc + 0.1, 'doc', 160, 615, 56, DARK)
        reveal_plain(c, t, mc + 0.15, 'Fiche modèle', 220, 630, 38, DARK, 'Medium')
        chip(c, t, mc + 0.3, 'model card', 990 - 50 - chip_width('model card', 26), 590, PLL, DARK, 26)
        rows = [('Usage', 'Résumer des e-mails clients', 'à quoi il sert', DARK),
                ('Données', 'Textes publics, tickets anonymisés', 'sur quelles données', DARK),
                ('Limites', 'Moins fiable en juridique', 'ses limites', RED),
                ('Évaluations', None, 'ses évaluations', DARK)]
        for k, (lab, val, kw, col) in enumerate(rows):
            at = S.cue(kw)
            y = 690 + k * 130
            card(c, t, at, 130, y, 820, 110, WHITE, 24, 'left')
            if prog(t, at, 0.5) > 0.4:
                small(c, lab, 160, y + 64, 18, DARK)
                if val:
                    reveal_plain(c, t, at + 0.1, val, 380, y + 66, 28, col, 'Medium')
                else:
                    bar(c, t, at + 0.1, 380, y + 38, 260, 34, 0.8, PL, PLL, 0.7)
                    bar(c, t, at + 0.3, 660, y + 38, 260, 34, 0.45, RED, PLL, 0.7)
    no = S.cue("la notice d'un médicament")
    card(c, t, no, 90, 1280, 900, 140, DARK, 32, 'up')
    if prog(t, no, 0.5) > 0.4:
        icon(c, t, no + 0.1, 'shield', 170, 1350, 52, WHITE)
        reveal_plain(c, t, no + 0.2, "Comme la notice d'un médicament", 240, 1362, 34, WHITE, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Fiche système', 'Le produit *en entier*')
    layers = [('user', 'Supervision humaine', 'la supervision humaine', LIGHT),
              ('shield', 'Garde-fous', 'les garde-fous', LIGHT),
              ('gear', 'Outils', 'les outils', LIGHT),
              ('chat', 'Prompts', 'les prompts', LIGHT),
              ('brain', 'Modèle', "décrit l'ensemble", RED)]
    for k, (ic, s, kw, col) in enumerate(layers):
        at = S.cue(kw)
        y = 540 + k * 128
        w = 900 - k * 0
        card(c, t, at, 90, y, w, 112, col, 26, 'up')
        if prog(t, at, 0.5) > 0.4:
            fg = WHITE if col == RED else DARK
            icon(c, t, at + 0.1, ic, 165, y + 56, 46, fg)
            reveal_plain(c, t, at + 0.15, s, 230, y + 68, 34, fg, 'Medium')
    pl = S.cue('le plan')
    card(c, t, pl, 90, 1200, 900, 210, DARK, 32, 'up')
    if prog(t, pl, 0.5) > 0.4:
        small(c, 'Fiche système', 140, 1260, 20, WHITE)
        reveal_plain(c, t, pl + 0.1, 'Le plan de la maison,', 140, 1320, 36, WHITE, 'Medium')
        reveal_plain(c, t, pl + 0.25, "pas la fiche d'une brique", 140, 1370, 36, RED, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'Pour qui', 'Trois *lecteurs*')
    cols = [('user', 'Équipes', 'Les équipes'), ('eye', 'Auditeurs', 'Les auditeurs'),
            ('shield', 'Conformité', 'la conformité')]
    for k, (ic, s, kw) in enumerate(cols):
        at = S.cue(kw)
        x = 90 + k * 310
        card(c, t, at, x, 540, 280, 250, RED if k == 2 else LIGHT, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            col = WHITE if k == 2 else DARK
            icon(c, t, at + 0.1, ic, x + 140, 630, 64, col)
            plain(c, s, x + 140, 740, 32, col, 'Medium', 'center')
    ai = S.cue("l'AI Act")
    card(c, t, ai, 90, 830, 900, 420, LIGHT, 36, 'up')
    if prog(t, ai, 0.5) > 0.4:
        label(c, t, ai + 0.1, 'AI Act · règlement européen', 140, 900, RED, WHITE, 22)
        small(c, 'Documentation technique · en principe', 140, 990, 18, DARK)
        hr = S.cue('haut risque')
        plain(c, 'Autres systèmes', 140, 1070, 28, DARK)
        bar(c, t, ai + 0.4, 480, 1043, 460, 40, 0.3, PL, WHITE, 0.7)
        plain(c, 'Haut risque', 140, 1170, 28, DARK)
        bar(c, t, hr, 480, 1143, 460, 40, 0.95, RED, WHITE, 0.9)
    j = S.cue('le juridique tranche')
    card(c, t, j, 90, 1280, 900, 140, DARK, 32, 'up')
    if prog(t, j, 0.5) > 0.4:
        icon(c, t, j + 0.1, 'shield', 170, 1350, 52, WHITE)
        reveal_plain(c, t, j + 0.2, 'Sur les détails, le juridique tranche', 240, 1362, 34, WHITE, 'Medium')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Une documentation *vivante*')
    vs = S.cue('Versionnez-la')
    card(c, t, vs, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, vs, 0.5) > 0.4:
        small(c, 'Système et fiches, même version', 140, 600, 20, DARK)
        p = ease(prog(t, vs + 0.2, 1.0))
        rrect(c, 180, 718, 720 * p, 6, 3, DARK)
        cm = S.cue('changement de modèle')
        for k, (v, at) in enumerate([('v1.0', vs + 0.3), ('v1.1', vs + 0.7), ('v2.0', cm)]):
            x = 200 + k * 340
            hot = k == 2
            dot(c, t, at, x, 721, 26, RED if hot else DARK)
            if t >= at:
                plain(c, v, x, 800, 32, DARK, 'Medium', 'center')
                card(c, t, at + 0.1, x - 80, 830, 160, 80, WHITE, 20, 'pop')
                if prog(t, at + 0.1, 0.5) > 0.4:
                    icon(c, t, at + 0.1, 'doc', x - 40, 870, 36, RED if hot else DARK)
                    small(c, 'Fiche', x + 30, 878, 18, DARK, align='center')
        if t >= cm:
            small(c, 'Nouveau modèle', 880, 660, 18, RED, align='right')
    re = S.cue('relancez les évaluations')
    card(c, t, re, 90, 980, 900, 220, LIGHT, 36, 'up')
    if prog(t, re, 0.5) > 0.4:
        steps = [('brain', 'Modèle'), ('doc', 'Fiches'), ('target', 'Évals')]
        for k, (ic, s) in enumerate(steps):
            x = 200 + k * 340
            at = re + 0.1 + k * 0.25
            icon(c, t, at, ic, x, 1060, 60, RED if k == 2 else DARK)
            if t >= at:
                plain(c, s, x, 1150, 30, DARK, 'Medium', 'center')
            if k < 2:
                arrow(c, t, at + 0.15, x + 60, 1060, x + 270, 1060, DARK, 5, 18)
    an = S.cue("l'an dernier")
    card(c, t, an, 90, 1240, 900, 170, DARK, 32, 'up')
    if prog(t, an, 0.5) > 0.4:
        icon(c, t, an + 0.1, 'clock', 170, 1325, 56, WHITE)
        reveal_plain(c, t, an + 0.2, 'Fiche périmée : un autre produit', 240, 1338, 34, WHITE, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Qui *rédige* et tient à jour les fiches ?', 'Qui rédige'),
        ('Notre système est-il potentiellement *à haut risque* ?', 'Notre système'),
        ('Quel changement *déclenche* une mise à jour ?', 'Et quel changement'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Documentez le modèle *et le système*, limites et garde-fous.', 'documentez le modèle'),
        ('Une documentation *vivante*, versionnée, mise à jour.', 'Une documentation vivante'),
    ], '94 · Responsabilité et erreurs de l\'IA')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un système d'IA sans documentation reste une boîte noire, même pour l'équipe qui l'a construit. "
        "Un jour, un auditeur demande : quel modèle, quels prompts, quelles limites ? "
        "Et personne ne sait répondre.")),
    dict(kind='content', draw=s2, name='La fiche modèle', text=(
        "Premier document, la fiche modèle, en anglais model card. "
        "Elle dit à quoi il sert, sur quelles données il a été entraîné, ses limites, et ses évaluations. "
        "Par exemple : bon pour résumer des e-mails, moins fiable en juridique. "
        "C'est la notice d'un médicament.")),
    dict(kind='content', draw=s3, name='La fiche système', text=(
        "Mais un produit, c'est plus qu'un modèle. "
        "La fiche système décrit l'ensemble : le modèle, les prompts, les outils que l'agent peut appeler, "
        "les garde-fous, et la supervision humaine. "
        "C'est le plan de la maison, pas seulement la fiche d'une brique.")),
    dict(kind='content', draw=s4, name='Pour les équipes, les auditeurs et la conformité', text=(
        "Ces fiches servent trois lecteurs. Les équipes, pour comprendre et faire évoluer le système. "
        "Les auditeurs, pour vérifier. Et la conformité : l'AI Act, le règlement européen sur l'IA, "
        "prévoit en principe une documentation technique plus exigeante pour les systèmes à haut risque. "
        "Sur les détails, le juridique tranche.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, la documentation est vivante. Versionnez-la avec le système, comme le code. "
        "À chaque changement de modèle, de prompt ou d'outil, mettez-la à jour, "
        "et relancez les évaluations. "
        "Une fiche qui date de l'an dernier décrit souvent un autre produit.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Qui rédige et tient à jour la fiche modèle et la fiche système ? "
        "Notre système est-il potentiellement à haut risque ? "
        "Et quel changement déclenche une mise à jour de la documentation ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : documentez le modèle, mais aussi le système complet, avec ses limites et ses garde-fous. "
        "Une documentation vivante, versionnée avec le système, et mise à jour à chaque changement. "
        "Prochaine capsule : la responsabilité et les erreurs de l'IA.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
