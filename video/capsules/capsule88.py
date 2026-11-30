from engine import *  # noqa
from engine import _paint  # noqa

NUM = 88
TITLE = 'JAILBREAKS'
FULL_TITLE = 'Jailbreaks'
SLUG = 'jailbreaks'
NEXT_CUE = 'prochaine capsule'
SERIES = (86, 95)
SERIES_LABEL = 'Saison 7'


def actor(c, t, at, kind, cx, cy, s, fill, fg, lab=None):
    """Pastille ronde avec picto, et légende en dessous."""
    dot(c, t, at, cx, cy, 70, fill)
    if prog(t, at, 0.35) > 0.5:
        icon(c, t, at + 0.05, kind, cx, cy, 64, fg)
        if lab:
            reveal_plain(c, t, at + 0.1, lab, cx, cy + 115, 28, s, 'Medium', 'center')


def s1(c, t, S):
    opening(c, t, S, CAP, "Aucun modèle n'est *à l'abri*.")
    rg = S.cue('les règles du modèle')
    card(c, t, rg, 90, 820, 900, 400, WHITE, 36, 'up')
    if prog(t, rg, 0.5) > 0.4:
        small(c, 'Schéma', 140, 880, 20, DARK)
        actor(c, t, rg + 0.1, 'user', 230, 1020, DARK, LIGHT, DARK, 'Utilisateur')
        card(c, t, rg + 0.2, 470, 920, 140, 200, DARK, 28, 'pop')
        if prog(t, rg + 0.2, 0.5) > 0.4:
            icon(c, t, rg + 0.3, 'shield', 540, 1000, 64, WHITE)
            plain(c, 'Règles', 540, 1090, 24, WHITE, 'Medium', 'center')
        actor(c, t, rg + 0.4, 'brain', 850, 1020, DARK, LIGHT, DARK, 'Modèle')
        ct = S.cue('contourner')
        if t >= ct:
            # le chemin qui passe à côté des règles
            arrow(c, t, ct, 300, 960, 380, 900, RED, 7, 0)
            arrow(c, t, ct + 0.3, 380, 900, 700, 900, RED, 7, 0)
            arrow(c, t, ct + 0.6, 700, 900, 780, 960, RED, 7, 20)
    ci = S.cue('un contenu interdit')
    if t >= ci:
        chip(c, t, ci, 'Contenu interdit', 90, 1250, RED, WHITE, 30)
    dv = S.cue('déverrouillage')
    if t >= dv:
        icon(c, t, dv, 'lock', 140, 1395, 56, WHITE)
        reveal_plain(c, t, dv + 0.1, 'Jailbreak : littéralement « évasion »', 200, 1410, 34, WHITE, 'Medium')


def s2(c, t, S):
    header(c, t, S, 'Les familles', 'Habiller *la demande*')
    rows = [('user', 'Le jeu de rôle', 'Un personnage sans règles', 'Le jeu de rôle'),
            ('doc', 'Le scénario fictif', "La demande déguisée en histoire", 'Le scénario fictif'),
            ('target', 'La demande découpée', 'Des morceaux anodins un à un', 'découpée en morceaux')]
    for k, (ic, s, sub, kw) in enumerate(rows):
        at = S.cue(kw)
        y = 545 + k * 215
        card(c, t, at, 90, y, 900, 190, LIGHT, 32, 'left')
        if prog(t, at, 0.5) > 0.4:
            c.drawCircle(175, y + 95, 55, _paint(WHITE))
            icon(c, t, at + 0.1, ic, 175, y + 95, 56, RED)
            reveal_plain(c, t, at + 0.15, s, 260, y + 85, 36, DARK, 'Medium')
            reveal_plain(c, t, at + 0.25, sub, 260, y + 140, 28, DARK, 'Medium')
            if k == 2:
                for j in range(3):
                    rrect(c, 830 + j * 44, y + 70, 36, 50, 10, RED if t >= at + 0.4 + j * 0.2 else PL)
    an = S.cue('un enfant')
    card(c, t, an, 90, 1200, 900, 220, DARK, 32, 'up')
    if prog(t, an, 0.5) > 0.4:
        small(c, 'Analogie', 140, 1260, 20, WHITE)
        icon(c, t, an + 0.1, 'chat', 180, 1345, 56, RED)
        reveal_plain(c, t, an + 0.2, 'Trois détours pour un « non »', 240, 1358, 34, WHITE)


