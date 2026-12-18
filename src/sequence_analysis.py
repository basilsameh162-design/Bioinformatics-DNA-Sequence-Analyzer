from src.sequence_operations import calculate_reverse_complement

def find_longest_shortest(records):

    valid_records = [
        record for record in records
        if record["is_valid"]
    ]

    if not valid_records:
        return {
            "longest": [],
            "shortest": []
        }

    longest_length = max(
        record["length"] for record in valid_records
    )

    shortest_length = min(
        record["length"] for record in valid_records
    )

    longest = [
        record["id"] for record in valid_records
        if record["length"] == longest_length
    ]

    shortest = [
        record["id"] for record in valid_records
        if record["length"] == shortest_length
    ]

    return {
        "longest": longest,
        "longest_length": longest_length,
        "shortest": shortest,
        "shortest_length": shortest_length
    }


def search_motif(sequence, motif):

    sequence = sequence.upper()
    motif = motif.upper()

    if not motif:
        raise ValueError("Motif cannot be empty")

    positions = []

    start = 0

    while True:

        position = sequence.find(motif, start)

        if position == -1:
            break

        positions.append(position + 1)

        start = position + 1

    return positions




def search_motif_both_strands(sequence, motif):

    sequence = sequence.upper()
    motif = motif.upper()

    forward_positions = search_motif(sequence, motif)

    reverse_sequence = calculate_reverse_complement(sequence)

    reverse_positions = search_motif(reverse_sequence, motif)

    return {
        "forward_positions": forward_positions,
        "reverse_positions": reverse_positions
    }
