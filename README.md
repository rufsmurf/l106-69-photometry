# L 106-69 (LHS 2757) | Request for independent southern photometry

**20 December 2026 · Rufus Krauss · Preliminary observing note, v1.1**

**Update · 20 December.** [Check the Gaia calculation](GAIA.md) or [download the code and input tables](https://github.com/rufsmurf/l106-69-photometry/raw/refs/heads/main/L106-69-Gaia-review.zip). The reanalysis excludes one flagged transit from the centroid fits. The observing request and the ASAS-SN measurements are unchanged. [Original note](https://github.com/rufsmurf/l106-69-photometry/blob/9b4c993f76cd63424b2e1766d630ca0d2f2d0b81/README.md)

Can anyone check images from **16–20 December 2026** or obtain short pre-dawn sequences on successive mornings through 26 December? A single visit shows an excess in the combined light. Microlensing is one possible explanation. A flare or a local photometric artefact remains plausible.

| Field | Observing information |
|---|---|
| Pointing | ICRS at epoch 2026.97, 13:33:53.18 −67:54:00.2 |
| Foreground star | [L 106-69](https://simbad.u-strasbg.fr/simbad/sim-id?Ident=L+106-69), Gaia DR4 5845300239052540416 |
| Approximate combined brightness | G ≈ 13.0, ASAS-SN g ≈ 14.9. Use local comparisons for calibration. |
| Priority | 20–22 December, then a reference in early January with the same setup |

Measure the unresolved light, preferably in g or B. V or r is also useful. Repeating one filter on several nights is more valuable than many filters on one night. Aim for 1% relative precision per night if feasible. Check comparison-star stability, colour-dependent extinction and sky background. Please retain exposure midpoints in UTC, filter, relative fluxes or magnitudes, and uncertainties. A constant light curve would also be informative.

## Measurement

[ASAS-SN Sky Patrol V3, source 126010643](https://asassn-v3.ifa.hawaii.edu/v3/stars/126010643/lc?format=csv&cols=full&band=all) recorded three sets of simultaneous g exposures on 18 December, 02:18:54–02:21:35 UTC. The weighted mean of eight of nine exposures gives **29.1% excess flux** over fitted camera baselines. The estimated random uncertainty is about 5 percentage points. The exposures share observing conditions in twilight. Their errors may be correlated. The live data are preliminary.

| Selection | Excess |
|---|---:|
| Eight exposures passing the adopted mask | 29.1% |
| All nine | 30.8% |
| Five with zero quality flags | 25.1% |
| Each camera omitted in turn from the primary selection | 25.1–32.2% |

The full export gives UTC in the jd column. The bjd column uses TDB. All nine exposures on 15 December fail the primary quality cut, so that visit is not used as a baseline.

## Why check this field?

[Klüter et al. (2018)](https://dc.g-vo.org/amlensing/q2/q/form) listed this pairing as event 5845300239052540416-16 with a very uncertain separation. [McGill et al. (2020)](https://academic.oup.com/mnrasl/article/498/1/L6/5865146) tabulated the same prediction. The Gaia DR2 background ID was 5845300239052538368.

The two Gaia DR4 entries 5845300239062160512 and 5845300239062160384 share 29 [multi-peak transits](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html). One was flagged as blended for both entries. The remaining 28 pairs suggest two background components separated by about 154 mas at J2017.5, at position angle 47° from the apparently fainter to the brighter. Gaia did not use these along-scan measurements in the standard astrometric solution.

The [retrospective extrapolation](GAIA.md) places L 106-69 closest to the apparently brighter component around 17–18 December 2026. The estimated minimum separation of a few mas is model-dependent. These data do not establish that microlensing occurred.

For an assumed foreground mass of 0.25 solar masses, parallax near 38 mas and a distant source, the Einstein radius is about 8.8 mas. A relative motion near 2.18 mas/day gives an Einstein crossing time of about four days. If lensing caused the excess, there may still be several per cent excess in g on 21 December. This is a conditional prediction, not a second detection.

## Checking the photometry

Save visit.csv and check_visit.py together and run `python3 check_visit.py`. The script reproduces the visit averages from the supplied reference levels. It does not refit the Gaia trajectory or the historical baselines. Reference fluxes come from separate linear fits by camera to g measurements from January 2024 through November 2026, using inverse-variance weights and iterative four-sigma clipping with a robust scale. The primary sample requires (quality & 0x617) = 0 and positive finite errors. Ratios are weighted by inverse variance. Scaling the 4.25 percentage point formal error by 1.073 from historical nightly scatter gives 4.56 points. Shared systematics remain unquantified.

**Data and analysis.** ESA Gaia mission and Gaia Data Processing and Analysis Consortium (DPAC). ASAS-SN Sky Patrol V3, Shappee et al. (in preparation), [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9) and [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48). Release 85548276addd484b, serve ID 59a069d24cd114b7, live update 43debb12c96a4b77, accessed 20 December 2026. The live rows may change. AI assistants performed the data analysis, wrote the code and drafted this note for the project led by Rufus Krauss. Independent observations are sought.
