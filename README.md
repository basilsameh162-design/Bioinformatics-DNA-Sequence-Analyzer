# Bioinformatics-DNA-Sequence-Analyzer# 🧬 DNA Sequence Quality & Statistics Toolkit

A Python-based Bioinformatics project for analyzing DNA sequences from FASTA files. The toolkit provides sequence validation, nucleotide statistics, sequence operations, motif searching, and report generation through an interactive Streamlit web interface.

## 📌 Project Overview

The DNA Sequence Quality & Statistics Toolkit is designed to simplify basic DNA sequence analysis.

Users can upload their own FASTA files or analyze downloaded gene sequence data from NCBI. The application processes multiple FASTA records and provides useful biological information about each valid DNA sequence.

## ✨ Features

- **FASTA File Reading:** Read and process multiple DNA sequences from FASTA files.
- **Sequence Normalization:** Convert sequences to uppercase and remove whitespace.
- **Sequence Validation:** Detect invalid nucleotide symbols and report their positions.
- **Nucleotide Statistics:** Calculate sequence length and nucleotide counts (A, T, G, C, N).
- **GC Content:** Calculate the percentage of G and C nucleotides.
- **N Content:** Calculate the percentage of ambiguous N nucleotides.
- **Complement:** Generate the complementary DNA sequence.
- **Reverse Complement:** Generate the reverse complementary sequence.
- **Sequence Analysis:** Identify the longest and shortest valid sequences.
- **Motif Search:** Search for user-defined DNA motifs on both forward and reverse-complement strands.
- **Report Generation:** Export analysis results as CSV and TXT files.
- **Interactive Interface:** Analyze sequences through a Streamlit web application.

## 🛠️ Technologies Used

- Python
- Streamlit
- Git & GitHub
- NCBI Gene Data Package
- Python Standard Library

## 📂 Project Structure

```text
Bioinformatics-DNA-Sequence-Analyzer/
│
├── app.py
├── .gitignore
│
├── data/
│   ├── sample.fasta
│   ├── test_invalid.fasta
│   └── ncbi_dataset/
│       └── data/
│           ├── gene.fna
│           ├── rna.fna
│           ├── protein.faa
│           ├── data_report.jsonl
│           ├── product_report.jsonl
│           └── dataset_catalog.json
│
├── src/
│   ├── fasta_reader.py
│   ├── validator.py
│   ├── sequence_processor.py
│   ├── sequence_statistics.py
│   ├── sequence_operations.py
│   ├── sequence_analysis.py
│   └── report_generator.py
│
├── reports/
│   ├── sequence_report.txt
│   └── sequence_summary.csv
│
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/basilsameh162-design/Bioinformatics-DNA-Sequence-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Bioinformatics-DNA-Sequence-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install streamlit
```

## 🚀 Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your web browser.

## 🧪 How to Use

1. Open the application.
2. Choose between an NCBI downloaded file or uploading your own FASTA file.
3. Select the DNA gene sequence file if using NCBI data.
4. Enter a DNA motif (for example, `ATG`).
5. Click **Analyze Sequences**.
6. Explore the sequence statistics and analysis results.
7. Download the generated CSV and TXT reports.

## 📊 Analysis Results

The application provides:

- Total number of FASTA records.
- Number of valid and invalid sequences.
- Sequence lengths.
- Nucleotide counts.
- GC and N content percentages.
- Complement and reverse-complement sequences.
- Longest and shortest valid sequences.
- Forward and reverse-complement motif positions.

Motif positions are reported using one-based indexing.

## 📁 Output Reports

Two report formats are generated:

- `sequence_report.txt`: A human-readable summary of the analysis.
- `sequence_summary.csv`: A structured table containing sequence statistics and analysis results.

## ⚠️ Current Limitations

- The current sequence validator is designed for DNA sequences containing A, T, G, C, and N.
- RNA and protein sequences are not currently supported by the DNA analysis algorithms.
- Motif searching currently performs exact sequence matching.
- Invalid records are reported but excluded from biological statistics and sequence operations.

## 🎓 Academic Project

This project was developed as part of the **Introduction to Bioinformatics** course at the Faculty of Computers and Artificial Intelligence, Benha University.

## 👨‍💻 Author

**Basel Sameh**

GitHub: [@basilsameh162-design](https://github.com/basilsameh162-design)

---

*DNA Sequence Quality & Statistics Toolkit – Introduction to Bioinformatics Project.*