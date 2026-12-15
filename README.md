# FdeR and LuxR–pLux biosensor plasmid library

[![DOI](https://zenodo.org/badge/github/1489076972.svg)](https://doi.org/10.5281/zenodo.25135952) · [Zenodo archive for v1.0.0](https://doi.org/10.5281/zenodo.25135953)

**v1.0.0 · 14 plasmids · 2 transcriptional biosensors · GenBank and SBOL 3**

[Clone index](metadata/manuscript_constructs.csv) · [Citation](CITATION.cff) · [License](LICENSE) · [Release notes](RELEASE_NOTES.md)

This collection links the dose–response curves in our study to the plasmids measured in each experiment. Four FdeR constructs sense naringenin. Ten LuxR–pLux constructs sense an acyl-homoserine lactone (AHL). Both systems use GFP as the readout.

> **Companion manuscript for *Scientific Reports***  
> **Model-guided tuning of transcriptional biosensor responses reveals trade-offs and limits of part transferability**  
> Andrés Arboleda-García and Yadira Boada (equal contributions), Jesús Picó and Alejandro Vignoni  
> Synthetic Biology and Biosystems Control Lab (SB2CL), Institut ai2, Universitat Politècnica de València, Spain  
> [Experimental data](https://doi.org/10.5281/zenodo.24950282) · [Analysis code](https://github.com/sb2cl/biosensor-scientific-reports-repro) · [Archived code](https://doi.org/10.5281/zenodo.24942535)

## From the paper to a plasmid

A biosensor can reach the midpoint of its response at a useful concentration and still give too little fluorescence to distinguish samples. The study asks how changes in the circuit affect **where the sensor responds**, **how much the signal changes** and **whether these effects carry over to another context**.

| Question in the manuscript | Where to look | Plasmid records |
| --- | --- | --- |
| How do changes at the regulator and reporter positions affect the naringenin response? | Figures 1–3 and 4a–b, Table 1 and Supplementary Table S2 | [Four FdeR variants](#fder) |
| What changes when the same regulator and reporter units are carried on different plasmid backbones? | Figure 4c–f, Supplementary Figure S1 and Supplementary Table S3 | [Five LuxR–pLux pairs](#luxr-plux) |

**Example.** In Table 1, the reference R4R3 appears in experiments 1 and 2. Both measurements correspond to clone `pNBCRho1R4R3gfp.3.07` and the [same plasmid record](genbank/pNBCRho1_R4R3gfp.gb). The two curves come from different plates. Keep the experiment number when matching a curve to the [measurement archive](https://doi.org/10.5281/zenodo.24950282).

The [clone index](metadata/manuscript_constructs.csv) maps all 14 measured clone IDs to plasmid names and file paths. The [sequence inventory](metadata/constructs.csv) gives lengths, annotations and SHA-256 checksums. Join the two tables on `plasmid`.

## FdeR

**Naringenin sensing · Supplementary Table S2 and Figure S7**

The two positions in each name identify the ribosome binding sites (RBSs) for **FdeR first** and **GFP second**. R3 denotes B0034 and R4 denotes J61100. All four constructs share a pSEVA341-derived backbone.

![FdeR circuit with variable regulator and reporter RBSs. The circular map shows R3R3.](docs/biosensors/FdeR.svg)

[Vector PDF](docs/biosensors/FdeR.pdf) · [PNG](docs/biosensors/FdeR.png) · [Editable SVG](docs/biosensors/FdeR.svg)

| Variant | Measured clone in Table S2 | Experiment | Annotated plasmid |
| --- | --- | --- | --- |
| R4R3 | `pNBCRho1R4R3gfp.3.07` | 1, 2 | [`pNBCRho1_R4R3gfp`](genbank/pNBCRho1_R4R3gfp.gb) |
| R3R3 | `pNBCRho1R3R3gfp.2` | 1, 3 | [`pNBCRho1_R3R3gfp`](genbank/pNBCRho1_R3R3gfp.gb) |
| R4R4 | `pNBCRho1R4R4gfp.16` | 2 | [`pNBCRho1_R4R4gfp`](genbank/pNBCRho1_R4R4gfp.gb) |
| R3R4 | `pNBCRho1R3R4gfp.5` | 3 | [`pNBCRho1_R3R4gfp`](genbank/pNBCRho1_R3R4gfp.gb) |

Experiments 1 and 2 each compare one variant with R4R3 on the same plate. Experiment 3 pairs a fresh culture of R3R3 with R3R4. Its fluorescence measurements provided an independent test of model transfer.

## LuxR-pLux

**AHL sensing · Supplementary Table S3 and Figures S1 and S8**

Each row below is one matched pair. The two plasmids in a row share the same LuxR and GFP expression units. Changing the backbone changes the dosage of both units together. The study compares the full response curves because similar midpoints can mask differences at the lower and upper ends of the response.

![LuxR–pLux circuit with five reporter RBSs across two backbones. The circular map shows pASSO1L5.](docs/biosensors/pLux.svg)

[Vector PDF](docs/biosensors/pLux.pdf) · [PNG](docs/biosensors/pLux.png) · [Editable SVG](docs/biosensors/pLux.svg)

| Pair | GFP RBS | Higher copy · modified pGreen | Lower copy · pSEVA471-derived |
| --- | --- | --- | --- |
| 1 | B0030 | [`pASSO11`](genbank/pASSO11.gb) | [`pASSO1L1`](genbank/pASSO1L1.gb) |
| 2 | B0032 | [`pASSO12`](genbank/pASSO12.gb) | [`pASSO1L2`](genbank/pASSO1L2.gb) |
| 3 | B0034 | [`pASSO13`](genbank/pASSO13.gb) | [`pASSO1L3`](genbank/pASSO1L3.gb) |
| 4 | J61100 | [`pASSO14`](genbank/pASSO14.gb) | [`pASSO1L4`](genbank/pASSO1L4.gb) |
| 5 | J61101 | [`pASSO15`](genbank/pASSO15.gb) | [`pASSO1L5`](genbank/pASSO1L5.gb) |

The plate archive appends `.1` to each plasmid name. For example, clone `pASSO1L5.1` corresponds to `pASSO1L5.gb`. Anna Pushkareva generated the LuxR constructs and measurements for her [2023 degree project at UPV](https://www.researchgate.net/publication/377052104_Design_and_implementation_of_digital_twins_of_synthetic_inducible_gene_expression_circuits). The companion manuscript reanalyses those measurements.

## What this archive contains

| Resource | Contents |
| --- | --- |
| [GenBank files](genbank/) | One author-annotated circular plasmid record per construct. Use these files for feature coordinates. |
| [SBOL 3 document](sbol/biosensor_library.candidate.sbol3.xml) | A single RDF/XML file with 14 sequence-bearing components and three combinatorial derivations, one for each plasmid family. |
| [Metadata](metadata/) | Construct inventory, annotation history, backbone comparisons and experimental provenance. |
| [Circuit figures](docs/biosensors/) | The schematics used in the Supplementary Information. Each circular map illustrates one example and is drawn without a length scale. |
| [NCBI submission files](submission/) | The submitted sequence, source and feature files, retained for provenance. |
| [Validation workflow](.github/workflows/validate-library.yml) | Checks of the sequence records and SBOL document. [View workflow runs](https://github.com/sb2cl/combinatorial-biosensor-library/actions/workflows/validate-library.yml). |

### GenBank release status

NCBI has assigned accession numbers to all 14 records. At the time this archive was prepared, the records were on hold at GenBank, with release scheduled for **1 February 2028** or earlier publication of the sequences or accession numbers, whichever comes first.

The sequence files in this repository are already public. The hold applies to the NCBI records. Once the records are public, a subsequent release will link each plasmid to its GenBank accession and record URL. The plasmid names provide the link between releases.

<details>
<summary><strong>Sequence evidence and annotation scope</strong></summary>

The authors verified the assembled regions by Sanger sequencing before use and used known sequences for the backbones. The records preserve the nucleotide strings and circular start positions of the original exports. The verification did not cover every base of every backbone.

- **FdeR regulatory region.** FdeOp in the schematic corresponds to the refactored PfdeO region in the manuscript. The authors defined the boundaries of this 267 bp composite region from their experiments and [prior refactoring work](https://doi.org/10.1016/j.ifacol.2024.10.002). The annotation does not assign separate operator and core promoter boundaries or an exact transcription start site. See [annotation provenance](metadata/fdeo_provenance.csv) and the [native regulatory system](https://doi.org/10.1111/1462-2920.13604).
- **Backbone assignments.** The [comparison table](metadata/backbone_comparison.csv) documents the regions compared with the earlier library. The pSEVA471 assignment is based on parental provenance. A complete alignment against an official reference was unavailable. The original pUC strand annotation was retained.
- **Marker annotation.** The [annotation history](metadata/spmr_correction.csv) records the LuxR marker review. The functional description was retained because the specific gene assignment lacked independent confirmation.
- **Experimental context.** The host was *Escherichia coli* 10G. The [experimental metadata](metadata/experimental_confirmation.json) document strain and culture information.
- **Validation history.** The [quality-control report](metadata/qc_report.txt) and status fields in the inventory describe earlier curation stages. The filename of the SBOL document also retains its original `candidate` label. See the workflow runs for checks associated with a specific commit.

</details>

## Related datasets and software

| To find | Archived resource |
| --- | --- |
| Experimental measurements, calibration and numerical data | [Biosensor data v1.0.0](https://doi.org/10.5281/zenodo.24950282) |
| Model fitting, simulations and figure reproduction | [Scientific Reports reproducibility package v1.0.0](https://doi.org/10.5281/zenodo.24942535) |
| Interactive analysis of dose–response features | [BioSensor Feature Studio v1.0.0](https://doi.org/10.5281/zenodo.23461067) |
| Independent Python implementation | [BioSensor Python Pipeline v0.2.0](https://doi.org/10.5281/zenodo.24952823) |
| Constitutive reporter library used to estimate part strengths | [Promoter–RBS library v1.0.2](https://doi.org/10.5281/zenodo.18828308) |

## How to cite

For the plasmids used in the companion study, cite the archived version below.

> Arboleda-García, A., Boada, Y., Picó, J., & Vignoni, A. (2026). *FdeR and LuxR–pLux biosensor plasmid library for naringenin and AHL sensing* (1.0.0) [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.25135953](https://doi.org/10.5281/zenodo.25135953)

The [DOI for all versions](https://doi.org/10.5281/zenodo.25135952) points to the latest release. For experimental results or model interpretation, also cite the companion study and the relevant data or software archive listed above.

## License

The original dataset, documentation and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scripts and validation workflow use the MIT License. Third-party materials retain their own terms. See [LICENSE](LICENSE) for scope and attribution.

[GitHub releases](https://github.com/sb2cl/combinatorial-biosensor-library/releases) · [Report a record discrepancy](https://github.com/sb2cl/combinatorial-biosensor-library/issues) · [Contact Alejandro Vignoni](mailto:vignoni@isa.upv.es)
