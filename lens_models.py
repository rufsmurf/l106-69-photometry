"""Expected extra light from L 106-69 for four trajectories, compared with the ASAS-SN and ATLAS values.

No network access. Reads L106-69-Gaia-review.zip and measurements.csv from the same directory. Needs NumPy and Astropy.
Trajectories use Gaia DR4 positions only. Assumptions: lens mass 0.25 +- 0.03 solar masses, source share of the combined
light estimated from Gaia photometry (g 14.1 +- 1.8 %, ATLAS orange 4.4 +- 0.6 %), point source, single lens.
The percentiles include the fit covariance, the lens mass and these shares, but no orbital motion or calibration errors.
"""
import csv, io, zipfile
from pathlib import Path
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from astropy.utils import iers

iers.conf.auto_download = False
HERE = Path(__file__).resolve().parent
MAS = np.pi/180/3.6e6


def table(name):
    with zipfile.ZipFile(HERE/'L106-69-Gaia-review.zip') as z:
        return list(csv.DictReader(io.StringIO(z.read('gaia-check/data/'+name).decode())))


def median(s):
    return np.nanmedian([float(x) for x in s.strip('()').split(',')[1:]])


def fit(t, angle, pf, along, free, scale):
    """Position, proper motion and optional parallax with a soft L1 loss. Returns parameters and covariance."""
    A = np.c_[np.sin(angle), np.cos(angle), np.sin(angle)*t, np.cos(angle)*t]
    A = np.c_[A, pf] if free else A
    x = np.linalg.lstsq(A, along, rcond=None)[0]
    for _ in range(500):
        r = (A@x-along)/scale; W = 1/np.sqrt(1+r*r); new = np.linalg.solve(A.T@(A*W[:, None]), A.T@(along*W))
        done = np.abs(new-x).max() < 1e-10; x = new
        if done:
            break
    r = A@x-along
    return x, np.linalg.inv(A.T@(A*W[:, None]))*np.sum(W*r*r)/(len(along)-len(x))


rows = [r for r in table('5845300239062160512_EPOCH_ASTROMETRY.csv') if r['multipeak'] == 'true' and r['blended'] != 'true']
ra0, dec0 = np.radians([float(rows[0]['ra0']), float(rows[0]['dec0'])])
centroid = [np.array(x) for x in zip(*[((median(r['obs_time_tcb'])+float(r['obs_time_bary_corr']))/8.64e13/365.25-7.5, np.radians(median(r['scan_pos_angle'])),
                                       float(r['parallax_factor_al']), median(r['centroid_pos_al'])) for r in rows])]
joint = table('joint_transits.csv'); g = lambda k: np.array([float(r[k]) for r in joint])
image = [g('t')/365.25-7.5, np.radians(g('ang')), g('p'), g('w1')+153.53*np.cos(np.radians(g('ang')-48.02))]
LENS = {k: float(v) for k, v in table('lens.csv')[0].items()}


def unit(a, d):
    return np.array([np.cos(a)*np.cos(d), np.sin(a)*np.cos(d), np.sin(d)])


def separation(p, time):
    """Geocentric lens-source separation in mas."""
    p = np.r_[p, 0][:5]; dt = time.tcb.jyear-2017.5; earth = get_body_barycentric('earth', time).xyz.to_value('AU')
    E, N = np.array([-np.sin(ra0), np.cos(ra0), 0]), np.array([-np.cos(ra0)*np.sin(dec0), -np.sin(ra0)*np.sin(dec0), np.cos(dec0)])
    a, d = np.radians(LENS['ra']), np.radians(LENS['dec'])
    EL, NL = np.array([-np.sin(a), np.cos(a), 0]), np.array([-np.cos(a)*np.sin(d), -np.sin(a)*np.sin(d), np.cos(d)])
    radial = LENS['radial_velocity']*31557600/149597870.7*LENS['parallax']*MAS
    v = unit(a, d)[:, None]*(1+radial*dt)+MAS*(LENS['pmra']*dt*EL[:, None]+LENS['pmdec']*dt*NL[:, None])-MAS*LENS['parallax']*earth
    z = unit(ra0, dec0)@v
    return np.hypot((E@v)/z/MAS-p[0]-p[2]*dt+p[4]*(E@earth), (N@v)/z/MAS-p[1]-p[3]*dt+p[4]*(N@earth))


def magnification(p, time, mass):
    p = np.r_[p, 0][:5]; u = separation(p, time)/np.sqrt(8.144*mass*(LENS['parallax']-p[4]))
    return (u*u+2)/(u*np.sqrt(u*u+4))-1


data = list(csv.DictReader(open(HERE/'measurements.csv'))); when = Time([float(r['jd_utc']) for r in data], format='jd')
fine = Time(np.arange(2461390, 2461396, .001), format='jd'); coarse = fine[::20]; rng = np.random.default_rng(106); n = 4000
mass = np.clip(rng.normal(.25, .03, n), .15, .4); share = {'g': rng.normal(.141, .018, n), 'o': rng.normal(.044, .006, n)}
print('model,quantity,percentile_16,median,percentile_84')
models = [(d, free, s) for d, s in ((centroid, .65), (image, 1.)) for free in (False, True)]
for i, (d, free, s) in enumerate(models, 1):
    x, C = fit(*d, free, s); sep = separation(x, fine); k = sep.argmin()
    print('%d,closest approach %s UTC at %.2f mas (best fit),,,' % (i, fine[k].iso[:16], sep[k]))
    P = rng.multivariate_normal(x, C, n); Z = np.array([magnification(p, when, m) for p, m in zip(P, mass)])
    for j, r in enumerate(data):
        print('%d,%s %s extra light in percent,%.1f,%.1f,%.1f' % (i, r['date_utc'], r['band'], *np.percentile(100*share[r['band']]*Z[:, j], [16, 50, 84])))
    print('%d,minimum separation in mas,%.1f,%.1f,%.1f' % (i, *np.percentile([separation(p, coarse).min() for p in P], [16, 50, 84])))
