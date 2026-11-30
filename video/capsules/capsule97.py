from engine import *  # noqa
from engine import _paint  # noqa

NUM = 97
TITLE = 'TESTS ET REVUE IA'
FULL_TITLE = "Tests et revue de code par l'IA"
SLUG = 'tests_revue_ia'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def diff_line(c, t, at, x, y, w, kind, lw):
    """Ligne de modification : '+' ajoutée, '-' retirée, ' ' inchangée."""
    if t < at:
        return
    bg = {'+': PLL, '-': LIGHT, ' ': WHITE}[kind]
    rrect(c, x, y, w, 40, 10, bg)
    if kind != ' ':
        plain(c, kind, x + 18, y + 30, 28, DARK, 'Medium')
    p = ease(prog(t, at, 0.4))
    rrect(c, x + 50, y + 14, lw * p, 12, 6, PL if kind != '-' else DARK)


def s1(c, t, S):
    opening(c, t, S, CAP, "L'IA relit votre code. *Pas toujours* juste.")
    a = S.cue('en quelques secondes')
    card(c, t, a, 90, 830, 900, 360, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Revue · exemple', 140, 885, 20, DARK)
        kinds = [' ', '+', '+', '-', ' ', '+']
        lws = [420, 380, 300, 340, 260, 400]
        for k in range(6):
            diff_line(c, t, a + 0.2 + k * 0.08, 140, 910 + k * 44, 560, kinds[k], lws[k])
        bg = S.cue('des bugs')
        if t >= bg:
            arrow(c, t, bg, 840, 980, 720, 980, RED, 5, 16)
            c.drawCircle(880, 980, 34, _paint(RED))
            icon(c, t, bg + 0.1, 'check', 880, 980, 36, WHITE)
        fx = S.cue("n'existent pas")
        if t >= fx:
            arrow(c, t, fx, 840, 1110, 720, 1110, DARK, 5, 16)
            c.drawCircle(880, 1110, 34, _paint(DARK))
            icon(c, t, fx + 0.1, 'cross', 880, 1110, 36, WHITE)
    fa = S.cue('une fausse assurance')
    card(c, t, fa, 90, 1240, 900, 160, RED, 30, 'up')
    if prog(t, fa, 0.5) > 0.4:
        icon(c, t, fa + 0.1, 'shield', 170, 1320, 56, WHITE)
        reveal_plain(c, t, fa + 0.2, 'Un outil puissant, pas une garantie', 240, 1333, 34, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Générer des tests', 'Des cas *limites* en plus')
    cl = S.cue('des cas limites')
    card(c, t, cl, 90, 540, 900, 400, LIGHT, 32, 'up')
    if prog(t, cl, 0.5) > 0.4:
        small(c, 'Cas limites proposés', 140, 600, 20, DARK)
        rows = [('Panier vide', 'un panier vide'), ('29 février', 'vingt-neuf'),
                ('Montant négatif', 'un montant négatif')]
        for k, (s, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 630 + k * 96
            card(c, t, at, 140, y, 800, 80, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'target', 190, y + 40, 40, RED)
                plain(c, s, 240, y + 52, 30, DARK)
        ei = S.cue('et si ?')
        if t >= ei:
            chip(c, t, ei, 'Et si ?', 780, 560, RED, WHITE, 28)
    tq = S.cue('tel qu\'il est')
    card(c, t, tq, 90, 980, 900, 440, DARK, 32, 'up')
    if prog(t, tq, 0.5) > 0.4:
        small(c, 'Piège · exemple', 140, 1040, 20, WHITE)
        plain(c, 'Code : remise = 5 %', 140, 1110, 32, WHITE)
        small(c, 'attendu : 10 %', 940, 1110, 18, RED, align='right')
        plain(c, 'Test généré : attend 5 %', 140, 1180, 32, WHITE)
        c.drawCircle(880, 1170, 28, _paint(PL))
        icon(c, t, tq + 0.3, 'check', 880, 1170, 30, DARK)
        bc = S.cue('bug compris')
        if t >= bc:
            icon(c, t, bc, 'cross', 165, 1320, 44, RED)
            reveal_plain(c, t, bc + 0.1, 'Le test valide le bug', 210, 1332, 34, RED, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Relire', 'Une revue *ligne à ligne*')
    pr = S.cue('pull request')
    card(c, t, pr, 90, 540, 900, 440, LIGHT, 32, 'up')
    if prog(t, pr, 0.5) > 0.4:
        small(c, 'Demande de modification', 140, 600, 20, DARK)
        kinds = [' ', '+', '-', '+', ' ', '+', '+']
        lws = [300, 260, 220, 280, 200, 300, 240]
        for k in range(7):
            diff_line(c, t, pr + 0.2 + k * 0.08, 140, 630 + k * 48, 480, kinds[k], lws[k])
        tags = [('Bug probable', 'des bugs probables', 1), ('Faille', 'des failles', 3),
                ('Incohérence', 'des incohérences', 5)]
        for s, kw, li in tags:
            at = S.cue(kw)
            if t >= at:
                yl = 630 + li * 48 + 20
                arrow(c, t, at, 700, yl, 630, yl, RED, 4, 14)
                chip(c, t, at, s, 710, yl - 22, RED, WHITE, 22, h=44)
    lo = S.cue('les erreurs locales')
    card(c, t, lo, 90, 1020, 900, 400, LIGHT, 32, 'up')
    if prog(t, lo, 0.5) > 0.4:
        small(c, 'Ce que la revue IA repère · illustratif', 140, 1080, 20, DARK)
        plain(c, 'Erreurs locales', 140, 1150, 30, DARK)
        bar(c, t, lo + 0.2, 140, 1170, 800, 40, 0.85, RED, WHITE, 0.8)
        ar = S.cue("d'architecture")
        if t >= ar:
            plain(c, 'Architecture, besoin métier', 140, 1290, 30, DARK)
            bar(c, t, ar, 140, 1310, 800, 40, 0.3, PL, WHITE, 0.8)


def s4(c, t, S):
    header(c, t, S, 'Faux positifs', 'Trop d\'alertes, *plus d\'écoute*')
    fp = S.cue('les faux positifs')
    card(c, t, fp, 90, 540, 900, 520, LIGHT, 32, 'up')
    if prog(t, fp, 0.5) > 0.4:
        small(c, 'Douze alertes · illustratif', 140, 600, 20, DARK)
        for k in range(12):
            r, q = divmod(k, 6)
            x, y = 200 + q * 136, 700 + r * 150
            at = fp + 0.2 + k * 0.1
            real = k == 7
            dot(c, t, at, x, y, 44, RED if real else PL)
            if t >= at + 0.1:
                icon(c, t, at + 0.1, 'bolt' if real else 'cross', x, y, 40, WHITE if real else DARK)
        small(c, '1 vraie, 11 inutiles', 940, 1020, 18, DARK, align='right')
    ig = S.cue('tout ignorer')
    if t >= ig:
        chip(c, t, ig, 'Même la vraie est ignorée', 90, 1090, RED, WHITE, 30)
    al = S.cue('une alarme de voiture')
    card(c, t, al, 90, 1220, 900, 190, DARK, 30, 'up')
    if prog(t, al, 0.5) > 0.4:
        icon(c, t, al + 0.1, 'bolt', 170, 1315, 56, RED)
        reveal_plain(c, t, al + 0.2, "Une alarme qui sonne pour rien", 240, 1300, 34, WHITE)
        pr = S.cue('plus personne')
        if t >= pr:
            reveal_plain(c, t, pr, 'Plus personne ne se retourne', 240, 1355, 30, PL)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', "L'humain *conclut*")
    a = S.cue("l'IA prépare")
    card(c, t, a, 90, 540, 900, 300, LIGHT, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        c.drawCircle(260, 660, 64, _paint(WHITE))
        icon(c, t, a + 0.1, 'brain', 260, 660, 64, DARK)
        plain(c, "L'IA prépare", 260, 790, 30, DARK, 'Medium', 'center')
        hu = S.cue("l'humain la conclut")
        arrow(c, t, hu, 360, 660, 700, 660, DARK, 6, 20)
        if t >= hu:
            c.drawCircle(820, 660, 64, _paint(RED))
            icon(c, t, hu + 0.1, 'user', 820, 660, 64, WHITE)
            plain(c, "L'humain conclut", 820, 790, 30, DARK, 'Medium', 'center')
    tiles = [('Défauts trouvés', 'les défauts trouvés', 0.7),
             ('Faux positifs', 'le taux de faux positifs', 0.35),
             ('Temps de revue', 'le temps de revue', 0.5)]
    for k, (s, kw, f) in enumerate(tiles):
        at = S.cue(kw)
        x = 90 + k * 310
        card(c, t, at, x, 880, 280, 380, LIGHT, 28, 'pop')
        if prog(t, at, 0.5) > 0.4:
            text_block(c, t, at + 0.1, s, x + 30, 950, 30, 'Medium', DARK, RED, maxw=230, max_lines=2)
            bh = 180 * f
            p = ease(prog(t, at + 0.2, 0.6))
            rrect(c, x + 100, 1220 - bh * p, 80, bh * p, 10, RED if k == 0 else PL)
    sm = S.cue('Sans ces mesures')
    if t >= sm:
        reveal_plain(c, t, sm, "Sans mesure, impossible de juger l'outil", 540, 1340, 30, DARK, 'Medium', 'center')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Les tests vérifient-ils le comportement *attendu* ?', 'Les tests générés'),
        ("Qui *valide* les remarques de l'IA ?", 'Qui valide'),
        ('Combien de *faux positifs* tolérer ?', 'combien de faux positifs'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("L'IA teste et relit, surtout bien pour les erreurs *locales*.", "l'IA génère"),
        ('La revue *humaine* reste, et se mesure.', 'la revue humaine'),
    ], "98 · Recherche d'entreprise")


SCENES = [
    dict(kind='open', draw=s1, text=(
        "L'IA relit votre code en quelques secondes. "
        "Elle trouve des bugs qu'un humain aurait pu rater. "
        "Et parfois, elle en signale qui n'existent pas. "
        "Bien utilisée, elle accélère tests et revue de code. Mal utilisée, elle donne une fausse assurance.")),
    dict(kind='content', draw=s2, name="Générer des tests et des cas limites", text=(
        "D'abord, l'IA écrit des tests, et propose des cas limites, ces situations aux frontières qu'on oublie : "
        "un panier vide, un vingt-neuf février, un montant négatif. "
        "Comme un collègue pointilleux qui demande toujours : et si ? "
        "Piège : un test qui vérifie le code tel qu'il est, bug compris, au lieu du comportement attendu.")),
    dict(kind='content', draw=s3, name="Relire les demandes de modification", text=(
        "Ensuite, la revue. L'IA relit une demande de modification, une pull request : "
        "le lot de changements proposé avant intégration. "
        "Elle signale des bugs probables, des failles, des incohérences. "
        "Elle repère bien les erreurs locales, ligne à ligne. "
        "Elle voit moins bien les problèmes d'architecture, ou un besoin métier mal compris.")),
    dict(kind='content', draw=s4, name="Le piège des faux positifs", text=(
        "Autre risque : les faux positifs, ces alertes qui ne correspondent à aucun vrai problème. "
        "S'il y en a trop, l'équipe finit par tout ignorer, y compris l'alerte utile. "
        "C'est une alarme de voiture qui sonne pour rien : plus personne ne se retourne.")),
    dict(kind='content', draw=s5, name="Ce que ça change côté produit", text=(
        "Côté produit, l'IA prépare la revue, l'humain la conclut. "
        "Et mesurez : les défauts trouvés, le taux de faux positifs, le temps de revue. "
        "Sans ces mesures, impossible de savoir si l'outil aide vraiment.")),
    dict(kind='content', draw=s6, name="Questions à poser au cadrage", text=(
        "Au cadrage, posez trois questions. "
        "Les tests générés vérifient-ils le comportement attendu, ou le code actuel ? "
        "Qui valide les remarques de l'IA ? "
        "Et combien de faux positifs l'équipe est-elle prête à tolérer ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : l'IA génère des tests et relit le code, surtout bien pour les erreurs locales. "
        "Mais la revue humaine reste, et elle se mesure : défauts trouvés, faux positifs, temps de revue. "
        "Prochaine capsule : la recherche d'entreprise.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
