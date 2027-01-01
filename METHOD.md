# How I measure L 106-69 against nearby stars

**Rufus Krauss | 1 January 2027**

This page describes how I measure brightness changes of L 106-69 on a series of images taken with the same telescope and filter. It is ordinary differential photometry. No measurements are given here, only the method and the code.

## Steps

1. **Add the images of one night.** Images with the same filter and exposure time are aligned on the stars and added. Each star must also be usable on every separate image, so an overexposed star is left out.
2. **Measure every star in the same way.** Star positions are predicted from Gaia, including the proper motion of L 106-69. The sky is estimated from a ring between 12 and 19 pixels from the predicted position. The centre is then refined on the image. Sky-subtracted light is summed within an aperture of radius 4 pixels, with partial weight given to pixels at the edge.
3. **Compare each star with a reference night.** For every star, the flux of the night is divided by its flux on the first night.
4. **Correct with the 40 nearest usable stars.** Each night, the program sorts all other stars usable on both that night and the reference night by their angular distance from L 106-69. It takes the nearest 40 and divides the ratio of L 106-69 by the median of their ratios. I multiply the corrected ratio by 100, so the brightness on the reference night is 100% by definition.

   The selection rule is fixed. If a star is unusable one night, the next nearest usable star takes its place. The list can therefore change slightly from night to night. The brightness of L 106-69 plays no part in the selection.

5. **Estimate the nightly error from two groups of test stars.** Each test star gets the same treatment, using its own 40 nearest usable neighbours. Both the test star itself and L 106-69 are excluded from its correction. Stars previously selected because they looked stable are excluded from the test sample.

   - **Whole field.** All usable test stars show how well the correction works across the image.
   - **Near L 106-69.** Only test stars within 0.25° of L 106-69 are used to calculate the error bars on its light curve.

   I calculate the nightly error in exactly the same way for both groups. For each test star, I take the signed deviation of its corrected brightness from 100%, in percentage points. The error is √(m² + s²), where *m* is the median of these deviations and *s* is 1.4826 times the median absolute deviation from *m*.

   The two groups usually give different errors because they cover different parts of the image. For each group, the mean nightly error is the average of its nightly errors, excluding the reference night.

## Why nearby stars?

The zero point can differ slightly across an image, and that pattern can change from night to night. Stars close to the target share most of that effect. A fixed list of stars spread over a wider area does not remove it as well.

I tested two corrections on stars other than L 106-69: the 40 nearest neighbours and a smooth surface fitted across the image. Each test star was excluded from its own correction. Both gave smaller errors than a fixed list of comparison stars. I kept the 40 neighbours because that method is simple and worked slightly better close to the target.

## Limits

- L 106-69 is very red, and most comparison stars are not. The few stars with a similar colour and brightness did not show smaller errors. There were too few of them to establish whether the error bars underestimate the uncertainty for L 106-69.
- The script reports zero error for the reference night because its brightness is fixed at 100% by definition. The reference measurement itself has an uncertainty. An error in the reference flux of L 106-69 shifts all later measurements in the same direction.
- The aperture also contains faint light from background stars. The result is the change in the total light at that position.
- If the exposure time changes, the comparison is only fair while the camera responds linearly and the star is not overexposed.

## Code

[`nearest_stars.py`](nearest_stars.py) compares the fluxes of each night. It also contains the function `aperture_flux` that measures one star on an image. Aligning and adding the images is not included. It needs Python 3 and NumPy.

```bash
python3 nearest_stars.py --demo
python3 nearest_stars.py fluxes.csv TARGET_ID --radius 0.25
python3 nearest_stars.py fluxes.csv TARGET_ID --radius 180
```

- `--radius 0.25` (default) estimates the error near L 106-69.
- `--radius 180` estimates the error across the whole field.

The radius only determines which test stars enter the error calculation. It does not change the selection of the 40 neighbours or the measured brightness of L 106-69.

The demo uses invented stars. The input table has the columns `id, ra, dec, test` and then one flux column per night, starting with the reference night. Coordinates are in degrees. Set `test` to `1` for test stars and `0` for other stars. Leave a cell empty if a star is not usable that night.

The code and calculations were made with AI assistance and checked in separate calculations.
