"""Closest approach if the background object is one star. Needs NumPy and Astropy. Usage: python3 single_star.py

1. Position and proper motion from the Gaia DR4 main catalogue (source 5845300239062160512), source parallax zero.
2. A new fit to the DR4 epoch astrometry without the multi-peak transits. Transits are resampled 2,000 times for the ranges.
3. How often Gaia saw more than one peak, against the projected separation of the fitted pair (154.16 mas at 47.09 degrees).
Reads L106-69-Gaia-review.zip. Assumptions: lens mass 0.25 solar masses. The whole background object supplies 26% of the
combined g light. The ranges hold only if the object is one star. They leave out the uncertainty of the lens mass and light fraction.
"""
import csv, io, zipfile
from pathlib import Path
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from astropy.utils import iers

iers.conf.auto_download = False
MAS, MASS, SHARE = np.pi/180/3.6e6, .25, .26
RA, DEC, PMRA, PMDEC = 203.47157080823095, -67.90004128216916, -4.562134879806308, -6.146403289468621   # J2017.5
with zipfile.ZipFile(Path(__file__).resolve().parent/'L106-69-Gaia-review.zip') as z:
    read = lambda name: list(csv.DictReader(io.StringIO(z.read('gaia-check/data/'+name).decode())))
    LENS = {k: float(v) for k, v in read('lens.csv')[0].items()}
    ROWS = read('5845300239062160512_EPOCH_ASTROMETRY.csv')


def array(text):
    return np.array([np.nan if x.strip() in ('', 'NaN') else float(x) for x in text.strip('()').split(',')])


def axes(ra, dec):
    a, d = np.radians([ra, dec])
    return (np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]), np.array([-np.sin(a), np.cos(a), 0]),
            np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]))


# path of the lens in the tangent plane at the catalogue position, as seen from Earth
time = Time(np.arange(2461376.5, 2461476.5, .02), format='jd'); dt = time.tcb.jyear-2017.5
earth = get_body_barycentric('earth', time).xyz.to_value('AU').T
r, east, north = axes(LENS['ra'], LENS['dec'])
v = (r*(1+dt[:, None]*LENS['radial_velocity']/4.740470446*LENS['parallax']*MAS)
     + MAS*dt[:, None]*(LENS['pmra']*east+LENS['pmdec']*north)-LENS['parallax']*MAS*earth)
r, east, north = axes(RA, DEC); lx, ly = v@east/(v@r)/MAS, v@north/(v@r)/MAS


def separation(p):
    return np.hypot(lx-p[0]-p[2]*dt, ly-p[1]-p[3]*dt)


def g_excess(s):
    u = s/np.sqrt(8.144*MASS*LENS['parallax'])
    return 100*SHARE*((u*u+2)/(u*np.sqrt(u*u+4))-1)


def closest(p):
    s = separation(p); k = s.argmin(); return time.jd[k], s[k], g_excess(s[k])


transits = []
for row in ROWS:
    if not row['obs_time_bary_corr'] or not row['parallax_factor_al']:
        continue
    w, e = array(row['centroid_pos_al']), array(row['centroid_pos_error_al'])
    used = np.array([x.strip() == 'true' for x in row['used_by_agis_al'].strip('()').split(',')])
    good = np.isfinite(w) & np.isfinite(e); good = good & used if (good & used).any() else good
    t = 2010+(np.nanmedian(array(row['obs_time_tcb']))+float(row['obs_time_bary_corr']))/8.64e13/365.25-2017.5
    transits.append((t, np.radians(np.nanmedian(array(row['scan_pos_angle']))), np.median(w[good]), row['multipeak'] == 'true'))
t, angle, w, multi = map(np.array, zip(*transits))
design = np.c_[np.sin(angle), np.cos(angle), t*np.sin(angle), t*np.cos(angle)]


def fit(k):
    A, y = design[k], w[k]; p = np.linalg.lstsq(A, y, rcond=None)[0]
    for _ in range(300):                                     # soft L1 loss, scale from the residuals
        d = A@p-y; s = max(1.4826*np.median(abs(d)), .05); f = 1/np.sqrt(1+(d/s)**2)
        q = np.linalg.solve(A.T@(A*f[:, None]), A.T@(f*y))
        if abs(q-p).max() < 1e-9:
            break
        p = q
    return p


catalogue = [0, 0, PMRA, PMDEC]
j, s, g = closest(catalogue)
print('Catalogue solution: closest %s UTC, %.1f mas, combined g light +%.0f%%' % (Time(j, format='jd').iso[:16], s, g))
for day in ('2026-12-17 01:52', '2026-12-18 02:20', '2026-12-21 02:08', '2027-01-06 00:00', '2027-01-10 00:00', '2027-01-14 03:00', '2027-01-18 00:00', '2027-01-25 00:00', '2027-02-01 00:00'):
    i = abs(time.jd-Time(day).jd).argmin(); x = separation(catalogue)[i]
    print('  %s UTC  %5.1f mas  g +%.2f%%' % (day, x, g_excess(x)))
index, rng = np.flatnonzero(~multi), np.random.default_rng(14)
j, s, g = closest(fit(index))
print('New fit to %d transits: closest %s UTC, %.1f mas, g +%.0f%%' % (len(index), Time(j, format='jd').iso[:16], s, g))
draws = np.array([closest(fit(rng.choice(index, len(index)))) for _ in range(2000)])
for label, low, high in (('68%', 16, 84), ('95%', 2.5, 97.5)):
    a, b = np.percentile(draws, [low, high], axis=0)
    print('  %s range: %s to %s, %.1f to %.1f mas, g +%.0f to +%.0f%%' % (label, Time(a[0], format='jd').iso[:10], Time(b[0], format='jd').iso[:10], a[1], b[1], a[2], b[2]))
print('Transits with more than one peak, by projected separation of the pair:')
projected = abs(154.16*np.cos(angle-np.radians(47.09)))
for low, high in ((0, 110), (110, 130), (130, 160)):
    k = (projected >= low) & (projected < high); print('  %d-%d mas: %d of %d' % (low, high, multi[k].sum(), k.sum()))
