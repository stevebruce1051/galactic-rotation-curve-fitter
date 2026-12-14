# SPARC data record

Lelli, F., McGaugh, S. S., & Schombert, J. M. (2016). SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves. Astronomical Journal 152, 157. https://doi.org/10.3847/0004-6256/152/6/157

- Project page https://astroweb.case.edu/SPARC/
- Catalog https://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt
- Ring data https://astroweb.case.edu/SPARC/MassModels_Lelli2016c.mrt
- Alternate archive https://doi.org/10.5281/zenodo.16284118

The two raw files are line-indexed text snapshots of the official pages. Retrieved December 2026. All 273 and 3,416 displayed lines were recovered, including column metadata. Line endings, spacing and trailing whitespace may differ from direct downloads. No claim of byte identity to the separate ZIP release. SHA256SUMS.txt identifies the distributed files. Retain the original authors and the rotation-curve references in the catalog when redistributing or publishing. The SPARC Galaxy Rotation Curve archive lists both tables under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [Zenodo record 16284118](https://zenodo.org/records/16284118). This license covers the observational data independently of the MIT code license. The project converts text to CSV, selects comparison samples and computes derived quantities. No endorsement by the data creators is implied.

## Fields

Rings retain the mass-model distance Dmodel in Mpc. r is kpc. v and err are observed circular velocity and its random error in km/s. Signed gas, disk and bulge velocities are in km/s. Gas includes helium. Stellar components are normalized to unit solar M/L. SBdisk and SBbulge use solar luminosities per square parsec. The catalog distance and model header distances agree within 0.1 Mpc. Nominal fits use tabulated radii directly. Fractional perturbations use the catalog.

T is the numeric Hubble type, D and eD in Mpc, method the original distance code, inc and einc in degrees, L and eL in billions of solar luminosities at 3.6 microns. Re, Rd and RHI are effective, disk scale and HI radii in kpc. SB and SB0 are mean effective and disk central brightness in solar luminosities/pc². HI is in billions of solar masses. flat and eflat are km/s. Q is the quality class. refs preserves source codes defined in the header. Catalog zeros for unavailable quantities such as flat speed are retained as supplied. Treat them as missing where applicable.

## Selection

Every ring with its original uncertainty was kept. No cut on fractional velocity error. Require Q 1 or 2 and inc >= 30 degrees only for summary comparisons. The 153 galaxies are not the same point selection as the 2,693-point published RAR study. Some galaxies have too few rings for a finite AICc or fail individual models. A negative baryonic squared speed makes a baryon-only or algebraic MOND prediction undefined, even if a halo fit remains possible. No per-model ring deletion.
