# The Dirac Equation and Square-Barrier Scattering

*Lecture Notes from the Schrödinger Equation to Klein Tunneling*  
Osvaldo L. Santos-Pereira, UFRJ (2026)

[Read the manuscript](dirac_equation.pdf) · [LaTeX source](dirac_equation.tex) · [Bibliography](dirac_equation.bib) · [Build instructions](README_BUILD.md)

The notes derive the transmission probability for a one-dimensional electrostatic barrier using a factorized transfer matrix. The numerical checks compare the closed expression with direct matching of the four amplitudes, test flux conservation and resonant transmission, and compute the bound levels of a weak square well.

| Reproduction script | Recorded output | Data |
| --- | --- | --- |
| [Dirac barrier and well](scripts/verify_dirac_barrier.py) | [Residuals and eigenvalues](verification_output.txt) | [Transmission](figures/transmission_curve.dat), [resonances](figures/transmission_resonances.dat), [well levels](figures/bound_well_levels.dat) |
| [Schrödinger barrier](scripts/generate_schrodinger_tunneling.py) | [Flux and continuity](verification_schrodinger.txt) | [Wave profile](figures/schrodinger_tunneling_exact.dat) |
| [Page audit](scripts/audit_pages.py) | [Bottom whitespace by page](page_audit.csv) | Pages 1–56 of the 57-page PDF |

Run the scripts from this directory using Python with NumPy, SciPy and PyMuPDF. The figure source is available in [figures](figures/). Page 48 ends the conclusion before the bibliography starts on a new page.
