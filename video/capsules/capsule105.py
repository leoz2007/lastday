from engine import *  # noqa
from engine import _paint  # noqa

NUM = 105
TITLE = 'PRODUCT DISCOVERY'
FULL_TITLE = "Product discovery avec l'IA"
SLUG = 'product_discovery'
NEXT_CUE = 'Vous avez maintenant'
SERIES = (96, 105)
SERIES_LABEL = 'Saison 8'


def mock(c, t, at, x, y, w, h, variant, hot=False):
    """Maquette d'écran simplifiée ; variant = 0, 1, 2 change la disposition."""
    p = card(c, t, at, x, y, w, h, RED if hot else WHITE, 24, 'pop')
    if p <= 0.6:
        return
    fg = WHITE if hot else PL
    rrect(c, x + 20, y + 20, w - 40, 30, 10, fg)
    if variant == 0:
        for k in range(3):
            rrect(c, x + 20, y + 70 + k * 50, w - 40, 34, 10, PLL if not hot else WHITE)
    elif variant == 1:
        for k in range(2):
            for j in range(2):
                rrect(c, x + 20 + j * (w - 40) / 2, y + 70 + k * 60, (w - 40) / 2 - 10, 44, 10,
                      PLL if not hot else WHITE)
    else:
        rrect(c, x + 20, y + 70, w - 40, 110, 14, PLL if not hot else WHITE)
    rrect(c, x + w / 2 - 60, y + h - 60, 120, 36, 18, DARK if not hot else WHITE)


def s1(c, t, S):
    opening(c, t, S, CAP, 'Du *prototype* en quelques heures.')
    steps = [('Matin', 'Une idée', 'le matin', 'chat'),
             ('Après-midi', 'Un prototype', "l'après-midi", 'code'),
             ('Lendemain', 'Des retours', 'le lendemain', 'user')]
    for k, (when, s, kw, ic) in enumerate(steps):
        at = S.cue(kw)
        x = 90 + k * 310
        hot = k == 1
        card(c, t, at, x, 820, 280, 340, RED if hot else WHITE, 32, 'up')
        if prog(t, at, 0.5) > 0.4:
            fg = WHITE if hot else DARK
            small(c, when, x + 140, 880, 20, fg, align='center')
            icon(c, t, at + 0.1, ic, x + 140, 990, 80, fg)
            plain(c, s, x + 140, 1110, 32, fg, 'Medium', 'center')
        if k < 2:
            arrow(c, t, S.cue(steps[k + 1][2]) - 0.2, x + 284, 990, x + 306, 990, WHITE, 5, 12)
    pd = S.cue('la phase')
    card(c, t, pd, 90, 1200, 900, 210, WHITE, 32, 'up')
    if prog(t, pd, 0.5) > 0.4:
        icon(c, t, pd + 0.1, 'search', 180, 1305, 66, RED)
        reveal_plain(c, t, pd + 0.2, 'Product discovery', 260, 1290, 38, DARK)
        reveal_plain(c, t, pd + 0.35, 'Vérifier que le produit mérite', 260, 1345, 28, DARK)
        reveal_plain(c, t, pd + 0.45, "d'être construit", 260, 1385, 28, DARK)


def s2(c, t, S):
    header(c, t, S, 'Prototyper', 'Une maquette, *des variantes*')
    d = S.cue('Décrivez')
    card(c, t, d, 90, 540, 900, 380, LIGHT, 32, 'up')
    if prog(t, d, 0.5) > 0.4:
        small(c, 'Description', 140, 600, 20, DARK)
        icon(c, t, d + 0.1, 'doc', 220, 740, 90, DARK)
        reveal_plain(c, t, d + 0.2, '« Un écran de', 140, 860, 26, DARK)
        reveal_plain(c, t, d + 0.3, 'souscription »', 140, 895, 26, DARK)
        mq = S.cue('maquette cliquable')
        arrow(c, t, mq, 340, 740, 460, 740, DARK, 5, 16)
        mock(c, t, mq + 0.2, 500, 600, 440, 290, 0)
    v = S.cue('des variantes')
    card(c, t, v, 90, 950, 900, 380, LIGHT, 32, 'up')
    if prog(t, v, 0.5) > 0.4:
        small(c, 'Trois variantes à comparer', 140, 1010, 20, DARK)
        for k in range(3):
            mock(c, t, v + 0.3 + k * 0.2, 140 + k * 280, 1040, 240, 260, k, k == 1)
    ap = S.cue('apprendre vite')
    if t >= ap:
        reveal_plain(c, t, ap, 'Objectif : apprendre vite', 540, 1400, 34, RED, 'Medium', 'center')


