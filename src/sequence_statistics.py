
def calculate_statistics(sequence):

    sequence_length = len(sequence)

    nucleotide_counts = {
        "A": 0,
        "T": 0,
        "G": 0,
        "C": 0,
        "N": 0
    }

    for nucleotide in sequence:
        nucleotide_counts[nucleotide] += 1

    gc_content = (
        (nucleotide_counts["G"] + nucleotide_counts["C"])
        / sequence_length
    ) * 100

    n_content = (
        nucleotide_counts["N"] / sequence_length
    ) * 100

    return {
        "length": sequence_length,
        "nucleotide_counts": nucleotide_counts,
        "gc_content": round(gc_content, 2),
        "n_content": round(n_content, 2)
    }
