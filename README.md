# Biosensor plasmid library v8 — release candidate

14 plasmids: four FdeR (pSEVA341), five LuxR (pSEVA471), five LuxR (modified pGreen). Parental provenance confirmed by the author. All nucleotide strings and circular start coordinates are unchanged from the six original Benchling exports.

## Biosensor libraries

### FdeR · four variants

The two RBS positions in each variant name refer to FdeR and GFP, in that order.

![FdeR library with four regulator and reporter RBS combinations](docs/biosensors/FdeR.svg)

[PDF](docs/biosensors/FdeR.pdf) · [PNG](docs/biosensors/FdeR.png) · [Editable SVG](docs/biosensors/FdeR.svg)

### LuxR–pLux · ten variants

Each of the five reporter RBSs occurs in both plasmid backgrounds.

![LuxR–pLux library with five reporter RBSs across two backbones](docs/biosensors/pLux.svg)

[PDF](docs/biosensors/pLux.pdf) · [PNG](docs/biosensors/pLux.png) · [Editable SVG](docs/biosensors/pLux.svg)

Both circular maps show one example per library and are drawn schematically.

## Files
- genbank/: 14 curated GenBank flatfiles.
- submission/: three ASCII files for the NCBI GenBank Submission Portal, in upload order: multi-FASTA, source modifiers, five-column feature table.
- sbol/: candidate SBOL3 RDF/XML with 14 sequence-bearing plasmid Components and three cassette-level combinatorial derivations; namespace https://github.com/sb2cl/combinatorial-biosensor-library.
- metadata/: sequence inventory and checks, feature changes, previous corrections, reference comparisons.

## Evidence and outstanding checks
- pSC101 RepA and origin intervals match the supplied prior constitutive library exactly. pUC and pSa regions also match; pUC annotation strand differs from the earlier record, so the original current strand is retained. The official pSEVA471 flatfile could not be downloaded; its catalogue identity is confirmed, not a full sequence alignment.
- Sm/Sp protein sequences are identical across the ten LuxR plasmids (263 aa). Functional product name retained; independent reference confirmation of aadA assignment is pending.
- FdeO/FdeOp is a 267-bp refactored regulatory part with boundaries defined by the submitters on the basis of their experiments and prior work (Wassem et al., 2017; Arboleda-Garcia et al., 2024). The composite region is represented with regulatory_class=other; no separate core promoter/operator boundaries or exact transcription start site are asserted. The exact coordinates follow the original Benchling annotations.
- Lab_host is Escherichia coli 10G for all constructs (confirmed by the submitter). Vector-specific organism names follow the prior successful submission; the flatfiles retain synthetic construct source metadata. NCBI can normalize taxonomy at submission.
- The submitter confirmed that the supplied sequences are definitive and that assembled regions were verified by Sanger sequencing before use; the known backbone sequences were used. No whole-plasmid sequencing claim is made. No bases were changed.
- Formal pySBOL3 validation unavailable (dependency installation unsuccessful); run scripts/validate_sbol.py in a suitable environment. NCBI portal validation remains pending. Do not describe this candidate as accepted or accessioned. Dataset authorship and license must be approved before public release; no creator list or license is assigned in this package.

## References
- SEVA catalogue: https://seva-plasmids.com/canonical-seva-plasmid-list/
- Previous library: https://doi.org/10.5281/zenodo.18828308 (local supplied GenBank ZIP used for direct comparison).
- pSEVA341 prior review: https://www.novoprolabs.com/uploads/vector-maps/pSEVA341.gb (see rho1_origin_review.csv).
- NCBI feature table: https://www.ncbi.nlm.nih.gov/genbank/feature_table/
- FdeR regulatory context: https://doi.org/10.1093/synbio/ysae001

- Native FdeR regulatory system: https://doi.org/10.1111/1462-2920.13604
- Biosensor refactoring: https://doi.org/10.1016/j.ifacol.2024.10.002

## Local validation
Run `python scripts/make_submission.py` to regenerate the submission files from the curated GenBank records, and `python scripts/validate_library.py` to check the sequence hashes, CDS translations, feature table and SBOL RDF sequence concordance. Run `python scripts/validate_sbol.py` for formal pySBOL3 validation. The GitHub Actions workflow runs both validators.

## Confirmed experimental metadata
E. cloni 10G (Lucigen 60107-1; supplied by Sigma-Aldrich, LUC60107-1 as reported by the author). The full genotype and media compositions are documented in `metadata/experimental_confirmation.json`; manuscript-ready LaTeX is in `metadata/methods_strain_media.tex`. The NCBI `Lab_host` remains `Escherichia coli 10G`. Experimental metadata confirmed by the submitter: M9 Broth (Sigma-Aldrich 63011), 1x (10.5 g/L); casamino acids (Millipore 2240-OP), 2 g/L; chloramphenicol 35 ug/mL for FdeR and spectinomycin 50 ug/mL for LuxR, from 1000x stocks. The strain is intrinsically streptomycin-resistant.

Product references: https://www.sigmaaldrich.com/ES/en/product/sial/63011 and https://www.sigmaaldrich.com/ES/es/product/mm/2240op.
