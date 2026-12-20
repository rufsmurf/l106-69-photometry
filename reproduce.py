"""L 106-69 post-event geometry check. No network access or ASAS-SN inputs."""
import csv
from io import StringIO
from zipfile import ZipFile
from pathlib import Path
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import least_squares, minimize_scalar

iers.conf.auto_download = False
DATA = Path(__file__).resolve().parent / "data"
MAS = np.rad2deg(1.) * 3600000
A, B = "5845300239062160512", "5845300239062160384"


def rows(filename):
    if DATA.is_dir():
        content = (DATA / filename).read_text(encoding="utf-8")
    else:
        # The repository stores the same six input tables in the downloadable ZIP.
        with ZipFile(DATA.parent / "L106-69-Gaia-review.zip") as archive:
            content = archive.read("gaia-check/data/" + filename).decode("utf-8")
    return list(csv.DictReader(StringIO(content)))


def frame(ra, dec):
    a, d = np.radians([float(ra), float(dec)])
    c, s = np.cos(a), np.sin(a)
    k, j = np.cos(d), np.sin(d)
    return np.array([[c*k, s*k, j], [-s, c, 0], [-c*j, -s*j, k]])


def median(values):
    return np.nanmedian([float(v) for v in values.strip("()").split(",")[1:]])


def scans(source):
    raw = rows(source + "_EPOCH_ASTROMETRY.csv")
    flux = {r["transit_id"]: float(r["g_flux"] or "nan")
            for r in rows(source + "_EPOCH_PHOTOMETRY.csv")}
    origin = frame(raw[0]["ra0"], raw[0]["dec0"])
    signals, flagged = {}, set()
    for r in raw:
        if r["multipeak"] != "true":
            continue
        key = r["transit_id"]
        assert key not in signals and "true" not in r["used_by_agis_al"]
        assert np.allclose(origin, frame(r["ra0"], r["dec0"]), atol=1e-14, rtol=0)
        if r["blended"] == "true":
            flagged.add(key)
        days = (median(r["obs_time_tcb"]) + float(r["obs_time_bary_corr"])) / 8.64e13
        signals[key] = (days, median(r["scan_pos_angle"]), float(r["parallax_factor_al"]),
                        median(r["centroid_pos_al"]), flux.get(key, np.nan))
    return origin, signals, flagged


def fit(points, free, scale=.65):
    days, angle, pf, along = np.array(points).T[:4]
    dt = days/365.25 - 7.5
    x, y = np.sin(np.radians(angle)), np.cos(np.radians(angle))
    H = np.column_stack((x, y, x*dt, y*dt, pf))[:, :5 if free else 4]
    start = np.linalg.lstsq(H, along, rcond=None)[0]
    result = least_squares(lambda p: H @ p - along, start, loss="soft_l1", f_scale=scale)
    if not result.success:
        raise ValueError("fit failed")
    return np.pad(result.x, (0, 5-len(start)))


lens, = rows("lens.csv")
assert lens["SOURCE_ID"] == "5845300239052540416" and float(lens["ref_epoch"]) == 2017.5
L = frame(lens["ra"], lens["dec"])
mu = np.array([float(lens["pmra"]), float(lens["pmdec"])])
pi = float(lens["parallax"])
rv = float(lens["radial_velocity"]) * 31557600 / 149597870.7  # au/year
U, a, bad_a = scans(A)
V, b, bad_b = scans(B)
shared = a.keys() & b.keys()
pairs = sorted(shared - bad_a - bad_b)
valid = sorted(a.keys() - bad_a)
assert bad_a == bad_b == {"97711862629574025"}
print("A, B, shared, shared retained, A retained:", len(a), len(b), len(shared), len(pairs), len(valid))
for name, data in [("A", a), ("B", b)]:
    f = np.array([data[i][4] for i in pairs])
    print("G", name, "available", np.isfinite(f).sum(), "median", np.nanmedian(f))
diff = [(*a[i][:3], a[i][3]-b[i][3]) for i in pairs]
offset = fit(diff, False)[:2] + MAS * (U[1:] @ (U[0]-V[0]))
print("B to A at J2017.5, mas and PA deg:", np.linalg.norm(offset), np.degrees(np.arctan2(*offset)) % 360)


def minimum(p):
    def sep(day):
        t = Time(2461041.5 + day, format="jd", scale="utc")  # 2026 Jan 1 + days
        dt = t.tcb.jyear - 2017.5
        earth = get_body_barycentric("earth", t).xyz.value
        l = L[0]*(1 + dt*rv*pi/MAS) + (dt*mu @ L[1:] - pi*earth)/MAS
        s = U[0] + ((p[:2]+dt*p[2:4]) @ U[1:] - p[4]*earth)/MAS
        return MAS * np.arctan2(np.linalg.norm(np.cross(s, l)), s @ l)
    result = minimize_scalar(sep, bounds=(300., 425.), method="bounded",
                             options={"xatol": 1e-7})
    if not result.success or result.fun >= min(sep(300), sep(425)):
        raise ValueError("no interior minimum")
    return Time(2461041.5 + result.x, format="jd", scale="utc").iso[:16], result.fun


for label, keys in [("all A", sorted(a)), ("retained A", valid), ("paired only", pairs)]:
    for free in [False, True]:
        p = fit([a[i] for i in keys], free)
        print(label, "fit parallax", free, "UTC, mas", minimum(p), "parameters", p)
for free in [False, True]:
    results = [minimum(fit([a[i] for i in valid if a[i][0]//180 != group], free))
               for group in sorted({a[i][0]//180 for i in valid})]
    times, distances = zip(*results)
    print("Omit 180-day blocks, free", free, min(times), max(times), min(distances), max(distances))

# Alternative model starts from previously fitted image positions, not raw pixels.
images = []
for r in rows("joint_transits.csv"):
    angle = float(r["ang"])
    brighter = float(r["w1"]) + 153.53 * np.cos(np.radians(angle-48.02))
    images.append((float(r["t"]), angle, float(r["p"]), brighter))
for free in [False, True]:
    p = fit(images, free, scale=1.)
    print("image solution, fit parallax", free, "UTC, mas", minimum(p), "parameters", p)
