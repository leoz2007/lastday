from engine import *  # noqa
from engine import _paint  # noqa

NUM = 90
TITLE = 'DEEPFAKES'
FULL_TITLE = 'Deepfakes et ingénierie sociale'
SLUG = 'deepfakes_ingenierie_sociale'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def phone(c, x, y, w, h, fill=WHITE, screen=LIGHT):
    """Téléphone stylisé."""
    rrect(c, x, y, w, h, 32, fill)
    rrect(c, x + 16, y + 40, w - 32, h - 90, 16, screen)
    rrect(c, x + w / 2 - 30, y + h - 34, 60, 10, 5, PL)


def wave(c, t, at, x, y, w, h, color=DARK, n=14):
    """Onde vocale animée."""
    import math
    if t < at:
        return
    step = w / n
    for k in range(n):
        f = 0.35 + 0.6 * abs(math.sin(k * 1.3 + (t - at) * 5))
        bh = h * f
        rrect(c, x + k * step + step * 0.2, y + h / 2 - bh / 2, step * 0.6, bh, 5, color)


def s1(c, t, S):
    opening(c, t, S, CAP, "Ce n'est *pas elle* au téléphone")
    a = S.cue('le téléphone sonne')
    card(c, t, a, 90, 840, 360, 560, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        phone(c, 120, 870, 300, 500, LIGHT, WHITE)
        icon(c, t, a + 0.1, 'user', 270, 1000, 80, DARK)
        small(c, 'Directrice', 270, 1090, 20, DARK, align='center')
        v = S.cue('la voix de votre directrice')
        wave(c, t, v, 170, 1150, 200, 80, RED, 10)
    vi = S.cue('un virement urgent')
    card(c, t, vi, 490, 840, 500, 230, LIGHT, 32, 'left')
    if prog(t, vi, 0.5) > 0.4:
        icon(c, t, vi + 0.1, 'coin', 560, 920, 56, RED)
        reveal_plain(c, t, vi + 0.2, 'Virement urgent', 620, 932, 34, DARK)
        cf = S.cue('et confidentiel')
        if t >= cf:
            chip(c, t, cf, 'Confidentiel', 530, 980, DARK, WHITE, 28)
    df = S.cue('deepfake')
    card(c, t, df, 490, 1110, 500, 290, RED, 32, 'up')
    if prog(t, df, 0.5) > 0.4:
        icon(c, t, df + 0.1, 'cross', 560, 1190, 60, WHITE)
        reveal_plain(c, t, df + 0.2, 'Deepfake', 620, 1205, 40, WHITE)
        reveal_plain(c, t, df + 0.3, "Voix imitée par l'IA", 530, 1310, 34, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Voix et vidéo', 'Une imitation *convaincante*')
    iv = S.cue('imiter une voix')
    card(c, t, iv, 90, 540, 900, 330, LIGHT, 32, 'up')
    if prog(t, iv, 0.5) > 0.4:
        small(c, 'Extraits publics', 140, 600, 20, DARK)
        ex = S.cue('quelques extraits')
        for k in range(3):
            card(c, t, ex + k * 0.12, 140 + k * 110, 640, 90, 90, WHITE, 18, 'pop')
            if prog(t, ex + k * 0.12, 0.5) > 0.4:
                icon(c, t, ex + k * 0.12, 'chat' if k != 1 else 'eye', 185 + k * 110, 685, 44, DARK)
        arrow(c, t, ex + 0.5, 480, 685, 590, 685, DARK, 6, 20)
        icon(c, t, ex + 0.7, 'gear', 650, 685, 60, DARK)
        arrow(c, t, ex + 0.8, 710, 685, 790, 685, DARK, 6, 20)
        c_ = ex + 1.0
        if t >= c_:
            c.drawCircle(870, 685, 56, _paint(RED))
            icon(c, t, c_, 'user', 870, 685, 60, WHITE)
        small(c, 'Voix ou visage imité', 940, 830, 18, DARK, align='right')
    fd = S.cue('un faux dirigeant')
    card(c, t, fd, 90, 900, 900, 300, WHITE, 32, 'up')
    if prog(t, fd, 0.5) > 0.4:
        rrect(c, 90, 900, 900, 300, 32, LIGHT)
        small(c, 'Visioconférence', 140, 960, 20, DARK)
        rrect(c, 140, 990, 380, 180, 20, DARK)
        icon(c, t, fd + 0.1, 'user', 330, 1080, 90, WHITE)
        small(c, 'Faux dirigeant', 330, 1160, 18, WHITE, align='center')
        pu = S.cue('un paiement urgent')
        if t >= pu:
            text_block(c, t, pu, '« Payez *aujourd\'hui*, je compte sur vous. »', 560, 1060, 34,
                       'Medium', DARK, RED, maxw=400, max_lines=3)
    ur = S.cue("L'urgence et l'autorité")
    if t >= ur:
        x = 90
        for k, s in enumerate(['Urgence', 'Autorité']):
            chip(c, t, ur + k * 0.2, s, x, 1250, RED, WHITE, 34)
            x += chip_width(s, 34) + 20
        cc = S.cue('court-circuitent')
        if t >= cc:
            reveal_plain(c, t, cc, 'Prudence court-circuitée', 990, 1360, 30, DARK, 'Medium', 'right')


def s3(c, t, S):
    header(c, t, S, 'Hameçonnage', 'Personnalisé, *à grande échelle*')
    av = S.cue('Avant')
    card(c, t, av, 90, 540, 900, 260, LIGHT, 32, 'up')
    if prog(t, av, 0.5) > 0.4:
        small(c, 'Avant', 140, 600, 20, DARK)
        icon(c, t, av + 0.1, 'doc', 180, 700, 60, DARK)
        reveal_plain(c, t, av + 0.2, '« Cher client, votre conte', 240, 690, 32, DARK)
        reveal_plain(c, t, av + 0.3, 'a été bloquer... »', 240, 740, 32, RED)
    de = S.cue('Désormais')
    card(c, t, de, 90, 830, 900, 600, LIGHT, 32, 'up')
    if prog(t, de, 0.5) > 0.4:
        small(c, 'Désormais', 140, 890, 20, DARK)
        pe = S.cue('chacun personnalisé')
        for k in range(4):
            x = 140 + k * 210
            card(c, t, de + 0.2 + k * 0.1, x, 920, 180, 120, WHITE, 18, 'pop')
            if prog(t, de + 0.2 + k * 0.1, 0.5) > 0.4:
                icon(c, t, de + 0.2 + k * 0.1, 'chat', x + 50, 980, 40, RED if t >= pe else DARK)
                rrect(c, x + 85, 965, 70, 12, 6, PL)
                rrect(c, x + 85, 990, 50, 12, 6, PLL)
        rows = [('user', 'Votre nom', 'votre nom'),
                ('target', 'Votre projet', 'votre projet'),
                ('chat', 'Le ton de votre collègue', 'le ton')]
        for k, (ic, s, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 1080 + k * 110
            card(c, t, at, 140, y, 800, 90, WHITE, 24, 'left')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, ic, 195, y + 45, 40, RED)
                reveal_plain(c, t, at + 0.15, s, 250, y + 57, 32, DARK)


def s4(c, t, S):
    header(c, t, S, 'Détecter ?', "Ni l'œil, ni *l'oreille*")
    iv = S.cue('Les indices visuels')
    card(c, t, iv, 90, 540, 900, 330, LIGHT, 32, 'up')
    if prog(t, iv, 0.5) > 0.4:
        small(c, 'Indices repérables · tendance', 140, 600, 20, DARK)
        rrect(c, 140, 820, 800, 4, 2, DARK)
        u = clamp((t - iv - 0.2) / 2.0)
        for k in range(7):
            if u * 7 <= k:
                break
            h = 170 - k * 22
            rrect(c, 170 + k * 110, 820 - h, 60, h, 10, RED if k == 0 else PL)
        small(c, 'Les outils progressent', 940, 855, 18, DARK, align='right')
    dt = S.cue('Les détecteurs')
    card(c, t, dt, 90, 900, 900, 220, LIGHT, 32, 'left')
    if prog(t, dt, 0.5) > 0.4:
        icon(c, t, dt + 0.1, 'search', 170, 970, 56, DARK)
        reveal_plain(c, t, dt + 0.2, 'Détecteurs automatiques', 240, 985, 34, DARK)
        im = S.cue('imparfaits')
        bar(c, t, im, 140, 1040, 800, 36, 0.62, PL, WHITE, 0.9)
        if t >= im:
            small(c, 'Utiles, imparfaits', 940, 1100, 18, DARK, align='right')
    cp = S.cue('comptez sur la procédure')
    card(c, t, cp, 90, 1150, 900, 270, RED, 32, 'up')
    if prog(t, cp, 0.5) > 0.4:
        icon(c, t, cp + 0.1, 'eye', 170, 1230, 50, WHITE)
        icon(c, t, cp + 0.1, 'cross', 230, 1230, 34, WHITE)
        icon(c, t, cp + 0.3, 'shield', 170, 1340, 56, WHITE)
        reveal_plain(c, t, cp + 0.2, 'Pas votre intuition', 280, 1242, 34, WHITE)
        reveal_plain(c, t, cp + 0.4, 'Votre procédure', 280, 1352, 40, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Des *procédures*, pas des réflexes')
    small(c, 'Organisation', 90, 580, 20, DARK)
    rows = [('check', 'Double validation des paiements', 'double validation'),
            ('chat', 'Rappel sur un numéro connu', 'un numéro connu'),
            ('lock', 'Mot de code convenu', 'un mot de code'),
            ('user', 'Formation des équipes', 'de la formation')]
    for k, (ic, s, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 600 + k * 150
        card(c, t, at, 90, y, 900, 130, LIGHT, 30, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(165, y + 65, 42, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 165, y + 65, 44, RED)
            reveal_plain(c, t, at + 0.15, s, 240, y + 77, 34, DARK)
    te = S.cue('Côté technique')
    if t >= te:
        small(c, 'Technique', 90, 1230, 20, DARK)
    af = S.cue('authentification forte')
    w = chip(c, t, af, 'Authentification forte', 90, 1260, RED, WHITE, 32)
    dp = S.cue('la détection en appoint')
    chip(c, t, dp, 'Détection en appoint', 90 + w + 20, 1260, PLL, DARK, 32)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelles actions sensibles un *simple appel* peut-il déclencher ?', 'Quelles actions'),
        ('Quelle *vérification indépendante* avant un paiement ?', 'Quelle vérification'),
        ('Nos équipes sont-elles *formées* à ces scénarios ?', 'Et nos équipes'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Une voix ou un visage ne prouvent *plus une identité*.', 'une voix ou un visage'),
        ('Protégez les actions sensibles par des *procédures*.', 'protégez'),
    ], '91 · Confidentialité différentielle')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Le téléphone sonne. C'est la voix de votre directrice, pressée : "
        "il faut un virement urgent, et confidentiel. "
        "Sauf que ce n'est pas elle. "
        "C'est un deepfake, un faux réaliste fabriqué par l'IA, ici une voix imitée.")),
    dict(kind='content', draw=s2, name='Voix et vidéo imitées', text=(
        "L'IA peut désormais imiter une voix ou un visage de manière convaincante, "
        "parfois à partir de quelques extraits publics. "
        "Le scénario classique : un faux dirigeant, en appel ou en visioconférence, "
        "demande un paiement urgent. "
        "L'urgence et l'autorité court-circuitent la prudence.")),
    dict(kind='content', draw=s3, name="L'hameçonnage à grande échelle", text=(
        "L'hameçonnage, en anglais phishing, change aussi d'échelle. "
        "Avant, un message piège était souvent générique, et plein de fautes. "
        "Désormais, on peut en produire en très grand nombre, chacun personnalisé : "
        "votre nom, votre projet, le ton de votre collègue. Le piège devient crédible.")),
    dict(kind='content', draw=s4, name='Ne pas compter sur ses sens', text=(
        "Faut-il apprendre à repérer les faux ? Pas vraiment, même pour un expert. "
        "Les indices visuels ou sonores s'effacent à mesure que les outils progressent. "
        "Les détecteurs automatiques aident, mais restent imparfaits. "
        "Ne comptez ni sur l'œil ni sur l'oreille : comptez sur la procédure.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit et organisation, la parade est surtout procédurale. "
        "Une double validation pour tout paiement. "
        "Un rappel sur un numéro connu, jamais celui donné par l'appelant. "
        "Un mot de code convenu à l'avance. Et de la formation. "
        "Côté technique : une authentification forte, qui exige plusieurs preuves d'identité, "
        "et la détection en appoint.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelles actions sensibles un simple appel peut-il déclencher ? "
        "Quelle vérification indépendante est imposée avant un paiement ? "
        "Et nos équipes sont-elles formées à ces scénarios ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : une voix ou un visage ne prouvent plus une identité. "
        "Protégez les actions sensibles par des procédures, pas par l'intuition. "
        "Prochaine capsule : la confidentialité différentielle, protéger les personnes cachées dans les données.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
