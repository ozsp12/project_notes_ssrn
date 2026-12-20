# The Dirac Equation and Square-Barrier Scattering — SSRN lecture notes

## Contents

`dirac_equation.tex` — primary LaTeX source (article class).

`dirac_equation.bib` — bibliography used by `biblatex` with `biber`.

`figures/energy_transmission_infographic.tex` — editable PGFPlots transmission/energy-zone figure.

`figures/*.dat` — numerical data used in the figures and bound-state table.

`scripts/generate_schrodinger_tunneling.py` — exact Schrödinger square-barrier wave profile, NumPy only.

`scripts/verify_dirac_barrier.py` — direct numerical matching, resonance and well-level checks (NumPy and SciPy).

`verification_output.txt` and `verification_schrodinger.txt` — numerical verification logs.

## Reproduce figures and compile the manuscript

From the package root:

```bash
python3 scripts/generate_schrodinger_tunneling.py
python3 scripts/verify_dirac_barrier.py
export extra_mem_top=6000000
pdflatex -interaction=nonstopmode -halt-on-error dirac_equation.tex
biber dirac_equation
pdflatex -interaction=nonstopmode -halt-on-error dirac_equation.tex
pdflatex -interaction=nonstopmode -halt-on-error dirac_equation.tex
```

The full PGFPlots data and Python listing can exceed the default pdfTeX memory pool. The build above uses additional dynamic memory under TeX Live. In PowerShell set $env:extra_mem_top = "6000000" before running pdfLaTeX. The bundled PDF needs no build step.

Run python3 scripts/audit_pages.py from this directory with PyMuPDF and NumPy to reproduce page_audit.csv for the supplied PDF.
