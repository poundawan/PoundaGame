# Simulation v11 : arbres de progression des 6 classes (niveaux 1, 5, 10, 15, 20)
#
# Combat abstrait (sans grille), dans la lignée de sim10 : une mission de 3 combats
# (Chaos de pierres, champignonnière, Lumivore), 4 héros de classes différentes, chacun
# avec l'un des deux arbres types de sa classe (docs/arbres/<classe>.md).
# Seuls les nœuds de combat sont codés ; les aptitudes d'exploration n'ont aucun effet ici.
#
# Hypothèses (faute de bestiaire au-delà de la Lisière) :
#  - créatures de la profondeur d (0 Lisière … 3 Cœur) : attaque +2d, Défense +d,
#    dégâts +d crans de dé ; leurs PV sont multipliés par K, calé pour ~82 % de victoires
#    en moyenne à chaque niveau. K mesure donc la puissance du groupe.
#  - héros : +1 PV par niveau, +1 Éclat tous les 5, +1 Défense tous les 10 ; tous les 3 niveaux,
#    alternativement Maîtrise puis Instinct (Maîtrise 16 au plus). Pas d'équipement.
#  - entre deux combats : 2 tours de repos (+3 PV, +1 Éclat chacun).
#
# Usage : python3 tools/simulation/sim11.py [parties par niveau] [graine]
import random, sys, json, itertools

R = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
def d(n): return R.randint(1, n)
def roll(score):
    r = d(20); return r == 1 or (r != 20 and r <= score)
STEP = [4, 6, 8, 10, 12]
def up(die, n=1):
    """Monte un dé de n crans ; au-delà de d12, +2 par cran."""
    i = STEP.index(die) if die in STEP else 4
    j = i + n
    return (STEP[min(j, 4)], 2 * max(0, j - 4))
def dmg(die, n=0):
    dd, flat = up(die, n); return d(dd) + flat

# ---------------- classes ----------------
# pv, défense, maîtrise, éclats (réserve), rôle
BASE = {'rempart': (12, 3, 10, 4, 'melee'), 'tisseur': (9, 1, 11, 6, 'ranged'), 'lamesort': (10, 2, 12, 5, 'melee'),
        'pisteur': (9, 1, 12, 5, 'ranged'), 'elementaliste': (7, 0, 12, 7, 'ranged'), 'passeombre': (9, 2, 11, 5, 'mid')}
CLASSES = list(BASE)
TREES = {
 'rempart': {
  'spe': 'racine lis-a lis-ab lis-ca pen-a1 pen-a2 pen-c2 pen-b1 lis-b pro-a1 pro-a2 pro-c2 pro-b1 pro-b2 coe-a1 coe-a2 pou-a coe-c2 coe-b1',
  'mel': 'racine lis-b lis-bc lis-c pen-b1 pen-b2 pen-c1 pen-c2 lis-ca pro-b1 pro-b2 pro-c1 pro-c2 pro-a1 coe-b2 coe-c1 pou-b coe-b1 coe-a1'},
 'tisseur': {
  'spe': 'racine lis-a lis-ab lis-ca pen-a1 pen-a2 pen-b1 pen-c2 lis-b pro-a1 pro-a2 pro-c2 pro-b1 pro-c1 coe-a1 coe-a2 pou-a coe-c2 coe-b1',
  'mel': 'racine lis-b lis-bc lis-c pen-b2 pen-c1 pen-c2 pen-b1 lis-ca pro-b2 pro-c1 pro-c2 pro-b1 pro-a1 coe-c1 coe-b2 pou-c coe-c2 coe-b1'},
 'lamesort': {
  'spe': 'racine lis-a lis-ca lis-ab pen-a1 pen-a2 lis-b lis-c pen-b1 pen-c2 pro-a1 pro-a2 pro-b1 pro-c2 coe-a1 coe-a2 pou-a pen-b2 coe-c2',
  'mel': 'racine lis-b lis-bc lis-c pen-b2 pen-c1 lis-a lis-ab pen-b1 pen-c2 pro-b2 pro-c1 pro-b1 pro-c2 coe-b2 coe-b1 pou-b coe-c1 pen-a2'},
 'pisteur': {
  'spe': 'racine lis-a lis-ca lis-ab pen-a1 pen-a2 pen-b1 pen-c2 lis-b pro-a1 pro-a2 pro-b1 pro-c2 pen-b2 coe-a1 coe-a2 pou-a coe-b1 coe-c2',
  'mel': 'racine lis-b lis-c lis-bc pen-b1 pen-c1 pen-b2 pen-c2 lis-ca pro-b1 pro-c1 pro-c2 pro-b2 lis-ab coe-b1 coe-c1 pou-b coe-c2 coe-b2'},
 'elementaliste': {
  'spe': 'racine lis-a lis-ca lis-ab pen-a1 pen-a2 pen-c2 pen-b1 lis-c pro-a1 pro-a2 pro-b1 pro-c2 pro-c1 coe-a1 coe-a2 pou-a coe-c2 coe-b1',
  'mel': 'racine lis-b lis-c lis-bc pen-b1 pen-b2 pen-c2 pen-c1 lis-ab pro-b2 pro-b1 pro-c2 pro-c1 pen-a2 coe-b2 coe-c2 pou-b coe-c1 coe-a2'},
 'passeombre': {
  'spe': 'racine lis-a lis-ab lis-ca pen-a1 pen-a2 pen-b1 pen-c2 lis-c pro-a1 pro-a2 pro-c2 pro-b1 pro-c1 coe-a1 coe-a2 pou-a coe-c2 coe-b1',
  'mel': 'racine lis-b lis-c lis-bc pen-b2 pen-c1 pen-b1 pen-c2 lis-ca pro-b2 pro-c1 pro-b1 pro-c2 pro-a2 coe-b2 coe-c1 pou-b coe-c2 coe-b1'},
}
POWER_COST = {'rempart': 4, 'tisseur': 5, 'lamesort': 5, 'pisteur': 5, 'passeombre': 5, 'elementaliste': 6}
OPT = {}   # réglages de test (ex. {'mille_lames': 7})

class Hero:
    def __init__(s, cls, tree, L, drop=()):
        s.c = cls; s.tree = tree; s.L = L
        pv, df, m, e, s.role = BASE[cls]
        k = L // 3
        s.pv0 = pv + (L - 1); s.df0 = df + L // 10; s.m0 = min(16, m + (k + 1) // 2); s.e0 = e + L // 5
        s.n = set(TREES[cls][tree].split()[:max(0, L - 1)]) - set(drop)
        s.pv = s.pv0; s.e = s.e0; s.down = False
        s.potion = True; s.souffle = True
        s.dealt = 0; s.healed = 0; s.power_used = 0
    def has(s, *ids): return all(i in s.n for i in ids)
    def power(s):
        for p in ('pou-a', 'pou-b', 'pou-c'):
            if p in s.n: return p
        return None

