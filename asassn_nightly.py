"""Nightly ASAS-SN g values for L 106-69, relative to each camera's usual level.

Usage: python3 asassn_nightly.py asassn_export.csv > asassn_nightly.csv
Optional: a list of cameras, for example "bn,bp", keeps only those cameras. Needs NumPy.
asassn_export.csv is the Sky Patrol V3 export for source 126010643 (link in README.md). The script also reads exports of other stars.
Method: g exposures with (quality & 0x617) = 0, nonzero flux and positive error. Negative fluxes are kept.
Each flux is divided by the median of the same camera in intervals of 365.25 days from JD 2458000, with more than 20 exposures.
From 1 January 2025 one interval up to 1 December 2026 is used instead. Nights are floor(jd - 0.3) and need five exposures.
The error combines the weighted error, inflated when the exposures disagree, with the scatter of the earlier nights.
"""
import csv, math, sys
import numpy as np

R = [r for r in csv.DictReader(l for l in open(sys.argv[1]) if l[0] != '#')
     if r['band'] == 'g' and (len(sys.argv) < 3 or r['camera'] in sys.argv[2].split(',')) and (int(r['quality']) & 0x617) == 0 and r['flux'] and float(r['flux'] or 0) and float(r['flux_err'] or 0) > 0]
jd, flux, err = (np.array([float(r[k]) for r in R]) for k in ('jd', 'flux', 'flux_err'))
camera = np.array([r['camera'] for r in R])
EVENT = 2461375.5                                    # 1 December 2026
usual = np.full(len(R), np.nan)
intervals = [(a, a+365.25) for a in np.arange(2458000, 2460676, 365.25)]+[(2460676.5, EVENT)]
for c in set(camera):
    for a, b in intervals:
        s = (camera == c) & (jd >= a) & (jd < b)
        if s.sum() > 20:
            usual[(camera == c) & (jd >= a) & (jd < (b if b < EVENT else 9e9))] = np.median(flux[s])
ok = np.isfinite(usual)
jd, excess, err = jd[ok], 100*(flux[ok]/usual[ok]-1), 100*err[ok]/usual[ok]
night, rows = np.floor(jd-.3), []
for q in np.unique(night):
    z = night == q
    if z.sum() >= 5:
        w = err[z]**-2; m = np.average(excess[z], weights=w); chi = (w*(excess[z]-m)**2).sum()/(z.sum()-1)
        rows.append([jd[z].mean(), m, w.sum()**-.5*math.sqrt(max(1, chi)), z.sum()])
scatter = np.std([r[1] for r in rows if r[0] < EVENT])
print('jd_utc,excess_percent,error_percent,exposures')
for j, m, e, n in rows:
    print('%.5f,%.2f,%.2f,%d' % (j, m, math.hypot(e, scatter), n))
