# How I measure L 106-69 against nearby stars

**Rufus Krauss | 1 January 2027**

This page describes how I measure brightness changes of L 106-69 on a series of images taken with the same telescope and filter. It is ordinary differential photometry. No measurements are given here, only the method and the code.

## Steps

1. **Add the images of one night.** Images with the same filter and exposure time are aligned on the stars and added. Each star must also be usable on every separate image, so an overexposed star is left out.
2. **Measure every star in the same way.** Light is summed within 4 pixels of the centre of the star. The sky comes from a ring between 12 and 19 pixels. Star positions are predicted from Gaia, including the proper motion of L 106-69.
3. **Compare each star with a reference night.** For every star, the flux of the night is divided by its flux on the first night.
4. **Correct with the 40 nearest stars.** The ratio of L 106-69 is divided by the median ratio of the 40 usable stars closest to it on the sky. L 106-69 itself never takes part.
5. **Estimate the error from other stars.** Test stars within 0.25 degrees get the same treatment, each with its own 40 nearest neighbours. Stars that were picked earlier because they looked stable are not used as test stars. On average they should stay at 100%. The error is √(m² + s²), where m is the median of their deviations from 100%, in percentage points, and s is 1.4826 times the median absolute deviation from m.

## Why nearby stars?

The zero point can differ slightly across an image, and that pattern can change from night to night. Stars close to the target share most of that effect. A fixed list of stars spread over a wider area does not remove it as well.

The choice was made on other stars first, without using L 106-69. Two calculations were made separately, each on stars that did not take part in their own correction. Both gave smaller errors than a fixed list of comparison stars. The version with 40 neighbours was kept because it is simple and worked slightly better close to the target.

## Limits

- L 106-69 is very red, and most comparison stars are not. The few stars with a similar colour and brightness did not show a smaller error, so the error can be too small for L 106-69.
- The reference night has its own error, which affects all later nights in the same direction.
- The aperture also contains faint light from background stars. The result is the change in the total light at that position.
- If the exposure time changes, the comparison is only fair while the camera responds linearly and the star is not overexposed.

## Code

[`nearest_stars.py`](nearest_stars.py) compares the fluxes of each night. It also contains the function `aperture_flux` that measures one star on an image. Aligning and adding the images is not included. It needs Python 3 and numpy.

```
python3 nearest_stars.py --demo
python3 nearest_stars.py fluxes.csv TARGET_ID
```

The demo uses invented stars. The input table has the columns `id, ra, dec, test` and then one flux column per night, starting with the reference night. Coordinates are in degrees. Leave a cell empty if a star is not usable that night.

The code and calculations were made with AI assistance and checked in separate calculations.
