from Bio import SeqIO

def read_fasta(file_path):

    """
    Reads a FASTA file and returns
    the sequence ID, DNA sequence,
    and genome length.
    """
    
    record = next(SeqIO.parse(file_path, "fasta"))
    
    sequence_id = record.id
    sequence = str(record.seq).upper()
    sequence_length = len(sequence)

    return sequence_id, sequence, sequence_length


if __name__ == "__main__":

    file_path = r"D:\bioinformatics\SARS_CoV2_Variant_Mutation_Analyzer_Project\data\Reference\Wuhan reference.fasta"

    name, sequence, length = read_fasta(file_path)

    print(f"Sequence ID : {name}")

    print(f"Genome Length : {length}")

    print(f"First 100 Bases : {sequence[ :100]}")
 
    # print(f"Last 100 Bases : \n {sequence[-100: ]}")
      