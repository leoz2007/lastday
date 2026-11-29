from engine import *  # noqa
from engine import _paint  # noqa

NUM = 101
TITLE = 'AGENTS ASYNCHRONES'
FULL_TITLE = 'Agents asynchrones'
SLUG = 'agents_asynchrones'
NEXT_CUE = 'prochaine capsule'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def outline(c, x, y, w, h, r, color, width=5):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), r, r), _paint(color, width))


def dashed(c, x, y, w, h, color, seg=26, gap=16, width=5):
    """Cadre en pointillés (bac à sable)."""
    p = _paint(color, width)
    for (x1, y1, x2, y2) in [(x, y, x + w, y), (x + w, y, x + w, y + h),
                             (x + w, y + h, x, y + h), (x, y + h, x, y)]:
        L = math.hypot(x2 - x1, y2 - y1)
        d = 0
        while d < L:
            e = min(L, d + seg)
            c.drawLine(x1 + (x2 - x1) * d / L, y1 + (y2 - y1) * d / L,
                       x1 + (x2 - x1) * e / L, y1 + (y2 - y1) * e / L, p)
            d = e + gap


def s1(c, t, S):
    opening(c, t, S, CAP, 'Confiez, partez, *revenez relire*.')
    items = [('doc', 'Confier', 'une tâche longue', 90),
             ('gear', 'Il travaille', 'en réunion', 400),
             ('check', 'À relire', 'prêt à relire', 710)]
    for k, (ic, s, kw, x) in enumerate(items):
        at = S.cue(kw)
        hot = k == 2
        card(c, t, at, x, 860, 280, 330, RED if hot else WHITE, 32, 'up')
        if prog(t, at, 0.5) > 0.4:
            icon(c, t, at + 0.1, ic, x + 140, 990, 90, WHITE if hot else DARK)
            plain(c, s, x + 140, 1130, 32, WHITE if hot else DARK, 'Medium', 'center')
        if k:
            arrow(c, t, at - 0.2, x - 26, 1025, x - 4, 1025, WHITE, 5, 14)
    r = S.cue('en réunion')
    if t >= r:
        icon(c, t, r, 'user', 150, 1300, 60, WHITE)
        reveal_plain(c, t, r + 0.1, 'Pendant ce temps, vous êtes ailleurs', 210, 1315, 34, WHITE, 'Medium')


def s2(c, t, S):
    header(c, t, S, 'Le principe', 'Sans attendre *en direct*')
    a = S.cue('en arrière-plan')
    card(c, t, S.cue('sans attendre'), 90, 540, 900, 560, LIGHT, 36, 'up')
    if prog(t, S.cue('sans attendre'), 0.5) > 0.4:
        small(c, 'Une matinée · exemple', 140, 600, 20, DARK)
        plain(c, 'Vous', 140, 700, 32, DARK)
        plain(c, 'Agent', 140, 880, 32, DARK)
        rrect(c, 300, 760, 640, 4, 2, PL)
        b = S.cue('ensemble de bugs')
        chip(c, t, b, 'Bugs', 300, 655, RED, WHITE, 28)
        chip(c, t, b + 0.6, 'Réunion', 430, 655, PLL, DARK, 28)
        chip(c, t, b + 1.0, 'Mails', 640, 655, PLL, DARK, 28)
        bar(c, t, a, 300, 860, 520, 34, 1.0, RED, WHITE, 3.0)
        rv = S.cue('revient avec un résultat')
        if t >= rv:
            arrow(c, t, rv, 860, 860, 860, 735, DARK, 6, 18)
            c.drawCircle(860, 700, 34, _paint(RED))
            icon(c, t, rv + 0.3, 'check', 860, 700, 40, WHITE)
        for k, h in enumerate(['9 h', '10 h', '11 h', '12 h']):
            small(c, h, 300 + k * 200, 1050, 20, DARK)
    m = S.cue('le matin')
    card(c, t, m, 90, 1140, 900, 250, WHITE, 32, 'up')
    if prog(t, m, 0.5) > 0.4:
        outline(c, 90, 1140, 900, 250, 32, PLL, 4)
        icon(c, t, m + 0.1, 'user', 180, 1265, 70, RED)
        text_block(c, t, m + 0.2, 'Comme un *collègue* à qui l\'on délègue un dossier', 260, 1245, 34,
                   'Medium', DARK, RED, maxw=680, max_lines=2)


