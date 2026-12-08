import argparse
import platform
import logging

from pandas.errors import EmptyDataError, ParserError

from savontanalysis.analysis import basic_overview, assignment_overview, richness_overview, loss_overview
from savontanalysis.exceptions import SavontAnalysisErrors
from savontanalysis.taxonomy import profile2CAMI
from savontanalysis.custom_db_gen import custom_db_gen, pr2_to_silva
from savontanalysis.db_merging import db_merge
from savontanalysis.result_merging import savont_result_merging

logger = logging.getLogger(__name__)

def setup_cli():
    """
    Sets up the CLI interface, with different submodules
    :return: Parsed arguments
    """
    parser = argparse.ArgumentParser(description="Savont metagenomics "
                                                 "analyser")
    subparsers = parser.add_subparsers(dest="type", required=True,
                                       help="Pick what kind of "
                                            "analysis you want")

    basic_overview.register(subparsers)
    profile2CAMI.register(subparsers)
    custom_db_gen.register(subparsers)
    db_merge.register(subparsers)
    pr2_to_silva.register(subparsers)
    savont_result_merging.register(subparsers)
    assignment_overview.register(subparsers)
    richness_overview.register(subparsers)
    loss_overview.register(subparsers)

    return parser.parse_args()


def main(argv=None):
    """
    Dispatches the right submodule based on the users CLI choice
    :param argv: -
    :return: None
    """
    args = setup_cli()
    if platform.system() == "Windows":
        print("Tool not compatible with Windows")
        return
    dispatch = {"basic_overview": basic_overview.run,
                "profile2CAMI": profile2CAMI.run,
                "customdb": custom_db_gen.run,
                "mergeDB": db_merge.run,
                "PR2Transform": pr2_to_silva.run,
                "savont_result_merger": savont_result_merging.run,
                "assignment_overview": assignment_overview.run,
                "richness_overview": richness_overview.run,
                "loss_overview": loss_overview.run}
    try:
        dispatch[args.type](args)
    except (SavontAnalysisErrors ,OSError, EmptyDataError, ParserError) as exc:
        logger.error(exc)

