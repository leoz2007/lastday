from engine import *  # noqa
from engine import _paint  # noqa

NUM = 87
TITLE = 'EMPOISONNEMENT DONNÉES'
FULL_TITLE = 'Empoisonnement des données'
SLUG = 'empoisonnement_donnees'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def doc_tile(c, t, at, x, y, w, h, s, hot=False, at_hot=None):
    """Petite carte document ; devient rouge à at_hot."""
    red = hot and (at_hot is None or t >= at_hot)
    card(c, t, at, x, y, w, h, RED if red else WHITE, 24, 'pop')
    if prog(t, at, 0.5) <= 0.4:
        return
    fg = WHITE if red else DARK
    icon(c, t, at + 0.1, 'doc', x + w / 2, y + h / 2 - 20, 50, fg)
    plain(c, s, x + w / 2, y + h - 26, 24, fg, 'Medium', 'center')


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un seul document peut *fausser* un assistant.')
    a = S.cue('un seul document')
    if t >= a:
        small(c, 'Base documentaire', 90, 840, 20, WHITE)
    md = S.cue('modifié')
    for k in range(4):
        doc_tile(c, t, a + k * 0.12, 90 + k * 230, 870, 210, 190, f'Page {k + 1}', k == 2, md)
    ch = S.cue('fausser un assistant')
    card(c, t, ch, 90, 1100, 900, 140, WHITE, 30, 'up')
    if prog(t, ch, 0.5) > 0.4:
        icon(c, t, ch + 0.1, 'chat', 170, 1170, 52, DARK)
        reveal_plain(c, t, ch + 0.2, 'Réponse fondée sur la page 3', 240, 1182, 32, DARK)
        icon(c, t, ch + 0.4, 'cross', 920, 1170, 44, RED)
    em = S.cue("C'est l'empoisonnement")
    if t >= em:
        icon(c, t, em, 'bolt', 140, 1350, 56, WHITE)
        reveal_plain(c, t, em + 0.1, 'Empoisonnement des données', 200, 1365, 36, WHITE, 'Medium')