def s3(c, t, S):
    header(c, t, S, 'En parallèle', 'Vous devenez *chef d\'équipe*')
    p = S.cue('en parallèle')
    card(c, t, p, 90, 540, 900, 700, LIGHT, 36, 'up')
    if prog(t, p, 0.5) > 0.4:
        c.drawCircle(200, 890, 70, _paint(WHITE))
        icon(c, t, p + 0.1, 'user', 200, 890, 70, RED)
        small(c, 'Vous', 200, 1000, 20, DARK, align='center')
        rp = S.cue('vous répartissez')
        ab = S.cue('un agent par bug')
        for k in range(3):
            y = 650 + k * 190
            at = ab + k * 0.25
            arrow(c, t, at, 275, 890, 345, y + 50, DARK, 5, 16)
            card(c, t, at, 360, y, 420, 100, WHITE, 26, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, 'gear', 405, y + 50, 40, DARK)
                plain(c, f'Agent {k + 1} · bug {k + 1}', 445, y + 62, 28, DARK)
                bar(c, t, at + 0.3, 445, y + 76, 300, 12, [1.0, 0.7, 1.0][k], RED, PLL, 2.5)
        if t >= rp:
            chip(c, t, rp, 'Répartir', 115, 1120, DARK, WHITE, 26)
        rl = S.cue('vous relisez')
        for k in range(3):
            arrow(c, t, rl + k * 0.1, 790, 700 + k * 190, 840, 890, DARK, 5, 16)
        if t >= rl:
            c.drawCircle(890, 890, 50, _paint(RED))
            icon(c, t, rl + 0.2, 'eye', 890, 890, 50, WHITE)
            small(c, 'Relire', 890, 980, 20, DARK, align='center')
    ce = S.cue("chef d'équipe")
    if t >= ce:
        reveal_plain(c, t, ce, 'Moins faire, plus répartir et relire', 540, 1320, 36, DARK, 'Medium', 'center')


