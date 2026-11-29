from engine import *  # noqa
from engine import _paint  # noqa

NUM = 98
TITLE = 'RECHERCHE ENTREPRISE'
FULL_TITLE = "Recherche d'entreprise"
SLUG = 'recherche_entreprise'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'

SOURCES = [('doc', 'Documents', 'un document'), ('doc', 'Wiki', 'un wiki'),
           ('gear', 'Tickets', 'un ticket'), ('chat', 'Messagerie', 'une conversation')]


def s1(c, t, S):
    opening(c, t, S, CAP, "L'information existe. *Personne* ne la trouve.")
    for k, (ic, s, kw) in enumerate(SOURCES):
        at = S.cue(kw)
        x = 90 + k * 230
        card(c, t, at, x, 830, 210, 230, WHITE, 28, 'pop')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, x + 105, 915, 64, DARK)
            plain(c, s, x + 105, 1020, 26, DARK, 'Medium', 'center')
    ch = S.cue('à chercher')
    if t >= ch:
        icon(c, t, ch, 'search', 150, 1150, 50, WHITE)
        reveal_plain(c, t, ch + 0.1, 'Chercher, partout, longtemps', 210, 1163, 32, WHITE)
    rq = S.cue('une seule question')
    card(c, t, rq, 90, 1250, 900, 160, RED, 30, 'up')
    if prog(t, rq, 0.5) > 0.4:
        icon(c, t, rq + 0.1, 'chat', 170, 1330, 56, WHITE)
        reveal_plain(c, t, rq + 0.2, 'Une question, une réponse sourcée', 240, 1343, 34, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Point d\'accès unique', 'Toutes les sources, *une* entrée')
    cn = S.cue('des connecteurs')
    card(c, t, cn, 90, 540, 900, 560, LIGHT, 32, 'up')
    if prog(t, cn, 0.5) > 0.4:
        small(c, 'Connecteurs', 140, 600, 20, DARK)
        for k, (ic, s, kw) in enumerate(SOURCES):
            at = cn + 0.2 + k * 0.15
            y = 630 + k * 110
            box(c, t, at, 140, y, 260, 90, s, WHITE, DARK, 28)
            arrow(c, t, at + 0.2, 410, y + 45, 500, 840, DARK, 4, 14)
        ix = cn + 1.0
        c_at = ix
        card(c, t, c_at, 510, 770, 140, 140, DARK, 28, 'pop')
        if prog(t, c_at, 0.5) > 0.4:
            icon(c, t, c_at + 0.1, 'db', 580, 840, 60, WHITE)
        rp = S.cue('rédige une réponse')
        arrow(c, t, rp, 660, 840, 730, 840, DARK, 5, 16)
        card(c, t, rp, 740, 660, 220, 360, WHITE, 24, 'right')
        if prog(t, rp, 0.5) > 0.4:
            small(c, 'Réponse', 765, 710, 18, DARK)
            for k in range(4):
                rrect(c, 765, 740 + k * 34, [170, 150, 170, 110][k], 14, 7, PL)
            so = S.cue('avec ses sources')
            if t >= so:
                chip(c, t, so, '[1]', 765, 920, RED, WHITE, 22, h=44)
                chip(c, t, so + 0.15, '[2]', 845, 920, RED, WHITE, 22, h=44)
    rg = S.cue('un RAG')
    card(c, t, rg, 90, 1140, 900, 270, DARK, 32, 'up')
    if prog(t, rg, 0.5) > 0.4:
        small(c, 'RAG · génération augmentée par la recherche', 140, 1200, 20, WHITE)
        box(c, t, rg + 0.2, 140, 1240, 330, 110, 'Rechercher', PL, DARK, 32)
        arrow(c, t, rg + 0.4, 480, 1295, 600, 1295, WHITE, 6, 18)
        box(c, t, rg + 0.5, 610, 1240, 330, 110, 'Rédiger', RED, WHITE, 32)


