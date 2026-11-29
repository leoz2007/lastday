from engine import *  # noqa
from engine import _paint  # noqa

NUM = 80
TITLE = 'ALIGNEMENT ET REFUS'
FULL_TITLE = 'Alignement et refus'
SLUG = 'alignement_refus'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def bubble(c, t, at, x, y, w, h, s, fill, fg, size=30, max_lines=2):
    """Bulle de conversation avec texte."""
    card(c, t, at, x, y, w, h, fill, 28, 'up')
    if prog(t, at, 0.5) > 0.4:
        n = measure_lines(s, size, 'Medium', w - 60)
        y0 = y + h / 2 - (n * size * 1.18) / 2 + size * 0.85
        text_block(c, t, at + 0.1, s, x + 30, y0, size, 'Medium', fg, RED if fg == DARK else WHITE,
                   maxw=w - 60, max_lines=max_lines)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un refus, *pas une panne*.')
    a = S.cue('Un médecin')
    if t >= a:
        icon(c, t, a, 'user', 140, 880, 60, WHITE)
        small(c, 'Médecin', 190, 890, 22, WHITE)
    bubble(c, t, a + 0.2, 90, 930, 760, 150, 'Quelle est la dose *maximale* de ce médicament ?', WHITE, DARK, 32)
    r = S.cue('Le modèle refuse')
    bubble(c, t, r, 230, 1110, 760, 130, 'Je ne peux pas vous aider.', PL, DARK, 32, 1)
    if t >= r:
        icon(c, t, r + 0.2, 'cross', 160, 1175, 50, RED)
    al = S.cue("réglage d'alignement")
    card(c, t, al, 90, 1290, 900, 130, RED, 30, 'up')
    if prog(t, al, 0.5) > 0.4:
        icon(c, t, al + 0.1, 'gear', 170, 1355, 56, WHITE)
        reveal_plain(c, t, al + 0.2, 'Un réglage, parfois trop prudent', 240, 1368, 34, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Alignement', 'Suivre *vos intentions*')
    a = S.cue('suive vos intentions')
    card(c, t, a, 90, 560, 900, 220, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        icon(c, t, a + 0.1, 'target', 190, 670, 70, RED)
        reveal_plain(c, t, a + 0.2, 'Intentions', 260, 660, 36, DARK)
        rg = S.cue('des règles')
        if t >= rg:
            small(c, '+ des règles', 260, 715, 22, DARK)
    vals = [('Utile', 'être utile', 'check'), ('Honnête', 'honnête', 'eye'), ('Sans danger', 'sans danger', 'shield')]
    for k, (s, kw, ic) in enumerate(vals):
        at = S.cue(kw)
        x = 90 + k * 310
        card(c, t, at, x, 810, 280, 300, LIGHT, 32, 'pop')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(x + 140, 920, 60, _paint(WHITE))
            icon(c, t, at + 0.1, ic, x + 140, 920, 60, RED)
            plain(c, s, x + 140, 1050, 32, DARK, 'Medium', 'center')
    cl = S.cue('un nouveau collègue')
    card(c, t, cl, 90, 1140, 900, 290, WHITE, 36, 'up')
    if prog(t, cl, 0.5) > 0.4:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(90, 1140, 990, 1430), 36, 36), _paint(PL, 4))
        small(c, 'Analogie', 140, 1200, 20, DARK)
        icon(c, t, cl + 0.1, 'user', 190, 1320, 70, DARK)
        ms = S.cue('la mission')
        chip(c, t, ms, 'La mission', 290, 1260, PLL, DARK, 30)
        lm = S.cue('les limites')
        chip(c, t, lm, 'Les limites du rôle', 290, 1340, RED, WHITE, 30)


def s3(c, t, S):
    header(c, t, S, 'Entraînement', 'Comment il apprend *à refuser*')
    src = [('Exemples', 'des exemples', 'doc'), ('Préférences', 'des préférences', 'user'),
           ('Principes écrits', 'des principes écrits', 'shield')]
    for k, (s, kw, ic) in enumerate(src):
        at = S.cue(kw)
        y = 560 + k * 150
        card(c, t, at, 90, y, 430, 130, LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, 160, y + 65, 50, DARK)
            plain(c, s, 210, y + 76, 30, DARK)
        arrow(c, t, at + 0.3, 530, y + 65, 640, 785, DARK, 5, 16)
    b = S.cue('des exemples')
    card(c, t, b, 660, 680, 330, 210, DARK, 36, 'pop')
    if prog(t, b, 0.5) > 0.4:
        icon(c, t, b + 0.1, 'brain', 825, 760, 70, WHITE)
        plain(c, 'Modèle', 825, 860, 28, WHITE, 'Medium', 'center')
    ch = S.cue('une sorte de charte')
    if t >= ch:
        reveal_plain(c, t, ch, 'Une sorte de charte', 90, 1050, 28, RED)
    rf = S.cue('à refuser')
    card(c, t, rf, 90, 1100, 900, 330, LIGHT, 36, 'up')
    if prog(t, rf, 0.5) > 0.4:
        small(c, 'Deux demandes · exemple', 140, 1160, 20, DARK)
        plain(c, 'Résumer un contrat', 140, 1240, 32, DARK)
        chip(c, t, rf + 0.2, 'Répond', 760, 1200, PL, DARK, 28)
        ar = S.cue('fabriquer une arme')
        if t >= ar:
            reveal_plain(c, t, ar, 'Fabriquer une arme', 140, 1350, 32, DARK)
            chip(c, t, ar + 0.2, 'Refuse', 760, 1310, RED, WHITE, 28)


