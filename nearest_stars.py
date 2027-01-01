"""Differential photometry of one star against its nearest neighbours on the same image.

Usage:
    python3 nearest_stars.py fluxes.csv TARGET_ID [--n 40] [--radius 0.25]
    python3 nearest_stars.py --demo

fluxes.csv has one row per star: id, ra, dec (degrees), test (1 or 0), then one
column of aperture fluxes per night. Stars with test = 1 are used to estimate the
error. Use 0 for stars that were picked because they looked stable, since they
would make the error too small. The first night is the reference. Leave a cell empty
if the star is not usable that night.

With the default of 40 neighbours, each later night with a usable target needs at
least 41 other stars that are usable on both that night and the reference night. At
least 10 of them must be test stars within the selected radius. The default radius of
0.25 degrees gives the error near the target, --radius 180 the error over the whole
field. Aligning and adding the images is not part of this script.
Needs only numpy. See METHOD.md for the explanation.
"""
import argparse
import csv
import sys
import numpy as np


def aperture_flux(image, x, y, radius=4.0, inner=12.0, outer=19.0):
    """Flux within `radius` pixels of (x, y), minus the local sky.

    (x, y) is the predicted position. It is refined with a Gaussian-weighted
    centroid. Returns None if the star is too close to the edge or not found.
    """
    half = int(outer) + 1
    ix, iy = int(round(x)), int(round(y))
    if min(ix, iy) < half or ix + half >= image.shape[1] or iy + half >= image.shape[0]:
        return None
    cut = np.asarray(image[iy-half:iy+half+1, ix-half:ix+half+1], float)
    yy, xx = np.mgrid[-half:half+1, -half:half+1]
    cx, cy = x - ix, y - iy
    r = np.hypot(xx - cx, yy - cy)
    ring = cut[(r > inner) & (r < outer)]
    middle = np.median(ring)
    spread = 1.4826 * np.median(abs(ring - middle))
    sky = ring[ring <= middle + 2.5 * spread].mean()
    for _ in range(4):
        weight = np.exp(-((xx - cx)**2 + (yy - cy)**2) / 8) * (np.hypot(xx - cx, yy - cy) < 6)
        light = (cut - sky) * weight
        total = light.sum()
        if not total > 0:
            return None
        cx, cy = cx + 2 * (light * (xx - cx)).sum() / total, cy + 2 * (light * (yy - cy)).sum() / total
    if np.hypot(cx - (x - ix), cy - (y - iy)) > 1.2:
        return None
    r = np.hypot(xx - cx, yy - cy)
    flux = ((cut - sky) * np.clip(radius + 0.5 - r, 0, 1)).sum()   # soft edge: partial pixels count partly
    return float(flux) if flux > 0 else None


def offsets(ra, dec, ra0, dec0):
    """Distance in degrees on the sky from (ra0, dec0)."""
    a, d, a0, d0 = np.radians([ra, dec, np.full_like(ra, ra0), np.full_like(dec, dec0)])
    h = np.sin((d - d0) / 2)**2 + np.cos(d) * np.cos(d0) * np.sin((a - a0) / 2)**2
    return np.degrees(2 * np.arcsin(np.sqrt(h)))


def compare(flux, ra, dec, test, target, n=40, radius=0.25):
    """Return a list of (value, error, stars used, test stars) per night, reference night = 100."""
    flux = np.where(np.isfinite(flux) & (flux > 0), flux, np.nan)     # unusable fluxes never count
    if np.isnan(flux[target, 0]):
        raise SystemExit('The target has no usable flux on the reference night.')
    results = [(100.0, 0.0, 0, 0)]
    near = offsets(ra, dec, ra[target], dec[target])
    for night in range(1, flux.shape[1]):
        ratio = flux[:, night] / flux[:, 0]
        good = np.isfinite(ratio)
        if not good[target]:
            results.append((np.nan, np.nan, 0, 0))
            continue
        good[target] = False                       # the target never takes part in the correction
        pool = np.nonzero(good)[0]
        if len(pool) < n + 1:
            raise SystemExit('Not enough comparison stars on night %d.' % (night + 1))

        def zero_point(star):
            others = pool[pool != star]
            d = offsets(ra[others], dec[others], ra[star], dec[star])
            return np.median(ratio[others[np.argsort(d, kind='stable')[:n]]])

        value = 100 * ratio[target] / zero_point(target)
        tests = pool[(near[pool] < radius) & test[pool]]
        if len(tests) < 10:
            raise SystemExit('Fewer than 10 test stars within %.2f degrees.' % radius)
        residual = np.array([100 * (ratio[s] / zero_point(s) - 1) for s in tests])
        middle = np.median(residual)
        spread = 1.4826 * np.median(abs(residual - middle))
        results.append((value, float(np.hypot(middle, spread)), n, len(tests)))
    return results


def read(path):
    with open(path, newline='') as f:
        rows = list(csv.reader(f))
    head, rows = rows[0], rows[1:]
    number = lambda s: float(s) if s.strip() else np.nan
    table = np.array([[number(c) for c in r[1:]] for r in rows])
    return head[4:], [r[0] for r in rows], table[:, 0], table[:, 1], table[:, 2] == 1, table[:, 3:]


def demo():
    """Invented stars, not observations. The target fades by 5% and the field has a gradient that changes every night."""
    rng = np.random.default_rng(1)
    count, nights = 300, 6
    ra, dec = 10 + rng.uniform(-.35, .35, count), rng.uniform(-.35, .35, count)
    ra[0], dec[0] = 10, 0
    flux = np.empty((count, nights))
    brightness = rng.uniform(5e4, 2e5, count)
    for k in range(nights):
        gx, gy = rng.normal(0, .06, 2)
        flux[:, k] = brightness * rng.uniform(.8, 1.2) * (1 + gx * (ra - 10) + gy * dec) * rng.normal(1, .01, count)
    flux[0, 1:] *= .95
    return ['night %d' % (k + 1) for k in range(nights)], ['star %d' % i for i in range(count)], ra, dec, np.ones(count, bool), flux


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('table', nargs='?')
    p.add_argument('target', nargs='?')
    p.add_argument('--n', type=int, default=40)
    p.add_argument('--radius', type=float, default=0.25)
    p.add_argument('--demo', action='store_true')
    a = p.parse_args()
    if a.demo:
        names, ids, ra, dec, test, flux = demo()
        target = 0
        print('Invented example. True values: 100 on night 1, 95 on every other night.')
    elif a.table and a.target:
        names, ids, ra, dec, test, flux = read(a.table)
        if a.target not in ids:
            sys.exit('Target not found in the table.')
        target = ids.index(a.target)
    else:
        p.error('give a table and a target, or use --demo')
    for name, (value, error, used, tests) in zip(names, compare(flux, ra, dec, test, target, a.n, a.radius)):
        print('%-16s %7.2f +/- %.2f   (%d comparison stars, %d test stars)' % (name, value, error, used, tests))
