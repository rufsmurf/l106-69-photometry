# L 106-69 (LHS 2757) | Possible microlensing in December 2026

**Rufus Krauss | 2 January 2027 | Version 2.7.1 | Preliminary observing note**

## What was seen?

Two surveys recorded extra light at the position of L 106-69 on three nights. On 27 and 29 December, the measurements were consistent with the usual brightness.

| Date | Survey | Filter | Extra light |
|---|---|---|---:|
| 17 December 2026 | ATLAS | Orange | **6.1 ± 1.4%** |
| 18 December 2026 | ASAS-SN | g | **29.8 ± 7.7%** |
| 21 December 2026 | ASAS-SN | g | **13.6 ± 5.1%** |
| 27 December 2026 | ATLAS | Orange | 0.8 ± 2.6% |
| 29 December 2026 | ASAS-SN | g | 3.0 ± 4.7% |

For 17 December the table gives ChatGPT's direct measurement of the four ATLAS images. The other values are Claude's. The 27 December value comes from ATLAS forced photometry. For 17 December, ATLAS forced photometry of the same four images agrees within the uncertainties.

## How certain is it?

**The timing and the measured increases are consistent with some microlensing models. The cause remains uncertain.**

The microlensing hypothesis involves three stars. L 106-69 is a nearby red dwarf. Gaia measurements suggest that the background object may be two stars, A and B. If so, L 106-69 may have passed almost directly in front of A and magnified its light. B would have been too far to one side for noticeable magnification.

Four fits to Gaia DR4 epoch data, all assuming two background stars, place the closest approach to A on 17–18 December.

On 27 and 29 December, the four two-source models predict median increases of just 0.1–0.4%, much smaller than the measurement uncertainties. A flare that had already faded would also fit these two measurements.

Both surveys observed from the same site in South Africa. The ASAS-SN observations of 18 and 21 December were in twilight, and the 21 December result alone is weak evidence. A flare, other variability of the red dwarf or measurement errors remain possible. Astronomers have not independently reviewed the analysis.

## What is still missing?

- A light curve showing the shape and duration of the peak.
- Confirmation from another observing site.
- Proof that A and B are separate stars.
- Matching reference observations for any additional December images, taken with the same telescope, camera and filter.

## How you can help

I would particularly like to hear from anyone with images of this field taken between **10 and 31 December 2026**.

If you have December images, please observe the field again in **late January or February 2027** with the same equipment to establish a reference brightness.

## How this star was found

On 19 December 2026 AI assistants searched public Gaia data for nearby stars that would pass in front of a distant star and magnify its light.

From the Gaia Catalogue of Nearby Stars they selected 10,930 stars with parallax above 10 mas, proper motion above 300 mas/yr, G between 9 and 19 and RUWE below 1.4. Their paths were compared with Gaia DR4 stars for 2027-2037. This gave 430 pairs passing within 1 arcsec, six of them within 10 mas. L 106-69 was one of the six, with a predicted passage on 14 January 2027.

The background object had a poor Gaia fit, so its individual measurements were examined. Those with multiple light peaks pointed to 16-18 December 2026 instead. Only then were public ASAS-SN data checked, and they showed extra light on 18 December.

The passage itself was not a new prediction. The same day, a literature check showed that Klüter et al. had listed it in 2018 (see Earlier predictions). A first note was posted here on 20 December. The ATLAS data and the ASAS-SN data of 21 December were added on 24 December. The measurements of 27 and 29 December were added on 2 January 2027.

## Measurements

The ASAS-SN values are increases in the combined, unresolved light over its reference level. For 17 December ATLAS appears twice, for the same four exposures. The direct measurement on the images is the main result and is a relative increase. Claude's forced-photometry results are differences in percentage points (pp) between normalised fluxes. The differences of 7.5 and 0.8 points correspond to relative increases of 7.4% and 0.8%. ChatGPT's results are reported as relative increases. The two columns use the same underlying observations. Exposure counts refer to Claude's analysis. For 18 and 21 December, ChatGPT's check of 30 December is listed. Its earlier check of 24 December, published up to version 2.7, gave +21.2 ± 10.9% and +10.2 ± 3.6% from the same ASAS-SN measurements. Both checks used five exposures on 18 December and nine on 21 December. The earlier check used separate reference levels for sharper and less sharp images from each camera. The later check used one reference level per camera. This accounts for most of the change in the estimated brightness. The later check also used different weights and a different method to estimate the uncertainties. The results agree within their uncertainties. The ChatGPT results are listed for comparison, without reproduction scripts. The ASAS-SN scripts start from the exported light curve, `atlas_nightly.py` from the forced-photometry measurements, and `atlas_images.py` from the extracted aperture fluxes. The original image extraction is not repeated here. For the direct measurement, the uncertainty of 1.2% combines in quadrature the 0.9% scatter across 54 other nights and the 0.8% scatter among 59 quiet field stars on 17 December. The 6.1 ± 1.4% at the top of this page is the ChatGPT value, which has the larger uncertainty.

