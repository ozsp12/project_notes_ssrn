# Kolmogorov Means and Diversity Indices

## SSRN submission fields

### Title

Kolmogorov Means and Diversity Indices: From the Herfindahl–Hirschman Index to Rényi Entropy. Lecture Notes

### Abstract

These lecture notes develop the quasi-arithmetic mean introduced by Kolmogorov and Nagumo in 1930 and use it to organise the standard measures of concentration and diversity: the Simpson and Herfindahl–Hirschman index, the Gini–Simpson index and its normalised form, Shannon entropy and the Rényi entropies. A Kolmogorov mean transforms the data by a continuous, strictly monotone function, takes the ordinary average and transforms back; its properties (internality, monotonicity, substitution of partial means, bisymmetry, balancing and behaviour under a change of variable) follow from a single identity. The central result is that the diversity of order q of a distribution of shares p_1, ..., p_k is the reciprocal of a typical share: D_q = 1/M_{q-1}(p; p) = (sum of p_i^q over the occupied classes)^(1/(1-q)), where M_{q-1} is the power mean of order q-1 of the shares weighted by themselves. The orders 0, 1 and 2 give the number of occupied classes, the exponential of Shannon entropy and the reciprocal of the Herfindahl–Hirschman index. The same quantity appears a second time as ln D_q = H_q, the Kolmogorov mean of the surprisals -ln p_i with an exponential generator; the two constructions are one mean written in two coordinates. A running numerical example, worked exercises and a summary table allow every formula to be checked by hand.

### Keywords

quasi-arithmetic mean; Kolmogorov–Nagumo mean; power mean; Herfindahl–Hirschman index; Simpson index; Gini–Simpson index; index of qualitative variation; Shannon entropy; Rényi entropy; Hill numbers; effective number of classes

---

## Revision 6

The manuscript uses standard LaTeX Computer Modern text and mathematics. The title page lists the author’s ORCID and institutional email beneath the affiliation. It omits the date and classification codes. Equation (6.3) now appears without a frame.

The contents page links to the references and both appendices. Appendix A contains the six exercises and their solutions, with equations (A.1)–(A.6). Appendix B contains the glossary. The main text retains the numbering of Sections 1–8.

### Compilation

The PDF is ready for reading. To compile the source, keep diversity_v4.png and kolmogorov_references_v4.bib in the same directory as kolmogorov_means_diversity_v6.tex. Run pdfLaTeX, BibTeX and pdfLaTeX twice, then rerun pdfLaTeX if the cross-references have changed.
