import os

from read_fasta import read_fasta
from compare_sequences import compare_sequences
from save_report import save_report


def mutation_analyzer():
    """
    
    Main controller of the SARS-COV-2 Mutation Analyzer

    Responsibilities:
    1. Display the project banner.
    2. Display all available variants.
    3. Allow the user to select a variant.
    4. Read the reference and selected variant FASTA files.
    5. Ask the user for the genomic range.
    6. Compare the sequences.
    7. Display the mutations.
    8. Save the mutation report.
    
    """

    print("=" * 40)
    print("   SARS-COV-2 MUTATION ANALYZER")
    print("=" * 40)

    # ------------------------------------------------------
    # FILE PATHS
    # ------------------------------------------------------

    variant_folder = r"D:\bioinformatics\SARS_CoV2_Variant_Mutation_Analyzer_Project\data\Variants"

    reference_file = r"D:\bioinformatics\SARS_CoV2_Variant_Mutation_Analyzer_Project\data\Reference\Wuhan reference.fasta"

    # ------------------------------------------------------
    # FIND ALL FASTA FILES
    # ------------------------------------------------------

    variant_files = sorted(
        [
            file for file in os.listdir(variant_folder)
            if file.endswith(".fasta")
        ]
    )

    print("\nAVAILABLE VARIANTS\n")

    for index, file in enumerate(variant_files, start=1):
        print(f"{index}. {os.path.splitext(file)[0]}")

    # ------------------------------------------------------
    # USER SELECTS VARIANT
    # ------------------------------------------------------

    while True:

        try:
            choice = int(input("\nCHOOSE VARIANT : "))

            if 1 <= choice <= len(variant_files):
                break

            print("\nINVALID CHOICE. PLEASE TRY AGAIN.")

        except ValueError:
            print("\nPLEASE ENTER A VALID NUMBER.")

    sample_file = os.path.join(
        variant_folder,
        variant_files[choice - 1]
    )

    # ------------------------------------------------------
    # READ FASTA FILES
    # ------------------------------------------------------

    ref_name, ref_seq, ref_length = read_fasta(reference_file)

    sample_name, sample_seq, sample_length = read_fasta(sample_file)

    # ------------------------------------------------------
    # ASK GENOMIC RANGE
    # ------------------------------------------------------

    while True:

        try:

            start = int(input("\n ENTER THE START POSITION : "))
            end = int(input("\n ENTER THE END POSITION : "))

            if (
                start < 1
                or end > min(ref_length, sample_length)
                or start > end
            ):
                print("\n INVALID GENOMIC RANGE. \n")
                continue

            break

        except ValueError:
            print("\n PLEASE ENTER A VALID NUMBER. \n")

    # ------------------------------------------------------
    # COMPARE SEQUENCES
    # ------------------------------------------------------

    print("\n COMPARING... \n")

    mutations = compare_sequences(
        ref_seq,
        sample_seq,
        start,
        end
    )

    # ------------------------------------------------------
    # DISPLAY RESULTS
    # ------------------------------------------------------

    print(f"Reference : {ref_name}")
    print(f"Sample    : {sample_name}")

    print("\nMUTATIONS FOUND\n")

    if len(mutations) == 0:
        print("No mutations found.")

    else:
        for position, ref, sample in mutations:
            print(
                f"Position {position} : {ref} -> {sample}"
            )

    print(f"\nTOTAL MUTATIONS FOUND : {len(mutations)}")

    # ------------------------------------------------------
    # SAVE REPORT
    # ------------------------------------------------------

    report_path = save_report(
        ref_name,
        sample_name,
        start,
        end,
        mutations
    )

    print("\nReport saved successfully!")
    print(f"Location : {report_path}")


if __name__ == "__main__":
    mutation_analyzer()