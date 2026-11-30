from engine import *  # noqa
from engine import _paint  # noqa

NUM = 79
TITLE = 'RÉCOMPENSE VÉRIFIABLE'
FULL_TITLE = 'Récompenses vérifiables'
SLUG = 'recompenses_verifiables'
NEXT_CUE = 'prochaine capsule'
SERIES = (76, 85)
SERIES_LABEL = 'Saison 6'


def verdict(c, t, at, cx, cy, ok, r=30, bg=None):
    """Pastille juste / faux."""
    dot(c, t, at, cx, cy, r, bg or (RED if ok else DARK))
    icon(c, t, at + 0.1, 'check' if ok else 'cross', cx, cy, r * 1.2, WHITE)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Pas de professeur, juste *un correcteur*.')
    a = S.cue("pas toujours besoin")
    card(c, t, a, 90, 840, 900, 300, WHITE, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Un exercice · exemple', 140, 900, 20, DARK)
        c.drawCircle(200, 1020, 56, _paint(LIGHT))
        icon(c, t, a + 0.1, 'brain', 200, 1020, 64, DARK)
        arrow(c, t, a + 0.3, 270, 1020, 370, 1020, DARK, 6, 18)
        chip(c, t, a + 0.5, '17 + 25 = 42', 390, 990, PLL, DARK, 34)
        ca = S.cue('correcteur automatique')
        arrow(c, t, ca, 700, 1020, 790, 1020, DARK, 6, 18)
        c.drawCircle(860, 1020, 52, _paint(LIGHT)) if t >= ca else None
        icon(c, t, ca + 0.1, 'gear', 860, 1020, 64, DARK)
    jf = S.cue('juste ou faux')
    if t >= jf:
        verdict(c, t, jf, 140, 1220, True, 30, RED)
        reveal_plain(c, t, jf + 0.1, 'Juste', 190, 1232, 34, WHITE)
        verdict(c, t, jf + 0.3, 400, 1220, False, 30, PL)
        reveal_plain(c, t, jf + 0.4, 'Faux', 450, 1232, 34, WHITE)
    rv = S.cue('récompenses vérifiables')
    card(c, t, rv, 90, 1300, 900, 130, RED, 30, 'up')
    if prog(t, rv, 0.5) > 0.4:
        icon(c, t, rv + 0.1, 'target', 170, 1365, 56, WHITE)
        reveal_plain(c, t, rv + 0.2, 'Récompense vérifiable', 240, 1378, 36, WHITE)


def s2(c, t, S):
    header(c, t, S, 'Renforcement', 'Essayer, puis *renforcer*')
    a = S.cue('Le modèle essaie')
    card(c, t, a, 90, 560, 900, 420, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'La boucle', 140, 620, 20, DARK)
        steps = [('Essai', 'essaie', 'bolt'), ('Récompense', 'reçoit une récompense', 'coin'),
                 ('Renforcer', 'renforce ce qui', 'target')]
        for k, (s, kw, ic) in enumerate(steps):
            at = S.cue(kw)
            x = 140 + k * 280
            card(c, t, at, x, 660, 240, 260, WHITE, 30, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, ic, x + 120, 750, 70, RED if k == 1 else DARK)
                plain(c, s, x + 120, 870, 28, DARK, 'Medium', 'center')
            if k < 2:
                arrow(c, t, S.cue(steps[k + 1][1]) - 0.2, x + 244, 790, x + 276, 790, DARK, 5, 14)
    v = S.cue('le vélo')
    card(c, t, v, 90, 1010, 900, 270, LIGHT, 36, 'up')
    if prog(t, v, 0.5) > 0.4:
        small(c, 'Essais successifs · illustratif', 140, 1070, 20, DARK)
        for k in range(8):
            h = 30 + k * 18
            at = v + 0.3 + k * 0.12
            p = ease(prog(t, at, 0.4))
            if p > 0:
                rrect(c, 160 + k * 100, 1250 - h * p, 60, h * p, 10, RED if k == 7 else PL)
    q = S.cue('qui donne la récompense')
    if t >= q:
        chip(c, t, q, 'Qui donne la récompense ?', 540, 1320, RED, WHITE, 34, align='center')


def s3(c, t, S):
    header(c, t, S, 'Deux sources', 'Un jugement, ou *un contrôle*')
    h = S.cue('les préférences humaines')
    card(c, t, h, 90, 560, 435, 820, LIGHT, 36, 'up')
    if prog(t, h, 0.5) > 0.4:
        small(c, 'Préférences', 130, 620, 20, DARK)
        icon(c, t, h + 0.1, 'user', 307, 720, 80, DARK)
        cp = S.cue('comparent deux réponses')
        box(c, t, cp, 130, 810, 160, 120, 'A', WHITE, DARK, 44)
        box(c, t, cp + 0.2, 325, 810, 160, 120, 'B', WHITE, DARK, 44)
        ch = S.cue('choisissent la meilleure')
        if t >= ch:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(322, 807, 488, 933), 26, 26), _paint(RED, 6))
            icon(c, t, ch, 'check', 405, 990, 50, RED)
        jg = S.cue('est un jugement')
        if t >= jg:
            chip(c, t, jg, 'Un avis', 307, 1250, DARK, WHITE, 32, align='center')
    v = S.cue('Deuxième option')
    card(c, t, v, 555, 560, 435, 820, LIGHT, 36, 'up')
    if prog(t, v, 0.5) > 0.4:
        small(c, 'Vérifiable', 595, 620, 20, DARK)
        icon(c, t, v + 0.1, 'gear', 772, 720, 80, DARK)
        rows = [('Calcul juste', 'le calcul est juste'), ('Tests passent', 'les tests passent'),
                ('Format respecté', 'le format est respecté')]
        for k, (s, kw) in enumerate(rows):
            at = S.cue(kw)
            y = 810 + k * 120
            card(c, t, at, 595, y, 355, 100, WHITE, 24, 'left')
            if prog(t, at, 0.5) > 0.4:
                verdict(c, t, at + 0.1, 640, y + 50, True, 22)
                plain(c, s, 680, y + 60, 28, DARK)
        rs = S.cue('Pas un avis')
        if t >= rs:
            chip(c, t, rs, 'Un résultat', 772, 1250, RED, WHITE, 32, align='center')


