import argparse
import shutil
import pytest
import pandas as pd
from pathlib import Path
from savontanalysis.analysis import assignment_overview
DATA = Path("src/tests/data")


@pytest.mark.parametrize("label, informative", [
    ("Escherichia coli", True),
    ("UNCLASSIFIED-(final_asv_5)", False),
    ("Echinodermata XX", False),
    ("Alveolata_X", False),
    ("Cyanobacteria_Incertae_sedis", False),
    ("Unknown Family", False),
    ("Xanthomonas", True),
])
def test_calculate_informative_perc(label, informative):
    expected = 100.0 if informative else 0.0
    assert assignment_overview.calculate_informative_perc(pd.Series([label])) == expected


def test_calculate_informative_perc_empty_series():
    result = assignment_overview.calculate_informative_perc(pd.Series())
    assert pd.isna(result)


def test_run_writes_overview(tmp_path):
    shutil.copy(DATA / "small_asv_mapping.tsv", tmp_path / "asv_mappings.tsv")
    out = tmp_path / "out.tsv"
    assignment_overview.run(argparse.Namespace(
        input_dir = str(tmp_path), output=str(out)
    ))
    result = pd.read_csv(out, sep = "\t")
    expected = pd.read_csv(DATA / "small_expected_assignment.tsv", sep="\t")
    pd.testing.assert_frame_equal(result, expected)