| Date and time (UTC) | Survey | Filter | Exposures | Claude | ChatGPT |
|---|---|---|---:|---:|---:|
| 17 Dec 2026 01:52 | ATLAS South Africa, measured on the images | o | 4 | +6.2 ± 1.2% | +6.1 ± 1.4% |
| 17 Dec 2026 01:52 | ATLAS South Africa, forced photometry | o | 4 | +7.5 ± 2.6 pp | +6.5 ± 3.0% |
| 18 Dec 2026 02:20 | ASAS-SN | g | 8 | +29.8 ± 7.7% | +24.0 ± 11.3% |
| 21 Dec 2026 02:08 | ASAS-SN | g | 9 | +13.6 ± 5.1% | +12.6 ± 3.0% |
| 27 Dec 2026 01:57 | ATLAS South Africa, forced photometry | o | 3 | +0.8 ± 2.6 pp | +0.6 ± 3.0% |
| 29 Dec 2026 01:58 | ASAS-SN | g | 8 | +3.0 ± 4.7% | +2.6 ± 5.5% |

All measurements in this table were made at Sutherland, South Africa. The ATLAS and ASAS-SN measurements retained here are from different nights. The ASAS-SN measurements used cameras bm, bn and bp. On 18 and 21 December the target was 40 degrees above the horizon during the ASAS-SN observations, and the Sun was 12 and 14 degrees below it. On 29 December the target was at 42 degrees and the Sun at -17 degrees. During the ATLAS observations the target was at 37 degrees on 17 December and 42 degrees on 27 December, with the Sun at -17 degrees both times.

The December ASAS-SN rows are preliminary and may change.

## Where to look

L 106-69 is a red dwarf at about 26 pc (86 light-years). Its proper motion is approximately 0.79 arcsec/year. Its Gaia magnitudes are G = 13.07 and RP = 11.84. The unresolved object is approximately g = 14.9 in ASAS-SN.

### Position of L 106-69 (ICRS)

| Epoch | RA | Dec |
|---|---|---|
| 2000.0 | 13:33:56.62 | -67:53:51.6 |
| 2017.0 | 13:33:54.45 | -67:53:57.0 |
| 2026.97 | 13:33:53.17 | -67:54:00.2 |

The epoch matters when identifying the star on archival images. At J2017.0 the foreground star was about 7.8 arcsec from the fixed ASAS-SN measurement position.

### Gaia identifiers

| Object | Release | Source ID |
|---|---|---|
| L 106-69, foreground star | DR2, DR3, DR4 | 5845300239052540416 |
| Background object, listed as one source | DR2, DR3 | 5845300239052538368 |
| Star A, the one that would be magnified | DR4 main catalogue and epoch data | 5845300239062160512 |
| Star B, too far to the side | DR4 epoch data only | 5845300239062160384 |

The foreground star is 2MASS 13335661-6753515. The background object is 2MASS 13335320-6753599 and has Gaia DR3 G = 15.76.

## Earlier predictions

