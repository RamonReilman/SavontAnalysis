import pytest
import argparse
import shutil
import pandas as pd
from pathlib import Path
from savontanalysis.result_merging import savont_result_merging
DATA = Path("src/tests/data")


def test_main(tmp_path):
    shutil.copy(DATA / "small_asv_mapping.tsv", tmp_path / "asv_mappings.tsv")
    shutil.copy(DATA / "small_feature-table.tsv", tmp_path / "feature-table.tsv")
    shutil.copy(DATA / "small_final_assignments.tsv", tmp_path / "final_assignments.tsv")
    out = tmp_path / "species_abundance.tsv"
    savont_result_merging.run(argparse.Namespace(
        asv_directory = str(tmp_path), classify_directories = [str(tmp_path)],
        output = str(out)
    ))
    result = pd.read_csv(out, sep = "\t")
    expected = pd.read_csv(DATA / "small_expected_species_abundance.tsv", sep="\t")
    pd.testing.assert_frame_equal(result, expected)