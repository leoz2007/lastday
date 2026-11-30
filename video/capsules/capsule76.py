from engine import *  # noqa
from engine import _paint  # noqa
import math

NUM = 76
TITLE = 'PLANIFIER UN AGENT'
FULL_TITLE = 'Planifier un agent'
SLUG = 'planifier_agent'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def loop_arrow(c, t, at, cx, cy, r, color=RED, width=8):
    """Flèche circulaire : un agent qui tourne en rond."""
    p = ease(prog(t, at, 0.6))
    if p <= 0:
        return
    rect = skia.Rect(cx - r, cy - r, cx + r, cy + r)
    path = skia.Path()
    sweep = 300 * p
    path.addArc(rect, -90, sweep)
    c.drawPath(path, _paint(color, width))
    if p > 0.95:
        a = math.radians(-90 + sweep)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        dx, dy = -math.sin(a), math.cos(a)
        nx, ny = math.cos(a), math.sin(a)
        tri = skia.Path()
        tri.moveTo(ex + dx * 18, ey + dy * 18)
        tri.lineTo(ex + nx * 14, ey + ny * 14)
        tri.lineTo(ex - nx * 14, ey - ny * 14)
        tri.close()
        c.drawPath(tri, _paint(color))


def s1(c, t, S):
    opening(c, t, S, CAP, 'Un agent *décide* à chaque étape.')
    a = S.cue('prochaine action')
    card(c, t, a, 90, 830, 900, 270, WHITE, 32, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Prochaine action ?', 140, 890, 20, DARK)
        icon(c, t, a + 0.1, 'brain', 190, 1000, 70, DARK)
        opts = ['Lire', 'Chercher', 'Tester']
        x = 300
        for k, s in enumerate(opts):
            hot = k == 1 and t >= a + 0.9
            chip(c, t, a + 0.3 + k * 0.15, s, x, 965, RED if hot else PLL, WHITE if hot else DARK, 32)
            x += chip_width(s, 32) + 24
    ef = S.cue('un agent efficace')
    card(c, t, ef, 90, 1140, 440, 280, RED, 32, 'pop')
    if prog(t, ef, 0.5) > 0.4:
        icon(c, t, ef + 0.1, 'target', 310, 1250, 90, WHITE)
        plain(c, 'Efficace', 310, 1375, 34, WHITE, 'Medium', 'center')
    rd = S.cue('tourne en rond')
    card(c, t, rd, 550, 1140, 440, 280, WHITE, 32, 'pop')
    if prog(t, rd, 0.5) > 0.4:
        loop_arrow(c, t, rd + 0.1, 770, 1250, 55, DARK, 8)
        plain(c, 'Tourne en rond', 770, 1375, 34, DARK, 'Medium', 'center')


def node(c, t, at, cx, cy, ic, hot):
    p = back(prog(t, at, 0.4))
    if p <= 0:
        return
    c.drawCircle(cx, cy, 72 * p, _paint(RED if hot else WHITE))
    icon(c, t, at + 0.1, ic, cx, cy, 64, WHITE if hot else DARK)


def s2(c, t, S):
    header(c, t, S, 'Schéma ReAct', 'Raisonner, agir, *observer*')
    r = S.cue("L'agent raisonne")
    card(c, t, r, 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, r, 0.5) > 0.4:
        small(c, 'La boucle', 140, 600, 20, DARK)
        ag = S.cue('agit, par')
        ob = S.cue('observe le résultat')
        rc = S.cue('Et il recommence')
        pts = [(540, 680, 'brain', r, 'Raisonner'), (790, 930, 'gear', ag, 'Agir'),
               (290, 930, 'eye', ob, 'Observer')]
        cur = max([k for k in range(3) if t >= pts[k][3] + 0.2] or [0])
        if t >= rc:
            cur = int((t - rc) / 0.6) % 3
        for k, (x, y, ic, at, s) in enumerate(pts):
            node(c, t, at + 0.2, x, y, ic, k == cur)
            if t >= at + 0.3:
                if k == 0:
                    plain(c, s, 640, 693, 30, DARK, 'Medium')
                else:
                    plain(c, s, x, 1060, 30, DARK, 'Medium', 'center')
        arrow(c, t, ag, 595, 735, 735, 875, RED, 6, 20)
        arrow(c, t, ob, 705, 930, 375, 930, RED, 6, 20)
        arrow(c, t, rc, 345, 875, 485, 735, RED, 6, 20)
    cu = S.cue('cuisinier')
    card(c, t, cu, 90, 1130, 900, 300, LIGHT, 36, 'up')
    if prog(t, cu, 0.5) > 0.4:
        small(c, 'Analogie', 140, 1190, 20, DARK)
        icon(c, t, cu + 0.1, 'eye', 190, 1300, 64, RED)
        reveal_plain(c, t, cu + 0.2, 'Goûter la sauce,', 260, 1290, 36, DARK, 'Medium')
        reveal_plain(c, t, cu + 0.4, 'puis ajouter du sel', 260, 1345, 36, DARK, 'Medium')


def s3(c, t, S):
    header(c, t, S, 'Plan-and-execute', 'Planifier, puis *exécuter*')
    li = S.cue('liste des étapes')
    card(c, t, li, 90, 540, 900, 600, LIGHT, 36, 'up')
    if prog(t, li, 0.5) > 0.4:
        small(c, 'Plan · exemple', 140, 600, 20, DARK)
        de = S.cue('les déroule')
        im = S.cue('un fichier introuvable')
        rp = S.cue('il replanifie')
        steps = ['Lire le ticket', 'Ouvrir config.yaml', 'Corriger la valeur', 'Lancer les tests']
        for k, s in enumerate(steps):
            at = li + 0.2 + k * 0.15
            y = 640 + k * 120
            card(c, t, at, 130, y, 820, 100, WHITE, 24, 'left')
            if prog(t, at, 0.5) <= 0.4:
                continue
            txt = s
            col = DARK
            if k == 1 and t >= rp:
                txt, col = 'Chercher le fichier', RED
            plain(c, txt, 230, y + 62, 32, col, 'Medium')
            cx = 180
            if k == 0 and t >= de:
                c.drawCircle(cx, y + 50, 26, _paint(RED))
                icon(c, t, de, 'check', cx, y + 50, 30, WHITE)
            elif k == 1 and im <= t < rp:
                c.drawCircle(cx, y + 50, 26, _paint(DARK))
                icon(c, t, im, 'cross', cx, y + 50, 30, WHITE)
            else:
                c.drawCircle(cx, y + 50, 18, _paint(PL))
            if k == 1 and t >= rp:
                chip(c, t, rp + 0.1, 'Replanifié', 690, y + 22, RED, WHITE, 24)
    gp = S.cue('un GPS')
    card(c, t, gp, 90, 1170, 900, 260, LIGHT, 36, 'up')
    if prog(t, gp, 0.5) > 0.4:
        small(c, 'Comme un GPS', 140, 1230, 20, DARK)
        rrect(c, 140, 1318, 760, 10, 5, PL)
        rb = S.cue('route barrée')
        if t >= rb:
            rrect(c, 470, 1290, 70, 66, 14, DARK)
            icon(c, t, rb, 'cross', 505, 1323, 40, WHITE)
            arrow(c, t, rb, 400, 1310, 470, 1265, RED, 6, 16)
            arrow(c, t, rb + 0.15, 470, 1265, 560, 1265, RED, 6, 16)
            arrow(c, t, rb + 0.3, 560, 1265, 620, 1310, RED, 6, 16)
        icon(c, t, gp + 0.2, 'target', 920, 1323, 50, RED)


def s4(c, t, S):
    header(c, t, S, 'Auto-critique', 'Se *relire* avant de rendre')
    r = S.cue('relit son travail')
    card(c, t, r, 90, 540, 900, 540, LIGHT, 36, 'up')
    if prog(t, r, 0.5) > 0.4:
        small(c, 'Brouillon', 140, 600, 20, DARK)
        cp = S.cue('compare à la demande')
        chip(c, t, cp, 'Demande : résumé en 3 points', 140, 630, WHITE, DARK, 28)
        er = S.cue('repère parfois une erreur')
        ws = [0.9, 0.75, 0.85, 0.6]
        for k, w in enumerate(ws):
            y = 760 + k * 70
            col = RED if (k == 2 and t >= er) else PL
            bar(c, t, r + 0.2 + k * 0.1, 140, y, 640, 30, w, col, WHITE, 0.5)
        if t >= er:
            small(c, '4 points au lieu de 3', 140, 1050, 18, RED)
        # loupe qui parcourt les lignes
        q = ease(prog(t, r + 0.4, 1.6))
        if t >= r + 0.4:
            icon(c, t, r + 0.4, 'search', 880, lerp(775, 915, q), 70, DARK)
    rm = S.cue('relire un mail')
    card(c, t, rm, 90, 1110, 900, 320, LIGHT, 36, 'up')
    if prog(t, rm, 0.5) > 0.4:
        icon(c, t, rm + 0.1, 'chat', 180, 1190, 56, DARK)
        reveal_plain(c, t, rm + 0.2, 'Relire un mail avant envoi', 250, 1203, 34, DARK, 'Medium')
        pt = S.cue('pas toujours')
        if t >= pt:
            icon(c, t, pt, 'cross', 180, 1300, 50, RED)
            reveal_plain(c, t, pt + 0.1, 'Certaines erreurs passent', 250, 1312, 34, DARK, 'Medium')
        gr = S.cue('pas une garantie')
        chip(c, t, gr, 'Pas une garantie', 650, 1355, RED, WHITE, 26)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Un plan *coûte*, puis rapporte')
    tk = S.cue('plus de tokens')
    card(c, t, tk, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, tk, 0.5) > 0.4:
        small(c, 'Tokens par tâche · illustratif', 140, 600, 20, DARK)
        plain(c, 'Avec plan', 140, 690, 30, DARK, 'Medium')
        p1 = ease(prog(t, tk + 0.2, 0.6))
        if p1 > 0:
            rrect(c, 140, 715, 160 * p1, 50, 14, RED)
        p2 = ease(prog(t, tk + 0.7, 0.6))
        if p2 > 0:
            rrect(c, 310, 715, 300 * p2, 50, 14, PL)
        if t >= tk + 0.4:
            small(c, 'Plan', 220, 750, 18, WHITE, align='center')
        rd = S.cue('tourner en rond')
        plain(c, 'Sans plan', 140, 830, 30, DARK, 'Medium')
        p3 = ease(prog(t, rd, 0.9))
        if p3 > 0:
            rrect(c, 140, 855, 800 * p3, 50, 14, PL)
        if t >= rd + 0.6:
            loop_arrow(c, t, rd + 0.6, 870, 760, 36, DARK, 6)
            small(c, 'Boucles', 810, 770, 18, DARK, align='right')
    pv = S.cue('un plan visible')
    card(c, t, pv, 90, 970, 900, 460, LIGHT, 36, 'up')
    if prog(t, pv, 0.5) > 0.4:
        small(c, 'Plan proposé', 140, 1030, 20, DARK)
        for k, s in enumerate(['1. Lire le ticket', '2. Modifier la config', '3. Lancer les tests']):
            reveal_plain(c, t, pv + 0.2 + k * 0.15, s, 140, 1100 + k * 60, 30, DARK, 'Medium')
        icon(c, t, pv + 0.5, 'user', 800, 1140, 80, DARK)
        va = S.cue('de le valider')
        chip(c, t, va, 'Valider', 715, 1215, RED, WHITE, 32)
        dv = S.cue('un devis')
        if t >= dv:
            reveal_plain(c, t, dv, 'Comme un devis avant les travaux', 140, 1380, 30, RED, 'Medium')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Nos tâches sont-elles assez longues pour *un plan* ?', 'Nos tâches'),
        ('Qui *valide* le plan avant les actions sensibles ?', 'Qui valide'),
        ("Que fait l'agent face à un *imprévu* ?", "Et que fait l'agent"),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Raisonner, agir, observer, ou planifier puis *replanifier*.', 'un agent alterne'),
        ('Un plan *visible*, validé par un humain avant d\'agir.', 'Rendez le plan visible'),
    ], '77 · Long contexte ou RAG')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Un agent ne suit pas un script figé : à chaque étape, il décide de sa prochaine action. "
        "Bien décider, c'est toute la différence entre un agent efficace et un agent qui tourne en rond. "
        "Voyons comment il s'y prend concrètement.")),
    dict(kind='content', draw=s2, name='La boucle ReAct', text=(
        "Premier schéma, la boucle dite ReAct, de l'anglais reasoning and acting, raisonner et agir. "
        "L'agent raisonne, agit, par exemple en appelant un outil, puis observe le résultat. "
        "Et il recommence. "
        "Comme un cuisinier qui goûte la sauce avant d'ajouter du sel.")),
    dict(kind='content', draw=s3, name='Planifier puis exécuter', text=(
        "Deuxième schéma : planifier d'abord, puis exécuter, en anglais plan-and-execute. "
        "L'agent écrit la liste des étapes, puis les déroule. "
        "Si un imprévu survient, par exemple un fichier introuvable, il replanifie. "
        "Comme un GPS qui recalcule l'itinéraire après une route barrée.")),
    dict(kind='content', draw=s4, name="L'auto-critique", text=(
        "Troisième technique, l'auto-critique. "
        "Avant de rendre, l'agent relit son travail et le compare à la demande. "
        "Comme relire un mail avant de l'envoyer. "
        "Il repère parfois une erreur, mais pas toujours : ce n'est donc pas une garantie.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, planifier a un prix : plus de tokens, donc plus de coût et de délai. "
        "Mais un bon plan évite souvent de tourner en rond. "
        "Et un plan visible permet à l'humain de le valider avant l'exécution, "
        "comme un devis avant les travaux.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Nos tâches sont-elles assez longues pour justifier un plan ? "
        "Qui valide le plan avant les actions sensibles, comme un envoi ou une suppression ? "
        "Et que fait l'agent quand un imprévu survient ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un agent alterne raisonner, agir et observer, ou bien planifie, exécute, "
        "et replanifie au besoin. "
        "Rendez le plan visible, pour qu'un humain le valide avant d'agir. "
        "Prochaine capsule : long contexte ou RAG, faut-il tout envoyer au modèle ?")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