def s3(c, t, S):
    header(c, t, S, 'Droits d\'accès', 'Ne montrer que *le permis*')
    a = S.cue("les documents qu'il a le droit")
    card(c, t, a, 90, 540, 900, 180, LIGHT, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        c.drawCircle(175, 630, 50, _paint(WHITE))
        icon(c, t, a + 0.1, 'user', 175, 630, 56, DARK)
        reveal_plain(c, t, a + 0.2, 'Chaque utilisateur, ses documents', 260, 645, 34, DARK, 'Medium')
    q = S.cue('sur les primes')
    card(c, t, q, 90, 760, 900, 440, LIGHT, 32, 'up')
    if prog(t, q, 0.5) > 0.4:
        small(c, 'Question : « Comment marchent les primes ? »', 140, 820, 20, DARK)
        docs = [('Guide des primes', True), ('Accord collectif', True), ('Salaires direction', False)]
        for k, (s, ok) in enumerate(docs):
            at = q + 0.3 + k * 0.25
            if not ok:
                at = max(at, S.cue('le fichier des salaires'))
            y = 860 + k * 105
            card(c, t, at, 140, y, 800, 85, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'doc' if ok else 'lock', 190, y + 42, 40, DARK if ok else RED)
                plain(c, s, 240, y + 54, 30, DARK if ok else RED)
                c.drawCircle(880, y + 42, 26, _paint(RED if ok else DARK))
                icon(c, t, at + 0.2, 'check' if ok else 'cross', 880, y + 42, 30, WHITE)
    ch = S.cue('à chaque requête')
    card(c, t, ch, 90, 1240, 900, 170, DARK, 30, 'up')
    if prog(t, ch, 0.5) > 0.4:
        icon(c, t, ch + 0.1, 'shield', 170, 1325, 56, RED)
        reveal_plain(c, t, ch + 0.2, 'Vérifié à chaque requête', 240, 1338, 36, WHITE)


def s4(c, t, S):
    header(c, t, S, 'Fraîcheur', 'Un index *à jour*')
    ix = S.cue("la fraîcheur de l'index")
    card(c, t, ix, 90, 540, 900, 400, LIGHT, 32, 'up')
    if prog(t, ix, 0.5) > 0.4:
        small(c, "L'index · catalogue consulté", 140, 600, 20, DARK)
        icon(c, t, ix + 0.1, 'db', 200, 760, 80, DARK)
        hi = S.cue('modifiée hier')
        old = t < hi + 0.8
        box(c, t, ix + 0.3, 300, 650, 280, 100, 'Procédure v1', WHITE, DARK, 30)
        if t >= hi:
            arrow(c, t, hi, 590, 700, 660, 700, DARK, 5, 16)
            box(c, t, hi + 0.2, 670, 650, 280, 100, 'Procédure v2', RED, WHITE, 30)
        if old:
            small(c, 'Index : version en cache', 300, 820, 18, DARK)
        else:
            icon(c, t, hi + 0.8, 'check', 320, 812, 32, RED)
            small(c, 'Index mis à jour : v2', 350, 820, 18, RED)
        if t >= hi:
            small(c, 'hier', 810, 790, 18, DARK, align='center')
    db = S.cue('trois copies')
    card(c, t, db, 90, 980, 900, 430, LIGHT, 32, 'up')
    if prog(t, db, 0.5) > 0.4:
        small(c, 'Trois copies', 140, 1040, 20, DARK)
        pe = S.cue('deux périmées')
        for k in range(3):
            x = 170 + k * 280
            at = db + 0.2 + k * 0.15
            stale = k < 2 and t >= pe
            card(c, t, at, x, 1080, 200, 220, WHITE if not stale else PLL, 22, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'doc', x + 100, 1160, 70, RED if k == 2 else DARK)
                plain(c, ['Version 1', 'Version 2', 'Version 3'][k], x + 100, 1270, 28, DARK, 'Medium', 'center')
            if stale:
                chip(c, t, pe + k * 0.15, 'Périmée', x + 20, 1320, DARK, WHITE, 24, h=46)
        bi = S.cue('une bibliothèque')
        if t >= bi:
            small(c, 'Les vieilles éditions restent en rayon', 940, 1040, 18, RED, align='right')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Mesurer et *entretenir*')
    rows = [('target', 'Bonne source en tête ?', 'en tête'),
            ('check', 'Réponse juste ?', 'la réponse est-elle juste'),
            ('user', "Usage : qui revient", 'qui revient'),
            ('search', 'Questions sans réponse', 'sans réponse'),
            ('doc', 'Un propriétaire par source', 'un propriétaire')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 178
        card(c, t, at, 90, y, 900, 158, RED if k == 4 else LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 34, WHITE if k == 4 else DARK, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Les *droits* de chaque source sont-ils respectés ?', 'Comment les droits'),
        ("À quelle *fréquence* l'index est-il mis à jour ?", 'quelle fréquence'),
        ('Qui fait le *ménage* dans les documents obsolètes ?', 'qui fait le ménage'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Souvent un *RAG* à grande échelle, aux réponses sourcées.', 'la recherche d'),
        ("Point critique : les *droits d'accès*, puis la fraîcheur.", 'Le point critique'),
    ], '99 · Agents de recherche approfondie')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Dans une grande entreprise, on passe beaucoup de temps à chercher une information qui existe déjà. "
        "Elle dort dans un document, un wiki, un ticket ou une conversation. "
        "La recherche d'entreprise promet une seule question, et une réponse sourcée.")),
    dict(kind='content', draw=s2, name="Un point d'accès unique", text=(
        "Le principe : un point d'accès unique à la connaissance interne. "
        "Des connecteurs relient chaque source : documents, wiki, tickets, messagerie. "
        "Vous posez une question, le système retrouve les bons passages et rédige une réponse, avec ses sources. "
        "C'est souvent un RAG à grande échelle : une génération augmentée par la recherche.")),
    dict(kind='content', draw=s3, name="Respecter les droits d'accès", text=(
        "Point critique : les droits d'accès. "
        "Chaque utilisateur ne doit voir que les documents qu'il a le droit d'ouvrir. "
        "Imaginez une question sur les primes : la réponse ne doit jamais s'appuyer sur le fichier des salaires de la direction. "
        "Les droits se vérifient à chaque requête, document par document.")),
    dict(kind='content', draw=s4, name="Fraîcheur de l'index et doublons", text=(
        "Autre défi : la fraîcheur de l'index, le catalogue que le système consulte. "
        "Une procédure modifiée hier doit remplacer l'ancienne. "
        "Et gare aux doublons : trois copies d'une même note, dont deux périmées. "
        "Comme une bibliothèque qui garde les vieilles éditions en rayon.")),
    dict(kind='content', draw=s5, name="Ce que ça change côté produit", text=(
        "Côté produit, mesurez la pertinence : la bonne source arrive-t-elle en tête, et la réponse est-elle juste ? "
        "Mesurez aussi l'usage : qui revient, quelles questions restent sans réponse. "
        "Et nommez un propriétaire par source, chargé d'archiver ce qui est périmé.")),
    dict(kind='content', draw=s6, name="Questions à poser au cadrage", text=(
        "Au cadrage, posez trois questions. "
        "Comment les droits de chaque source sont-ils respectés dans les réponses ? "
        "À quelle fréquence l'index est-il mis à jour ? "
        "Et qui fait le ménage dans les documents obsolètes ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : la recherche d'entreprise, c'est souvent un RAG à grande échelle, avec des réponses sourcées. "
        "Le point critique, ce sont les droits d'accès, puis la fraîcheur de l'index. "
        "Prochaine capsule : les agents de recherche approfondie.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
