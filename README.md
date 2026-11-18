# Reproducing GFP Expression Data: Investigating mRNA Delivery for In Vivo CAR-T Engineering

**A computational reproduction of published experimental data using Python**

**Author:** Natalia Alvarez Rodríguez  
**Program:** The Knowledge Society (TKS)  
**Research Focus:** Biotechnology, Genetic Engineering & In Vivo CAR-T Cell Therapy  
**Project Stage:** BUILD — Learn → Build → Iterate → Create

---

## 1. Project Overview

What if CAR-T cells could be engineered directly inside the patient's body instead of being manufactured in a laboratory?

This question is at the center of my research Focus.

Conventional CAR-T therapy involves collecting a patient's T cells, genetically engineering them outside the body, and administering the modified cells back to the patient. Although this approach has transformed the treatment of certain cancers, individualized manufacturing introduces logistical, financial, and accessibility challenges.

In vivo CAR-T engineering offers a different possibility: delivering genetic instructions directly to cells inside the body.

However, one of the central technical challenges is ensuring that genetic material reaches the intended cells and produces the desired protein.

**For my first Build, I reproduced and analyzed published experimental measurements investigating nanoparticle-mediated mRNA delivery and GFP reporter expression.**

Using Python, I reconstructed descriptive results from Figures 2e, 2f, and 2g of a 2026 *Nature Materials* study by Cao and colleagues.

The objective was not to create a new biological experiment, but to develop technical competence in scientific programming, data analysis, visualization, and reproducibility while investigating a mechanism directly connected to my research Focus.

## 2. The Original Research

This project is based on:

**Cao, Q., Yao, Y., Zheng, W., et al. (2026).** *An inherent T cell-activating mRNA delivery carrier for in vivo CAR T generation.* Nature Materials, 25, 2072–2084.

**DOI:** https://doi.org/10.1038/s41563-026-02675-7

The researchers investigated a polymer–lipid nanoparticle delivery system known as ERTLNPs, designed to support mRNA delivery and T-cell activation.

In selected experiments, the researchers delivered GFP-encoding mRNA using this nanoparticle platform and measured the percentage of GFP-positive cells.

GFP (green fluorescent protein) serves as a reporter: when cells express GFP following delivery of its encoding mRNA, researchers can detect the resulting fluorescence.

This provides evidence relevant to the delivery and expression of genetic instructions, an important prerequisite for engineering CAR-T cells in vivo.

**GFP expression is not equivalent to functional CAR expression or therapeutic activity.**

## 3. Research Question

**How does the percentage of GFP-positive cells differ between PBS control conditions and ERTLNP-mediated GFP-mRNA delivery in different cellular preparations?**

To investigate this question, I reconstructed the descriptive results from three experimental panels:

| Published panel | Cellular preparation | Description |
|---|---|---|
| Figure 2e | Jurkat cells | Human T-cell-derived leukemia cell line |
| Figure 2f | Primary murine T cells | T cells isolated from mice |
| Figure 2g | PBMCs | Peripheral blood mononuclear cells |

Each selected dataset contains three published observations per experimental group.

### Experimental Groups

**PBS — Control condition**

PBS (phosphate-buffered saline) represents the control condition without the tested GFP-mRNA nanoparticle treatment. It provides a reference for background measurements.

**ERTLNPs/mGFP — Treatment condition**

Cells were exposed to ERTLNP nanoparticles carrying GFP-encoding mRNA.

The comparison evaluates whether treatment is associated with increased GFP reporter expression.

## 4. What I Built

I developed a Python program that:

1. Imports the original experimental measurements from the published Excel source-data file.
2. Identifies the selected figure panels and experimental groups.
3. Validates the structure and numerical range of the input data.
4. Calculates the arithmetic mean and sample standard deviation for each group.
5. Reconstructs scientific column graphs using the original measurements.
6. Displays individual observations alongside group means and standard deviation error bars.
7. Exports the numerical results into a CSV file.
8. Generates a SHA-256 fingerprint to document the identity of the source-data file.

