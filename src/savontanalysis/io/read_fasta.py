import gzip

from pathlib import Path

def main(fasta_path):
    """
    Reads a fasta file, can be a .gz file
    :param fasta_path: String of where the fasta file is located
    :return: List of strings containing the contents of the file.
    None if it could not be read
    """
    p = Path(fasta_path)
    if p.suffix == ".gz":
        with gzip.open(p, "rt") as f:
            return f.readlines()
    with open(p, "r") as f:
        return f.readlines()

