
import csv
import os

from src.sequence_processor import process_fasta
from src.sequence_analysis import (
    find_longest_shortest,
    search_motif_both_strands
)


def generate_reports(file_path, motif, output_dir="reports"):

    os.makedirs(output_dir, exist_ok=True)

    records = process_fasta(file_path)

    valid_records = [
        record for record in records
        if record["is_valid"]
    ]

    invalid_records = [
        record for record in records
        if not record["is_valid"]
    ]

    sequence_extremes = find_longest_shortest(records)

    for record in valid_records:
        record["motif_search"] = search_motif_both_strands(
            record["sequence"],
            motif
        )

    csv_path = os.path.join(output_dir, "sequence_summary.csv")
    txt_path = os.path.join(output_dir, "sequence_report.txt")

    # Export CSV
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as csv_file:

        fieldnames = [
            "id",
            "sequence",
            "length",
            "is_valid",
            "A",
            "T",
            "G",
            "C",
            "N",
            "gc_content",
            "n_content",
            "complement",
            "reverse_complement",
            "forward_motif_positions",
            "reverse_motif_positions",
            "invalid_symbols"
        ]

        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()

        for record in records:

            statistics = record.get("statistics", {})
            counts = statistics.get("nucleotide_counts", {})
            motif_result = record.get("motif_search", {})

            writer.writerow({
                "id": record["id"],
                "sequence": record["sequence"],
                "length": record["length"],
                "is_valid": record["is_valid"],
                "A": counts.get("A", ""),
                "T": counts.get("T", ""),
                "G": counts.get("G", ""),
                "C": counts.get("C", ""),
                "N": counts.get("N", ""),
                "gc_content": statistics.get("gc_content", ""),
                "n_content": statistics.get("n_content", ""),
                "complement": record.get("complement", ""),
                "reverse_complement": record.get("reverse_complement", ""),
                "forward_motif_positions": motif_result.get("forward_positions", ""),
                "reverse_motif_positions": motif_result.get("reverse_positions", ""),
                "invalid_symbols": record["invalid_symbols"]
            })

    # Export TXT
    with open(txt_path, "w", encoding="utf-8") as txt_file:

        txt_file.write("FASTA SEQUENCE ANALYSIS REPORT\n")
        txt_file.write("=" * 40 + "\n\n")

        txt_file.write(f"Input file: {file_path}\n")
        txt_file.write(f"Motif: {motif}\n")
        txt_file.write(f"Total records: {len(records)}\n")
        txt_file.write(f"Valid records: {len(valid_records)}\n")
        txt_file.write(f"Invalid records: {len(invalid_records)}\n\n")

        txt_file.write("LONGEST AND SHORTEST SEQUENCES\n")
        txt_file.write("-" * 40 + "\n")
        txt_file.write(f"Longest: {sequence_extremes['longest']}\n")
        txt_file.write(f"Shortest: {sequence_extremes['shortest']}\n\n")

        for record in records:

            txt_file.write(f"Record: {record['id']}\n")
            txt_file.write(f"Sequence: {record['sequence']}\n")
            txt_file.write(f"Length: {record['length']}\n")
            txt_file.write(f"Valid: {record['is_valid']}\n")

            if record["is_valid"]:

                statistics = record["statistics"]
                motif_result = record["motif_search"]

                txt_file.write(f"GC Content: {statistics['gc_content']}%\n")
                txt_file.write(f"N Content: {statistics['n_content']}%\n")
                txt_file.write(f"Nucleotide Counts: {statistics['nucleotide_counts']}\n")
                txt_file.write(f"Complement: {record['complement']}\n")
                txt_file.write(f"Reverse Complement: {record['reverse_complement']}\n")
                txt_file.write(f"Forward Motif Positions: {motif_result['forward_positions']}\n")
                txt_file.write(f"Reverse Motif Positions: {motif_result['reverse_positions']}\n")

            else:
                txt_file.write(f"Invalid Symbols: {record['invalid_symbols']}\n")

            txt_file.write("\n")

    return {
        "csv_report": csv_path,
        "txt_report": txt_path,
        "total_records": len(records),
        "valid_records": len(valid_records),
        "invalid_records": len(invalid_records)
    }