The project was developed using Visual Studio Code and Git, with version history maintained through GitHub.

### Programming Tools

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| pandas | Reading and organizing experimental data |
| NumPy | Numerical and statistical calculations |
| Matplotlib | Scientific data visualization |
| openpyxl | Reading Excel workbooks |
| hashlib | Generating a source-file integrity fingerprint |
| Git | Local version control |
| GitHub | Repository hosting and development history |

## 5. Results

The Python analysis reproduced the following descriptive statistics from the published source-data measurements:

| Cell preparation | PBS mean (%) | ERTLNPs/mGFP mean (%) |
|---|---:|---:|
| Jurkat cells | 0.84 | 87.73 |
| Primary murine T cells | 0.73 | 16.60 |
| PBMCs | 0.99 | 47.13 |

Values represent group means calculated from three reported measurements per condition.

### Figure 2e — Jurkat Cells

![Figure 2e: Jurkat cells](03_results/Fig_2e.png)

The treated Jurkat-cell group showed a mean of approximately 87.73% GFP-positive cells, compared with 0.84% in the PBS control group.

### Figure 2f — Primary Murine T Cells

![Figure 2f: Primary murine T cells](03_results/Fig_2f.png)

The treated primary murine T-cell group showed a mean of approximately 16.60% GFP-positive cells, compared with 0.73% in the PBS control group.

### Figure 2g — PBMCs

![Figure 2g: Peripheral blood mononuclear cells](03_results/Fig_2g.png)

The treated PBMC group showed a mean of approximately 47.13% GFP-positive cells, compared with 0.99% in the PBS control group.

### Interpretation

Across all three selected experiments, ERTLNP treatment was associated with higher percentages of GFP-positive cells than the corresponding PBS controls.

These results are consistent with reporter expression following nanoparticle-mediated mRNA delivery under the conditions investigated by the original researchers.

The findings do not establish that the same delivery efficiency would occur across all cell types, in human patients, or when delivering CAR-encoding mRNA instead of GFP-encoding mRNA.

## 6. Repository Structure

```text
CAR_T_BUILD_PLAN_B/
│
├── 01_original_data/
│   └── README.md
│
├── 02_code/
│   ├── reproduce_figure2.py
│   └── practica_python.py
│
├── 03_results/
│   ├── Fig_2e.png
│   ├── Fig_2f.png
│   ├── Fig_2g.png
│   ├── figure2_summary_results.csv
│   └── source_sha256.txt
│
├── .gitignore
├── README.md
└── requirements.txt
```

The original Excel workbook is kept locally and excluded from version control. The source-data download and original research are linked in this documentation.

## 7. How to Run the Project

### Step 1 — Download the repository

Clone the repository using Git:

```bash
git clone https://github.com/nataliaalvarezrdz/car-t-mrna-delivery-build.git
```

Open the project folder in Visual Studio Code.

### Step 2 — Prepare Python

Install Python 3 and create a virtual environment:

```powershell
py -m venv .venv
```

Install the required packages:

```powershell
.\.venv\Scripts\python.exe -m pip install numpy pandas openpyxl matplotlib
```

### Step 3 — Obtain the original dataset

Download **Source Data Figure 2** from the original publication:

https://www.nature.com/articles/s41563-026-02675-7

Save the workbook inside `01_original_data` with the filename:

`source_data_fig2.xlsx`

Do not modify the original measurement values.

### Step 4 — Execute the analysis

From the main project folder, run:

```powershell
.\.venv\Scripts\python.exe "02_code\reproduce_figure2.py"
```

The program will read the source workbook, calculate descriptive statistics, generate three PNG figures, export a CSV summary, and record a source-file SHA-256 fingerprint.

The terminal should display:

```text
ANALYSIS COMPLETE
```

### Step 5 — Review the output

