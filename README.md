# CCG 2.0 Paper II: Cosmological Evolution of the Bounded Holographic Threshold $a_0(z) = cH(z)/(2\pi)$ [v1.1.0 Erratum]

Official reproducibility repository for **Paper II (v1.1.0 Erratum)** (*K. Nagata, 2026*).  
**Official Zenodo DOI:** `10.5281/zenodo.25129480`

## Overview & v1.1.0 Erratum Summary
This repository provides the linear growth integration and Monte Carlo audit scripts testing bounded scalar **Computational Complexity Gravity 2.0 (CCG 2.0)** against high-redshift *JWST* galaxies ($z = 10.6\text{--}14.3$).

* **Bounded Holographic Saturation ($\Gamma_{\mathrm{th}} = 4/3$):** Corrects the v1.0.0 unbounded enhancement factor ($D(0)/D_{\Lambda\mathrm{CDM}}(0) = 21.128\times$ at fixed $A_s$) by enforcing the physical $4 \to 3$ dimensional saturation floor $\Gamma_{\mathrm{th}} = 4/3$, bringing late-time linear growth into agreement with $\Lambda\mathrm{CDM}$ ($D(0)/D_{\Lambda\mathrm{CDM}}(0) = 1.035\times$).
* **High-$z$ Structure Acceleration:** At $z = 12$, the bounded threshold $a_0(z) = cH(z)/(2\pi)$ boosts linear halo maturity by **$1.184\times$** ($z=0$ normalization) and **$1.226\times$** (fixed $A_s$).
* **500-Scenario Monte Carlo Audit:** Across 500 parameter realizations, the median maturity enhancement is **$1.188\times$** ($1.148\times\text{--}1.278\times$, $z=0$ norm) and **$1.213\times$** ($1.159\times\text{--}1.250\times$, fixed $A_s$), achieving $50.0\%$ ($6/6$) *JWST* coverage at fixed $A_s$.

## Visual Verification

![CCG 2.0 Early Universe JWST Growth](fig1_ccg_early_universe_jwst.png)
* **Figure 1:** Linear growth factor evolution and high-redshift *JWST* galaxy mass-assembly comparison under bounded $\Gamma_{\mathrm{th}} = 4/3$.

![500-Case Monte Carlo Audit Distribution](fig2_500case_audit_distribution.png)
* **Figure 2:** Distribution of maturity enhancement ratios across the 500-scenario Monte Carlo parameter audit.

## Reproducibility
1. Install dependencies: `pip install numpy scipy matplotlib`
2. Run the verification and figure generation script: `python3 reproduce_paper2.py`

## CCG 2.0 Series Overview (Complete 5-Paper Framework)
1. **Paper I (Sub-Parsec / *Gaia* DR4, v1.1.0):** `10.5281/zenodo.25240680`
2. **Paper II (High-$z$ / *JWST*, v1.1.0):** `10.5281/zenodo.25129480`
3. **Paper III (Unified Action & SPARC Halos, v1.2.0):** `10.5281/zenodo.25446297`
4. **Paper IV (Statistical Mechanics & Data Collapse, v1.3.0):** `10.5281/zenodo.25523350`
5. **Paper V (CMB Boltzmann Verification, v1.1.0):** `10.5281/zenodo.25436594`

## AI Assistance & Transparency Disclosure

This research series, including the theoretical formulations, LaTeX manuscripts, and Python/C verification pipelines, was developed through an iterative human–AI collaborative workflow using Large Language Models (LLMs). The human author conceived the core conceptual direction, guided the multi-scale verification strategy, and executed the data analysis pipelines, while AI tools assisted in mathematical derivation, CLASS Boltzmann code implementation, and manuscript drafting. All data, scripts, and reproduction pipelines are openly provided here for independent verification and exploration by the community.
