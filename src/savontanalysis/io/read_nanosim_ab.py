from pathlib import Path

import pandas as pd
import glob


def main(input_dir):
    """
    Reads the NanoSim abundance file from a directory
    :param input_dir: String of directory
    containing the quantification.tsv file
    :return: Pandas dataframe of the file, or None if it could not be opened
    """
    inp = Path(input_dir)
    if not inp.exists():
        raise NotADirectoryError(f"Input directory does not exist: {inp}")
    file = glob.glob(f"{input_dir}/*quantification.tsv")
    if not file:
        raise FileNotFoundError(
            f"No '*quantification.tsv' file found in {input_dir}\n"
            f"Make sure `--input_dir` points towards to nanosim output."
        )
    abundances = pd.read_csv(file[0], delimiter="\t")
    return abundances
