# Defending the project

## A short opening

A useful starting question is how often the preferred explanation changes when we change the stellar mass assigned to the same light. This study compares five models on SPARC rotation curves. In 47 of 142 paired cases, fitting the stellar normalization changed the lowest AICc model. The conclusion concerns sensitivity to modeling choices. Explain which portions you personally reproduced and extended.

## Physics

1. Why use a rotation curve? Orbital speed traces the inward gravitational acceleration at different radii. A spatially resolved curve can distinguish mass distributions that predict the same outer speed.

2. Why can you use GM/r for a halo but not directly for a disk? Spherical symmetry makes the shell theorem applicable. Material outside a disk radius can still contribute a radial force. SPARC supplies disk force templates.

3. Why do the speed terms add in quadrature? Each squared circular speed divided by radius represents an acceleration. Accelerations add, with the sign preserved for outward contributions.

4. How can a cusp have finite enclosed mass? NFW density rises as 1/r, but the shell volume scales as r² dr. The product integrates to a mass proportional to r².

5. Does Einasto necessarily win because it has a shape parameter? No. Its functional form and bounds restrict its curves. It pays a complexity penalty and may have poorly constrained curvature.

6. What is being tested under MOND? A specific algebraic acceleration relation with fixed a0, no external field and the same baryonic inputs as the halo models. A poor fit does not exclude all modified gravity theories.

7. Can this distinguish axions from WIMPs? No. These are macroscopic gravitational profiles. Distinct particle models can yield similar mass distributions.

## Computation

8. Why optimize in logs? Positive variables span multiple decades. A log step corresponds to a fractional change and prevents negative densities.

9. How did you verify the equations? Compare masses with midpoint integration, check analytic limits, recover synthetic parameters and replay published acceleration fits. Each checks a different failure mode.

10. How did you handle nonconvergence? Preserve status, iteration counts and start diagnostics. Exclude incomplete comparisons from rankings. Examine the original rows before concluding the physics failed.

11. How could you improve the optimizer? Compare independent bounded least squares with multiple starts, profile weak parameters, inspect edges and add a global exploration stage. The optional SciPy script checks local refinement only.

12. Why are there 6,125 attempts? There are 175 galaxies, five models and seven scenarios. Two baseline prescriptions have no adjustable parameters. Their predictions are direct evaluations.

## Statistical reasoning

13. What assumptions make chi-square appropriate? Independent Gaussian velocity errors with known standard deviations. Correlated rings and common geometry errors undermine that approximation.

14. Why are there 148 baseline galaxies? Inclination and quality leave 153. Five more lack a complete five-way AICc comparison. The full catalog is retained in the fit table.

15. Why use paired differences? Changing the usable sample can change rankings by itself. Pairing holds galaxy identity fixed while changing one assumption.

16. What is the strongest warning in your results? Of 148 baseline leaders, 91 have a fit flag and 50 have a margin below two. These sets can overlap. Reporting winner counts alone exaggerates certainty.

17. Why not rank by reduced chi-square alone? It adjusts the denominator but does not target the same predictive or evidence approximations as information criteria. Absolute fit quality and relative preference answer different questions.

18. Why does distance affect the modeled speed? At a fixed angular radius, physical size scales as D and luminosity as D². Thus baryonic V² scales as D. Observed Doppler speeds have a different dependence through inclination.

19. How would you test predictive performance? Hold out contiguous radial blocks, fit on the rest, and compare held-out log likelihoods. Random ring splits may leak correlated information between neighboring radii.

20. What would you do next? Choose a physically scaled inner radius, model distance and inclination jointly with measurement priors, and check the robustness of rankings to plausible error covariance.

## Research integrity

21. What did you reproduce from the literature? The calculation at four rounded published parameter sets reproduces reduced acceleration chi-square within 4%. It does not reproduce the original sampling, priors or posterior distributions.

22. What was your own contribution? Answer from your research log. Describe the original question, AI assistance, checks you personally ran, errors you investigated and changes you made. Avoid claiming independent authorship of generated code or faculty supervision without verification.
