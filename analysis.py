import os
import subprocess

DATA_DIR = "data"
ADAPTERS = "adapters/TruSeq3-PE.fa" 
RESULTS_DIR = "results"
REPORT_DIR = "report"

print("=== NGS Quality Control Automation Pipeline Started ===")


print("\n[Step 1/4] Running FastQC on Raw Reads...")

if not os.path.exists(f"{RESULTS_DIR}/fastqc_raw"):
    os.makedirs(f"{RESULTS_DIR}/fastqc_raw")
subprocess.run(f"fastqc {DATA_DIR}/*.fastq.gz -o {RESULTS_DIR}/fastqc_raw/", shell=True)


print("\n[Step 2/4] Running Trimmomatic...")

fastq_files = [f for f in os.listdir(DATA_DIR) if f.endswith("_1.fastq.gz")]

if not os.path.exists(f"{RESULTS_DIR}/trimmed_data"):
    os.makedirs(f"{RESULTS_DIR}/trimmed_data")

for f1 in fastq_files:
  
    sample_name = f1.replace("_1.fastq.gz", "")
    f2 = f1.replace("_1.fastq.gz", "_2.fastq.gz")
    
    r1_raw = os.path.join(DATA_DIR, f1)
    r2_raw = os.path.join(DATA_DIR, f2)
    
    r1_paired = os.path.join(RESULTS_DIR, "trimmed_data", f"{sample_name}_1_paired.fastq.gz")
    r1_unpaired = os.path.join(RESULTS_DIR, "trimmed_data", f"{sample_name}_1_unpaired.fastq.gz")
    r2_paired = os.path.join(RESULTS_DIR, "trimmed_data", f"{sample_name}_2_paired.fastq.gz")
    r2_unpaired = os.path.join(RESULTS_DIR, "trimmed_data", f"{sample_name}_2_unpaired.fastq.gz")
    
    trimmomatic_cmd = (
        f"trimmomatic PE -phred33 {r1_raw} {r2_raw} {r1_paired} {r1_unpaired} {r2_paired} {r2_unpaired} "
        f"ILLUMINACLIP:{ADAPTERS}:2:30:10 LEADING:3 TRAILING:3 SLIDINGWINDOW:4:15 MINLEN:36"
    )
    subprocess.run(trimmomatic_cmd, shell=True)


print("\n[Step 3/4] Running FastQC on Trimmed Reads...")
if not os.path.exists(f"{RESULTS_DIR}/fastqc_trimmed"):
    os.makedirs(f"{RESULTS_DIR}/fastqc_trimmed")
subprocess.run(f"fastqc {RESULTS_DIR}/trimmed_data/*_paired.fastq.gz -o {RESULTS_DIR}/fastqc_trimmed/", shell=True)


print("\n[Step 4/4] Generating Consolidated MultiQC Report...")
subprocess.run(f"multiqc {RESULTS_DIR}/ --dirs-depth 3 -o {REPORT_DIR}/", shell=True)

print("\n=== Pipeline Successfully Completed! ===")