def s4(c, t, S):
    header(c, t, S, 'Forces et limites', 'Fort là où *vérifier est facile*')
    m = S.cue('les maths et le code')
    card(c, t, m, 90, 560, 900, 400, LIGHT, 36, 'up')
    if prog(t, m, 0.5) > 0.4:
        small(c, 'Vérifiable automatiquement ?', 140, 620, 20, DARK)
        doms = [('Maths', 'les maths', True), ('Code', 'le code', True), ('Slogan', 'un bon slogan', False)]
        for k, (s, kw, ok) in enumerate(doms):
            at = S.cue(kw)
            y = 650 + k * 95
            card(c, t, at, 140, y, 800, 80, WHITE, 22, 'left')
            if prog(t, at, 0.5) > 0.4:
                plain(c, s, 180, y + 52, 30, DARK)
                verdict(c, t, at + 0.2, 880, y + 40, ok, 24)
    mc = S.cue('mal conçue')
    card(c, t, mc, 90, 990, 900, 440, DARK, 36, 'up')
    if prog(t, mc, 0.5) > 0.4:
        small(c, 'Contrôle : format seulement', 140, 1050, 20, WHITE)
        rf = S.cue('ne regarde que le format')
        if t >= rf:
            chip(c, t, rf, 'Total : 999 €', 140, 1090, WHITE, DARK, 32)
            small(c, 'Faux', 420, 1132, 20, RED)
            arrow(c, t, rf + 0.3, 520, 1120, 640, 1120, WHITE, 5, 16)
            verdict(c, t, rf + 0.5, 700, 1120, True, 30)
            small(c, 'Récompensé', 750, 1128, 20, WHITE)
        rh = S.cue('reward hacking')
        if t >= rh:
            icon(c, t, rh, 'target', 170, 1300, 56, RED)
            reveal_plain(c, t, rh + 0.1, 'Reward hacking', 230, 1295, 36, WHITE)
            small(c, 'Piratage de la récompense', 230, 1345, 20, WHITE)


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'Vos tâches *vérifiables*')
    a = S.cue('vos tâches vérifiables')
    card(c, t, a, 90, 560, 900, 560, LIGHT, 36, 'up')
    if prog(t, a, 0.5) > 0.4:
        small(c, 'Facilité à évaluer · illustratif', 140, 620, 20, DARK)
        rows = [('Code avec tests', 'des tests', 0.9, RED), ('Règles métier', 'des règles', 0.8, RED),
                ('Extraction de facture', 'champ par champ', 0.85, RED),
                ('Réponse de conseil', 'beaucoup moins', 0.25, PL)]
        for k, (s, kw, fr, col) in enumerate(rows):
            at = S.cue(kw)
            y = 670 + k * 110
            if t >= at:
                reveal_plain(c, t, at, s, 140, y + 30, 28, DARK)
            bar(c, t, at + 0.1, 140, y + 50, 800, 30, fr, col, WHITE, 0.6)
    p = S.cue("l'IA progresse le plus")
    card(c, t, p, 90, 1150, 900, 140, RED, 30, 'up')
    if prog(t, p, 0.5) > 0.4:
        icon(c, t, p + 0.1, 'bolt', 170, 1220, 56, WHITE)
        reveal_plain(c, t, p + 0.2, "L'IA y progresse le plus", 240, 1233, 34, WHITE)
    e = S.cue("l'évaluer le mieux")
    card(c, t, e, 90, 1310, 900, 120, LIGHT, 30, 'up')
    if prog(t, e, 0.5) > 0.4:
        icon(c, t, e + 0.1, 'eye', 170, 1370, 52, DARK)
        reveal_plain(c, t, e + 0.2, 'Et vous l\'y évaluez le mieux', 240, 1383, 34, DARK)


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelle part de la tâche se *vérifie* automatiquement ?', 'Quelle partie'),
        ('Nos contrôles repèrent-ils le faux *bien formaté* ?', 'Nos contrôles'),
        ('Qui *juge* ce qui ne se vérifie pas ?', 'Et qui juge'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ('Un contrôle automatique *juste ou faux* aide à entraîner et à évaluer.', 'un contrôle automatique'),
        ('Soignez vos vérifications : elles peuvent être *contournées*.', 'Soignez'),
    ], '80 · Alignement et refus')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Pour progresser en maths, un modèle n'a pas toujours besoin d'un professeur. "
        "Un correcteur automatique qui dit juste ou faux peut suffire. "
        "C'est l'idée des récompenses vérifiables.")),
    dict(kind='content', draw=s2, name="L'apprentissage par renforcement", text=(
        "Tout part de l'apprentissage par renforcement. "
        "Le modèle essaie, reçoit une récompense, et renforce ce qui a marché. "
        "Comme un enfant qui apprend le vélo : chaque essai réussi l'encourage à refaire le bon geste. "
        "Mais qui donne la récompense ?")),
    dict(kind='content', draw=s3, name='Un jugement ou un contrôle', text=(
        "Première option, les préférences humaines. "
        "Des personnes comparent deux réponses et choisissent la meilleure : la récompense est un jugement. "
        "Deuxième option, les récompenses vérifiables. "
        "Un contrôle automatique tranche : le calcul est juste, les tests passent, le format est respecté. "
        "Pas un avis, un résultat.")),
    dict(kind='content', draw=s4, name='Forces et limites', text=(
        "Cette approche a beaucoup aidé les modèles sur les maths et le code, où vérifier est simple. "
        "Mais seuls les domaines vérifiables en profitent directement : un bon slogan ne se vérifie pas. "
        "Et une vérification mal conçue peut être exploitée. "
        "Un contrôle qui ne regarde que le format récompense un total faux mais bien présenté : "
        "c'est le reward hacking, le piratage de la récompense.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, repérez vos tâches vérifiables : celles qui ont des tests, des règles, un format attendu. "
        "C'est là que l'IA progresse le plus, et là que vous pouvez l'évaluer le mieux. "
        "Une extraction de facture se contrôle champ par champ. "
        "Une réponse de conseil, beaucoup moins.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quelle partie de la tâche peut être vérifiée automatiquement ? "
        "Nos contrôles repèrent-ils une réponse fausse mais bien formatée ? "
        "Et qui juge ce qui ne se vérifie pas ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : quand un contrôle automatique peut dire juste ou faux, "
        "il aide à entraîner un modèle, et à l'évaluer. "
        "Soignez vos vérifications, car elles peuvent être contournées. "
        "Prochaine capsule : alignement et refus.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