[Klüter et al. (2018)](https://dc.g-vo.org/amlensing/q2/q/form), A&A 620, A175, listed L 106-69 and the background object as event 5845300239052540416-16. Their prediction from Gaia DR2 was 2026.91 ± 0.15, with a minimum separation of 15 ± 117 mas.

[McGill et al. (2020)](https://academic.oup.com/mnrasl/article/498/1/L6/5865146), MNRAS 498, L6, included this event from Klüter et al. It failed their own reliability criterion. The background object was brighter than G = 18 but had neither parallax nor proper motion in DR2 (Psi = 1.97).

The prediction predates this work. The question here is whether the photometry during the passage shows the expected magnification.

## Checking the photometry

### ASAS-SN

[Download the full ASAS-SN Sky Patrol V3 export for source 126010643](https://asassn-v3.ifa.hawaii.edu/v3/stars/126010643/lc?format=csv&cols=full&band=all).

The `jd` column gives UTC. The `bjd` column uses TDB.

The measurement aperture is centred on the background object. Over the years L 106-69 has moved into it. A single reference flux for the entire archive would therefore be inappropriate.

The primary analysis uses medians by camera in intervals of 365.25 days starting at JD 2458000, with more than 20 reference exposures each. For measurements from 1 January 2025 onward, a single reference interval ending before 1 December 2026 is used. The preceding annual reference sample extends into September 2025 and therefore overlaps this interval. Nights are grouped by floor(jd - 0.3). Across 1,080 earlier nights since 2018 with at least five good exposures, the nightly scatter was 3.0%. The largest earlier increase was 12.3%.

The nights of 18 and 21 December were observed in twilight. Nineteen earlier nights from Sutherland with the Sun between -16 and -10 degrees give a mean change of 0.0 ± 1.1%, a scatter of 4.6% and a largest increase of 9.7%. There is no sign of a fixed offset, so none is subtracted. The larger scatter of 4.6% is used in the uncertainties of 18 and 21 December. With this uncertainty the 21 December result on its own is weak evidence. `asassn_twilight.py` repeats the calculation.

On 29 December the Sun was 16.9 degrees below the horizon, just outside that twilight range. The uncertainty of 4.7% therefore uses the scatter of 3.0% of all earlier nights. Eight of the nine exposures pass the quality cut. ASAS-SN also took three exposures each on 27 December, 30 December and 1 January. None of these three visits has the five good exposures required here.

A separate ChatGPT analysis did subtract a twilight offset for each camera, estimated from seven, two and four earlier measurements. That gives +25.7 ± 7.1% on 18 December and +10.4 ± 4.1% on 21 December. It is not adopted here because the larger sample of nineteen nights shows no significant offset. A small offset is not excluded.

As a check, straight lines were fitted separately to the camera measurements from January 2024 through November 2026. These follow the slow drift in flux.

| Reference method | 18 December | 21 December |
|---|---:|---:|
| Median by camera and period | +29.8% | +13.6% |
| Straight line by camera | +29.1% | +13.1% |

The 18 December visit comprised three sets of simultaneous exposures from 02:18:54 to 02:21:35 UTC. The choice of exposures matters.

| Selection on 18 December | Excess with straight-line reference |
|---|---:|
| Eight exposures passing the adopted mask | +29.1% |
| All nine exposures | +30.8% |
| Five exposures with no quality flags | +25.1% |
| Each camera omitted in turn | +25.1% to +32.2% |

The straight-line calculation uses inverse-variance weights and iterative four-sigma clipping with a robust scale. The primary selection for that calculation requires `(quality & 0x617) == 0` and positive finite errors. All nine exposures on 15 December fail that cut.

The formal uncertainty of the eight-exposure straight-line result is 4.25 percentage points. Scaling it by 1.073 from historical nightly scatter gives 4.56 points. The exposures disagree more than their quoted errors suggest and share observing conditions. The uncertainty on the primary result in the first table is larger.

### ASAS-SN comparison stars

We applied the same selection criteria and reference method to the comparison stars. On 18 December all ten had six accepted exposures from bn and bp and none from bm. The target also had two from bm. With bn and bp alone the target excess is 33.7%.

| Night | Stars | Median change | Largest increase |
|---|---:|---:|---:|
| 18 December | 10 | -1.2% | +5.4% |
| 21 December | 16 | +0.4% | +10.4% |

The star with the largest increase on 21 December had an uncertainty of 13 percentage points. The next largest increase was 4.5%.

### ATLAS

Two analyses of the same four exposures show extra light. Neither establishes microlensing. The target is bright, at magnitude 12.8 in orange, and the position of the ATLAS forced photometry is fixed on the background object.

**Forced photometry.** Four exposures were available on 17 December and three on 27 December. For each star, including L 106-69, we divided the nightly median flux by its median over nights before 11 December. We then divided the normalised flux of L 106-69 by the median normalised flux of the four comparison stars. In the latest reduction this gives +9.2% on 17 December and +2.6% on 27 December, against a median of +1.7% on the five nights in the 60 days before 11 December. Using the unrounded values, the differences are 7.5 percentage points on 17 December and 0.8 percentage points on 27 December. The standard deviation of the differences on 44 earlier nights was 2.6 percentage points. Four comparison stars were available on 43 of those nights and three on one. Expressed as relative changes, the same 44 nights also give a scatter of 2.6%. The largest difference among those nights was 10.7 points, so in this reduction the increase of 17 December is not exceptional on its own. `atlas_nightly.py` repeats the calculation for all three accepted reductions.

We requested the ATLAS forced photometry six times. The values can change between requests. Three results were discarded because too many of the measurements failed. The three accepted reductions give for 17 December:

| Reduction | Difference | Largest of 44 earlier nights |
|---|---:|---:|
| First, 23 December | +6.8 ± 1.6 pp | +4.1 pp |
| Second, 24 December | +6.1 ± 1.9 pp | +4.1 pp |
| Third and latest, 28 December | +7.5 ± 2.6 pp | +10.7 pp |

Version 2.6.1 used the second reduction. We now use the third because it is the only one of the three that includes 27 December.

- Two comparison stars, 5845300445210992384 and 5845299517498001152, stayed within about half a percentage point of their recent levels on 17 December in all three reductions. Each comparison star is measured against the other four objects, including the target.
- In the first reduction all four remained within 0.7 points.
- The other two differed by +7.9 and -5.2 points in the second reduction, and by +1.7 and -4.9 points in the latest. In both reductions these two also had outliers beyond -20 points on earlier nights.
- On 27 December all four comparison stars remained within 0.6 points.

ChatGPT used the latest reduction for its separate calculation. An earlier calculation with the first reduction gave +8.4 ± 2.8%. These reductions are repeated measurements of the same images.

**Direct measurement on the images.** ChatGPT measured the four ATLAS images of 17 December directly, without using the ATLAS forced photometry, and compared L 106-69 with up to 40 of the nearest suitable stars on each image. The unresolved light was 6.1 ± 1.4% brighter than normal. All four images show the increase. None of the 54 other nights with the same telescope reached it; the highest was 2.3%. The peak pixels were at 23-29% of the saturation level given in the image headers. A joint correction for airmass, image sharpness, sky level, camera position and slow variations lowers the value to 4.5%. The increase does not show by itself whether it was microlensing or a flare. `atlas_images.py` repeats Claude's separate calculation, which gives 6.2 ± 1.2%.

### OGLE

Andrzej Udalski (OGLE) kindly provided the following photometry (private communication, December 2026, cited with permission).

| Object | Date | Magnitude |
|---|---|---|
| Background object, OGLE-IV GD1999.28.14919 | calibrated value, date not given | I = 14.857, V-I = 1.069 |
| Unresolved blend with L 106-69 | 13 May 2026 | I = 11.578 |
| Unresolved blend with L 106-69 | night of 24-25 December 2026 | I = 11.585 |

The statistical accuracy is about 0.01 mag. The zero-point uncertainty is also about 0.01 mag. If A and B are two stars, OGLE measures them together.

- **December compared with May: -0.6 ± 1.3%.** A shared photometric zero point cancels in the comparison, assuming independent statistical errors. If the light was normal in May and L 106-69 itself was constant, any excess on 24-25 December was below 1.5% (one-sided 95% limit).
- **This does not decide between lensing and constant light.** The four two-source models predict only 0.1-0.3% extra light in I that night, about a week after their predicted closest approach. It does not measure the light on 17, 18 or 21 December.
- **The background object supplies 4.9 ± 0.1% of the blend in I.** With V = 14.4 for L 106-69, estimated from Gaia, it supplies about 20% in V. If A gives 55% of that light, its share is about 2.7% in I and 11% in V. This agrees with the trend of the fractions assumed below, which are unchanged.

Under the single-source catalogue solution, the predicted peak around 14 January 2027 is about 4% in I. `ogle_check.py` calculates the comparison between May and December, the I-band light fractions and the expected detection significance of a 4% rise.

## Comparison with the lens models

The Gaia DR4 main catalogue has one entry for the background object, 5845300239062160512. Epoch data are also published under 5845300239062160384, which has no entry in the main catalogue. The evidence that there are two stars, A and B, comes from the individual along-scan measurements. After excluding one transit flagged as blended, 28 paired transits suggest a separation of about 154 mas between A and B at epoch 2017.5.

Star A appears to supply about 55% of the combined Gaia G light of A and B. The ground-based observations show L 106-69, A and B as one point of light. In these models L 106-69 passes almost directly in front of A. Star B lies about 17 Einstein radii away from A, so its light is hardly magnified.

The assumed lens mass is 0.25 ± 0.03 solar masses. The corresponding Einstein radius is about 8.8 mas and the Einstein crossing time about four days.

The estimated fractions of the total unresolved light supplied by star A are 14 ± 2% in g and 4.4 ± 0.6% in ATLAS orange. These are assumptions informed by Gaia photometry, with stars A and B assumed to have the same colour. They are not independent measurements of A in these filters. The orange fraction was estimated after seeing the ATLAS result.

The four trajectories use two ways of measuring star A in Gaia DR4, each with its parallax either fixed at zero or fitted freely. The photometric measurements during the passage were not used to fit the trajectories.

| Model | Gaia measurement | Source parallax | Closest approach, December 2026 (UTC) | Minimum separation |
|---|---|---|---|---:|
| 1 | Along-scan centroids | Fixed at zero | 18 Dec 16:19 | 1.6 (0.6-3.3) mas |
| 2 | Along-scan centroids | Fitted | 18 Dec 12:28 | 2.8 (1.6-4.1) mas |
| 3 | Image model | Fixed at zero | 17 Dec 21:18 | 5.4 (4.1-6.8) mas |
| 4 | Image model | Fitted | 17 Dec 13:14 | 6.3 (5.0-7.6) mas |

The times and minimum separations are best-fit values. The ranges in brackets give the 16th and 84th percentiles of the minimum separation from 4,000 draws. The percentiles exclude orbital motion of the pair and calibration errors. The differences between the models are much larger than the rounding of the times to the minute.

### Predicted excess in the combined light

Model entries give relative increases in percent, with the median and the 16th-84th percentiles from 4,000 draws evaluated at the observation times. The column for 17 December lists the direct measurement first and the forced photometry (FP) second. The FP values from Claude are in percentage points. Other measurements are reported in percent.

| Model or measurement | 17 Dec, ATLAS o | 18 Dec, ASAS-SN g | 21 Dec, ASAS-SN g | 27 Dec, ATLAS o | 29 Dec, ASAS-SN g |
|---|---:|---:|---:|---:|---:|
| 1 | 5.9 (4.2-7.9) | 42.8 (22.8-75.9) | 10.9 (8.2-13.7) | 0.2 (0.2-0.3) | 0.4 (0.3-0.4) |
| 2 | 5.3 (3.8-7.3) | 28.8 (17.2-51.8) | 8.8 (6.8-11.3) | 0.2 (0.2-0.2) | 0.3 (0.3-0.4) |
| 3 | 3.1 (2.0-5.1) | 10.8 (7.1-16.5) | 4.5 (3.1-6.8) | 0.2 (0.1-0.2) | 0.3 (0.2-0.4) |
| 4 | 2.5 (1.7-3.8) | 8.0 (5.4-11.9) | 3.4 (2.3-5.1) | 0.1 (0.1-0.2) | 0.2 (0.2-0.3) |
| Measured, Claude | 6.2 ± 1.2; FP 7.5 ± 2.6 pp | 29.8 ± 7.7 | 13.6 ± 5.1 | FP 0.8 ± 2.6 pp | 3.0 ± 4.7 |
| Measured, ChatGPT | 6.1 ± 1.4; FP 6.5 ± 3.0 | 24.0 ± 11.3 | 12.6 ± 3.0 | FP 0.6 ± 3.0 | 2.6 ± 5.5 |

Models 1 and 2 agree best with the observations of 17, 18 and 21 December. Model 4 agrees least well. All four agree with the later two nights, which therefore do not separate the models. The comparison was made retrospectively.

[GAIA.md](GAIA.md) describes the astrometric calculation and sensitivity checks in more detail.

### Search for earlier flares in TESS

A flare on L 106-69 could imitate a short brightening. TESS observed the star in sectors 11, 12, 38, 65, 100 and 101 (2019-2026), for 120.0 days of usable data. We searched our own pixel photometry and the public QLP light curves of the same images, using a 0.6-day running median as the baseline.

- **No two consecutive exposures were more than 4.5 sigma above the baseline.** The highest pair reached 2.6 sigma in our photometry and 3.2 sigma in QLP.
- **One 30-minute exposure in sector 11 was high** (12 May 2019, BTJD 1616.4311): +2.1% in our photometry and +1.1% in QLP. It is probably an image artefact. About 98% of the extra light in the aperture fell in one pixel column, compared with 41% expected from our model of L 106-69. The neighbouring pixels did not brighten as they would for a star.
- **Sectors 65, 100 and 101 have 200-second exposures and cover 61.7 days.** There, no single exposure rose by more than 1.3% in our photometry or 1.8% in QLP. A flare giving +30% in g for three minutes would give roughly 2-5% in at least one such exposure, assuming a 9000 K flare on a 3300 K star that contributes 74% of the combined g light.

This suggests that such flares are not frequent. It does not exclude a flare on 18 December 2026. TESS observes redder light, and flares shorter than an exposure are diluted, especially in the 30-minute data. A slow outburst lasting days could be partly removed by the baseline.

`tess_flares.py` repeats the search from the supplied light curves. It does not repeat the pixel photometry. ChatGPT made the photometry and Claude wrote this search. ChatGPT then repeated the search with separate code.

## If the background object is one star

With source parallax set to zero, the catalogue position and proper motion place closest approach on 14 January 2027 at 5.7 mas. A new fit to the 73 usable transits without multiple peaks gives the same day, with a 95% range of 7-18 January and 0.8-8.7 mas. The extra light on 17, 18 and 21 December would be below 0.1%, and the peak in January about 20% in the combined g light (95% range 9% to more than 100%). This assumes a lens of 0.25 solar masses and that the background object supplies 26% of the combined g light. If it is one star, lensing does not explain the December measurements.

The epoch data favour two stars. Gaia recorded more than one peak in 30 of the 35 transits in which the fitted pair would be separated by more than 110 mas along the scan, and in none of the other 68. The pair was fitted to these same multi-peak transits, so this is a consistency check and not an independent proof. Photometry around 14 January 2027 can test the single-star case. `single_star.py` gives the calculation.

## What remains uncertain

- It is not proven that the background object is two stars. All four models depend on this. The DR4 main catalogue fits it as a single star. That fit is poor (RUWE 4.9). The section [If the background object is one star](#if-the-background-object-is-one-star) gives the prediction for that case.
- The December ASAS-SN measurements are provisional. The result on 18 December is sensitive to exposure selection.
- The ASAS-SN nights of 18 and 21 December were observed in twilight. The scatter was 4.6% on the 19 earlier twilight nights, compared with 3.0% across all 1,080 earlier nights. A colour-dependent twilight effect specific to these two nights cannot be excluded.
- There is no good ASAS-SN night between 30 August and 18 December 2026. The onset of the brightening is therefore poorly constrained.
- Both surveys observed from the same site. The measurements are on different nights and in two different filters.
- Unstable comparison stars limit the weight of the ATLAS forced photometry. In its latest reduction an earlier night rose more than 17 December did. The direct measurement uses the same four images with other comparison stars, so the two results are not independent.
- The centroid measurements span roughly 2015-2020. Extrapolation to December 2026 magnifies small errors in proper motion. Omitting one 180-day group at a time gives minimum separations of about 0.3-6.6 mas across the two centroid models. This is a sensitivity check, not a confidence interval.
- The image model has substantial residuals and shares observations with the centroid analysis. The four trajectories are not independent predictions.
- The estimated light fractions depend on the interpretation of the background pair. The available Gaia G measurements of A and B are few and unpaired.
- A flare, other variability of L 106-69 or photometric errors could account for some or all of the excess.
- The two analyses were carried out by AI assistants using the same observations. They have not been independently reviewed by astronomers.

## Observations that would help

Please check any images covering **10-31 December 2026**. A time series from another telescope would help establish the shape and duration of the brightening. A constant light curve would also be useful.

Please also obtain a reference sequence in **late January or February 2027 with the same telescope, camera and filter**, checking that the brightness has stabilised.

Measure the unresolved light, preferably in g or B. V or r would also help. Repeating one filter on several nights is preferable to using many filters on one night. Relative precision near 1% per night would be useful if feasible.

Please retain exposure midpoints in UTC, filter, relative fluxes or magnitudes, uncertainties and information on comparison stars. Check saturation, colour-dependent extinction and sky background.

## Files and reproduction

| File | Contents |
|---|---|
| `measurements.csv` | Observing times, exposure counts and results for five nights. Claude's ATLAS forced-photometry values are in percentage points. The ASAS-SN and ChatGPT values are in percent. The columns `claude_unit` and `chatgpt_unit` state this for each row |
| `asassn_nightly.csv` | Nightly ASAS-SN measurements and historical comparison, with the scatter of all nights in the errors |
| `asassn_nightly.py` | ASAS-SN nightly calculation. Run `python3 asassn_nightly.py asassn_export.csv` |
| `asassn_twilight.py`, `asassn_twilight.txt` | Scatter on earlier twilight nights, used for the uncertainties of 18 and 21 December |
| `asassn_export.csv` | The ASAS-SN export used here, downloaded on 1 January 2027 |
| `asassn_field_stars.csv` | The comparison stars on 18 and 21 December, by Sky Patrol source number |
| `atlas_nights.csv` | ATLAS South Africa, orange, from 60 days before 11 December 2026: target and four comparison stars, in percent relative to the median of the comparison stars (latest reduction) |
| `atlas_nightly.py` | ATLAS calculation for the three accepted reductions |
| `atlas/latest`, `atlas/second`, `atlas/first` | The ATLAS forced photometry used: target and four field stars |
| `atlas_images.py` | Direct measurement of L 106-69 on ATLAS images compared with other nights. Needs NumPy |
| `atlas_image_fluxes.csv`, `atlas_image_list.csv` | Fluxes measured on 258 orange images of ATLAS South Africa, and the list of images |
| [METHOD.md](METHOD.md), `nearest_stars.py` | How I compare the star with its 40 nearest neighbours on new images, how the error is estimated, with code and an invented example. It contains no new measurements |
| `lens_models.py` | Expected light changes for the four trajectories. Reads the ZIP and `measurements.csv`. Needs NumPy and Astropy |
| `lens_models.csv` | Best-fit closest approaches and predicted excesses from 4,000 draws |
| `visit.csv` | Individual ASAS-SN exposures on 18 December and supplied reference levels |
| `check_visit.py` | Check of the 18 December visit using the straight-line reference method |
| `tess_lightcurves.csv` | TESS light curves of six sectors: our pixel photometry and QLP |
| `tess_flares.py`, `tess_flares.txt` | Search for flares in those light curves, with the output. Needs NumPy and SciPy |
| `tess_sector11_difference.csv` | The high exposure of 12 May 2019 minus the median of the four exposures before and the four after it, with a small background correction, 11 by 11 pixels, in electrons per second |
| `ogle_check.py`, `ogle_check.txt` | What the OGLE magnitudes say about late December and the background light, with the output. Needs NumPy |
| `single_star.py`, `single_star.txt` | Closest approach and predicted light if the background object is one star, with the output |
| [GAIA.md](GAIA.md) | Gaia methods, data selection and sensitivity checks |
| [reproduce.py](reproduce.py) | Gaia trajectory calculation |
| [result.txt](result.txt) | Numerical output of the Gaia calculation |
| [L106-69-Gaia-review.zip](https://github.com/rufsmurf/l106-69-photometry/raw/refs/heads/main/L106-69-Gaia-review.zip) | Gaia calculation and six input tables |

To check the original 18 December visit calculation, place `visit.csv` and `check_visit.py` together and run:

```sh
python3 check_visit.py
```

This reproduces the visit averages using the supplied straight-line reference levels. It does not refit the historical baselines or calculate the Gaia trajectories.

For the Gaia calculation, extract the ZIP, open the `gaia-check` directory and run:

```sh
python3 reproduce.py
```

The calculation requires NumPy, SciPy and Astropy. Compare the output with `result.txt`. The image comparison starts from fitted positions in the supplied tables. The package does not repeat the underlying pixel extraction or calibration.

## Changes

Version 2.7.1 lists ChatGPT's later check of the ASAS-SN values of 18 and 21 December: 24.0 ± 11.3% and 12.6 ± 3.0%, instead of 21.2 ± 10.9% and 10.2 ± 3.6%. The measurements themselves, Claude's values and the lens models are unchanged.

Version 2.7 adds the ATLAS measurement of 27 December and the ASAS-SN measurement of 29 December. Both are consistent with the usual brightness. The forced photometry of 17 December now uses the latest ATLAS reduction and changes from 6.1 ± 1.9 to 7.5 ± 2.6 points. Some explanations are more precise. The direct measurement of 17 December and the ASAS-SN values of 18 and 21 December are unchanged.

Version 2.6.1 has a clearer introduction, lists the direct ATLAS measurement in the tables and explains the error estimate in METHOD.md better. No measurements or models changed.

Version 2.6 adds a direct measurement of the ATLAS images of 17 December and a page about the method. The wording about the lens is more cautious. No earlier measurements or models changed.

Version 2.5 adds OGLE-IV photometry of the background object and the blend. No earlier measurements or models changed.

Version 2.4 adds the search for earlier flares in TESS data. No measurements changed.

Version 2.3 adds how this star was found. No measurements changed.

Changes in version 2.2. The measurements and their uncertainties are unchanged.

- Completed the calculation for a single background star, which was marked as being rechecked.
- Added the results of the alternative twilight correction, which is not adopted.
- Completed the citations, acknowledgements and data terms.

Version 2.1 enlarges the uncertainties of the two ASAS-SN results from 6.8 to 7.7 and from 3.7 to 5.1 percentage points, because both nights were observed in twilight. The measured increases are unchanged.

Version 2.0.1 only clarifies the wording. There are probably two background stars, A and B, and L 106-69 would have passed almost directly in front of A. No numbers changed.

Changes from version 1.1 to 2.0:

- Added the ASAS-SN observation of 21 December and the ATLAS observation of 17 December.
- Added the historical nightly comparison and the comparison-star checks.
- Adopted camera and period medians for the main ASAS-SN results. The 18 December estimate changes from 29.1% to 29.8%. The original straight-line calculation remains available.
- Added a second analysis of the three nights and a comparison of the accepted ATLAS reductions.
- Added predicted light changes for four Gaia trajectories, including the estimated contribution of the magnified source to the unresolved light.
- Corrected the description of the background object: only one of the two DR4 source IDs is in the main catalogue.
- Added that the predicted event does not meet the reliability criterion of McGill et al.
- Added that the single-star catalogue solution predicts too little magnification to explain the December measurements. That calculation was completed in version 2.2.
- Clarified the observing conditions and the limitations of the evidence.
- Extended the request for archival images to 10-31 December and requested matching reference observations from late January 2027.

## Sources and credits

- Klüter et al. (2018), A&A 620, A175. [Prediction of astrometric microlensing events from Gaia DR2 proper motions](https://doi.org/10.1051/0004-6361/201833978). [Event catalogue](https://dc.g-vo.org/amlensing/q2/q/form).
- McGill et al. (2020), MNRAS 498, L6. [Published paper](https://academic.oup.com/mnrasl/article/498/1/L6/5865146).
- Gaia Collaboration, Smart et al. (2021), A&A 649, A6. [The Gaia Catalogue of Nearby Stars](https://doi.org/10.1051/0004-6361/202039498).
- ESA Gaia mission and Gaia Data Processing and Analysis Consortium (DPAC).
- ASAS-SN Sky Patrol V3, Shappee et al. (in preparation), [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9) and [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48). The original 20 December export used release `85548276addd484b`, serve ID `59a069d24cd114b7`, live update `43debb12c96a4b77`. The export used for the present nightly table includes 45 preliminary rows under live update `3bdfdd8602b15d00`. Live rows may change.
- ATLAS forced photometry: [Tonry et al. 2018](https://doi.org/10.1088/1538-3873/aabadf), [Smith et al. 2020](https://doi.org/10.1088/1538-3873/ab936e), [Heinze et al. 2018](https://doi.org/10.3847/1538-3881/aae47f) and Shingles et al. 2021, TNS AstroNote 2021-7.
- OGLE-IV: Udalski, A., Szymański, M. K. and Szymański, G. 2015, Acta Astronomica 65, 1, [paper](https://scixplorer.org/abs/2015AcA....65....1U/abstract). Magnitudes: A. Udalski, private communication, December 2026.
- TESS: [Ricker et al. 2015](https://doi.org/10.1117/1.JATIS.1.1.014003). QLP light curves: Huang et al. 2020, RNAAS 4, [204](https://doi.org/10.3847/2515-5172/abca2e) and [206](https://doi.org/10.3847/2515-5172/abca2d), and [Kunimoto et al. 2021](https://doi.org/10.3847/2515-5172/ac2ef0). Data from MAST, [doi:10.17909/t9-r086-e880](https://doi.org/10.17909/t9-r086-e880). TIC 341702630.

### Acknowledgements

I thank Andrzej Udalski for providing the OGLE-IV photometry and its uncertainties.

ASAS-SN is supported by the Gordon and Betty Moore Foundation through grants GBMF5490 and GBMF10501, by the Alfred P. Sloan Foundation through grants G-2021-14192 and G-2026-79678, and by the U.S. National Science Foundation through grant AST-2407205.

This work has made use of data from the Asteroid Terrestrial-impact Last Alert System (ATLAS) project. The Asteroid Terrestrial-impact Last Alert System (ATLAS) project is primarily funded to search for near earth asteroids through NASA grants NN12AR55G, 80NSSC18K0284, and 80NSSC18K1575; byproducts of the NEO search include images and catalogs from the survey area. This work was partially funded by Kepler/K2 grant J1944/80NSSC19K0112 and HST GO-15889, and STFC grants ST/T000198/1 and ST/S006109/1. The ATLAS science products have been made possible through the contributions of the University of Hawaii Institute for Astronomy, the Queen's University Belfast, the Space Telescope Science Institute, the South African Astronomical Observatory, and The Millennium Institute of Astrophysics (MAS), Chile.

This work has made use of data from the European Space Agency (ESA) mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). [GAIA.md](GAIA.md) gives the full credit.

This work includes data collected by the TESS mission, obtained from the MAST data archive at the Space Telescope Science Institute (STScI). Funding for the TESS mission is provided by the NASA Explorer Program.

### Data terms

The OGLE magnitudes are included with permission from A. Udalski. Please cite Udalski et al. (2015) if you use them.

The survey data in this repository belong to the surveys and are included only so that the calculations can be repeated. Please obtain the data from the surveys for other work and cite them as above. The Gaia tables in the ZIP are ESA/Gaia/DPAC data under [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/). `joint_transits.csv` is derived from Gaia data.

AI assistants Claude and ChatGPT performed the data analysis, wrote the code and drafted the documentation for this project led by Rufus Krauss. Independent observations and checks are welcome.