def s3(c, t, S):
    header(c, t, S, 'À ne pas confondre', "Jailbreak ou *injection*")
    jb = S.cue("Dans un jailbreak")
    card(c, t, jb, 90, 540, 900, 400, LIGHT, 36, 'up')
    if prog(t, jb, 0.5) > 0.4:
        label(c, t, jb + 0.1, 'Jailbreak', 140, 580, RED, WHITE, 22)
        actor(c, t, jb + 0.2, 'user', 260, 760, DARK, RED, WHITE, "L'utilisateur attaque")
        arrow(c, t, jb + 0.4, 350, 760, 720, 760, RED, 7, 22)
        actor(c, t, jb + 0.5, 'brain', 820, 760, DARK, WHITE, DARK, 'Le modèle')
    ij = S.cue('Dans une injection')
    card(c, t, ij, 90, 970, 900, 450, LIGHT, 36, 'up')
    if prog(t, ij, 0.5) > 0.4:
        label(c, t, ij + 0.1, 'Injection de prompt', 140, 1010, DARK, WHITE, 22)
        actor(c, t, ij + 0.2, 'user', 220, 1190, DARK, WHITE, DARK, 'Utilisateur')
        arrow(c, t, ij + 0.3, 300, 1190, 450, 1190, DARK, 6, 18)
        actor(c, t, ij + 0.4, 'brain', 540, 1190, DARK, WHITE, DARK, 'Assistant')
        ct = S.cue('un contenu tiers')
        if t >= ct:
            arrow(c, t, ct + 0.3, 780, 1190, 630, 1190, RED, 7, 22)
            actor(c, t, ct, 'doc', 860, 1190, DARK, RED, WHITE, 'Mail, page web')


def s4(c, t, S):
    header(c, t, S, 'Une course', 'Le chat *et la souris*')
    ev = S.cue('Les techniques évoluent')
    card(c, t, ev, 90, 540, 900, 520, LIGHT, 36, 'up')
    if prog(t, ev, 0.5) > 0.4:
        small(c, 'Au fil du temps · schéma', 140, 600, 20, DARK)
        rrect(c, 140, 820, 800, 6, 3, DARK)
        rrect(c, 140, 640, 26, 26, 8, RED)
        plain(c, 'Nouvelle technique', 180, 663, 24, DARK)
        rrect(c, 500, 640, 26, 26, 8, PL)
        plain(c, 'Nouvelle défense', 540, 663, 24, DARK)
        for k in range(8):
            at = ev + 0.3 + k * 0.25
            x = 180 + k * 100
            up = k % 2 == 0
            p = ease(prog(t, at, 0.4))
            if p > 0:
                h = (70 + (k % 3) * 25) * p
                if up:
                    rrect(c, x, 820 - h, 50, h, 10, RED)
                else:
                    rrect(c, x, 826, 50, h, 10, PL)
    dm = S.cue('peut céder demain')
    if t >= dm:
        reveal_plain(c, t, dm, "Ce qui tient aujourd'hui peut céder demain", 540, 1010, 30, DARK, 'Medium', 'center')
    pp = S.cue('Partez donc du principe')
    card(c, t, pp, 90, 1100, 900, 220, RED, 32, 'up')
    if prog(t, pp, 0.5) > 0.4:
        icon(c, t, pp + 0.1, 'target', 175, 1210, 64, WHITE)
        reveal_plain(c, t, pp + 0.2, 'Hypothèse de travail :', 250, 1190, 32, WHITE, 'Medium')
        reveal_plain(c, t, pp + 0.3, 'un contournement finira par passer', 250, 1245, 32, WHITE, 'Medium')