def s3(c, t, S):
    header(c, t, S, 'Tester et synthétiser', 'De *vrais* utilisateurs')
    tt = S.cue('testez tôt')
    card(c, t, tt, 90, 540, 900, 220, LIGHT, 32, 'up')
    if prog(t, tt, 0.5) > 0.4:
        for k in range(3):
            icon(c, t, tt + 0.1 + k * 0.1, 'user', 180 + k * 100, 650, 60, DARK)
        reveal_plain(c, t, tt + 0.3, 'De vraies personnes', 500, 640, 32, DARK)
        jo = S.cue("l'IA qui joue")
        if t >= jo:
            icon(c, t, jo, 'cross', 520, 690, 30, RED)
            reveal_plain(c, t, jo + 0.1, "Pas l'IA qui joue le rôle", 550, 702, 26, RED)
    sy = S.cue('synthétiser')
    card(c, t, sy, 90, 790, 900, 400, LIGHT, 32, 'up')
    if prog(t, sy, 0.5) > 0.4:
        small(c, 'Entretiens', 140, 850, 20, DARK)
        for k in range(4):
            icon(c, t, sy + 0.1 + k * 0.08, 'doc', 170 + (k % 2) * 90, 930 + (k // 2) * 120, 56, DARK)
        arrow(c, t, sy + 0.5, 340, 990, 420, 990, DARK, 5, 16)
        small(c, 'Synthèse', 450, 850, 20, DARK)
        th = [('Thèmes', 'thèmes récurrents'), ('Citations', 'citations'), ('Irritants', 'irritants')]
        for k, (s, kw) in enumerate(th):
            chip(c, t, S.cue(kw), s, 450, 880 + k * 90, WHITE, DARK, 30)
    rl = S.cue('relisez la synthèse')
    card(c, t, rl, 90, 1220, 900, 210, RED, 32, 'up')
    if prog(t, rl, 0.5) > 0.4:
        icon(c, t, rl + 0.1, 'eye', 180, 1325, 66, WHITE)
        reveal_plain(c, t, rl + 0.2, 'Relire face aux transcriptions', 260, 1310, 34, WHITE)
        li = S.cue('lisser une nuance')
        if t >= li:
            reveal_plain(c, t, li, 'Une nuance lissée, une tendance inventée', 260, 1365, 26, WHITE)


def s4(c, t, S):
    header(c, t, S, 'Les risques', 'Trois *pièges*')
    rows = [('code', 'Prototype et produit', 'Sécurité, données, maintenance', 'Confondre prototype'),
            ('search', 'Biais de synthèse', 'Le signal faible écarté', 'Le biais de synthèse'),
            ('lock', "Données d'entretien", 'Informer, anonymiser, RGPD', "les données d'entretien")]
    for k, (ic, s, sub, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 260
        card(c, t, at, 90, y, 900, 230, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(190, y + 115, 64, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 190, y + 115, 64, RED)
            reveal_plain(c, t, at + 0.15, s, 290, y + 100, 38, DARK)
            reveal_plain(c, t, at + 0.3, sub, 290, y + 160, 30, DARK, 'Light')
    jr = S.cue('votre juridique')
    if t >= jr:
        chip(c, t, jr, 'Le juridique tranche', 540, 1340, RED, WHITE, 30, align='center')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', "L'IA accélère, *la PO décide*")
    ac = S.cue('elle ne décide pas')
    ev = [('Entretiens', 'quels entretiens', 'doc'), ('Tests', 'quels tests', 'check'),
          ('Réserves', 'quelles réserves', 'eye')]
    card(c, t, ac, 90, 540, 900, 260, LIGHT, 32, 'up')
    if prog(t, ac, 0.5) > 0.4:
        small(c, 'Décider', 140, 600, 20, DARK)
        for k, s in enumerate(['Quoi', 'Pour qui', 'Pourquoi']):
            kw = ['quoi construire', 'pour qui', 'et pourquoi'][k]
            chip(c, t, S.cue(kw), s, 140 + k * 260, 650, WHITE, DARK, 32)
    po = S.cue('reste responsable')
    card(c, t, po, 90, 830, 900, 200, RED, 32, 'up')
    if prog(t, po, 0.5) > 0.4:
        icon(c, t, po + 0.1, 'user', 180, 930, 76, WHITE)
        reveal_plain(c, t, po + 0.2, 'La PO, product owner,', 260, 915, 34, WHITE)
        reveal_plain(c, t, po + 0.35, 'responsable de la décision', 260, 970, 34, WHITE)
    lk = S.cue('Gardez le lien')
    card(c, t, lk, 90, 1060, 900, 370, LIGHT, 32, 'up')
    if prog(t, lk, 0.5) > 0.4:
        small(c, 'Chaque décision et ses preuves', 140, 1120, 20, DARK)
        for k, (s, kw, ic) in enumerate(ev):
            at = S.cue(kw)
            x = 140 + k * 280
            card(c, t, at, x, 1160, 240, 220, WHITE, 26, 'pop')
            if prog(t, at, 0.5) > 0.4:
                icon(c, t, at + 0.1, ic, x + 120, 1240, 60, RED)
                plain(c, s, x + 120, 1340, 30, DARK, 'Medium', 'center')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quelle *hypothèse* ce prototype teste-t-il ?', 'Quelle hypothèse'),
        ('Qui relit la synthèse face aux *entretiens bruts* ?', 'Qui relit'),
        ('Comment protéger les *données* des personnes ?', 'Et comment'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("L'IA fait *apprendre plus vite* ; la décision reste la vôtre.", "l'IA vous fait"),
        ('Prototypez, testez avec de vrais utilisateurs, *relisez*.', 'Prototypez'),
    ], 'À vous de *construire*', next_label='Parcours terminé')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Une idée le matin, un prototype cliquable l'après-midi, des retours d'utilisateurs le lendemain. "
        "Avec l'IA, la product discovery, la phase où l'on vérifie qu'un produit mérite d'être construit, "
        "va beaucoup plus vite.")),
    dict(kind='content', draw=s2, name='Prototyper et générer des variantes', text=(
        "D'abord, prototyper. Décrivez un écran ou un parcours : l'IA génère une maquette cliquable, "
        "voire une petite application. "
        "Générez aussi des variantes, par exemple trois façons de présenter un formulaire, pour les comparer. "
        "L'objectif n'est pas la qualité du code, mais apprendre vite.")),
    dict(kind='content', draw=s3, name='Tester tôt et synthétiser les entretiens', text=(
        "Ensuite, testez tôt, avec de vrais utilisateurs, pas avec l'IA qui joue l'utilisateur. "
        "Après les entretiens, l'IA aide à synthétiser : thèmes récurrents, citations, irritants. "
        "Mais relisez la synthèse face aux transcriptions : elle peut lisser une nuance, "
        "ou inventer une tendance.")),
    dict(kind='content', draw=s4, name='Trois risques', text=(
        "Trois risques. Confondre prototype et produit : la démo marche, mais sécurité, données et maintenance "
        "restent à construire. Le biais de synthèse : l'IA retient le fréquent, et peut écarter le signal faible. "
        "Enfin, les données d'entretien sont souvent personnelles : informez, anonymisez, "
        "et respectez le RGPD, le règlement européen sur les données personnelles, avec votre juridique.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, l'IA accélère la discovery, elle ne décide pas. "
        "La PO, la product owner, reste responsable de la décision : quoi construire, pour qui, et pourquoi. "
        "Gardez le lien entre chaque décision et ses preuves : quels entretiens, quels tests, quelles réserves.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. Quelle hypothèse ce prototype doit-il tester ? "
        "Qui relit la synthèse face aux entretiens bruts ? "
        "Et comment protégez-vous les données des personnes interrogées ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : l'IA vous fait apprendre plus vite, mais la décision reste la vôtre. "
        "Prototypez, testez avec de vrais utilisateurs, relisez. "
        "C'était la dernière capsule de la saison huit, et de tout ce parcours. "
        "Merci de l'avoir suivi jusqu'ici, avec autant de curiosité et d'exigence. "
        "Vous avez maintenant de quoi cadrer, questionner et décider. À vous de construire !")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
