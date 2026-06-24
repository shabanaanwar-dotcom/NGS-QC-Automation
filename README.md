# Genomic Variant Pipeline

An automated Next-Generation Sequencing (NGS) Quality Control pipeline developed for bioinformatics research. This project integrates FastQC, MultiQC, Python automation, and Flask deployment to provide a reproducible workflow for assessing raw genomic sequencing data prior to downstream analysis.

## Features

* Automated FASTQ file detection and processing
* FastQC quality assessment
* MultiQC report aggregation
* Flask-based interactive dashboard
* Linux (Ubuntu WSL) compatible
* Reproducible and scalable workflow

## Pipeline Workflow

FASTQ Files
↓
FastQC Analysis
↓
Python Automation (analysis.py)
↓
MultiQC Report Generation
↓
Flask Dashboard Visualization

## Project Structure

```text
Genomic-Variant-Pipeline/
│
├── adapters/
├── data/
├── report/
├── results/
├── screenshots/
├── analysis.py
├── app.py
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the quality control pipeline:

```bash
python analysis.py
```

Launch the Flask dashboard:

```bash
python app.py
```

## Technologies Used

* Python
* FastQC
* MultiQC
* Flask
* Ubuntu WSL
* Genomics & Bioinformatics

## Screenshots

Add screenshots of:

* Python automation script
* Terminal execution
* MultiQC report
* Flask dashboard

## Future Development

* Read Alignment (BWA-MEM2)
* Post-Alignment QC (Samtools, Picard)
* Variant Calling (GATK)
* Variant Annotation (VEP, ANNOVAR)
* Workflow Scaling with Snakemake/Nextflow

## Author

**Shabana Haji Anwar**

Bioinformatics Researcher | Genomics | NGS Data Analysis | Pipeline Automation

## License

This project is intended for educational and research purposes.
