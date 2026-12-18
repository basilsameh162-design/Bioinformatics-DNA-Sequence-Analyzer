
def read_fasta(file_path):
    records = []

    current_id = None
    current_sequence = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):

                if current_id is not None:
                    records.append({
                        "id": current_id,
                        "sequence": "".join(current_sequence)
                    })

                header = line[1:].strip()

                if not header:
                    raise ValueError("FASTA header is empty")

                current_id = header.split()[0]
                current_sequence = []

            else:

                if current_id is None:
                    raise ValueError(
                        "Sequence found before FASTA header"
                    )

                current_sequence.append(line)

    if current_id is not None:
        records.append({
            "id": current_id,
            "sequence": "".join(current_sequence)
        })

    if not records:
        raise ValueError("No FASTA records found")

    for record in records:
        if not record["sequence"]:
            raise ValueError(
                f"Sequence {record['id']} is empty"
            )

    return records
