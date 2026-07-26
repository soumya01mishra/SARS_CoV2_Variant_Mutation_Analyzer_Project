def compare_sequences(ref_seq, sample_seq, start, end):
    """
    Compare two DNA sequences within a specified genomic region.

    Parameters
    ----------
    ref_seq : str
        Reference DNA sequence.

    sample_seq : str
        Sample DNA sequence.

    start : int
        Starting genomic position (1-based).

    end : int
        Ending genomic position (1-based).

    Returns
    -------
    list
        A list of mutations.
        Each mutation is stored as:
        (position, reference_base, sample_base)
    """

    mutations = []

    # Convert biological indexing (1-based) to Python indexing (0-based)
    start -= 1

    # Prevent comparison beyond sequence length
    end = min(end, len(ref_seq), len(sample_seq))

    # Compare nucleotide by nucleotide
    for i in range(start, end):

        if ref_seq[i] != sample_seq[i]:

            mutations.append(
                (
                    i + 1,
                    ref_seq[i],
                    sample_seq[i]
                )
            )

    return mutations