def s5(c, t, S):
    header(c, t, S, 'Côté produit', 'La défense *en profondeur*')
    layers = [('Consignes claires', 'Des consignes claires', PLL, DARK),
              ('Guardrails en entrée', 'en entrée', PL, DARK),
              ('Guardrails en sortie', 'et en sortie', PL, DARK),
              ('Droits limités', 'Des droits limités', RED, WHITE)]
    for k, (s, kw, fill, fg) in enumerate(layers):
        at = S.cue(kw)
        inset = k * 40
        y = 545 + k * 130
        card(c, t, at, 90 + inset, y, 900 - 2 * inset, 110, fill, 28, 'pop')
        if prog(t, at, 0.5) > 0.4:
            reveal_plain(c, t, at + 0.1, s, 540, y + 68, 32, fg, 'Medium', 'center')
    rt = S.cue('du red teaming')
    card(c, t, rt, 90, 1080, 435, 340, LIGHT, 32, 'up')
    if prog(t, rt, 0.5) > 0.4:
        icon(c, t, rt + 0.1, 'bolt', 307, 1180, 70, RED)
        plain(c, 'Red teaming', 307, 1290, 32, DARK, 'Medium', 'center')
        small(c, 'Attaques simulées', 307, 1345, 18, DARK, align='center')
    sv = S.cue('une surveillance des tentatives')
    card(c, t, sv, 555, 1080, 435, 340, LIGHT, 32, 'up')
    if prog(t, sv, 0.5) > 0.4:
        icon(c, t, sv + 0.1, 'eye', 772, 1180, 70, RED)
        plain(c, 'Surveillance', 772, 1290, 32, DARK, 'Medium', 'center')
        small(c, 'Des tentatives', 772, 1345, 18, DARK, align='center')


def s6(c, t, S):
    questions(c, t, S, 'Trois *questions* à poser', [
        ('Quel est le *pire contenu* que notre assistant pourrait produire ?', 'Quel est le pire'),
        ("Si un jailbreak réussit, quels *droits* a-t-il ?", 'Que se passe-t-il'),
        ('À quel rythme fait-on du *red teaming* ?', 'à quel rythme'),
    ])


def s7(c, t, S):
    ending(c, t, S, CAP, [
        ("Un jailbreak contourne les règles : *aucun modèle* n'est à l'abri.", 'un jailbreak contourne'),
        ('Empilez les défenses, *limitez les droits*, testez, surveillez.', 'Empilez les défenses'),
    ], '89 · Provenance et tatouage')


SCENES = [
    dict(kind='open', draw=s1, text=(
        "Aucun modèle n'est à l'abri d'un jailbreak. "
        "Le mot vient du déverrouillage des téléphones. "
        "Ici, l'utilisateur cherche à contourner les règles du modèle lui-même, pour obtenir un contenu interdit.")),
    dict(kind='content', draw=s2, name='Les grandes familles', text=(
        "On connaît les grandes familles, sans entrer dans les recettes. "
        "Le jeu de rôle, qui prête au modèle un personnage. "
        "Le scénario fictif, qui habille la demande en histoire. "
        "Ou la demande découpée en morceaux anodins. "
        "Comme un enfant qui obtient par trois détours ce qu'on lui a refusé.")),
    dict(kind='content', draw=s3, name="Jailbreak ou injection de prompt", text=(
        "Ne confondez pas avec l'injection de prompt. "
        "Dans un jailbreak, c'est l'utilisateur lui-même qui attaque. "
        "Dans une injection, l'attaque vient d'un contenu tiers que l'assistant lit : "
        "une page web, un mail, un document. Les parades se recoupent, mais pas toutes.")),
    dict(kind='content', draw=s4, name='Le chat et la souris', text=(
        "Les modèles sont entraînés à refuser, mais aucun n'est infaillible. "
        "Les techniques évoluent, les défenses aussi : c'est le jeu du chat et de la souris. "
        "Une protection qui tient aujourd'hui peut céder demain. "
        "Partez donc du principe qu'un contournement finira par réussir.")),
    dict(kind='content', draw=s5, name='Ce que ça change côté produit', text=(
        "Côté produit, misez sur la défense en profondeur, plusieurs couches indépendantes. "
        "Des consignes claires. Des guardrails, des garde-fous, en entrée et en sortie. "
        "Des droits limités, pour qu'un contournement ait peu d'effet. "
        "Puis du red teaming régulier, des attaques simulées, et une surveillance des tentatives.")),
    dict(kind='content', draw=s6, name='Questions à poser au cadrage', text=(
        "Au cadrage, posez trois questions. "
        "Quel est le pire contenu que notre assistant pourrait produire ? "
        "Que se passe-t-il si un jailbreak réussit, avec ses droits actuels ? "
        "Et à quel rythme fait-on du red teaming ?")),
    dict(kind='end', draw=s7, text=(
        "À retenir : un jailbreak contourne les règles du modèle, et aucun modèle n'est à l'abri. "
        "Empilez les défenses, limitez les droits, testez et surveillez en continu. "
        "Prochaine capsule : la provenance et le tatouage, pour savoir d'où vient un contenu généré.")),
]

import sys as _sys  # noqa: E402
CAP = _sys.modules[__name__]