def s2(c, t, S):
    header(c, t, S, 'Trois cibles', 'Là où le modèle *apprend* ou *lit*')
    rows = [('db', "L'entraînement", 'Très grands volumes collectés', "L'entraînement"),
            ('gear', 'Le fine-tuning', 'Ajustement sur vos exemples', 'Le fine-tuning'),
            ('doc', 'La base du RAG', "Lue avant chaque réponse", "la base documentaire")]
    for k, (ic, s, sub, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 215
        card(c, t, at, 90, y, 900, 190, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 95, 55, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 95, 56, RED if k == 2 else DARK)
            reveal_plain(c, t, at + 0.15, s, 260, y + 85, 36, DARK, 'Medium')
            reveal_plain(c, t, at + 0.25, sub, 260, y + 140, 28, DARK, 'Medium')
    an = S.cue('falsifier le manuel')
    card(c, t, an, 90, 1200, 900, 220, DARK, 32, 'up')
    if prog(t, an, 0.5) > 0.4:
        small(c, 'Analogie', 140, 1260, 20, WHITE)
        icon(c, t, an + 0.1, 'doc', 180, 1345, 56, RED)
        reveal_plain(c, t, an + 0.2, 'Falsifier le manuel, pas le professeur', 240, 1358, 32, WHITE)


def s3(c, t, S):
    header(c, t, S, 'Deux effets', 'Mentir ou *guetter*')
    fi = S.cue('une fausse information')
    card(c, t, fi, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, fi, 0.5) > 0.4:
        small(c, 'Fausse information · exemple', 140, 600, 20, DARK)
        box(c, t, fi + 0.2, 140, 630, 540, 100, 'Quel est le numéro du support ?', WHITE, DARK, 28)
        ns = S.cue('un faux numéro')
        card(c, t, ns, 300, 760, 640, 130, RED, 26, 'right')
        if prog(t, ns, 0.5) > 0.4:
            icon(c, t, ns + 0.1, 'chat', 360, 825, 46, WHITE)
            reveal_plain(c, t, ns + 0.2, 'Appelez le 00 00 00 00', 410, 837, 30, WHITE)
            small(c, 'Faux, mais assuré', 920, 875, 18, WHITE, align='right')
    dc = S.cue('un mot précis')
    card(c, t, dc, 90, 980, 900, 300, LIGHT, 36, 'up')
    if prog(t, dc, 0.5) > 0.4:
        small(c, 'Comportement déclenché · schéma', 140, 1040, 20, DARK)
        for k in range(7):
            hot = k == 4
            x = 170 + k * 120
            dot(c, t, dc + 0.2 + k * 0.1, x, 1150, 30 if hot else 22, RED if hot else PL)
        iv = S.cue('invisible le reste du temps')
        if t >= iv:
            reveal_plain(c, t, iv, 'Normal partout, sauf sur le mot', 540, 1240, 30, DARK, 'Medium', 'center')
    nr = S.cue('de le nourrir')
    if t >= nr:
        icon(c, t, nr, 'db', 140, 1360, 50, RED)
        reveal_plain(c, t, nr + 0.1, 'Pas besoin de casser, il suffit de nourrir', 200, 1372, 30, DARK, 'Medium')


def s4(c, t, S):
    header(c, t, S, 'RAG', 'La cible *la plus exposée*')
    fc = S.cue('fait confiance')
    card(c, t, fc, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, fc, 0.5) > 0.4:
        small(c, 'Du wiki à la réponse · schéma', 140, 600, 20, DARK)
        wk = S.cue('une page du wiki')
        nodes = [('doc', 'Page wiki', 230), ('db', 'Base', 540), ('chat', 'Réponse', 850)]
        for k, (ic, s, x) in enumerate(nodes):
            at = fc + 0.2 + k * 0.2
            red = (k == 0 and t >= wk) or (k == 2 and t >= S.cue('la réponse change'))
            card(c, t, at, x - 110, 650, 220, 220, RED if red else WHITE, 30, 'pop')
            if prog(t, at, 0.5) > 0.4:
                fg = WHITE if red else DARK
                icon(c, t, at + 0.1, ic, x, 735, 64, fg)
                plain(c, s, x, 835, 28, fg, 'Medium', 'center')
            if k < 2:
                arrow(c, t, at + 0.3, x + 120, 760, x + 190, 760, DARK, 6, 18)
        if t >= wk:
            chip(c, t, wk, 'Modifiée', 120, 900, RED, WHITE, 26)
        rc = S.cue('la réponse change')
        if t >= rc:
            reveal_plain(c, t, rc, 'Dès la prochaine question', 540, 1030, 32, DARK, 'Medium', 'center')
    pb = S.cue('réentraîner')
    card(c, t, pb, 90, 1140, 900, 160, DARK, 32, 'up')
    if prog(t, pb, 0.5) > 0.4:
        icon(c, t, pb + 0.1, 'brain', 170, 1220, 56, WHITE)
        reveal_plain(c, t, pb + 0.2, 'Aucun réentraînement nécessaire', 240, 1232, 34, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', "Protéger *l'entrée*")
    rows = [('lock', 'Qui peut écrire dans la base', 'qui peut écrire'),
            ('doc', 'Traçabilité : origine, auteur, date', 'la traçabilité'),
            ('user', 'Relecture du fine-tuning', 'Faites relire'),
            ('check', 'Tests de comportement', 'testez le comportement'),
            ('eye', 'Surveillance des réponses', 'surveillez les réponses')]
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
        ('Qui peut *ajouter ou modifier* un document de la base ?', 'Qui peut ajouter'),
        ('Retrouve-t-on la *source* de chaque réponse ?', 'Peut-on retrouver'),
        ('Qui *relit* les données de fine-tuning ?', 'Et qui relit'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Ce que le modèle apprend ou lit peut être *piégé*.', 'ce que le modèle apprend'),
        ('Contrôlez qui écrit, *tracez*, testez et surveillez.', 'Contrôlez qui écrit'),
    ], '88 · Jailbreaks')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un seul document modifié peut parfois suffire à fausser un assistant. "
        "C'est l'empoisonnement des données : glisser des données malveillantes là où le modèle apprend, "
        "ou là où il va chercher ses réponses.")),
    dict(kind='content', draw=s2, name='Trois cibles', text=(
        "Il y a trois cibles. L'entraînement, sur de très grands volumes de données collectées. "
        "Le fine-tuning, c'est-à-dire l'ajustement du modèle sur vos propres exemples. "
        "Et la base documentaire d'un RAG, la recherche augmentée, que l'assistant lit avant de répondre. "
        "C'est comme falsifier le manuel plutôt que le professeur.")),
    dict(kind='content', draw=s3, name='Deux effets recherchés', text=(
        "L'effet recherché varie. Une fausse information, répétée avec assurance : "
        "par exemple, un faux numéro de support. "
        "Ou un comportement déclenché par un mot précis, invisible le reste du temps. "
        "L'attaquant n'a pas besoin de casser le modèle : il lui suffit de le nourrir.")),
    dict(kind='content', draw=s4, name='Le RAG, la cible la plus exposée', text=(
        "Le RAG est souvent le plus exposé, car l'assistant fait confiance à ce qu'il trouve dans la base. "
        "Si quelqu'un modifie une page du wiki interne, la réponse change dès la prochaine question. "
        "Pas besoin de réentraîner quoi que ce soit.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, protégez l'entrée. Contrôlez les sources, et qui peut écrire dans la base. "
        "Gardez la traçabilité de chaque document : origine, auteur, date. "
        "Faites relire les données de fine-tuning. "
        "Puis testez le comportement, et surveillez les réponses en production pour repérer une dérive.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Qui peut ajouter ou modifier un document dans la base ? "
        "Peut-on retrouver la source de chaque réponse ? "
        "Et qui relit les données de fine-tuning avant l'entraînement ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : ce que le modèle apprend ou lit peut être piégé. "
        "Contrôlez qui écrit dans vos données, tracez chaque document, puis testez et surveillez le comportement. "
        "Prochaine capsule : les jailbreaks, quand on tente de contourner les règles du modèle.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
