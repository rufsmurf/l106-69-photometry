"""How much do ASAS-SN g values of L 106-69 scatter on nights observed in twilight?

Usage: python3 asassn_twilight.py asassn_export.csv
Needs NumPy and Astropy. Same selection, reference levels and night grouping as asassn_nightly.py.
A twilight night here has at least five good exposures from Sutherland (cameras bm, bn, bp) with the Sun between -16 and -10 degrees.
"""
import csv, math, sys
import numpy as np
from astropy.coordinates import AltAz, EarthLocation, get_sun
from astropy.time import Time
from astropy.utils import iers
iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = 'ignore'

R = [r for r in csv.DictReader(l for l in open(sys.argv[1]) if l[0] != '#')
     if r['band'] == 'g' and r['camera'] in ('bm', 'bn', 'bp') and (int(r['quality']) & 0x617) == 0 and r['flux'] and float(r['flux']) and float(r['flux_err'] or 0) > 0]
jd, flux, err = (np.array([float(r[k]) for r in R]) for k in ('jd', 'flux', 'flux_err'))
camera = np.array([r['camera'] for r in R])
EVENT = 2461375.5                                    # 1 December 2026
usual = np.full(len(R), np.nan)
for c in set(camera):
    for a, b in [(a, a+365.25) for a in np.arange(2458000, 2460676, 365.25)]+[(2460676.5, EVENT)]:
        s = (camera == c) & (jd >= a) & (jd < b)
        if s.sum() > 20:
            usual[(camera == c) & (jd >= a) & (jd < (b if b < EVENT else 9e9))] = np.median(flux[s])
ok = np.isfinite(usual)
jd, excess, err = jd[ok], 100*(flux[ok]/usual[ok]-1), 100*err[ok]/usual[ok]
time = Time(jd, format='jd')
sun = get_sun(time).transform_to(AltAz(obstime=time, location=EarthLocation.from_geodetic(20.81, -32.38, 1800))).alt.deg
night, twilight = np.floor(jd-.3), (sun >= -16) & (sun <= -10)
old, new = [], []
for q in np.unique(night):
    z = (night == q) & twilight
    if z.sum() >= 5:
        w = err[z]**-2; m = np.average(excess[z], weights=w); chi = (w*(excess[z]-m)**2).sum()/(z.sum()-1)
        (old if jd[z].mean() < EVENT else new).append((jd[z].mean(), m, w.sum()**-.5*math.sqrt(max(1, chi))))
v = np.array([x[1] for x in old]); sd = v.std(ddof=1)
print('earlier twilight nights: %d, mean %.1f +/- %.1f%%, scatter %.1f%%, largest %.1f%%' % (len(v), v.mean(), sd/len(v)**.5, sd, v.max()))
for j, m, e in new:
    print('JD %.5f: %.1f +/- %.1f%%' % (j, m, math.hypot(e, sd)))
