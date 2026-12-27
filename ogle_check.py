"""What the two OGLE I-band blend magnitudes say, using 0.01 mag scatter and 0.01 mag zero-point uncertainty (A. Udalski, private communication, 27 December 2026).
Needs NumPy."""
import numpy as np
MAY, DEC, BACKGROUND, COLOUR = 11.578, 11.585, 14.857, 1.069
STAT = .01                                 # the shared zero point (also about 0.01) cancels below
A_SHARE, A_ERR = .549, .03                 # Gaia G share of star A in the pair, assumed the same in I
rng = np.random.default_rng(1); n = 400000
g = lambda s: rng.normal(0, s, n)
may, dec, back = MAY+g(STAT), DEC+g(STAT), BACKGROUND+g(STAT)      # shared zero point cancels in differences
d = 100*(10**(-.4*(dec-may))-1)
print('December relative to May: %+.2f +/- %.2f %%' % (100*(10**(-.4*(DEC-MAY))-1), d.std()))
print('one-sided 95%% upper limit on a brightening since May: %.1f %%' % np.percentile(d, 95))
f = 10**(-.4*(back-(may+dec)/2)); a = f*rng.normal(A_SHARE, A_ERR, n)
print('background share in I: %.2f +/- %.2f %%   star A: %.2f +/- %.2f %%' % (100*f.mean(), 100*f.std(), 100*a.mean(), 100*a.std()))
print('background V = %.3f' % (BACKGROUND+COLOUR))
e = 100*(10**(-.4*(DEC-MAY))-1)
for p in (.14, .26): print('lens predicts +%.2f %%: likelihood ratio lens / constant = %.2f' % (p, np.exp(-((e-p)**2-e**2)/2/d.std()**2)))
s = 100*np.log(10)*.4*STAT
print('4%% rise in January: %.1f sigma in one night against the mean of May and December' % (4/s/1.5**.5))
