"""L 106-69 measured directly on ATLAS orange images from South Africa (telescope 03a).

atlas_image_fluxes.csv holds aperture fluxes (radius 3 pixels, 5.6 arcsec) of the
target and of field stars on every image, and atlas_image_list.csv the images.
Each target flux is divided by the median of up to 40 of the nearest suitable stars.
The night of 17 December 2026 is then compared with all other nights.
Needs numpy. Usage: python3 atlas_images.py
"""
import csv
import numpy as np

TARGET, NIGHT = '5845300239052540416', 61391
images = list(csv.DictReader(open('atlas_image_list.csv')))
stars = list(csv.reader(open('atlas_image_fluxes.csv')))[1:]
value = lambda s: float(s) if s else np.nan
ids = [s[0] for s in stars]
t = ids.index(TARGET)
ra, dec, g, colour = np.array([[value(c) for c in s[1:5]] for s in stars]).T
variable = np.array([s[5] != '0' for s in stars])
flux = np.array([[value(c) for c in s[6:]] for s in stars])
flux[flux <= 0] = np.nan
mjd = np.array([float(i['mjd']) for i in images])
night = np.array([int(i['image'][3:8]) for i in images])
special = night == NIGHT
log = np.log(flux)
log -= np.nanmedian(log, axis=1)[:, None]


def series(star):
    """Percent above or below normal on every image."""
    distance = np.hypot((ra - ra[star]) * np.cos(np.radians(dec[t])), dec - dec[star])
    good = ~variable & (g < 15) & np.isfinite(log[:, special]).all(1) & (np.isfinite(log).mean(1) > .8)
    good[[t, star]] = False
    near = [i for i in np.argsort(distance, kind='stable') if good[i]][:40]
    return 100 * (np.exp(log[star] - np.nanmedian(log[near], axis=0)) - 1)


def nightly(y):
    """Median of every night with at least two images."""
    return {n: np.median(y[(night == n) & np.isfinite(y)]) for n in sorted(set(night)) if (np.isfinite(y) & (night == n)).sum() > 1}


def excess(star):
    values = nightly(series(star))
    if NIGHT not in values:
        return None
    other = np.array([v for n, v in values.items() if n != NIGHT])
    if len(other) < 25:
        return None
    middle = np.median(other)
    return values[NIGHT] - middle, 1.4826 * np.median(abs(other - middle)), np.max(other - middle), len(other)


result = excess(t)
print('Images on 17 December:', ', '.join('%+.1f%%' % v for v in series(t)[special]))
print('17 December: %+.1f%%. Scatter of %d other nights: %.1f%%. Highest other night: %+.1f%%' % (result[0], result[3], result[1], result[2]))
quiet = [e for e in (excess(i) for i in range(len(ids)) if i != t and g[i] < 14.6) if e and e[1] < 1.5]
print('%d quiet field stars, same night: largest change %.1f%%, standard deviation %.1f%%' % (len(quiet), max(abs(e[0]) for e in quiet), np.std([e[0] for e in quiet])))