Open `03_results` to inspect the reconstructed figures and exported numerical summary.

The figures display individual measurements, group means, and sample standard deviations.

## 8. Reproducibility and Validation

This project uses the original numerical measurements supplied with the publication, rather than generating simulated experimental values.

The code checks worksheet structure, experimental group labels, observation counts, and valid percentage ranges.

Descriptive statistics were independently cross-checked against the original workbook values.

A SHA-256 fingerprint is also generated to identify the specific input file used during analysis.

**Scope of reproducibility:** The program reconstructs descriptive statistics and graphical representations of selected published measurements. It does not independently reproduce the laboratory experiments, raw flow-cytometry processing, or the complete statistical analysis of the original article.

## 9. Scientific Limitations

This Build has several important limitations.

**First, it is computational rather than experimental.** I analyzed previously published measurements; I did not synthesize nanoparticles, deliver mRNA to cells, or perform flow cytometry.

**Second, GFP is a reporter protein, not a CAR.** GFP expression does not demonstrate CAR surface expression, antigen recognition, cytotoxicity, or therapeutic efficacy.

**Third, the three cellular preparations are biologically different.** Their numerical measurements should not be interpreted as a direct ranking of intrinsic nanoparticle targeting efficiency without accounting for experimental conditions.

**Fourth, the analysis is primarily descriptive.** The Python implementation calculates means and sample standard deviations. It does not independently reproduce all statistical hypothesis tests from the publication.

**Finally, these experiments alone do not establish the safety or effectiveness of in vivo CAR-T therapy in humans.**

## 10. Connection to My Research Focus

My larger research Focus explores why scientists are investigating CAR-T engineering directly inside the patient.

One potential advantage of in vivo approaches is reducing reliance on individualized ex vivo cell-manufacturing workflows.

However, in vivo engineering introduces major challenges involving cell targeting, intracellular genetic delivery, expression control, persistence, and safety.

This Build helped me examine experimental evidence related to one part of that process: **the ability of a nanoparticle-mediated mRNA delivery system to produce measurable reporter-protein expression in relevant cellular preparations.**

It also helped me understand the difference between observing successful reporter expression and demonstrating a functional therapeutic intervention.

### Connection to the TKS Innovation Cycle

**LEARN:** Investigated the scientific rationale for in vivo CAR-T engineering and its potential advantages over conventional manufacturing.

**BUILD:** Reconstructed and analyzed published GFP reporter-expression data using Python.

**ITERATE:** A potential next step is expanding the analysis to additional cellular populations or experimental conditions reported in the same publication.

**CREATE:** A future direction could involve developing a computational framework for comparing published genetic-delivery systems, provided that experimental variables and measurement definitions are appropriately standardized.

## 11. Related Work

My Learn Article:

**The Next Generation of CAR-T Might Be Made Inside Your Body. But Why?**

https://medium.com/@natalia.alvarez.rdz/the-next-generation-of-car-t-might-be-made-inside-your-body-but-why-aaafeae8dd2a

## 12. References

**Primary publication**

Cao, Q., Yao, Y., Zheng, W., et al. (2026). *An inherent T cell-activating mRNA delivery carrier for in vivo CAR T generation.* Nature Materials, 25, 2072–2084.

https://doi.org/10.1038/s41563-026-02675-7

**Publisher correction**

https://doi.org/10.1038/s41563-026-02753-w

**Technical documentation**

Python: https://docs.python.org/3/

pandas: https://pandas.pydata.org/docs/

NumPy: https://numpy.org/doc/stable/

Matplotlib: https://matplotlib.org/stable/

---

## Project Attribution

The biological experiments and original measurements belong to Cao and colleagues.

The Python code, computational reconstruction, visualizations, and project documentation were developed as an independent educational Build.

This project does not claim authorship of the original experimental research.

**Natalia Alvarez Rodríguez**  
The Knowledge Society — Biotechnology Focus