# ---------------- créatures ----------------
# att, déf, pv (base 2 héros), dé, mouvement : 'm' marche, 'f' vole, 'r' distance, 'v' vesse, 'e' élite, 'b' boss
CRE = {'chenille': (9, 0, 3, 4, 'm'), 'phalene': (12, 1, 5, 4, 'f'), 'cracheur': (11, 2, 5, 4, 'r'),
       'vesse': (0, 0, 4, 6, 'v'), 'blaireau': (13, 3, 13, 8, 'e'), 'lumivore': (12, 3, 23, 6, 'b')}
class Cre:
    def __init__(s, k, depth, K, nh):
        att, df, pv, die, s.kind = CRE[k]
        s.k = k; s.att = att + 2 * depth if att else 0; s.df = df + depth; s.die = die; s.step = depth
        f = 0.5 if s.kind == 'b' else 0.25
        s.pv0 = max(1, round(pv * (1 + f * (nh - 2)) * K)); s.pv = s.pv0
        s.engaged = s.kind in 'rbv'      # les immobiles n'ont pas à approcher
        s.root = 0; s.stun = 0; s.attmod = []; s.dfmod = 0; s.dftemp = []; s.burn = 0
        s.taunt = None; s.blind = 0; s.gone = 0; s.dazed = False
    def alive(s): return s.pv > 0
    def D(s, rnd): return s.df - s.dfmod - sum(v for v, u in s.dftemp if u >= rnd)
    def walker(s): return s.kind in 'me'

