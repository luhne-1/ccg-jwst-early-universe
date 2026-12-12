import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

def main():
    with PdfPages("paper2.pdf") as pdf:
        fig = plt.figure(figsize=(8.27, 11.69))
        fig.text(0.5, 0.935, "Cosmological Evolution of the Bounded Holographic Threshold\na0(z) = cH(z)/(2pi) in Scalar CCG 2.0 (v1.1.0 Erratum)", ha="center", va="top", fontsize=13.5, fontweight="bold")
        fig.text(0.5, 0.865, "K. Nagata (Independent Researcher, Japan)  |  December 2026\nCompanion Paper I: DOI 10.5281/zenodo.25059222", ha="center", va="top", fontsize=9.5, color="#333333")
        body = (
            "Abstract\n"
            "This v1.1.0 erratum aligns Paper II with the Lorentz-invariant scalar law of Paper I,\n"
            "whose gravitational boost saturates at Gamma_th = 4/3 below a0(z) = cH(z)/(2pi) with\n"
            "Omega_CDM = 0. Replacing the unbounded interpolation factor of v1.0.0\n"
            "(which gave D(0)/D_LCDM(0) = 21.1285x at fixed primordial amplitude A_s) with the bounded\n"
            "law G_eff/G_N = 1 + (1/3)(1 - exp(-1/sqrt(x))) yields D(0)/D_LCDM(0) = 1.0349x at fixed A_s.\n"
            "Fiducial z = 12 growth ratios are 1.1843x (z = 0 norm) and 1.2257x (fixed A_s).\n"
            "Across 500 scenarios, median z = 12 ratios are 1.1880x (1.1475x-1.2783x, z = 0 norm)\n"
            "and 1.2133x (1.1589x-1.2503x, fixed A_s), reaching 6/6 JWST galaxies in 50.0% of audits.\n\n"
            "1. Unified Bounded Law\n"
            "In a flat baryonic background (Omega_b = 0.0493, Omega_r = 9.2e-5, Omega_L = 1 - Omega_b - Omega_r),\n"
            "x = g_b(z)/a0(z) with a0(z) = cH(z)/(2pi). Consistent with Paper I, theta(x) is purely scalar."
        )
        fig.text(0.08, 0.80, body, ha="left", va="top", fontsize=9.2, linespacing=1.42)
        ax1 = fig.add_axes([0.10, 0.07, 0.80, 0.37])
        ax1.imshow(mpimg.imread("fig1_ccg_early_universe_jwst.png"))
        ax1.axis("off")
        ax1.set_title("Figure 1: JWST galaxies (z = 10.6-14.3) vs. bounded scalar CCG 2.0 (Gamma_th = 4/3)", fontsize=9, pad=4)
        pdf.savefig(fig)
        plt.close(fig)

        fig2 = plt.figure(figsize=(8.27, 11.69))
        ax2 = fig2.add_axes([0.10, 0.50, 0.80, 0.39])
        ax2.imshow(mpimg.imread("fig2_500case_audit_distribution.png"))
        ax2.axis("off")
        ax2.set_title("Figure 2: 500-scenario z = 12 maturity ratio distribution under Gamma_th = 4/3", fontsize=9, pad=4)
        notes = (
            "2. Open Frontiers and Reproducibility\n"
            "- Full 3D Boltzmann integration of the CMB acoustic peaks without LCDM priors remains future work.\n"
            "- Nonlinear scalar-field lensing in merging clusters (e.g., Bullet Cluster) remains future work.\n"
            "- All figures and audit numbers are reproduced by running: python reproduce_paper2.py"
        )
        fig2.text(0.08, 0.42, notes, ha="left", va="top", fontsize=9.5, linespacing=1.5)
        pdf.savefig(fig2)
        plt.close(fig2)
    print("Saved paper2.pdf")

if __name__ == "__main__":
    main()
