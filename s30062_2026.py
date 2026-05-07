# Album number: s30062
# Date: 2026-05-07
# Description: Random DNA sequence generator in FASTA format.

import random


def generate_sequence(length: int) -> str:
    """returns a random DNA sequence of the specified length."""
    nucleotides = ["A", "C", "G", "T"]
    return "".join(random.choice(nucleotides) for _ in range(length))


def calculate_stats(sequence: str) -> dict:
    """Returns sequence statistics."""

    total = len(sequence)

    a_count = sequence.count("A")
    c_count = sequence.count("C")
    g_count = sequence.count("G")
    t_count = sequence.count("T")

    gc_content = ((g_count + c_count) / total) * 100

    stats = {
        "A": (a_count / total) * 100,
        "C": (c_count / total) * 100,
        "G": (g_count / total) * 100,
        "T": (t_count / total) * 100,
        "GC": gc_content
    }

    return stats


def insert_name(sequence: str, name: str) -> str:
    """Insertss name into sequence at random position."""

    position = random.randint(0, len(sequence))

    modified_sequence = (
        sequence[:position]
        + name.lower()
        + sequence[position:]
    )

    return modified_sequence


def format_fasta(seq_id: str, description: str, sequence: str, line_width: int = 80) -> str:
    """Returns a formatted FASTA record as a string."""

    header = f">{seq_id}"
    if description:
        header += f" {description}"

    lines = []
    for i in range(0, len(sequence), line_width):
        lines.append(sequence[i:i + line_width])

    return header + "\n" + "\n".join(lines) + "\n"


def find_motif(sequence: str, motif: str) -> list:
    """Finds all motif positions in the sequence using 1-based indexing."""

    positions = []
    motif = motif.upper()

    for i in range(len(sequence) - len(motif) + 1):
        if sequence[i:i + len(motif)] == motif:
            positions.append(i + 1)

    return positions


def get_complement(sequence: str) -> str:
    """Returns the complementary DNA sequence."""

    table = str.maketrans("ACGT", "TGCA")
    return sequence.translate(table)


def get_reverse_complement(sequence: str) -> str:
    """Returns the reverse complementary DNA sequence."""

    return get_complement(sequence)[::-1]


def transcribe_to_mrna(sequence: str) -> str:
    """Returns mRNA sequence by replacing T with U."""

    return sequence.replace("T", "U")

def validate_positive_int(prompt: str, min_val: int = 1, max_val: int = 100_000) -> int:

    while True:
        value = input(prompt)

        try:
            number = int(value)
            if min_val <= number <= max_val:
                return number
        except ValueError:
            pass

        print(f"error: value must be an integer in the range [{min_val}, {max_val}].")


def main():
    """Main program function."""

    length = validate_positive_int("Enter sequence length: ")

    seq_id = input("Enter sequence ID: ")

    while " " in seq_id or seq_id == "":
        print("Error: ID cannot contain spaces.")
        seq_id = input("Enter sequence ID: ")

    description = input("Enter sequence description: ")

    name = input("Enter your name: ")

    sequence = generate_sequence(length)

    sequence_with_name = insert_name(sequence, name)
    stats = calculate_stats(sequence)

    complement = get_complement(sequence)
    reverse_complement = get_reverse_complement(sequence)
    mrna = transcribe_to_mrna(sequence)

    fasta_content = ""
    fasta_content += format_fasta(seq_id, description, sequence_with_name)
    fasta_content += format_fasta(seq_id + "_complement", "Complementary sequence", complement)
    fasta_content += format_fasta(seq_id + "_reverse_complement", "Reverse complementary sequence", reverse_complement)
    fasta_content += format_fasta(seq_id + "_mRNA", "Transcribed mRNA sequence", mrna)

    filename = f"{seq_id}.fasta"

    with open(filename, "w") as file:
        file.write(fasta_content)

    print(f"\nSequence saved to file: {filename}")

    print("\nSequence statistics:")

    print(f"A: {stats['A']:.2f}%")
    print(f"C: {stats['C']:.2f}%")
    print(f"G: {stats['G']:.2f}%")
    print(f"T: {stats['T']:.2f}%")
    print(f"GC-content: {stats['GC']:.2f}%")

    motif = input("\nEnter motif to search for, for example ATG: ")
    motif_positions = find_motif(sequence, motif)

    if motif_positions:
        print(f"Motif {motif.upper()} found at positions: {motif_positions}")
    else:
        print(f"Motif {motif.upper()} was not found.")

if __name__ == "__main__":
    main()