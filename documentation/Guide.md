# Learning the rotation curve fitter

## 1   Read one measurement

Open Explore.html and select DDO154. The horizontal axis tells you how far a ring of gas lies from the galaxy center. The vertical axis gives its inferred orbital speed. Astronomers use shifts in spectral lines to infer motion along our line of sight. The catalog has already corrected for inclination. Dividing the speeds by sin(i) again would introduce an error.

The first row gives radius 0.49 kpc, velocity 13.8 km/s, and uncertainty 1.6 km/s. One kiloparsec is about 3.086 x 10^19 m. A ring represents an estimate from a velocity field. Neighboring rings can share errors, especially when a telescope beam spans several rings.

For circular motion, the inward acceleration is v²/r. For a spherical distribution, Newton's shell theorem gives GM(<r)/r². Equating the two gives v² = GM(<r)/r. If the enclosed mass stops increasing, doubling r reduces speed by a factor of sqrt(2). If speed remains constant, the inferred spherical mass must grow in proportion to radius. A flattened disk requires its own gravitational field calculation. SPARC supplies these disk templates.

Exercise. Assume a spherical source produces 100 km/s at 10 kpc. Using G = 4.30091727 x 10^-6 in our units, compute M = v²r/G. You should get about 2.33 x 10^10 solar masses. Repeat at 20 kpc for the same speed.

## 2   Turn starlight into a prediction

The stellar mass-to-light ratio u tells us how much stellar mass to assign per unit infrared luminosity. Doubling stellar mass doubles its gravitational acceleration, so the corresponding speed grows by sqrt(2). Acceleration adds linearly. This is why we combine squared speeds.

The first DDO154 ring has gas 3.74, unit disk 12.31 and no bulge. At u = 0.5 the baryonic squared speed B is 3.74² + 0.5 x 12.31² = 89.75565 (km/s)². Its square root is about 9.47 km/s. The standardized residual is (13.8 - 9.47)/1.6 = 2.70. This ring contributes about 7.3 to chi-square. One ring cannot establish a halo.

Some gas distributions produce an outward force near the center. A negative template number denotes direction. In models/__init__.py, bary uses v times abs(v). Squaring every number would erase the sign. The observed circular speed is still a nonnegative magnitude.

Try changing ml from 0.5 to 0.8 in notebook 01 by calling bary(d[0], ml=0.8). Predict the direction of the change first. Does increasing u necessarily improve the entire curve?

## 3   Build a halo from shells

A thin spherical shell of thickness dr has volume approximately 4 pi r² dr. Multiply by density and sum up to the observed radius. In calculus the sum becomes M = integral of 4 pi t² density(t) dt from 0 to r. The units are solar masses because the volume cancels the inverse volume in density.

For NFW, set x = r/rs. Density is rho/[x(1+x)²]. The remaining dimensionless integrand is x/(1+x)². Write it as 1/(1+x) - 1/(1+x)². Integration gives ln(1+x) - x/(1+x). At small radii mass grows approximately as r², and the halo speed grows as sqrt(r). Density diverges, but the enclosed mass goes to zero.

Burkert uses rho/[(1+x)(1+x²)]. Near the origin the density approaches rho, so M approaches 4 pi rho r³/3 and speed is proportional to r. This distinction is why inner measurements matter. A large constant-density region can constrain density while leaving the core radius almost unknown.

Einasto uses rho exp[2(1-x^alpha)/alpha]. Its logarithmic slope is -2 x^alpha. At rs the slope is -2. A smaller positive alpha causes a slower change in slope with logarithmic radius. The substitution z = 2 x^alpha/alpha turns the mass integral into a lower incomplete gamma function. Page 2 of the report gives the prefactor. The code uses a convergent positive series, avoiding subtraction of nearly equal numbers.

Numerical check. Split 0 to r into N equal intervals. At each midpoint t evaluate 4 pi t² density(t) times r/N. Sum them. Read test_integral, change N from 10,000 to 100 and inspect the relative error. A midpoint never evaluates the NFW singularity at zero.

## 4   Change the acceleration law

The MOND option forms the Newtonian baryonic acceleration gN = B/r and predicts g = gN/[1 - exp(-sqrt(gN/a0))]. At high acceleration the exponential is negligible. At low acceleration, 1 - exp(-x) is approximately x. Then g approaches sqrt(gN a0). For a distant point mass this implies v^4 approaches G M a0, independent of radius.