class Game:
    def __init__(g, heroes, depth, K):
        g.H = heroes; g.depth = depth; g.K = K; g.rnd = 0
    def hs(g): return [h for h in g.H if not h.down]
    def foes(g, targetable=True):
        return [c for c in g.C if c.alive() and not (targetable and (c.gone >= g.rnd or (c.kind == 'b' and g.diving)))]

    # ----- dégâts aux créatures -----
    def hurt(g, h, c, n):
        if n <= 0 or not c.alive(): return False
        c.pv -= n; h.dealt += n
        if c.pv <= 0:
            if c.kind == 'v':
                for x in g.hs():
                    if x.role == 'melee' and R.random() < 0.5: g.hit_hero(x, d(6), None)
            if h.c == 'elementaliste' and h.has('lis-c') and not g.st[id(h)].get('echo'):
                g.st[id(h)]['echo'] = 1; h.e = min(h.e0, h.e + 1)
            return True
        return False
    def tohit(g, h, c, bonus=0):
        b = bonus + g.hero_hit_bonus(h, c)
        return roll(g.m(h) - c.D(g.rnd) + b)
    def m(g, h): return h.m0 - g.st[id(h)].get('malus', 0)
    def hero_hit_bonus(g, h, c):
        b = 0
        for p in g.H:   # Cible illuminée (Pisteur)
            if p.c == 'pisteur' and c in g.st[id(p)].get('lit', []): b = max(b, 2 if p.has('lis-b') else 1)
        if any(p.c == 'tisseur' and p.has('lis-bc') for p in g.H) and c.root >= g.rnd: b += 1
        fb = g.force.get(id(h))
        if fb: b += 2
        if g.ballet >= g.rnd: b += 0   # déjà compté par la Défense
        return b
    def dmg_bonus(g, h):
        fb = g.force.get(id(h)); return (fb[1] if fb else 0)
    def die_bonus(g, h):
        fb = g.force.get(id(h)); return (1 if fb and fb[2] else 0)
    def attack(g, h, c, die, bonus=0, steps=0, flat=0, auto=False):
        """Une attaque de héros : renvoie (touché, tué)."""
        if not c.alive(): return (False, False)
        if auto or g.tohit(h, c, bonus):
            n = dmg(die, steps + g.die_bonus(h)) + flat + g.dmg_bonus(h) + g.small_group
            return (True, g.hurt(h, c, n))
        return (False, False)

    # ----- dégâts aux héros -----
    def hit_hero(g, t, n, src):
        st = g.st[id(t)]
        if g.egide >= g.rnd and t is not g.egide_by and not t.down and t in g.egide_set:
            g.egide_by.pv -= 1; g.check_down(g.egide_by); return
        if t.c == 'elementaliste' and t.has('lis-ca') and not st.get('peau'): st['peau'] = 1; n -= 3
        if t.c == 'lamesort' and False: pass
        if n <= 0: return
        t.pv -= n
        g.check_down(t)
    def check_down(g, t):
        if t.pv > 0 or t.down: return
        if g.fortress.get(id(t), 0) >= g.rnd: t.pv = 1; return
        for p in g.hs():       # Armure salvatrice (Rempart), Dernier rempart (Lamesort)
            sp = g.st[id(p)]
            if p.c == 'rempart' and p.has('pro-a1') and not sp.get('salv') and id(t) in sp.get('armor', ()):
                sp['salv'] = 1; t.pv = 1; return
            if p.c == 'lamesort' and p.has('coe-b2') and not sp.get('dernier') and p is not t and p.pv > 6:
                sp['dernier'] = 1; p.pv -= (1 - t.pv); t.pv = 1; g.check_down(p); return
        if t.potion and t.pv > -4: t.potion = False; t.pv = max(1, t.pv + 6); return
        t.down = True

    def defense(g, t):
        st = g.st[id(t)]; b = t.df0
        for x in g.armor_on.get(id(t), []): b += 2
        if st.get('garde', 0) >= g.rnd: b += st.get('garde_v', 1)
        if st.get('garde_long'): b += 2
        if st.get('givre'): b += 2
        if st.get('dome_fils', 0) >= g.rnd: b += 2
        if st.get('avatar', 0) >= g.rnd: b += 2
        if any(p.c == 'rempart' and p.has('pro-a2') and not p.down and p is not t and id(t) in g.adj.get(id(p), ()) for p in g.H): b += 1
        if st.get('voile', 0) >= g.rnd: b += 3
        return b

    # ----- ciblage des créatures -----
    def target(g, c):
        hs = g.hs()
        if not hs: return None
        if c.taunt and not c.taunt[0].down and c.taunt[1] >= g.rnd: return c.taunt[0]
        if c.kind in 'fb' or (c.kind == 'e' and g.rnd % 2 == 0) or c.kind == 'r':
            return min(hs, key=lambda h: h.pv)
        front = [h for h in hs if h.role in ('melee', 'mid')] or hs
        rem = [h for h in front if h.c == 'rempart']
        if rem: return rem[0]
        return min(front, key=lambda h: h.pv)

    def creature_turn(g, c):
        if c.kind == 'v' or not c.alive() or c.gone >= g.rnd: return
        if c.kind == 'b' and g.diving: return
        if c.burn: g.hurt(g.burner, c, c.burn); c.burn = 0
        if not c.alive(): return
        if c.stun >= g.rnd: return
        moving = not c.engaged
        if c.walker() or c.kind == 'f':
            if c.dazed: c.dazed = False; c.engaged = False; return
            if c.root >= g.rnd:
                if not c.engaged: return
                if R.random() < 0.4: return      # la cible s'éloigne d'une case
            if moving and c.walker():
                if g.traps and g.spring_trap(c): return
                if g.blocks(c): return
            c.engaged = True
        t = g.target(c)
        if t is None: return
        # protections
        t = g.redirect(c, t)
        st = g.st[id(t)]
        if st.get('repli') == 'ready' and t.pv <= 0.5 * t.pv0: st['repli'] = 'used'; return
        att = c.att - sum(v for v, u in c.attmod if u >= g.rnd) - (3 if c.blind >= g.rnd else 0)
        if c.kind == 'r' and g.dome >= g.rnd: att -= 4
        if c.kind == 'r' and g.citadel >= g.rnd: att -= 4
        if c.walker() and g.citadel >= g.rnd and t is not g.citadel_by and R.random() < 0.5: return
        melee = c.kind in 'mef'
        if melee and st.get('riposte', 0) >= g.rnd: g.hurt(t, c, d(st.get('riposte_d', 4)))
        if melee and g.represailles(t, c): pass
        if not c.alive(): return
        if roll(att - g.defense(t)):
            if st.get('parry'): st['parry'] = 0; return
            for p in g.hs():
                sp = g.st[id(p)]
                if p.c == 'lamesort' and sp.get('parry_adj') and id(t) in g.adj.get(id(p), ()):
                    sp['parry_adj'] = 0; return
            n = dmg(c.die, c.step)
            if c.kind == 'r': st['malus'] = 2
            g.hit_hero(t, n, c)
        else:
            if melee and t.c == 'rempart' and t.has('pro-b2'):
                g.hurt(t, c, d(6) if st.get('riposte', 0) >= g.rnd else d(4))
            if melee and t.c == 'lamesort' and t.has('pen-a2'):
                if t.has('coe-a2'): g.hurt(t, c, d(8)); c.dazed = True
                else: g.hurt(t, c, d(4))

    def represailles(g, t, c):
        for p in g.hs():
            sp = g.st[id(p)]
            if p is not t and p.c == 'rempart' and p.has('coe-b2') and sp.get('riposte', 0) >= g.rnd and id(t) in g.adj.get(id(p), ()):
                g.hurt(p, c, d(sp.get('riposte_d', 4))); return True
        return False

    def redirect(g, c, t):
        for p in g.hs():
            if p is t: continue
            sp = g.st[id(p)]
            near = id(t) in g.adj.get(id(p), ())
            if p.c == 'rempart' and p.has('lis-a') and not sp.get('interpo') and t.pv <= 0.6 * t.pv0 and (near or (p.has('pen-a2') and R.random() < 0.8)):
                sp['interpo'] = 1; return p
            if p.c == 'lamesort' and p.has('pro-b2') and sp.get('interpo_r', 0) < g.rnd and near and p.pv > 0.5 * p.pv0:
                sp['interpo_r'] = g.rnd; return p
            if p.c == 'passeombre' and p.has('pro-b1') and not sp.get('gardienne') and t.pv <= 0.5 * t.pv0 and p.pv > 0.5 * p.pv0:
                sp['gardienne'] = 1; c.attmod.append((2, g.rnd)); return p
        if c.walker():   # Tenir la ligne (Lamesort), Mur vivant (Rempart)
            for p in g.hs():
                if p is t: continue
                if (p.c == 'lamesort' and p.has('pro-c1') or p.c == 'rempart' and p.has('coe-a2')) and R.random() < 0.3:
                    return p
        return t

    def spring_trap(g, c):
        tr = g.traps.pop(0)
        kind, owner = tr
        if R.random() > (0.95 if owner.has('lis-ca') else 0.85): return False
        if kind == 'runique':
            g.hurt(owner, c, d(8)); c.root = g.rnd + (1 if owner.has('lis-c') else 0); return True
        if kind == 'eclat':
            g.hurt(owner, c, d(6))
            for o in [x for x in g.foes() if x is not c][:1]: g.hurt(owner, o, d(6))
            return False
        if kind == 'aveugle':
            c.attmod.append((3, g.rnd + 1)); g.lit_new(owner, c); return False
        return False

    def blocks(g, c):
        """Murs, dômes : une créature qui marche ne peut pas atteindre sa cible."""
        if g.wall and c.walker() and c.kind != 'e':
            g.wall -= 1; return True
        if g.dome_closed >= g.rnd and c.walker() and R.random() < 0.5: return True
        return False

    def lit_new(g, p, c):
        st = g.st[id(p)]; L = st.setdefault('lit', [])
        L[:] = [x for x in L if x.alive()]
        cap = 2 if p.has('coe-b1') else 1
        if c not in L and len(L) < cap: L.append(c)

    # ---------------- un combat ----------------
    def fight(g, crs, boss=False):
        g.C = crs; g.rnd = 0; g.diving = False; g.phase2 = False; g.boss = boss
        g.st = {id(h): {'malus': 0, 'repli': 'ready' if h.has('pen-a2') and h.c == 'passeombre' else None} for h in g.H}
        g.force = {}; g.armor_on = {}; g.traps = []; g.wall = 0; g.dome = 0; g.dome_closed = 0
        g.egide = 0; g.egide_by = None; g.egide_set = []; g.fortress = {}; g.citadel = 0; g.citadel_by = None
        g.ballet = 0; g.burner = g.H[0]; g.extra = {}
        # voisinage : chaque héros a 1 à 2 alliés adjacents
        hs = g.H
        g.adj = {id(h): {id(x) for x in R.sample([x for x in hs if x is not h], min(2, len(hs) - 1))} for h in hs}
        for h in g.hs(): g.pre_fight(h)
        while g.hs() and g.foes(False):
            g.rnd += 1
            if g.rnd > 12: return False
            for h in g.H: g.st[id(h)]['echo'] = 0; g.st[id(h)]['surch'] = 0; g.st[id(h)]['econ'] = 0; g.st[id(h)]['grace'] = 0
            order = g.hs(); R.shuffle(order)
            for h in order:
                if h.down: continue
                h.e = min(h.e0, h.e + 1)
                acts = 2 + g.extra.pop(id(h), 0)
                if g.rnd == 1 and h.role == 'melee' and not g.st[id(h)].get('leger'): acts -= 1
                if g.rnd == 1 and h.role == 'mid': acts -= 1 if R.random() < 0.5 else 0
                g.st[id(h)]['acts'] = acts
                g.free_actions(h)
                while g.st[id(h)]['acts'] > 0 and not h.down:
                    g.st[id(h)]['acts'] -= 1
                    if not g.foes(): break
                    if not g.act(h): break
                g.st[id(h)]['malus'] = 0
                if not g.foes(False): break
            if boss:
                lb = [c for c in g.C if c.kind == 'b'][0]
                if g.diving: g.diving = False
                elif lb.alive() and lb.pv <= lb.pv0 / 2 and not g.phase2:
                    g.phase2 = True; g.diving = True
                    g.C += [Cre('cracheur', g.depth, g.K, len(g.H)), Cre('cracheur', g.depth, g.K, len(g.H))]
            for c in list(g.C): g.creature_turn(c)
            if not g.hs(): return False
        return bool(g.hs())

    def pre_fight(g, h):
        st = g.st[id(h)]
        if h.c == 'pisteur':
            if h.has('racine'):
                f = g.foes()
                if f: c = min(f, key=lambda c: c.pv); g.attack(h, c, g.bow_die(h), steps=0)
            n = (1 if h.has('lis-bc') else 0) + (2 if h.has('pro-c1') else 0)
            for _ in range(n): g.traps.append(('runique', h))
        if h.c == 'tisseur' and h.has('pro-c2'):
            f = [c for c in g.foes() if c.walker()]
            if f and not st.get('fils_used'): st['fils_used'] = 1; f[0].root = 1
        if h.c == 'elementaliste': st['coup_faible'] = h.has('pro-a2'); st['debord'] = h.has('coe-c1')

    def free_actions(g, h):
        st = g.st[id(h)]
        # pouvoirs « sans action »
        p = h.power()
        if p and not st.get('pow') and h.e >= POWER_COST[h.c]:
            if h.c == 'rempart' and (g.boss or len(g.foes()) >= 4) and g.rnd >= 1:
                st['pow'] = 1; h.e -= 4; h.power_used += 1; g.refund(h)
                if p == 'pou-a': g.egide = g.rnd + 1; g.egide_by = h; g.egide_set = [x for x in g.hs() if x is not h]
                if p == 'pou-b':
                    for c in g.foes(): c.taunt = (h, g.rnd + 2)
                    st['riposte'] = g.rnd + 2; st['riposte_d'] = 6 if h.has('lis-b') else 4; g.fortress[id(h)] = g.rnd + 2
                if p == 'pou-c': g.citadel = g.rnd + 2; g.citadel_by = h
            if h.c == 'pisteur' and p == 'pou-b' and st.get('lit') and (g.boss or len(g.foes()) >= 3):
                st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
                for x in g.hs(): g.extra[id(x)] = g.extra.get(id(x), 0) + 1; g.st[id(x)]['hallali'] = g.rnd + 1
                st['acts'] += 1
            if h.c == 'elementaliste' and p == 'pou-c' and (g.boss or len(g.foes()) >= 3):
                st['pow'] = 1; h.e -= 6; h.power_used += 1; g.refund(h); st['avatar'] = g.rnd + 2
        if h.c == 'elementaliste' and st.get('debord') and h.e <= 1: st['debord'] = False; h.e = min(h.e0, h.e + 3)
        if h.c == 'rempart' and h.has('coe-b1') and st.get('defi', 0) < g.rnd and h.e >= 1 and g.foes():
            g.defi(h); h.e -= 1
        if h.c == 'pisteur' and h.has('coe-c1') and h.e >= 2 and any(c.walker() and not c.engaged for c in g.foes()):
            h.e -= 1; g.traps.append(('runique', h))
        # potions
        if h.souffle and h.e == 0 and g.boss: h.souffle = False; h.e = h.e0

    # ---------------- choix d'action ----------------
    def act(g, h):
        if h.e <= 0: return False
        return getattr(g, 'act_' + h.c)(h)

    def weakest(g): return min(g.foes(), key=lambda c: c.pv)
    def biggest(g):
        f = g.foes(); b = [c for c in f if c.kind in 'be']
        return (b or f)[0] if (b or f) else None
    def hurt_ally(g, frac=0.5):
        x = [a for a in g.hs() if a.pv <= frac * a.pv0]
        return min(x, key=lambda a: a.pv / a.pv0) if x else None
    def multi(g, n): return sorted(g.foes(), key=lambda c: c.pv)[:n]

    # ---- Rempart ----
    def defi(g, h):
        g.st[id(h)]['defi'] = g.rnd
        for c in g.foes():
            if c.kind in 'mfe' or (c.kind == 'r' and (h.has('pro-b1') or R.random() < 0.6)) or (c.kind == 'b' and h.has('pro-b1') and R.random() < 0.5):
                c.taunt = (h, g.rnd + 1)
    def act_rempart(g, h):
        st = g.st[id(h)]; f = g.foes()
        walkers = [c for c in f if c.kind in 'mfe']
        if h.has('racine') and st.get('defi', 0) < g.rnd and (len(walkers) >= 2 or g.boss) and h.pv > 0.35 * h.pv0:
            h.e -= 1; g.defi(h); return True
        arm = st.setdefault('armor', [])
        cap = 2 if h.has('coe-a1') else 1
        if len(arm) < cap:
            cand = [x for x in g.hs() if id(x) not in arm and (x is h or h.has('pen-a1') or id(x) in g.adj[id(h)])]
            if cand:
                t = h if (h in cand and h.has('racine')) else min(cand, key=lambda x: x.pv0)
                h.e -= 1; arm.append(id(t)); g.armor_on.setdefault(id(t), []).append(h); return True
        if h.has('lis-c') and not g.wall and len(walkers) >= 2 and h.e >= (1 if h.has('pen-c1') else 2) and g.rnd <= 2:
            h.e -= 1 if h.has('pen-c1') else 2; g.wall = 2; return True
        if h.has('coe-c1') and h.e >= 1 and not st.get('prison_r') and any(c.kind == 'e' for c in f):
            h.e -= 1 if h.has('pen-c1') else 2; st['prison_r'] = 1
            c = [c for c in f if c.kind == 'e'][0]; c.stun = g.rnd + 1; c.gone = g.rnd + 1; return True
        if h.has('pen-c2') and h.e >= 2 and any(c.kind == 'r' or c.kind == 'b' for c in f) and g.dome < g.rnd:
            h.e -= 2; g.dome = g.rnd + (1 if h.has('coe-c2') else 0)
            if h.has('pro-c2'): g.dome_closed = g.dome
            return True
        if h.has('pen-b1') and h.e >= 1 and st.get('appel', 0) < g.rnd:
            r = [c for c in f if c.kind == 'r']
            if r and g.roll_hit(h, r[0]): r[0].taunt = (h, g.rnd + 1); st['appel'] = g.rnd; h.e -= 1; return True
        if st.get('riposte', 0) < g.rnd and sum(1 for c in walkers if c.taunt and c.taunt[0] is h) >= 1:
            h.e -= 1; st['riposte'] = g.rnd + (1 if h.has('pen-b2') else 0); st['riposte_d'] = 6 if h.has('lis-b') else 4; return True
        h.e -= 1; g.attack(h, g.weakest(), 6); return True
    def roll_hit(g, h, c): return g.tohit(h, c)

    # ---- Tisseur ----
    def act_tisseur(g, h):
        st = g.st[id(h)]; f = g.foes()
        hd = 8 if h.has('pen-a1') else 6
        p = h.power()
        if p and not st.get('pow') and h.e >= 5:
            if p == 'pou-a' and sum(1 for a in g.hs() if a.pv <= 0.5 * a.pv0) >= 2:
                st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
                for a in g.hs(): g.heal(h, a, d(6) + d(6) + d(6))
                return True
            if p == 'pou-b' and (g.boss or len(f) >= 4):
                st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
                for a in g.hs():
                    if a is not h: g.extra[id(a)] = g.extra.get(id(a), 0) + 1
                return True
            if p == 'pou-c' and (g.boss or len(f) >= 3):
                st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
                for c in f:
                    if c.kind == 'b' and roll(c.att - 3): continue
                    c.stun = g.rnd + (1 if h.has('coe-c1') else 0) + 1
                return True
        if h.has('coe-a1') and h.e >= 2 and sum(1 for a in g.hs() if a.pv <= 0.6 * a.pv0) >= 2:
            h.e -= 2
            for a in R.sample(g.hs(), min(3, len(g.hs()))): g.heal(h, a, d(8))
            return True
        a = g.hurt_ally(0.5)
        if a:
            h.e -= 1; g.heal(h, a, d(hd))
            if h.has('pro-a1'):
                o = [x for x in g.hs() if x is not a and x.pv < x.pv0]
                if o: g.heal(h, min(o, key=lambda x: x.pv), d(4))
            if h.has('racine') and not st.get('partage'):
                o = [x for x in g.hs() if x is not a and x.pv < x.pv0]
                if o: st['partage'] = 1; g.heal(h, min(o, key=lambda x: x.pv), d(hd))
            return True
        # Lien de force (soutien long)
        nf = 2 if h.has('pro-b2') else 1
        mine = [k for k, v in g.force.items() if v[0] is h]
        if len(mine) < nf:
            cand = [x for x in g.hs() if x is not h and id(x) not in g.force]
            if cand:
                t = max(cand, key=lambda x: {'lamesort': 5, 'elementaliste': 4, 'pisteur': 4, 'passeombre': 3}.get(x.c, 1))
                h.e -= 1; g.force[id(t)] = (h, 1 if h.has('pen-b2') else 0, h.has('coe-b2'))
                if h.has('racine') and not st.get('partage'):
                    o = [x for x in cand if x is not t]
                    if o: st['partage'] = 1; g.force[id(o[0])] = (h, 1 if h.has('pen-b2') else 0, h.has('coe-b2'))
                return True
        if h.has('coe-b1') and h.e >= 2 and (g.boss or len([c for c in f if c.kind in 'efb']) >= 1) and st.get('domef', 0) < g.rnd:
            h.e -= 2; st['domef'] = g.rnd + 1
            for a in R.sample(g.hs(), min(3, len(g.hs()))): g.st[id(a)]['dome_fils'] = g.rnd + 1
            return True
        if h.has('lis-b') and h.has('pro-b1') and not st.get('garde_cast'):
            t = min(g.hs(), key=lambda x: x.pv0); st['garde_cast'] = 1; h.e -= 1; g.st[id(t)]['garde_long'] = 1; return True
        if g.rnd == 1 and st.get('leger') is None:
            mel = [x for x in g.hs() if x.role == 'melee']
            st['leger'] = 0
            if mel: h.e -= 1; g.st[id(mel[0])]['leger'] = 1; return True
        if h.has('pro-c1') and h.e >= 2 and len([c for c in f if c.walker()]) >= 2:
            h.e -= 2
            for c in [c for c in f if c.walker()][:2]:
                if g.tohit(h, c): g.bind(h, c)
            return True
        if h.has('lis-c'):
            w = [c for c in f if c.walker() and c.root < g.rnd and c.kind == 'e'] or [c for c in f if c.walker() and c.root < g.rnd and not c.engaged]
            if w and h.e >= 2:
                h.e -= 1
                if g.tohit(h, w[0]): g.bind(h, w[0])
                return True
        if h.has('pen-c2'):
            h.e -= 1; c = g.weakest()
            hit, _ = g.attack(h, c, 8 if h.has('coe-c2') else 6)
            if hit and h.has('coe-c2'):
                a = g.hurt_ally(0.9)
                if a: g.heal(h, a, 3)
            return True
        h.e -= 1; c = g.weakest(); hit, _ = g.attack(h, c, hd)
        if hit and h.has('lis-ca'):
            a = g.hurt_ally(0.95)
            if a: g.heal(h, a, 1)
        return True
    def bind(g, h, c):
        c.root = g.rnd + (1 if h.has('coe-c1') else 0) + 1
        if h.has('pen-c1'): c.attmod.append((2, g.rnd + 1))
    def heal(g, h, a, n):
        n = min(n, a.pv0 - a.pv); a.pv += n; h.healed += n

    # ---- Lamesort ----
    def act_lamesort(g, h):
        st = g.st[id(h)]; f = g.foes()
        p = h.power()
        flux = 1 if h.has('racine') and st.get('form') else 0
        if p and not st.get('pow') and h.e >= 5 and (g.boss or len(f) >= 3):
            st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
            if p == 'pou-a':
                for _ in range(OPT.get('mille_lames', 6)):
                    fo = g.foes()
                    if not fo: break
                    g.attack(h, min(fo, key=lambda c: c.pv), 8)
            elif p == 'pou-b':
                t = g.biggest(); g.attack(h, t, 12, flat=d(12))
                for c in [c for c in g.foes() if c is not t][:2]: g.attack(h, c, 8); c.dazed = True
                if t.alive(): t.dazed = True
            else:
                for c in g.multi(min(3, len(f))): g.attack(h, c, 10, flat=d(10), auto=True)
            return True
        if h.has('pro-a2') and not st.get('parry') and (g.boss or any(c.kind == 'e' for c in f)) and st.get('bouclier', 0) < g.rnd:
            h.e -= 1; st['parry'] = 1; st['parry_adj'] = 1; st['bouclier'] = g.rnd; return True
        many = len(f) >= 3
        if h.has('coe-a1') and h.e >= 2 and len(f) >= 2:
            h.e -= 2
            for c in g.multi(3): g.attack(h, c, 8, flat=flux)
            st['form'] = 'lame'; return True
        if h.has('coe-b1') and h.e >= 2 and many:
            h.e -= 2
            for c in g.multi(3):
                hit, _ = g.attack(h, c, 6)
                if hit and c.walker(): c.root = g.rnd + 1; c.engaged = False
            st['form'] = 'marteau'; return True
        if h.has('pro-c2') and h.e >= 2 and many:
            h.e -= 2
            for c in g.multi(3): g.attack(h, c, 6)
            st['form'] = 'lance'; return True
        if h.has('pen-b2') and many and h.e >= 2:
            h.e -= 1
            for c in [c for c in f if c.walker() and c.engaged][:2]:
                hit, _ = g.attack(h, c, 4)
                if hit: c.engaged = False
            st['form'] = 'marteau'; return True
        # Marteau sur l'élite / créature dangereuse non sonnée
        tgt = [c for c in f if c.kind == 'e' and not c.dazed] or [c for c in f if c.walker() and c.att >= 12 and not c.dazed]
        if tgt and st.get('form') != 'marteau':
            c = tgt[0]; h.e -= 1
            hit, kill = g.attack(h, c, 6, flat=(d(4) if h.has('lis-b') and R.random() < 0.4 else 0) + (flux if st.get('form') else 0))
            if hit and not kill:
                c.dazed = True; st['enclume'] = c if h.has('lis-ab') else None
                if h.has('pro-b1'): c.dfmod = min(2, c.dfmod + 1)
            st['form'] = 'marteau'; return True
        bonus = 2 if st.get('enclume') is not None and st.get('enclume') in f else 0
        if h.has('lis-a') and h.e >= 2:
            h.e -= 2
            for _ in range(2):
                fo = g.foes()
                if not fo: break
                c = st.get('enclume') if st.get('enclume') in fo else min(fo, key=lambda c: c.pv)
                g.attack(h, c, 8, bonus=bonus, flat=(flux if st.get('form') != 'lame' else 0))
            st['form'] = 'lame'; return True
        if len(f) >= 2 and st.get('form') == 'lame':
            h.e -= 1
            for c in g.multi(2) if R.random() < 0.6 else g.multi(1): g.attack(h, c, 6, flat=flux)
            st['form'] = 'lance'; return True
        h.e -= 1; c = min(f, key=lambda c: c.pv)
        g.attack(h, c, 8, bonus=bonus, flat=(flux if st.get('form') not in (None, 'lame') else 0)); st['form'] = 'lame'
        return True

    # ---- Pisteur ----
    def bow_die(g, h):
        die = 8 if h.has('lis-a') else 6
        if h.has('pen-a1'): die = up(die)[0]
        return die
    def act_pisteur(g, h):
        st = g.st[id(h)]; f = g.foes()
        lit = [c for c in st.setdefault('lit', []) if c.alive()]; st['lit'] = lit
        if not lit and h.has('pen-b1') and st.get('had_lit') and g.biggest():
            g.lit_new(h, g.biggest()); lit = st['lit']
        p = h.power()
        if p in ('pou-a', 'pou-c') and not st.get('pow') and h.e >= 5 and (g.boss or len(f) >= 3):
            st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
            tg = f if p == 'pou-a' else g.multi(3)
            for c in tg:
                hit, _ = g.attack(h, c, 8, flat=d(8))
                if p == 'pou-c' and c.alive() and c.walker(): c.root = g.rnd + 2
            return True
        cap = 2 if h.has('coe-b1') else 1
        if len(lit) < cap and (g.boss or any(c.kind in 'eb' for c in f) or len(lit) == 0 and h.has('lis-b')):
            c = [x for x in f if x not in lit and x.kind in 'eb'] or [x for x in f if x not in lit and x.kind != 'v']
            if c:
                h.e -= 1; g.lit_new(h, max(c, key=lambda x: x.pv)); st['had_lit'] = 1; return True
        walkers_free = [c for c in f if c.walker() and not c.engaged]
        if walkers_free and len(g.traps) < 2 and g.rnd <= 2:
            h.e -= 1
            kinds = ['runique'] + (['runique'] if h.has('pen-c1') else [])
            if h.has('pro-c2') and h.e >= 1 and R.random() < 0.5: kinds = ['aveugle']
            elif h.has('pen-c2') and len(f) >= 3 and R.random() < 0.5: kinds = ['eclat']
            for k in kinds: g.traps.append((k, h))
            return True
        if h.has('coe-c2') and h.e >= 3 and any(c.kind == 'e' and c.stun < g.rnd for c in f):
            h.e -= 2; [c for c in f if c.kind == 'e'][0].stun = g.rnd + 1; return True
        if h.has('pro-a2') and h.e >= 2 and len(f) >= 3:
            h.e -= 2; n = 3 if h.has('coe-a2') else 2; die = 8 if h.has('coe-a2') else 6
            for c in g.multi(n): g.attack(h, c, die, auto=False)
            return True
        if h.has('pen-a2') and h.e >= 2 and len(f) >= 2 and R.random() < 0.6:
            h.e -= 2
            for c in g.multi(2): g.attack(h, c, 8)
            return True
        if h.has('pro-a1'):
            cost = 1 if h.has('coe-a1') else 2
            big = [c for c in f if c.kind in 'eb' or c.pv > 8]
            if big and h.e >= cost:
                h.e -= cost; c = big[0]
                g.attack(h, c, 12, bonus=2, flat=(d(4) if h.has('coe-a1') else 0)); return True
        h.e -= 1
        tgt = [c for c in f if c in lit] or [min(f, key=lambda c: c.pv)]
        g.attack(h, tgt[0], g.bow_die(h)); return True

    # ---- Élémentaliste ----
    def el_pay(g, h, cost):
        st = g.st[id(h)]
        if st.get('avatar', 0) >= g.rnd: cost = max(1, cost - 1)
        if h.has('pen-c1') and cost >= 2 and not st.get('econ'): st['econ'] = 1; cost -= 1
        return cost
    def el_surch(g, h, cost):
        st = g.st[id(h)]
        if not h.has('racine') or st.get('surch'): return 0, 0
        if st.get('avatar', 0) >= g.rnd: st['surch'] = 1; return 1, 0
        if h.e - cost >= 2: st['surch'] = 1; return 1, 1
        return 0, 0
    def act_elementaliste(g, h):
        st = g.st[id(h)]; f = g.foes()
        p = h.power()
        if p in ('pou-a', 'pou-b') and not st.get('pow') and h.e >= 6 and (g.boss or len(f) >= 3):
            st['pow'] = 1; h.e -= 6; h.power_used += 1; g.refund(h)
            if p == 'pou-a':
                t = g.biggest(); g.hurt(h, t, sum(d(12) for _ in range(5)))
            else:
                for c in g.multi(4): g.hurt(h, c, d(8) + d(8))
            return True
        single_bonus = 0
        if h.has('pen-a2'): single_bonus = 2 if R.random() < 0.6 else 1
        auto_zone = h.has('coe-b2')
        opts = []
        # (valeur estimée, coût, fonction)
        n = len(f)
        def zone(die, k, cost):
            def run(st_, s):
                for c in g.multi(k + (1 if auto_zone else 0)): g.attack(h, c, die, steps=s, auto=auto_zone)
            return (k * 0.6 * (die / 2 + .5), cost, run)
        if h.has('coe-b1') and n >= 3: opts.append(zone(8, min(n, 6), 5))
        if h.has('pro-b2') and n >= 3: opts.append(zone(10, 3, 4))
        if h.has('pen-b2') and n >= 2: opts.append(zone(6, min(3, n), 2))
        elif n >= 2: opts.append(zone(4, 2, 1))
        # foudre
        if h.has('pen-b1'): k, die, cost = 5, 6, 2
        elif h.has('lis-b'): k, die, cost = 3, 4, 1
        else: k, die, cost = 2, 4, 1
        if n >= 2:
            def chain(st_, s, k=k, die=die):
                tg = g.multi(min(k, n)); first = True
                for c in tg: g.attack(h, c, die, steps=s, auto=(h.has('pro-b1') and not first)); first = False
            opts.append((min(k, n) * 0.65 * (die / 2 + .5), cost, chain))
        # cible unique
        def single(die, cost, flat=None, burn=0, extra=None):
            def run(st_, s):
                t = g.biggest() if die >= 10 else g.weakest()
                auto = False; mult = 1
                if st.get('coup_faible') and t.kind in 'eb': st['coup_faible'] = False; auto = True; mult = 2
                if auto:
                    nn = (dmg(die, s) + (flat() if flat else 0)) * mult; g.hurt(h, t, nn); hit, kill = True, not t.alive()
                else:
                    hit, kill = g.attack(h, t, die, bonus=single_bonus, steps=s, flat=(flat() if flat else 0))
                if hit and burn and t.alive(): t.burn = max(t.burn, d(burn)); g.burner = h
                if hit and extra and t.alive(): extra(t)
                if kill and h.has('coe-a2') and not st.get('grace') and g.foes():
                    st['grace'] = 1; t2 = g.weakest(); g.attack(h, t2, die, bonus=single_bonus, flat=(flat() if flat else 0))
            return ((die / 2 + .5 + (3.5 if flat else 0)) * 0.65, cost, run)
        if h.has('pen-a1'):
            opts.append(single(12, 2 if h.has('coe-a1') else 3, flat=lambda: d(6), burn=(6 if h.has('coe-a1') else 0)))
        if h.has('pro-a1'): opts.append(single(12, 2, burn=4))
        else: opts.append(single(8 if h.has('lis-a') else 6, 1))
        if h.has('pro-c2'):
            def freeze(t):
                if t.kind != 'b': t.stun = g.rnd + 1 if t.walker() else t.stun
            opts.append(single(10, 2, extra=freeze))
        if h.has('coe-c2') and not st.get('givre_cast') and h.e >= 3:
            def armor(st_, s):
                st['givre_cast'] = 1; st['givre'] = 1
                a = [x for x in g.hs() if x is not h]
                if a: g.st[id(min(a, key=lambda x: x.pv0))]['givre'] = 1
            opts.append((6, 2, armor))
        best = None
        for val, cost, run in opts:
            cost2 = g.el_pay(h, cost)
            if cost2 > h.e: continue
            score = val / cost2 if h.e < h.e0 else val
            if best is None or score > best[0]: best = (score, cost2, run)
        if best is None: return False
        _, cost, run = best
        steps, extra = g.el_surch(h, cost)
        h.e -= cost + extra
        run(st, steps)
        return True

    # ---- Passe-Ombre ----
    def act_passeombre(g, h):
        st = g.st[id(h)]; f = g.foes()
        p = h.power()
        lame = 10 if h.has('coe-c1') else 8 if h.has('lis-c') else 6
        tapie = 2 if h.has('pen-c2') and R.random() < 0.6 else 0
        if g.eclipse_by(h) and h.has('pen-c2'): tapie = 2
        if p and not st.get('pow') and h.e >= 5 and (g.boss or len(f) >= 3):
            st['pow'] = 1; h.e -= 5; h.power_used += 1; g.refund(h)
            if p == 'pou-a':
                for _ in range(4):
                    fo = g.foes()
                    if not fo: break
                    if h.has('pro-a1'):
                        for c in fo[:1]: g.hurt(h, c, d(4))
                    fo = g.foes()
                    if fo: g.attack(h, min(fo, key=lambda c: c.pv), lame, bonus=(2 if h.has('pen-a1') else 0) + tapie, flat=(1 if h.has('pen-a1') else 0))
            elif p == 'pou-b':
                g.ballet = g.rnd + 1
                for c in f:
                    if c.kind != 'b': c.dftemp.append((2, g.rnd + 1)); c.engaged = False if c.walker() else c.engaged
            else:
                st['eclipse'] = g.rnd + 1
            return True
        if st.get('eclipse', 0) >= g.rnd:
            h.e -= 1
            for c in g.multi(3): g.attack(h, c, lame, bonus=2 if h.has('pen-c2') else 0)
            return True
        # sauvetage : Échange d'ombres sur un allié en danger
        a = g.hurt_ally(0.4)
        if a and a is not h and h.pv > 0.6 * h.pv0 and st.get('swap', 0) < g.rnd:
            h.e -= 1; st['swap'] = g.rnd
            for c in f:
                if c.taunt is None and c.walker(): c.taunt = (h, g.rnd)
            if h.has('pro-b2'):
                w = [c for c in f if c.walker()]
                if w: w[0].dazed = True
            return True
        if h.has('pro-a2') and (g.boss or any(c.kind == 'e' for c in f)) and st.get('voile_c', 0) < g.rnd and h.pv <= 0.7 * h.pv0:
            h.e -= 1; st['voile_c'] = g.rnd; st['voile'] = g.rnd + 1
            adj = [x for x in g.hs() if id(x) in g.adj[id(h)]]
            if adj: g.st[id(adj[0])]['voile'] = g.rnd + 1
            return True
        if h.has('coe-b2') and h.e >= 2 and any(c.kind == 'e' for c in f) and not st.get('prison'):
            c = [c for c in f if c.kind == 'e'][0]; h.e -= 2; st['prison'] = 1
            if g.tohit(h, c): c.gone = g.rnd + 1; c.stun = g.rnd + 1
            return True
        if h.has('pro-c2') and h.e >= 2 and len(f) >= 3:
            h.e -= 2; k = 3 if h.has('coe-c2') else 2
            for c in g.multi(k): g.attack(h, c, 8 if h.has('coe-c2') else 6)
            return True
        moved = False; bonus = tapie
        if h.has('lis-b') and st.get('pull', 0) < g.rnd and h.e >= 2 and (h.has('lis-bc') or h.has('pro-b2') or h.has('pro-c1')):
            r = [c for c in f if c.kind in 'rme' and c.kind != 'b']
            if r:
                c = max(r, key=lambda c: c.att); h.e -= 1; st['pull'] = g.rnd
                if g.tohit(h, c):
                    st['moved'] = c
                    if h.has('pro-b2'): c.dazed = True
                    if h.has('pen-b2') and R.random() < 0.4: g.hurt(h, c, d(4))
                return True
        if st.get('pas', 0) < g.rnd and h.has('pen-a1') and h.e >= 2:
            h.e -= 1; st['pas'] = g.rnd; st['flash'] = 1
            if h.has('pro-a1'):
                for c in g.multi(1 + (1 if R.random() < 0.5 else 0)): g.hurt(h, c, d(4))
            return True
        tgt = st.get('moved') if st.get('moved') in f else None
        if tgt is not None and h.has('lis-bc'): bonus += 2
        steps = 0
        if h.has('pen-c1') and h.e >= 2 and len(f) >= 2:
            h.e -= 2; die = 8 if h.has('coe-c1') else 6
            for c in g.multi(2):
                s2 = 1 if h.has('pro-c1') and (c is tgt or c.pv <= c.pv0 / 2) else 0
                g.po_blade(h, c, die, bonus + s2, s2)
            st['moved'] = None; return True
        h.e -= 1
        c = tgt or min(f, key=lambda c: c.pv)
        s2 = 1 if h.has('pro-c1') and (c is tgt or c.pv <= c.pv0 / 2) else 0
        g.po_blade(h, c, lame, bonus + s2, s2)
        st['moved'] = None
        return True
    def po_blade(g, h, c, die, bonus, steps):
        st = g.st[id(h)]; flat = 0
        if st.get('flash'): bonus += 2; flat = 1; st['flash'] = 0
        hit, kill = g.attack(h, c, die, bonus=bonus, steps=steps, flat=flat)
        if kill and h.has('coe-a1') and st.get('chain', 0) < g.rnd:
            st['chain'] = g.rnd; st['flash'] = 1 if h.has('pen-a1') else 0
            if h.has('pro-a1'):
                for o in g.multi(1): g.hurt(h, o, d(4))
    def refund(g, h):
        if getattr(h, 'free_power', False): h.e = min(h.e0, h.e + POWER_COST[h.c])
    def eclipse_by(g, h): return g.st[id(h)].get('eclipse', 0) >= g.rnd