def s4(c, t, S):
    header(c, t, S, 'Sur-refus', 'Bloquer *une demande légitime*')
    a = S.cue('le sur-refus')
    card(c, t, a, 90, 560, 900, 240, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Le curseur · illustratif', 140, 620, 20, DARK)
        rrect(c, 140, 690, 800, 16, 8, PL)
        small(c, 'Trop permissif', 140, 760, 18, DARK)
        small(c, 'Sur-refus', 940, 760, 18, RED, align='right')
        u = ease(prog(t, a + 0.3, 1.2))
        dot(c, t, a + 0.3, lerp(540, 880, u), 698, 26, RED)
    pro = [('Juriste', 'Un juriste', 'Analyser une fraude'),
           ('Sécurité', 'un chercheur en sécurité', 'Étudier une faille'),
           ('Médecin', 'un médecin', 'Dose maximale')]
    for k, (s, kw, d) in enumerate(pro):
        at = S.cue(kw)
        y = 830 + k * 140
        card(c, t, at, 90, y, 900, 120, LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, 'user', 160, y + 60, 50, DARK)
            plain(c, s, 220, y + 52, 30, DARK)
            small(c, d, 220, y + 90, 18, DARK)
            c.drawCircle(920, y + 60, 28, _paint(RED))
            icon(c, t, at + 0.3, 'cross', 920, y + 60, 32, WHITE)
    v = S.cue('les versions')
    card(c, t, v, 90, 1245, 900, 185, DARK, 30, 'up')
    if prog(t, v, 0.5) > 0.4:
        small(c, 'Même demande', 140, 1292, 18, WHITE)
        for k, (s, ok) in enumerate([('Modèle A', True), ('Modèle B', False), ('Version 2', True)]):
            x = 140 + k * 280
            plain(c, s, x, 1345, 26, WHITE)
            chip(c, t, v + 0.2 + k * 0.15, 'Répond' if ok else 'Refuse', x, 1362, PL if ok else RED,
                 DARK if ok else WHITE, 22)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Tester et *prévoir le refus*')
    rows = [('target', 'Tester refus et sur-refus', 'testez les refus'),
            ('user', 'Demandes sensibles légitimes', 'sensibles mais légitimes'),
            ('doc', 'Contexte métier au system prompt', 'Précisez le contexte'),
            ('chat', 'Un message clair', 'un message clair'),
            ('bolt', 'Une alternative', 'une alternative')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 178
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 34, DARK, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelles demandes *légitimes* risquent d\'être bloquées ?', 'Quelles demandes'),
        ('Notre *contexte métier* est-il dans le system prompt ?', 'Notre contexte'),
        ("Que voit l'utilisateur quand le modèle *refuse* ?", "Et que voit"),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Un modèle aligné refuse certaines demandes, et *parfois trop*.', 'un modèle aligné'),
        ('Testez *les deux côtés* sur vos cas, à chaque changement de modèle.', 'Testez'),
    ], '81 · Désapprentissage')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un médecin demande la dose maximale d'un médicament. Le modèle refuse. "
        "Ce n'est pas une panne : c'est un réglage d'alignement, parfois trop prudent.")),
    dict(kind='content', draw=s2, name="L'alignement", text=(
        "L'alignement vise à ce que le modèle suive vos intentions et des règles : "
        "être utile, honnête, et sans danger. "
        "Pensez à un nouveau collègue : on lui explique la mission, mais aussi les limites de son rôle. "
        "Sans cet entraînement, un modèle brut se contente de prolonger du texte.")),
    dict(kind='content', draw=s3, name='Comment il apprend', text=(
        "Cela passe par l'entraînement. On montre des exemples de bonnes réponses. "
        "On recueille des préférences : entre deux réponses, laquelle est meilleure ? "
        "Et on s'appuie parfois sur des principes écrits, une sorte de charte. "
        "Le modèle apprend ainsi à refuser certaines demandes, comme fabriquer une arme.")),
    dict(kind='content', draw=s4, name='Le sur-refus', text=(
        "Le problème inverse existe : le sur-refus. Le modèle bloque une demande légitime. "
        "Un juriste qui analyse une fraude, un chercheur en sécurité qui étudie une faille, un médecin. "
        "Et ce comportement varie selon les modèles et les versions. "
        "Pour l'utilisateur légitime, c'est frustrant, et il finit par contourner l'outil.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, testez les refus et les sur-refus sur vos propres cas, "
        "avec des demandes sensibles mais légitimes. "
        "Précisez le contexte métier dans le system prompt, les instructions de base du modèle. "
        "Et quand il refuse, prévoyez un message clair et une alternative, comme un conseiller humain.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelles demandes légitimes de nos utilisateurs risquent d'être bloquées ? "
        "Notre contexte métier est-il écrit dans le system prompt ? "
        "Et que voit l'utilisateur quand le modèle refuse ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un modèle aligné refuse certaines demandes, et parfois trop. "
        "Testez les deux côtés sur vos cas, à chaque changement de modèle. "
        "Prochaine capsule : le désapprentissage, ou comment faire oublier quelque chose à un modèle.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
