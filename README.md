# 🧬 Genomic Variant Pipeline

> An automated Next-Generation Sequencing (NGS) Quality Control pipeline for bioinformatics research — integrating FastQC, MultiQC, Python automation, and a Flask-based interactive dashboard into a reproducible, scalable workflow.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat&logo=flask&logoColor=white)
![FastQC](https://img.shields.io/badge/FastQC-0.12+-4CAF50?style=flat)
![MultiQC](https://img.shields.io/badge/MultiQC-1.x-FF9800?style=flat)
![Platform](https://img.shields.io/badge/Platform-Ubuntu%20WSL-E95420?style=flat&logo=ubuntu&logoColor=white)
![License](https://img.shields.io/badge/License-Research%20%26%20Educational-blue?style=flat)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Pipeline Workflow](#pipeline-workflow)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Roadmap](#roadmap)
- [Author](#author)
- [License](#license)

---

## Overview

This pipeline automates the quality control stage of NGS data analysis. Starting from raw FASTQ files, it runs FastQC for per-sample assessment, aggregates results with MultiQC, and visualizes findings through a Flask web dashboard — all with a single Python script. Designed for reproducibility on Linux/Ubuntu WSL environments.

---

## Pipeline Workflow

```
Raw FASTQ Files
      │
      ▼
 FastQC Analysis
 (per-sample QC metrics)
      │
      ▼
 Python Automation
 (analysis.py — file detection, orchestration, logging)
      │
      ▼
 MultiQC Report Generation
 (aggregated HTML report across all samples)
      │
      ▼
 Flask Dashboard
 (interactive visualization via app.py)
```

---

## Features

- **Automated FASTQ detection** — scans the `data/` directory and queues all samples for processing
- **FastQC integration** — per-sample quality metrics including base quality scores, GC content, adapter contamination, and sequence duplication
- **MultiQC aggregation** — consolidates FastQC outputs into a single, navigable HTML report
- **Flask dashboard** — interactive web interface for exploring QC results without the command line
- **Reproducible workflow** — consistent results across runs; easily portable to new datasets
- **Ubuntu WSL compatible** — tested and optimized for Linux-on-Windows environments

---

## Project Structure

```
Genomic-Variant-Pipeline/
│
├── adapters/           # Adapter sequences for trimming reference
├── data/               # Input raw FASTQ files (.fastq / .fastq.gz)
├── report/             # MultiQC aggregated HTML reports
├── results/            # FastQC per-sample output files
├── screenshots/        # UI and terminal screenshots
│
├── analysis.py         # Core pipeline script (FastQC + MultiQC orchestration)
├── app.py              # Flask web dashboard
├── requirements.txt    # Python dependencies
└── README.md
```

---

## Prerequisites

Ensure the following are installed before running the pipeline:

| Tool | Purpose | Install |
|------|---------|---------|
| Python 3.8+ | Core scripting | [python.org](https://www.python.org/downloads/) |
| FastQC | Per-sample QC | `sudo apt install fastqc` |
| MultiQC | Report aggregation | `pip install multiqc` |
| Java (JDK 11+) | Required by FastQC | `sudo apt install default-jdk` |

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/Genomic-Variant-Pipeline.git
cd Genomic-Variant-Pipeline
```

**2. Install Python dependencies**

```bash
pip install -r requirements.txt
```

**3. Verify FastQC is accessible**

```bash
fastqc --version
```

---

## Usage

**Step 1 — Place your FASTQ files in the `data/` directory**

```bash
cp /path/to/your/*.fastq.gz data/
```

**Step 2 — Run the QC pipeline**

```bash
python analysis.py
```

This will:
- Detect all FASTQ files in `data/`
- Run FastQC on each sample → outputs saved to `results/`
- Run MultiQC to aggregate → report saved to `report/`

**Step 3 — Launch the Flask dashboard**

```bash
python app.py
```

Then open your browser at `http://localhost:5000` to explore results interactively.

---

## Screenshots

> _Add screenshots to the `screenshots/` directory and update the paths below._

| Component | Preview |
|-----------|---------|
| Python automation terminal | `screenshots/terminal_run.png` |
| FastQC per-sample output | `screenshots/fastqc_output.png` |
| MultiQC aggregated report | `screenshots/multiqc_report.png` |
| Flask dashboard | `screenshots/flask_dashboard.png` |

---

## Roadmap

This pipeline is designed as the first stage of a full variant calling workflow. Planned extensions:

- [ ] **Read Trimming** — Trimmomatic / fastp adapter removal
- [ ] **Read Alignment** — BWA-MEM2 alignment to reference genome
- [ ] **Post-Alignment QC** — Samtools flagstat, Picard metrics
- [ ] **Variant Calling** — GATK HaplotypeCaller
- [ ] **Variant Annotation** — VEP and ANNOVAR integration
- [ ] **Workflow Scaling** — Snakemake / Nextflow pipeline management
- [ ] **Docker support** — containerized, environment-independent deployment

---

## Author

**Shabana Haji Anwar**
Bioinformatics Researcher | NGS Data Analysis | Genomics | Pipeline Automation

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/your-profile)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github)](https://github.com/your-username)

---

## License

This project is intended for **educational and research purposes only**.

Feel free to fork, adapt, and build upon this work with attribution. For commercial use or collaboration inquiries, please reach out directly.

---

<p align="center">
  Built with 🧬 for the bioinformatics community
</p>
