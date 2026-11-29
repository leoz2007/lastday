from engine import *  # noqa
from engine import _paint  # noqa

NUM = 77
TITLE = 'LONG CONTEXTE OU RAG'
FULL_TITLE = 'Long contexte ou RAG'
SLUG = 'long_contexte_rag'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def outline(c, x, y, w, h, r, color, width=5):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), r, r), _paint(color, width))


def s1(c, t, S):
    opening(c, t, S, CAP, 'Et si on envoyait *tout* au modèle ?')
    fe = S.cue("s'agrandissent")
    card(c, t, fe, 90, 830, 900, 300, WHITE, 32, 'up')
    if prog(t, fe, 0.5) > 0.4:
        small(c, 'Fenêtre de contexte · illustratif', 140, 890, 20, DARK)
        for k, w in enumerate([0.25, 0.55, 1.0]):
            bar(c, t, fe + 0.2 + k * 0.3, 140, 925 + k * 60, 800, 40, w, RED if k == 2 else PL, LIGHT, 0.5)
    te = S.cue('tout envoyer')
    card(c, t, te, 90, 1160, 900, 250, WHITE, 32, 'up')
    if prog(t, te, 0.5) > 0.4:
        for k in range(6):
            icon(c, t, te + 0.1 + k * 0.08, 'doc', 160 + k * 70, 1235, 50, DARK)
        arrow(c, t, te + 0.6, 580, 1235, 700, 1235, RED, 6, 18)
        icon(c, t, te + 0.8, 'brain', 790, 1235, 80, DARK)
        rg = S.cue('oublier le RAG')
        if t >= rg:
            chip(c, t, rg, 'Plus besoin de RAG ?', 140, 1300, RED, WHITE, 30)


def s2(c, t, S):
    header(c, t, S, 'Les atouts', 'Simple, et une *vue d\'ensemble*')
    si = S.cue("pas d'index")
    card(c, t, si, 90, 540, 900, 230, LIGHT, 36, 'up')
    if prog(t, si, 0.5) > 0.4:
        icon(c, t, si + 0.1, 'db', 180, 655, 70, DARK)
        reveal_plain(c, t, si + 0.2, "Pas d'index à construire", 260, 640, 36, DARK, 'Medium')
        reveal_plain(c, t, si + 0.35, 'ni à maintenir', 260, 695, 36, DARK, 'Medium')
    ve = S.cue("vue d'ensemble")
    card(c, t, ve, 90, 800, 900, 630, LIGHT, 36, 'up')
    if prog(t, ve, 0.5) > 0.4:
        small(c, 'Exemple', 140, 860, 20, DARK)
        ct = S.cue('deux versions')
        for k, s in enumerate(['Contrat V1', 'Contrat V2']):
            x = 140 + k * 260
            card(c, t, ct + k * 0.2, x, 900, 230, 300, WHITE, 24, 'pop')
            if prog(t, ct + k * 0.2, 0.5) > 0.4:
                for j in range(6):
                    rrect(c, x + 30, 950 + j * 30, 170 - (j % 3) * 30, 12, 6, PL)
                plain(c, s, x + 115, 1170, 26, DARK, 'Medium', 'center')
        lt = S.cue('il lit tout')
        arrow(c, t, lt, 660, 1050, 760, 1050, RED, 6, 18)
        icon(c, t, lt + 0.2, 'brain', 850, 1050, 90, DARK)
        if t >= lt:
            reveal_plain(c, t, lt + 0.3, "Tout le texte, d'un bout à l'autre", 540, 1320, 34, RED, 'Medium', 'center')


