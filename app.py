
import streamlit as st
import os
import tempfile

from src.report_generator import generate_reports
from src.sequence_processor import process_fasta
from src.sequence_analysis import (
    find_longest_shortest,
    search_motif_both_strands
)


# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="DNA Sequence Analyzer",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 DNA Sequence Quality & Statistics Toolkit")

st.write(
    "Upload or select a FASTA file to analyze DNA sequences, "
    "calculate statistics, search motifs, and generate reports."
)

st.divider()


# =========================
# SIDEBAR SETTINGS
# =========================

st.sidebar.header("Analysis Settings")

source = st.sidebar.radio(
    "Choose FASTA source",
    ["NCBI downloaded file", "Upload my own file"]
)

uploaded_file = None
selected_path = None

if source == "NCBI downloaded file":

    ncbi_files = {
        "Gene sequences (DNA)": "data/ncbi_dataset/data/gene.fna",
        "RNA transcripts": "data/ncbi_dataset/data/rna.fna",
        "Protein sequences": "data/ncbi_dataset/data/protein.faa"
    }

    selected_label = st.sidebar.selectbox(
        "Select NCBI file",
        list(ncbi_files.keys())
    )

    selected_path = ncbi_files[selected_label]

else:

    uploaded_file = st.sidebar.file_uploader(
        "Upload FASTA File",
        type=["fasta", "fa", "fna", "txt"]
    )


motif = st.sidebar.text_input(
    "Enter DNA Motif",
    placeholder="Example: ATG"
)

analyze_button = st.sidebar.button(
    "Analyze Sequences",
    type="primary",
    use_container_width=True
)


# =========================
# ANALYSIS
# =========================

if analyze_button:

    temp_path = None

    try:

        # Select input file

        if source == "Upload my own file":

            if uploaded_file is None:
                st.error("Please upload a FASTA file.")
                st.stop()

            with tempfile.NamedTemporaryFile(
                mode="wb",
                suffix=".fasta",
                delete=False
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

        else:

            if not os.path.exists(selected_path):
                st.error("Selected FASTA file was not found.")
                st.stop()

            temp_path = selected_path

        # Validate motif

        motif = motif.strip().upper()

        if not motif:
            st.error("Please enter a DNA motif.")
            st.stop()

        # Process FASTA records

        with st.spinner("Analyzing DNA sequences..."):

            records = process_fasta(temp_path)

            valid_records = [
                record for record in records
                if record["is_valid"]
            ]

            invalid_records = [
                record for record in records
                if not record["is_valid"]
            ]

            report_result = generate_reports(
                temp_path,
                motif
            )

        # =========================
        # SUMMARY
        # =========================

        st.header("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Records",
            len(records)
        )

        col2.metric(
            "Valid Records",
            len(valid_records)
        )

        col3.metric(
            "Invalid Records",
            len(invalid_records)
        )

        st.divider()

        # =========================
        # LONGEST AND SHORTEST
        # =========================

        st.subheader("Longest and Shortest Sequences")

        extremes = find_longest_shortest(records)

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Longest Sequences**")

            st.write(extremes["longest"])

        with col2:

            st.write("**Shortest Sequences**")

            st.write(extremes["shortest"])

        st.divider()

        # =========================
        # SEQUENCE DETAILS
        # =========================

        st.subheader("Sequence Details")

        for record in records:

            status = (
                "Valid"
                if record["is_valid"]
                else "Invalid"
            )

            with st.expander(
                f"{record['id']} - {status}"
            ):

                st.write("**Sequence:**", record["sequence"])

                st.write("**Length:**", record["length"])

                if record["is_valid"]:

                    stats = record["statistics"]

                    st.write("**Nucleotide Counts**")

                    st.json(stats["nucleotide_counts"])

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "GC Content",
                        f"{stats['gc_content']}%"
                    )

                    col2.metric(
                        "N Content",
                        f"{stats['n_content']}%"
                    )

                    st.write(
                        "**Complement:**",
                        record["complement"]
                    )

                    st.write(
                        "**Reverse Complement:**",
                        record["reverse_complement"]
                    )

                else:

                    st.error("Invalid DNA Sequence")

                    st.write(
                        "**Invalid Symbols:**",
                        record["invalid_symbols"]
                    )

        st.divider()

        # =========================
        # MOTIF SEARCH
        # =========================

        st.header(f"Motif Search: {motif}")

        for record in valid_records:

            motif_results = search_motif_both_strands(
                record["sequence"],
                motif
            )

            forward = motif_results["forward_positions"]

            reverse = motif_results["reverse_positions"]

            st.subheader(record["id"])

            col1, col2 = st.columns(2)

            with col1:

                st.write("**Forward Strand**")

                st.metric(
                    "Matches Found",
                    len(forward)
                )

                if forward:

                    st.code(
                        ", ".join(map(str, forward[:100]))
                    )

                    if len(forward) > 100:

                        st.caption(
                            f"Showing first 100 of {len(forward)} positions."
                        )

                else:

                    st.info("No matches found.")

            with col2:

                st.write("**Reverse Strand**")

                st.metric(
                    "Matches Found",
                    len(reverse)
                )

                if reverse:

                    st.code(
                        ", ".join(map(str, reverse[:100]))
                    )

                    if len(reverse) > 100:

                        st.caption(
                            f"Showing first 100 of {len(reverse)} positions."
                        )

                else:

                    st.info("No matches found.")

        st.divider()

        # =========================
        # DOWNLOAD REPORTS
        # =========================

        st.header("Download Reports")

        col1, col2 = st.columns(2)

        with col1:

            with open(
                report_result["csv_report"],
                "rb"
            ) as csv_file:

                st.download_button(
                    label="Download CSV Report",
                    data=csv_file,
                    file_name="sequence_summary.csv",
                    mime="text/csv",
                    use_container_width=True
                )

        with col2:

            with open(
                report_result["txt_report"],
                "rb"
            ) as txt_file:

                st.download_button(
                    label="Download TXT Report",
                    data=txt_file,
                    file_name="sequence_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )

        st.success("Analysis completed successfully!")

    except Exception as error:

        st.error(f"An error occurred: {error}")

    finally:

        if temp_path and temp_path != selected_path:

            if os.path.exists(temp_path):

                os.unlink(temp_path)