def s4(c, t, S):
    header(c, t, S, 'Les enjeux', 'Tout se joue *au départ*')
    sp = S.cue('la spécification')
    card(c, t, sp, 90, 540, 435, 420, LIGHT, 36, 'up')
    if prog(t, sp, 0.5) > 0.4:
        small(c, 'Spécification', 130, 600, 20, DARK)
        icon(c, t, sp + 0.1, 'doc', 307, 720, 100, RED)
        for k, s in enumerate(['Objectif', 'Critères', 'Limites']):
            chip(c, t, sp + 0.3 + k * 0.2, s, 130 + k * 0 , 800 + k * 0, PLL, DARK, 24) if k == 0 else None
        x = 130
        for k, s in enumerate(['Objectif', 'Critères']):
            x += chip(c, t, sp + 0.3 + k * 0.2, s, x, 830, WHITE, DARK, 24) + 10
        chip(c, t, sp + 0.7, 'Limites', 130, 890, WHITE, DARK, 24)
    ei = S.cue('environnement isolé')
    card(c, t, ei, 555, 540, 435, 420, LIGHT, 36, 'up')
    if prog(t, ei, 0.5) > 0.4:
        small(c, 'Bac à sable', 595, 600, 20, DARK)
        bs = S.cue('bac à sable')
        if t >= bs:
            dashed(c, 615, 640, 315, 230, RED)
        icon(c, t, ei + 0.1, 'gear', 772, 755, 90, DARK)
        rc = S.cue('rien casser')
        if t >= rc:
            icon(c, t, rc, 'shield', 772, 915, 50, RED)
    pc = S.cue('points de contrôle')
    card(c, t, pc, 90, 1000, 900, 400, LIGHT, 36, 'up')
    if prog(t, pc, 0.5) > 0.4:
        small(c, 'Avancement · points de contrôle', 140, 1060, 20, DARK)
        bar(c, t, pc + 0.1, 140, 1160, 800, 30, 0.7, RED, WHITE, 2.0)
        for k in range(4):
            xx = 160 + k * 250
            on = t >= pc + 0.4 + k * 0.5 and k < 3
            dot(c, t, pc + 0.4 + k * 0.5, xx, 1175, 26, DARK if on else PL)
            if on:
                icon(c, t, pc + 0.5 + k * 0.5, 'check', xx, 1175, 30, WHITE)
        rm = S.cue('reprendre la main')
        if t >= rm:
            icon(c, t, rm, 'user', 180, 1300, 56, RED)
            reveal_plain(c, t, rm + 0.1, 'Vous pouvez reprendre la main', 230, 1315, 34, DARK, 'Medium')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Prévoir *le cadre*')
    rows = [('chat', 'Notifications', 'des notifications'),
            ('coin', 'Budget par tâche', 'un budget par tâche'),
            ('clock', 'Arrêt si ça tourne sans fin', 'sans fin'),
            ('eye', 'Revue systématique', 'une revue systématique')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 180
        card(c, t, at, 90, y, 900, 158, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 79, 50, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 79, 52, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 92, 36, DARK, 'Medium')
        if k == 0:
            bl = S.cue('bloque')
            if t >= bl:
                chip(c, t, bl, 'Bloqué', 800, y + 50, RED, WHITE, 26)
            elif t >= at + 0.4:
                chip(c, t, at + 0.4, 'En cours', 780, y + 50, PL, DARK, 26)
    fu = S.cue('fusionner')
    if t >= fu:
        small(c, 'Avant de', 90, 1300, 20, DARK)
        x = 90
        for k, s in enumerate(['Fusionner le code', 'Envoyer le dossier']):
            x += chip(c, t, fu + k * 0.3, s, x, 1330, PLL, DARK, 28) + 14


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelles tâches sont assez *bien définies* pour être déléguées ?', 'Quelles tâches'),
        ('Quel *budget maximum* par tâche ?', 'Quel budget'),
        ('Qui *relit* les résultats, et quand ?', 'Qui relit'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("L'agent travaille *en arrière-plan*, pendant que vous faites autre chose.", 'un agent asynchrone'),
        ('Votre rôle : *spécifier*, répartir, relire.', 'Votre rôle'),
    ], '102 · Traduction et localisation')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Et si vous n'attendiez plus devant l'écran ? "
        "Vous confiez une tâche longue à un agent, vous partez en réunion, "
        "et vous revenez à un résultat prêt à relire. "
        "C'est le principe de l'agent asynchrone.")),
    dict(kind='content', draw=s2, name='Le principe', text=(
        "Asynchrone veut dire : sans attendre la réponse en direct. "
        "Vous confiez par exemple la correction d'un ensemble de bugs, ou la préparation d'un dossier. "
        "L'agent travaille en arrière-plan, puis revient avec un résultat. "
        "Comme un collègue à qui l'on délègue un dossier le matin.")),
    dict(kind='content', draw=s3, name='Plusieurs agents en parallèle', text=(
        "Mieux : plusieurs agents peuvent travailler en parallèle, par exemple un agent par bug. "
        "Vous ne faites plus la tâche vous-même : vous répartissez le travail, puis vous relisez. "
        "Votre rôle change, un peu comme celui d'un chef d'équipe.")),
    dict(kind='content', draw=s4, name='Les enjeux', text=(
        "Cela demande de la rigueur. La spécification doit être claire dès le départ : "
        "en cours de route, l'agent ne peut pas toujours vous poser ses questions. "
        "Il travaille dans un environnement isolé, une sorte de bac à sable, pour ne rien casser ailleurs. "
        "Et des points de contrôle permettent de suivre où il en est, et de reprendre la main.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, prévoyez le cadre. Des notifications quand la tâche avance, ou quand elle bloque. "
        "Un budget par tâche, en temps et en coût, pour qu'un agent ne tourne pas sans fin. "
        "Et une revue systématique du résultat, avant de le fusionner dans le code ou de l'envoyer.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelles tâches sont assez bien définies pour être déléguées ? "
        "Quel budget maximum accorder à chaque tâche ? "
        "Et qui relit les résultats, et dans quel délai ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un agent asynchrone travaille en arrière-plan, pendant que vous faites autre chose. "
        "Votre rôle devient de bien spécifier, de répartir le travail et de relire. "
        "Prochaine capsule : traduction et localisation, adapter un produit à chaque langue et à chaque culture.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