Convert a0 = 1.2 x 10^-10 m/s² by dividing by 1,000 to get km/s² and multiplying by 3.08568 x 10^16 km/kpc. The result is 3702.81 (km/s)²/kpc. For DDO154's first ring the MOND speed is about 21.22 km/s. It overshoots despite the baryon-only prediction falling short. Inspect the remaining rings and try the free stellar normalization.

## 5   Understand the optimizer

The objective is chi-square = sum of [(observed - predicted)/error]². A 5 km/s discrepancy contributes 25 for a 1 km/s uncertainty and only one for a 5 km/s uncertainty. If velocity errors are independent normal variables with known standard deviations, minimizing this objective maximizes the likelihood.

The solver works in natural logs. Taking a step of ln(2) doubles a parameter, whether its initial value was 1 or 10 million. In two dimensions the search keeps a triangle of trial points. It tries reflecting the worst vertex across the opposite side, expanding a successful move, contracting a failed one, or shrinking the triangle. Three starts reduce the risk of a poor local solution. A tiny triangle can still collapse onto a bound.

Open analysis/fitting.py. Trace fit to objective, residual, predict and back to simplex. The output spread is the largest final objective minus the smallest across starts. A large spread tells you to try more initial conditions. It cannot tell you which minimum is globally optimal.

Exercise. In a copy, add a start at rho = 3e7, rs = 3, ml = 0.65, alpha = 0.45. Refit flagged Einasto rows. Count improvements exceeding one chi-square unit. Keep the original data and report your changes separately.

## 6   Compare models fairly

With n data and k fitted parameters, reduced chi-square divides by n-k. Values near one are plausible when the likelihood and error model are reasonable. Values below one can also signal exaggerated uncertainties or correlations.

For DDO154 the Burkert fit has chi-square 12.436 and k = 2. With n = 12, AICc equals 12.436 + 4 + 12/9 = 17.770. Einasto gives 7.788 + 6 + 24/8 = 16.788. Raw chi-square falls by 4.65, yet the AICc advantage is only 0.98. The Einasto optimum also carries a boundary flag. A claim of decisive preference would be hard to defend.

AIC adds 2k. BIC adds k ln(n). Lower scores are preferred for a shared dataset and likelihood. They are not probabilities. AICc becomes undefined for n <= k+1. Compare paired cases because a different missing-data pattern could otherwise create an apparent change.

Exercise. Compute the two BIC scores for DDO154. Then repeat for a hypothetical 150 rings with unchanged chi-square difference. Which penalty changes and why is that hypothetical example only illustrative?

## 7   Learn what an error bar means

The Jacobian J contains how much each standardized residual changes when a log parameter moves slightly. Near a well-behaved optimum the objective resembles a bowl. The inverse of J transpose J approximates the covariance. The square root of each diagonal element estimates a log standard error. Exponentiating log estimate plus or minus 1.96 such errors gives asymmetric limits. These are local approximations. The calculation assumes the supplied velocity errors are known.

When increasing density and decreasing scale radius produce almost the same curve, the bowl becomes a narrow valley. Large correlations and sensitivity to bounds then matter more than the number of decimal places. An interval extending beyond the search limits should not be read as a physically allowed range.

Run python simulation.py. It creates 100 synthetic Burkert curves for each of two radial coverages with a true 4 kpc scale, density 2 x 10^7 solar masses/kpc³ and Gaussian noise of 2 km/s. Extended curves reach 30 kpc. Their median recovered scale is 4.012 kpc, with 91/100 intervals containing the truth. Inner-only curves stop at 1.5 kpc. Among 79 available scale intervals, 72 cover the truth, with another 21 unavailable. This is a small controlled experiment, not a calibration for real SPARC errors.

## 8   Own the investigation

Trace the workflow from catalog.py to batch.py to population.py. The first constructs physical inputs, the second runs the same engine over scenarios and the third pairs results by galaxy. Use benchmark.py to understand why published acceleration statistics differ from velocity statistics. The README maps the interface, figure and testing modules.

Notebook 02 asks whether selecting a different inner sample changes the result. One ring admits 133 galaxies. Three admit 75 and five admit 44. The fraction with smaller Burkert inner RMS is approximately 73%, 75% and 73%. Similar percentages do not guarantee identical sample composition.

Suggested extension. Replace the fixed 2 kpc cutoff with one disk scale length using Rd from the catalog. Exclude missing or nonpositive scale lengths explicitly. Require at least three rings by each definition. Pair galaxy IDs, count reversals and examine their brightness and resolution. Record the rule before viewing the result. Preserve a table of excluded objects and reasons.

Before discussing the project, reproduce one curve, derive one limiting case, change one assumption, run the tests and explain one failed fit. Keep a dated research log that distinguishes your own decisions from generated code.
