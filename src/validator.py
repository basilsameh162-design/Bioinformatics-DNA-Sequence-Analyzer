
def normalize_sequence(sequence):
    """
    Convert sequence to uppercase
    and remove all whitespace.
    """

    sequence = sequence.upper()

    sequence = "".join(sequence.split())

    return sequence


def validate_sequence(sequence):
    """
    Check whether all symbols are valid DNA symbols.

    Allowed symbols: A, T, G, C, N
    Returns invalid symbols and their positions.
    """

    valid_symbols = set("ATGCN")

    invalid_symbols = []

    for position, symbol in enumerate(sequence, start=1):

        if symbol not in valid_symbols:

            invalid_symbols.append({
                "symbol": symbol,
                "position": position
            })

    return {
        "is_valid": len(invalid_symbols) == 0,
        "invalid_symbols": invalid_symbols
    }