# ---------------- mission ----------------
def mission(heroes, depth, K):
    g = Game(heroes, depth, K); n = len(heroes)
    g.small_group = 1 if n == 2 else 0
    fights = [
        (['chenille'] * 5 + ['phalene'], False),
        (['cracheur', 'cracheur', 'vesse', 'blaireau'], False),
        (['lumivore'], True)]
    for crs, boss in fights:
        C = [Cre(k, depth, K, n) for k in crs]
        if not g.fight(C, boss): return False, g
        for _ in range(2):
            for h in g.hs(): h.pv = min(h.pv0, h.pv + 3); h.e = min(h.e0, h.e + 1)
    return True, g

DEPTH = {1: 0, 5: 0, 10: 1, 15: 2, 20: 3}
def group(L, cls_list=None, tree=None, drop=None):
    cl = cls_list or R.sample(CLASSES, 4)
    return [Hero(c, tree or R.choice(['spe', 'mel']), L, drop=(drop.get(c, ()) if drop else ())) for c in cl]

def run(L, K, N, drop=None, opt=None):
    global OPT
    OPT = opt or {}
    res = []
    for _ in range(N):
        H = group(L, drop=drop)
        win, g = mission(H, DEPTH[L], K)
        res.append((win, [(h.c, h.tree, h.dealt, h.healed, h.power_used, h.down) for h in H]))
    return res

