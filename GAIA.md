# L 106-69 · How close was the apparent passage?

Rufus Krauss · 25 December 2026 · Retrospective geometry check · Version 2.2

Behind the nearby red dwarf L 106-69 there are probably two stars close together on the sky, A and B. This pair is not proven. The calculations below assume that it is real and ask how close L 106-69 came to star A. In these models, star B, about 154 mas from A, was too far from the lens on the sky to be magnified noticeably.

**The centroid fits put closest approach to star A on 18 December 2026.** A separate model of the Gaia images gives 17 December. Both use archival observations. Independent photometry would help test whether the excess light persisted. The calculations do not establish microlensing.

## Model comparison

| Gaia measurement used | Background parallax | Approximate time, UTC | Minimum angular separation |
|---|---|---|---:|
| Along-scan centroids, 29 retained transits of A | Fixed at zero | 18 Dec, 16 h | 1.6 mas |
| Same centroids | Fitted, about 0.41 mas | 18 Dec, 12 h | 2.8 mas |
| Image model, 100 transits | Fixed at zero | 17 Dec, 21 h | 5.4 mas |
| Same image model | Fitted, about 0.90 mas | 17 Dec, 13 h | 6.3 mas |

One milliarcsecond (mas) is 0.001 arcseconds. The times and separations describe the modelled distance on the sky between **L 106-69 and star A**. The approximately 154 mas separation **between background stars A and B** is a different measurement.

The retained centroid data span roughly 2015–2020. Extrapolating several years magnifies small errors in proper motion. Omitting one 180-day group at a time gives minima from roughly 0.3 to 6.6 mas across the two centroid models. This sensitivity check is not a confidence interval. Unmodelled orbital motion, calibration or blending can shift the result. The ASAS-SN brightness data were not used to fit either trajectory.

## Reproduce the calculation

**[Download the calculation and six input tables (ZIP)](https://github.com/rufsmurf/l106-69-photometry/raw/refs/heads/main/L106-69-Gaia-review.zip)** · [Read the Python code](reproduce.py) · [Inspect the numerical output](result.txt)

Extract the ZIP and open the `gaia-check` directory.

With NumPy, SciPy and Astropy installed, run the following command from the directory containing the script.

```sh
python3 reproduce.py
```

All inputs are local. The script can use the extracted data directory or the ZIP beside it. Compare the output with `result.txt`. The tested versions were NumPy 1.26.4, SciPy 1.13.1 and Astropy 6.0.1. The output shows numerical times to the minute for comparison between runs. The models differ by many hours.

## Which transits were used?

Gaia DR4 DataLink supplied the EPOCH_ASTROMETRY and EPOCH_PHOTOMETRY tables for 5845300239062160512 (A) and 5845300239062160384 (B). Only the source ID associated with A appears in the main catalogue (`gaiadr4.gaia_source`), where the background object is fitted as a single star. The reference positions in the two epoch tables nearly coincide. The evidence that A and B are two stars comes from the along-scan measurements. See the [Gaia epoch astrometry documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) for the flag definitions.

- **29 shared multi-peak transits.** The original note used all 29 for the comparison. Transit `97711862629574025` has the blended flag for both entries. Its two positions differ by only 0.061 mas along the scan.
- **28 retained pairs.** Excluding this transit leaves 28 pairs for estimating the A–B separation at J2017.5. The position angle from B to A is about 47° east of north. A appears brighter in Gaia G. The G samples are small and unpaired, with 22 flux measurements for A and six for B.
- **29 retained transits for A alone.** A has an additional multi-peak transit, `109038541218828715`, without a corresponding multi-peak B measurement. The standard Gaia astrometric solution used none of these multi-peak along-scan positions. The script also shows the results with all 30 A transits and with only the 28 paired transits.

## Fit and closest approach

The calculation takes medians over the astrometric CCDs excluding the first array element, applies the barycentric time correction and fits along-scan coordinates relative to the tangent point. For time in Julian years from J2017.5 the model is

    w = (E + mu_E t) sin(theta) + (N + mu_N t) cos(theta) + parallax P_AL

Here E and N are position offsets in mas, mu denotes the corresponding proper motion in mas per year, theta is the scan position angle and P_AL is the along-scan parallax factor. The differential fit uses paired centroid differences with a correction for the different tangent points. The individual fit for A uses its own centroids. Both use a soft L1 loss with a scale of 0.65 mas.

The lens parameters in `lens.csv` are from `gaiadr4.gaia_source` for L 106-69 (5845300239052540416). Coordinates are in degrees at J2017.5, proper motions in mas per year, parallax in mas and radial velocity in km/s. The eastward proper motion includes cos(dec).

One model fixes source parallax at zero as a distant-source approximation. Another fits it freely. Both retain lens parallax and radial velocity and use the barycentric position of Earth. A bounded minimisation of the two propagated directions’ angular separation estimates geocentric closest approach, over days 300–425 after 1 January 2026 at 00 UTC.

## If the background object is a single star

The DR4 main catalogue gives one astrometric solution for the background object: position 203.4715708, -67.9000413 at J2017.5, proper motion (-4.56, -6.15) mas/yr. With source parallax set to zero, the catalogue position and proper motion place closest approach on 14 January 2027 at 5.7 mas. A new fit to the 73 usable transits without multiple peaks gives the same day, with a 95% range of 7-18 January and 0.8-8.7 mas. The extra light on 17, 18 and 21 December would be below 0.1%, and the peak in January about 20% in the combined g light (95% range 9% to more than 100%). This assumes a lens of 0.25 solar masses and that the background object supplies 26% of the combined g light. If it is one star, lensing does not explain the December measurements. `single_star.py` in the repository gives the calculation. The catalogue fit is poor, with RUWE 4.9 and an excess noise of 1.6 mas. The trajectories above therefore depend on A and B being two separate stars.

## Scope of the image comparison

The file `joint_transits.csv` contains fitted positions from a two-component model of 100 Gaia DR4 EPOCH_IMAGE transits of A. This comparison shares observations with the centroid analysis and retains the transit flagged above. It starts from previously fitted image positions and the rounded pair solution of 153.53 mas at 48.02°. Its soft L1 scale is 1 mas. The image model has substantial residuals. Use it as a sensitivity check. The package does not repeat the underlying pixel extraction or calibration.

The [observing note and separate photometry check](https://github.com/rufsmurf/l106-69-photometry#checking-the-photometry) give the ASAS-SN exposure table and visit-average calculation. That script uses supplied reference levels.

## Sources and credits

This work uses data from [ESA’s Gaia mission](https://www.cosmos.esa.int/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). The Gaia tables are distributed under [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/), credit ESA/Gaia/DPAC. National institutions, especially participants in the Gaia Multilateral Agreement, funded DPAC. See [Gaia Collaboration 2016](https://doi.org/10.1051/0004-6361/201629272), [Gaia Collaboration 2026](https://arxiv.org/abs/2612.06191) and [Hernández et al. 2026](https://arxiv.org/abs/2612.03167).

AI assistants performed the data analysis, wrote the code and helped draft this material for the independent project led by Rufus Krauss.
