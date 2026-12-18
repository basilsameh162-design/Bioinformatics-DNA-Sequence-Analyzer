
from src.fasta_reader import read_fasta
from src.validator import normalize_sequence, validate_sequence
from src.sequence_statistics import calculate_statistics
from src.sequence_operations import (
    calculate_complement,
    calculate_reverse_complement
)


def process_fasta(file_path):

    records = read_fasta(file_path)
    processed_records = []

    for record in records:

        sequence = normalize_sequence(record["sequence"])
        validation = validate_sequence(sequence)

        processed_record = {
            "id": record["id"],
            "sequence": sequence,
            "length": len(sequence),
            "is_valid": validation["is_valid"],
            "invalid_symbols": validation["invalid_symbols"]
        }

        if validation["is_valid"]:

            processed_record["statistics"] = calculate_statistics(sequence)

            processed_record["complement"] = calculate_complement(sequence)

            processed_record["reverse_complement"] = calculate_reverse_complement(sequence)

        processed_records.append(processed_record)

    return processed_records