def winrate(res): return sum(r[0] for r in res) / len(res)

def calibrate(L, target=0.82, N=900):
    lo, hi = 0.3, 12.0
    for _ in range(9):
        mid = (lo * hi) ** 0.5
        w = winrate(run(L, mid, N))
        if w > target: lo = mid
        else: hi = mid
    return (lo * hi) ** 0.5

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    out = {}
    for L in (1, 5, 10, 15, 20):
        K = calibrate(L)
        res = run(L, K, N)
        w = winrate(res)
        by = {}
        for win, hs in res:
            for c, t, dealt, healed, pw, down in hs:
                b = by.setdefault((c, t), [0, 0, 0, 0, 0, 0]); b[0] += 1; b[1] += win; b[2] += dealt; b[3] += healed; b[4] += pw; b[5] += down
        rows = {f'{c}/{t}': {'parties': b[0], 'victoire': round(b[1] / b[0], 3), 'degats': round(b[2] / b[0], 1),
                              'soins': round(b[3] / b[0], 1), 'pouvoir': round(b[4] / b[0], 2), 'a_terre': round(b[5] / b[0], 2)}
                for (c, t), b in sorted(by.items())}
        out[L] = {'K': round(K, 2), 'victoire': round(w, 3), 'classes': rows}
        print(f'== niveau {L} (profondeur {DEPTH[L]}) : K = {K:.2f}, victoire {w:.1%}')
        for k, v in rows.items():
            print(f"   {k:22s} {v['victoire']:.1%}  dégâts {v['degats']:6.1f}  soins {v['soins']:5.1f}  pouvoir {v['pouvoir']:.2f}  à terre {v['a_terre']:.2f}")
        sys.stdout.flush()
    json.dump(out, open('sim11_resultats.json', 'w'), ensure_ascii=False, indent=1)
