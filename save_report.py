import os


def save_report(reference_name, sample_name, start, end, mutations):
    """
    Saves the mutation analysis report to a text file.

    Parameters:
        reference_name (str): Name of the reference sequence.
        sample_name (str): Name of the sample sequence.
        start (int): Starting position of comparison.
        end (int): Ending position of comparison.
        mutations (list): List containing mutation tuples.
    """

    # Create the reports folder if it does not exist
    reports_folder = "../reports"
    os.makedirs(reports_folder, exist_ok=True)

    # Create the report filename
    report_file = os.path.join(
        reports_folder,
        f"{sample_name}_mutation_report.txt"
    )

    # Open the report file in write mode
    with open(report_file, "w") as file:

        file.write("=" * 40 + "\n")
        file.write("SARS-CoV-2 Mutation Report\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Reference : {reference_name}\n")
        file.write(f"Sample    : {sample_name}\n\n")

        file.write("Region Compared\n")
        file.write(f"{start} - {end}\n")

        file.write("-" * 40 + "\n\n")

        file.write("Mutations Found\n\n")

        # Write every mutation
        for position, ref_base, sample_base in mutations:
            file.write(
                f"Position {position} : {ref_base} -> {sample_base}\n"
            )

        file.write("\n")
        file.write("-" * 40 + "\n")
        file.write(f"Total Mutations : {len(mutations)}\n")

    return report_file