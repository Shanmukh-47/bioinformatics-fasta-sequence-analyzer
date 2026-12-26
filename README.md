
# Bioinformatics FASTA Sequence Analyzer

## Project Description

This project is developed as part of the UpStartInterns Bioinformatics Internship.

It is a Python-based tool that reads DNA sequences from a FASTA file and performs basic sequence analysis.

The program automatically calculates:
- Total sequence length
- Nucleotide composition (A, T, G, C)
- Number of ambiguous bases
- GC content percentage

The results are displayed in the terminal and saved as a CSV report.


## Requirements

- Python 3.8 or later
- No external Python libraries required (uses the standard library).

## How to Run

Clone or download this repository.

Open the project folder in a terminal and run:

```bash
python fasta_analyzer.py data/human_mitochondrial.fasta
```

To analyze another FASTA file:

```bash
python fasta_analyzer.py path/to/your_file.fasta
```

To see the available command-line options:

```bash
python fasta_analyzer.py --help
```
 

## Dataset Information

The project uses a human mitochondrial DNA sequence downloaded in FASTA format from the NCBI Nucleotide database.

- Accession ID: CP139510.1
- Organism: Homo sapiens
- Sequence type: Mitochondrial DNA
- Sequence length: 16,570 base pairs

## Analysis Method

**GC Content Formula:**

GC Content (%) = ((G + C) / (A + T + G + C)) × 100

Ambiguous nucleotide characters are excluded from the GC content calculation.

## Output

The analysis results are saved in:

`output/sequence_report.csv`

The CSV report contains the sequence ID, sequence length, nucleotide counts, ambiguous base count and GC content percentage.
