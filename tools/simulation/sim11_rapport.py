# Rapport des simulations v11 (arbres de progression)
# Usage : python3 tools/simulation/sim11_rapport.py [parties par cas]
import sys, json, random
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import sim11 as S

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
LEVELS = (1, 5, 10, 15, 20)
out = {'N': N, 'niveaux': {}}

def forced(L, K, c, tree, N, drop=None, opt=None, depth=None):
    """Groupes de 4 : la classe c (arbre imposé) + 3 autres classes au hasard, arbres au hasard."""
    S.OPT = opt or {}
    w = 0; dealt = 0; healed = 0; pw = 0; down = 0
    for _ in range(N):
        others = S.R.sample([x for x in S.CLASSES if x != c], 3)
        H = [S.Hero(c, tree, L, drop=(drop or ()))] + [S.Hero(o, S.R.choice(['spe', 'mel']), L) for o in others]
        win, g = S.mission(H, S.DEPTH[L] if depth is None else depth, K)
        w += win; dealt += H[0].dealt; healed += H[0].healed; pw += H[0].power_used; down += H[0].down
    S.OPT = {}
    return {'victoire': round(w / N, 3), 'degats': round(dealt / N, 1), 'soins': round(healed / N, 1),
            'pouvoir': round(pw / N, 2), 'a_terre': round(down / N, 2)}

def calibrate_depth0(L, target=0.82, n=900):
    lo, hi = 0.3, 12.0
    for _ in range(9):
        mid = (lo * hi) ** 0.5
        w = 0
        for _ in range(n):
            win, _g = S.mission(S.group(L), 0, mid); w += win
        if w / n > target: lo = mid
        else: hi = mid
    return (lo * hi) ** 0.5

for L in LEVELS:
    K = S.calibrate(L)
    K0 = calibrate_depth0(L)
    rows = {}
    for c in S.CLASSES:
        for t in ('spe', 'mel'):
            rows[f'{c}/{t}'] = forced(L, K, c, t, N)
    mean = sum(r['victoire'] for r in rows.values()) / len(rows)
    out['niveaux'][L] = {'K': round(K, 2), 'K_lisiere': round(K0, 2), 'moyenne': round(mean, 3), 'classes': rows}
    print(f'== niveau {L} : K = {K:.2f} (profondeur {S.DEPTH[L]}) · K en Lisière = {K0:.2f} · moyenne {mean:.1%}')
    for k, r in rows.items():
        flag = '  <<< +' if r['victoire'] - mean > 0.05 else ('  >>> −' if mean - r['victoire'] > 0.05 else '')
        print(f"   {k:22s} {r['victoire']:.1%} ({(r['victoire']-mean)*100:+.1f})  dégâts {r['degats']:6.1f}  soins {r['soins']:5.1f}  pouvoir {r['pouvoir']:.2f}  à terre {r['a_terre']:.2f}{flag}")
    sys.stdout.flush()

# Valeur des pouvoirs au niveau 20 : même classe, avec et sans son pouvoir
L = 20; K = out['niveaux'][20]['K']
out['pouvoirs'] = {}
print('== Pouvoirs au niveau 20 : victoire avec / sans le pouvoir')
for c in S.CLASSES:
    for t in ('spe', 'mel'):
        p = [x for x in S.TREES[c][t].split() if x.startswith('pou')][0]
        a = forced(L, K, c, t, N); b = forced(L, K, c, t, N, drop=(p,))
        out['pouvoirs'][f'{c}/{t}/{p}'] = {'avec': a['victoire'], 'sans': b['victoire'], 'utilise': a['pouvoir']}
        print(f"   {c:14s} {t} {p}: {a['victoire']:.1%} / {b['victoire']:.1%}  (écart {(a['victoire']-b['victoire'])*100:+.1f} pts, lancé {a['pouvoir']:.2f} fois par mission)")
        sys.stdout.flush()

# Mille lames : 6 ou 7 attaques
a = forced(20, K, 'lamesort', 'spe', N, opt={'mille_lames': 6})
b = forced(20, K, 'lamesort', 'spe', N, opt={'mille_lames': 7})
out['mille_lames'] = {'6': a['victoire'], '7': b['victoire']}
print(f"== Mille lames : 6 attaques {a['victoire']:.1%} · 7 attaques {b['victoire']:.1%}")

json.dump(out, open('sim11_rapport.json', 'w'), ensure_ascii=False, indent=1)
