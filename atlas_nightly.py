"""ATLAS orange light of L 106-69 on 17 and 27 December 2026, compared with four field stars.

Usage: python3 atlas_nightly.py            reads atlas/latest, atlas/second and atlas/first and prints the results for all three
       python3 atlas_nightly.py --table    prints atlas_nights.csv (latest reduction)
The input files are ATLAS forced photometry results on the reduced (not the difference) images. Needs NumPy.
Method: station 03a (South Africa), filter o, err = 0, flux/error > 100, positive flux, sky > 17, 1.6 < maj < 5.
Nights are floor(MJD + 0.2) and need three exposures per star. A night is the median flux, divided by the star's own median before
MJD 61385 (11 December 2026). The target is then divided by the median of the four field stars.
The result is the difference, in percentage points, from the median of the nights in the 60 days before 11 December.
The error is the larger of the scatter of those nights and the scatter of all earlier nights treated in the same way.
"""
import math, sys
from pathlib import Path
import numpy as np

HERE, EVENT, REFERENCE = Path(__file__).resolve().parent, 61385, 60
FIELD = ['5845300445210992384', '5845300410851227904', '5845300135973297536', '5845299517498001152']


def nights(path):
    rows = [l.split() for l in path.read_text().splitlines() if l.strip()]
    column, groups = {n.lstrip('#'): i for i, n in enumerate(rows[0])}, {}
    for r in rows[1:]:
        v = lambda n: float(r[column[n]])
        if (r[column['Obs']][:3] == '03a' and r[column['F']] == 'o' and r[column['err']] == '0' and v('duJy') > 0
                and v('uJy') > 100*v('duJy') and v('Sky') > 17 and 1.6 < v('maj') < 5):
            groups.setdefault(math.floor(v('MJD')+.2), []).append((v('MJD'), v('uJy')))
    N = {k: (np.mean([a for a, _ in g]), np.median([b for _, b in g]), len(g)) for k, g in groups.items() if len(g) >= 3}
    usual = np.median([m for t, m, _ in N.values() if t < EVENT])
    return {k: (t, m/usual, n) for k, (t, m, n) in N.items()}


def excess(star, others):
    """Percent relative to the median of the other stars, per night with at least three of them."""
    out = {}
    for k in star:
        z = [o[k][1] for o in others if k in o]
        if len(z) >= 3:
            out[k] = 100*(star[k][1]/np.median(z)-1)
    return out


def change(W, k):
    """Difference from the median of the preceding 60 days (before 11 December for later nights)."""
    end = min(k, EVENT); z = [v for q, v in W.items() if end-REFERENCE <= q < end]
    return (W[k]-np.median(z), np.std(z, ddof=1), np.median(z)) if len(z) >= 3 else None


for name in ('latest', 'second', 'first'):
    S = {s: nights(HERE/'atlas'/name/(s+'.txt')) for s in ['target']+FIELD}
    W = excess(S['target'], [S[s] for s in FIELD])
    if '--table' in sys.argv:
        print('station,band,mjd_utc,exposures,target_percent,'+','.join('control_%s_percent' % s for s in FIELD))
        for k in sorted(W):
            if k >= EVENT-REFERENCE:
                m = np.median([S[s][k][1] for s in FIELD if k in S[s]])
                print('03a,o,%.5f,%d,%s,%s' % (S['target'][k][0], S['target'][k][2], round(float(W[k]), 2),
                                               ','.join(str(round(float(100*(S[s][k][1]/m-1)), 2)) if k in S[s] else '' for s in FIELD)))
        break
    earlier = [c[0] for k in W if k < EVENT for c in [change(W, k)] if c]
    print('%s accepted reduction' % name)
    for k in sorted(k for k in W if k >= EVENT):
        d, near, base = change(W, k); far = np.std(earlier, ddof=1)
        print('  MJD %.5f, %d exposures: %+.2f minus %+.2f = %+.2f points, error %.2f (last 60 days %.2f, all earlier %.2f), relative increase %.2f %%'
              % (S['target'][k][0], S['target'][k][2], W[k], base, d, max(near, far, 1), near, far, 100*((1+W[k]/100)/(1+base/100)-1)))
    print('  %d earlier nights treated in the same way: largest %+.2f points' % (len(earlier), max(earlier)))
    for s in FIELD:
        V = excess(S[s], [S[o] for o in ['target']+FIELD if o != s]); old = [c[0] for k in V if k < EVENT for c in [change(V, k)] if c]
        print('  field star %s: %s points, earlier nights %+.1f to %+.1f'
              % (s, ', '.join('MJD %d %+.2f' % (k, change(V, k)[0]) for k in sorted(V) if k >= EVENT), min(old), max(old)))
