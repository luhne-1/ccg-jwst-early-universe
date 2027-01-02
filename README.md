# CCG 2.0 Paper II: Cosmological Evolution of the Bounded Holographic Threshold $a_0(z) = cH(z)/(2\pi)$ [v1.2.0]

Official reproducibility repository for **Paper II (v1.2.0)** (*K. Nagata, 2026*).  
**Official Zenodo Concept DOI:** `10.5281/zenodo.25097900`

## Overview & v1.2.0 Summary
This repository provides the continuous nonlinear spherical collapse ODE integration and zero-parameter audit scripts testing bounded scalar **Computational Complexity Gravity 2.0 (CCG 2.0)** against high-redshift *JWST* galaxies ($z = 10.6\text{--}14.3$).

* **Linear Screening & Cross-Paper Consistency:** By activating the spatial gradient sector exclusively in nonlinear quasi-static regimes ($Y > 0$) via the minimal Padé weight $w_{\mathrm{nl}}(\delta) = \delta^2/(1+\delta^2)$, linear cosmological perturbations remain fully screened ($D(0)/D_{\Lambda\mathrm{CDM}}(0) = 1.000\times$), preserving the linear structure growth ($f\sigma_8$) and CMB observables of Papers III and V.
* **High-$z$ Nonlinear Collapse Acceleration:** Coupling the continuous spherical top-hat collapse ODE with the Eisenstein–Hu linear mass variance $\sigma(M)$ (normalized to *Planck* 2018) lowers the critical collapse threshold at $z = 12$ from $\delta_{c,\Lambda\mathrm{CDM}} = 1.7721$ to $\delta_{c,\mathrm{CCG}} = 1.5324$, yielding a **$3.76\times$** ($+0.575\,\mathrm{dex}$) halo mass boost at fixed survey rarity ($\nu = 3.56\sigma$).
* **500-Scenario Zero-Parameter Audit:** Across 500 cosmological and astrophysical parameter realizations ($H_0 \in [66, 74]$, $\Omega_b \in [0.047, 0.051]$, $\epsilon_* \in [0.15, 0.35]$), the median $z = 12$ mass enhancement is **$3.87\times$** ($3.66\times\text{--}4.05\times$, $+0.587\,\mathrm{dex}$), reproducing $5/6$ spectroscopically confirmed *JWST* galaxies ($z = 10.6\text{--}13.2$) in **$100\%$** of audits, while extreme $z = 14.32$ (`JADES-GS-z14-0`) requires a $>4\sigma$ peak.

## Visual Verification

![CCG 2.0 Early Universe JWST Growth](fig1_ccg_early_universe_jwst.png)
* **Figure 1:** High-redshift *JWST* galaxy mass assembly ($z = 10.6\text{--}14.3$) compared against the zero-parameter continuous spherical collapse ODE and *Planck* 2018 $\sigma(M)$ under bounded $\Gamma_{\mathrm{th}} = 4/3$.

![500-Scenario Zero-Parameter Audit Distribution](fig2_500case_audit_distribution.png)
* **Figure 2:** Distribution of pure gravitational halo mass enhancement ratios $M_{\mathrm{CCG}} / M_{\Lambda\mathrm{CDM}}$ at $z = 12$ across the 500-scenario zero-parameter audit.

## Reproducibility

1. Install dependencies: `pip install numpy matplotlib`
2. Run the verification and figure generation script: `python3 reproduce_paper2.py`

## The CCG 2.0 Pentalogy

* **Paper I (*Gaia* DR4 Wide Binaries):** https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg | Concept DOI: `10.5281/zenodo.25059221`
* **Paper II (JWST High-$z$ Early Galaxies):** https://github.com/luhne-1/ccg-jwst-early-universe | Concept DOI: `10.5281/zenodo.25097900`
* **Paper III (Unified SPARC Halos, KiDS-1000 & DESI DR1):** https://github.com/luhne-1/ccg-unified-sparc-halos | Concept DOI: `10.5281/zenodo.25293043`
* **Paper IV (Statistical-Mechanical & Edge-Mode Origin — This Repo):** https://github.com/luhne-1/ccg-statistical-mechanics-universality | Concept DOI: `10.5281/zenodo.25332628`
* **Paper V (Full-Sky CMB Boltzmann Verification in `CLASS`):** https://github.com/luhne-1/ccg2-cmb-boltzmann-paper5 | Concept DOI: `10.5281/zenodo.25412850`

## AI Assistance & Transparency Disclosure

This research series, including the theoretical formulations, LaTeX manuscripts, and Python/C verification pipelines, was developed through an iterative human–AI collaborative workflow using Large Language Models (LLMs). The human author conceived the core conceptual direction, guided the multi-scale verification strategy, and executed the data analysis pipelines, while AI tools assisted in mathematical derivation, CLASS Boltzmann code implementation, and manuscript drafting. All data, scripts, and reproduction pipelines are openly provided here for independent verification and exploration by the community.