def s3(c, t, S):
    header(c, t, S, 'Les limites', 'Tout envoyer a *un prix*')
    co = S.cue('coût et délai')
    card(c, t, co, 90, 540, 900, 220, LIGHT, 36, 'left')
    if prog(t, co, 0.5) > 0.4:
        small(c, 'À chaque question', 140, 600, 20, DARK)
        for k in range(3):
            x = 140 + k * 140
            icon(c, t, co + 0.1 + k * 0.15, 'coin', x + 30, 670, 50, RED)
            icon(c, t, co + 0.2 + k * 0.15, 'clock', x + 90, 670, 50, DARK)
        reveal_plain(c, t, co + 0.6, 'Tout le texte,', 940, 660, 30, DARK, 'Medium', 'right')
        reveal_plain(c, t, co + 0.7, 'à chaque appel', 940, 710, 30, DARK, 'Medium', 'right')
    mi = S.cue('au milieu')
    card(c, t, mi, 90, 790, 900, 300, LIGHT, 36, 'left')
    if prog(t, mi, 0.5) > 0.4:
        small(c, 'Un long texte · illustratif', 140, 850, 20, DARK)
        bar(c, t, mi + 0.1, 140, 890, 800, 50, 1.0, DARK, PLL, 0.6)
        if t >= mi + 0.5:
            rrect(c, 340, 890, 400, 50, 10, PLL)
            dot(c, t, mi + 0.6, 540, 915, 16, RED)
        ai = S.cue('une aiguille')
        if t >= ai:
            reveal_plain(c, t, ai, 'Au milieu : parfois moins bien pris en compte', 540, 1030, 28, DARK,
                         'Medium', 'center')
    vo = S.cue('le volume')
    card(c, t, vo, 90, 1120, 900, 310, LIGHT, 36, 'left')
    if prog(t, vo, 0.5) > 0.4:
        small(c, 'Vos données face à la fenêtre', 140, 1180, 20, DARK)
        p = ease(prog(t, vo + 0.2, 1.2))
        rrect(c, 140, 1230, 1 + 800 * p, 70, 16, PL)
        outline(c, 140, 1220, 450, 90, 18, DARK, 5)
        small(c, 'Fenêtre', 365, 1345, 18, DARK, align='center')
        if p > 0.9:
            small(c, 'Débordement', 900, 1345, 18, RED, align='right')


