import argparse
import csv  
from pathlib import Path

def read_fasta(file_path):
    sequences = {}
    sequence_id = None

    valid_bases = set("ACGTRYSWKMBDHVN")

    with open(file_path, "r") as file:

        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):

                sequence_id = line[1:].strip()

                if not sequence_id:
                    raise ValueError(
                        f"Empty sequence ID at line {line_number}"
                    )

                if sequence_id in sequences:
                    raise ValueError(
                        f"Duplicate sequence ID: {sequence_id}"
                    )

                sequences[sequence_id] = ""

            else:

                if sequence_id is None:
                    raise ValueError(
                        f"Sequence found before FASTA header at line {line_number}"
                    )

                sequence = line.upper()

                invalid_bases = set(sequence) - valid_bases

                if invalid_bases:
                    raise ValueError(
                        f"Invalid characters at line {line_number}: {invalid_bases}"
                    )

                sequences[sequence_id] += sequence

    if not sequences:
        raise ValueError("No sequences found in FASTA file")

    return sequences

def analyze_sequence(sequence):

    length = len(sequence)

    composition = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

    standard_bases = sum(composition.values())

    ambiguous_bases = length - standard_bases

    gc_count = composition["G"] + composition["C"]

    gc_content = (
        (gc_count / standard_bases) * 100
        if standard_bases else 0
    )

    return length, composition, ambiguous_bases, gc_content


# Main program
parser = argparse.ArgumentParser(
    description="Analyze DNA sequences from a FASTA file"
)

parser.add_argument(
    "input",
    help="Path to the input FASTA file"
)

args = parser.parse_args()

fasta_file = Path(args.input)

if not fasta_file.is_file():
    parser.error(f"Input FASTA file not found: {fasta_file}")

sequences = read_fasta(fasta_file)

output_file = Path("output/sequence_report.csv")
output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", newline="") as csvfile:

    fieldnames = [
        "Sequence_ID",
        "Length",
        "A",
        "T",
        "G",
        "C",
        "Ambiguous_Bases",
        "GC_Content_Percent"
    ]

    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for sequence_id, sequence in sequences.items():

        length, composition, ambiguous_bases, gc_content = analyze_sequence(sequence)

        writer.writerow({
            "Sequence_ID": sequence_id,
            "Length": length,
            "A": composition["A"],
            "T": composition["T"],
            "G": composition["G"],
            "C": composition["C"],
            "Ambiguous_Bases": ambiguous_bases,
            "GC_Content_Percent": round(gc_content, 2)
        })

        print("\n========== DNA ANALYSIS ==========")
        print("Sequence ID:", sequence_id)
        print("Sequence Length:", length)
        print("Nucleotide Composition:", composition)
        print("Ambiguous Bases:", ambiguous_bases)
        print(f"GC Content: {gc_content:.2f}%")

print("\nCSV report generated successfully!")
print("Saved at:", output_file)