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
- No external Python libraries required (uses the Python standard library).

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

- **Accession ID:** CP139510.1
- **Organism:** Homo sapiens
- **Sequence type:** Mitochondrial DNA
- **Sequence length:** 16,570 base pairs

**Dataset source:** https://www.ncbi.nlm.nih.gov/nuccore/CP139510.1

## Analysis Method

### GC Content Formula

GC Content (%) = ((G + C) / (A + T + G + C)) * 100

Only standard bases (A, T, G, C) are included in the GC content calculation. Ambiguous nucleotide characters are counted separately and excluded from this calculation.

The analyzer also supports multiple sequences in a single FASTA file and validates FASTA headers and nucleotide characters.

## Sample Results

| Metric | Result |
|---|---:|
| Sequence length | 16,570 bp |
| A | 5,118 |
| T | 4,094 |
| G | 2,175 |
| C | 5,183 |
| Ambiguous bases | 0 |
| GC content | 44.41% |

## Output

The analysis results are saved in:

`output/sequence_report.csv`

The CSV report contains:

- Sequence ID
- Sequence length
- Nucleotide counts
- Ambiguous base count
- GC content percentage

## Project Structure

```text
bioinformatics-fasta-sequence-analyzer/
│
├── data/
│   └── human_mitochondrial.fasta
│
├── output/
│   └── sequence_report.csv
│
├── fasta_analyzer.py
├── README.md
└── .gitignore
```

## Author

Developed as part of the UpStartInterns Bioinformatics Internship.