def s4(c, t, S):
    header(c, t, S, 'Le RAG reste utile', 'Corpus, fraîcheur, *droits*')
    cols = [('Grands corpus', 'grands corpus', 'db'), ('Fraîcheur', 'La fraîcheur', 'clock'),
            ('Droits', 'Et les droits', 'lock')]
    for k, (s, kw, ic) in enumerate(cols):
        at = S.cue(kw)
        x = 90 + k * 310
        hot = k == 2
        card(c, t, at, x, 540, 280, 300, RED if hot else LIGHT, 32, 'up')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, x + 140, 650, 80, WHITE if hot else DARK)
            plain(c, s, x + 140, 790, 32, WHITE if hot else DARK, 'Medium', 'center')
    mj = S.cue("on met à jour l'index")
    card(c, t, mj, 90, 870, 900, 220, LIGHT, 36, 'left')
    if prog(t, mj, 0.5) > 0.4:
        icon(c, t, mj + 0.1, 'doc', 180, 980, 60, RED)
        arrow(c, t, mj + 0.2, 230, 980, 330, 980, DARK, 5, 16)
        icon(c, t, mj + 0.3, 'db', 390, 980, 60, DARK)
        reveal_plain(c, t, mj + 0.4, "Seul l'index change", 470, 995, 34, DARK, 'Medium')
    dr = S.cue('le droit de voir')
    card(c, t, dr, 90, 1120, 900, 310, LIGHT, 36, 'left')
    if prog(t, dr, 0.5) > 0.4:
        small(c, 'Récupéré pour cet utilisateur', 140, 1180, 20, DARK)
        for k in range(6):
            x = 170 + k * 90
            locked = k in (1, 4)
            if locked:
                icon(c, t, dr + k * 0.05, 'lock', x, 1300, 50, DARK)
            else:
                icon(c, t, dr + k * 0.05, 'doc', x, 1300, 50, RED)
        arrow(c, t, dr + 0.3, 700, 1300, 790, 1300, DARK, 5, 16)
        icon(c, t, dr + 0.4, 'user', 860, 1300, 70, DARK)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Souvent, on *combine*')
    se = S.cue('sélectionne')
    card(c, t, se, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, se, 0.5) > 0.4:
        small(c, 'Corpus', 140, 600, 20, DARK)
        for k in range(24):
            dot(c, t, se + 0.1 + k * 0.02, 160 + (k % 4) * 50, 650 + (k // 4) * 50, 14,
                RED if k in (5, 14, 19) else PL)
        arrow(c, t, se + 0.6, 360, 775, 440, 775, DARK, 5, 16)
        icon(c, t, se + 0.7, 'search', 500, 775, 60, DARK)
        plain(c, 'RAG', 500, 860, 26, DARK, 'Medium', 'center') if t >= se + 0.7 else None
        arrow(c, t, se + 0.9, 560, 775, 630, 775, DARK, 5, 16)
        for k in range(3):
            icon(c, t, se + 1.0 + k * 0.1, 'doc', 680, 690 + k * 85, 56, RED)
        le = S.cue('les lit en entier')
        arrow(c, t, le, 730, 775, 800, 775, DARK, 5, 16)
        icon(c, t, le + 0.2, 'brain', 870, 775, 80, DARK)
        if t >= le + 0.2:
            plain(c, 'Long contexte', 860, 880, 26, DARK, 'Medium', 'center')
        pe = S.cue('petits extraits')
        if t >= pe:
            reveal_plain(c, t, pe, 'Documents entiers, pas des extraits', 540, 1040, 32, RED, 'Medium', 'center')
    an = S.cue('un documentaliste')
    card(c, t, an, 90, 1130, 900, 300, LIGHT, 36, 'up')
    if prog(t, an, 0.5) > 0.4:
        small(c, 'Analogie', 140, 1190, 20, DARK)
        icon(c, t, an + 0.1, 'search', 190, 1290, 56, DARK)
        reveal_plain(c, t, an + 0.2, 'Le documentaliste choisit', 250, 1303, 32, DARK, 'Medium')
        ex = S.cue('un expert')
        icon(c, t, ex, 'eye', 190, 1375, 56, RED)
        reveal_plain(c, t, ex + 0.1, "L'expert lit tout", 250, 1388, 32, DARK, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quel *volume* de documents, et à quel rythme change-t-il ?', 'Quel volume'),
        ('Qui a le *droit* de voir quoi ?', 'Qui a le droit'),
        ('Que disent nos *evals* sur les deux options ?', "Et qu'en disent"),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Long contexte : simple. RAG : *échelle*, fraîcheur et droits.', 'le long contexte simplifie'),
        ('Souvent, on combine, et on tranche *sur ses evals*.', 'on combine'),
    ], '78 · Fusion de modèles')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Les fenêtres de contexte, la quantité de texte qu'un modèle lit en une fois, s'agrandissent. "
        "Alors, pourquoi ne pas tout envoyer au modèle, et oublier le RAG, "
        "qui va chercher les seuls passages utiles ? "
        "La tentation est forte. La réponse est plus nuancée.")),
    dict(kind='content', draw=s2, name='Les atouts du long contexte', text=(
        "Le long contexte a de vrais atouts. C'est simple : pas d'index à construire ni à maintenir. "
        "Et le modèle a une vue d'ensemble. "
        "Pour comparer deux versions d'un contrat, il lit tout, d'un bout à l'autre.")),
    dict(kind='content', draw=s3, name='Les limites du long contexte', text=(
        "Mais il a des limites. Chaque appel renvoie tout le texte : coût et délai, à chaque question. "
        "Une information au milieu d'un long texte peut être moins bien prise en compte, "
        "comme une aiguille dans une botte de foin. "
        "Et le volume de vos données finit souvent par dépasser la fenêtre.")),
    dict(kind='content', draw=s4, name='Pourquoi le RAG reste utile', text=(
        "Le RAG reste utile, pour trois raisons. Les grands corpus, comme toute une base documentaire. "
        "La fraîcheur : quand un document change, on met à jour l'index, sans rien reconstruire d'autre. "
        "Et les droits : on ne récupère que ce que l'utilisateur a le droit de voir.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, on combine souvent les deux. "
        "Le RAG sélectionne quelques documents pertinents, puis le long contexte les lit en entier, "
        "au lieu de petits extraits. "
        "Comme un documentaliste qui choisit les dossiers, et un expert qui les lit.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quel volume de documents, et à quel rythme change-t-il ? "
        "Qui a le droit de voir quoi ? "
        "Et qu'en disent nos evals, nos tests de qualité, sur les deux options ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : le long contexte simplifie, le RAG passe à l'échelle et respecte les droits. "
        "Souvent, on combine, et on tranche en mesurant sur ses evals. "
        "Prochaine capsule : la fusion de modèles, combiner plusieurs modèles en un seul.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
