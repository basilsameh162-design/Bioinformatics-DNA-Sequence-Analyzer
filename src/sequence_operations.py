
def calculate_complement(sequence):

    complement_map = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "N": "N"
    }

    complement = ""

    for nucleotide in sequence:
        complement += complement_map[nucleotide]

    return complement


def calculate_reverse_complement(sequence):

    complement = calculate_complement(sequence)

    reverse_complement = complement[::-1]

    return reverse_complement
