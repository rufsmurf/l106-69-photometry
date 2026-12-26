"""Search six TESS sectors of L 106-69 for flares. Usage: python3 tess_flares.py  (needs NumPy and SciPy)

Input: tess_lightcurves.csv. pixel_flux_change is our own aperture photometry, as a fraction of the
estimated light of L 106-69. qlp_flux is the public MIT Quick-Look Pipeline light curve.
Baseline: running median of 0.6 day. Sigma: 1.4826 times the median absolute deviation in each sector.
"""
import csv
import numpy as np
from scipy.ndimage import median_filter

LIMIT = 4.5
rows = list(csv.reader(open('tess_lightcurves.csv')))[1:]
data = np.array(rows, dtype=float)
for name, column in (('Own pixel photometry', 2), ('QLP light curve', 3)):
    print(name)
    days = 0
    for sector in np.unique(data[:, 0]):
        part = data[data[:, 0] == sector]
        time, flux = part[:, 1], part[:, column]
        step = np.median(np.diff(time))
        days += len(time) * step
        width = int(0.6 / step) // 2 * 2 + 1
        change = flux - median_filter(flux, width)
        sigma = 1.4826 * np.median(abs(change - np.median(change)))
        z = change / sigma
        adjacent = np.diff(time) < 1.5 * step
        pair = np.minimum(z[:-1], z[1:])[adjacent]
        print(f'  sector {sector:3.0f}  {len(time):5d} exposures of {step*1440:4.1f} min  sigma {100*sigma:.2f}%'
              f'  consecutive pairs above {LIMIT}: {(pair > LIMIT).sum()} (highest pair {pair.max():.1f})')
        for i in np.flatnonzero(z > LIMIT):
            print(f'      single exposure at BTJD {time[i]:.4f}: {100*change[i]:+.2f}%, {z[i]:.1f} sigma')
    print(f'  total {days:.1f} days')
