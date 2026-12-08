from savontanalysis.exceptions import SavontAnalysisErrors
from savontanalysis.io import read_species_abundance, dir_check
from savontanalysis.result_merging.savont_result_merging import create_lineage
from savontanalysis.viz.venn_plot import create_venn
from savontanalysis.viz.loss_analysis_plots import create_unique_lineages, create_cumulative_abundance


def register(subparsers):
    """
    Registers the right CLI arguments for this submodule
    :param subparser: Subparser given by CLI.py
    :return: None
    """
    p = subparsers.add_parser("loss_overview",
                              help="Generate an overview that looks into the "
                                   "loss of information between 2 results")
    p.add_argument("--classify_directories", nargs="+",
                   help="savont classify directory", required=True)
    p.add_argument("--names", nargs="+", default=["A", "B"],
                   help="Uses these names in the venn diagram", )
    p.add_argument("--output", default="./", help="Output directory.")


def run(args):
    """
    Generates 3 plots and 1 metric:

    - Abundance weighted overlap: A sum of the minimum
    relative abundance per for all lineages
    - Venn-diagram: Highlighting the amount fo shared,
    and individual lineages between 2 results
    - Unique lineages abundances plot: On the x-axis the abundances ranks
    (sorted decreasing on abundance)
    y-axis has the relative abundance in log-space.
    These lineages are not shared between datasets.
    - Cumulative abundance plot: X-axis the number of lineages,
    y-axis the culumative relative abundance.
    This is also for all taxonomies that are not shared between the 2 datasets.

    :param args: CLI arguments
    :Raises SavontAnalysisErrors when there are more
    or less than 2 classify directories specified.
    """
    if len(args.classify_directories) != 2:
        raise SavontAnalysisErrors(f"Can only give 2 classify directories "
                                   f"(cli got: "
                                   f"{len(args.classify_directories)})")
    if len(args.names) != 2:
        raise SavontAnalysisErrors(f"Can only give "
                                   f"2 names (cli got: {len(args.names)})")

    abundance_1 = read_species_abundance.main(
        args.classify_directories[0])
    abundance_2 = read_species_abundance.main(
        args.classify_directories[1])
    create_lineage(abundance_1)
    create_lineage(abundance_2)
    taxonomic_ranks = ["lineage", "species", "genus"]

    for rank in taxonomic_ranks:
        dir_check.main(f"{args.output}/{rank}/")
        a, b, only_a, only_b, shared_1, shared_2 = get_sets_for_col(
            abundance_1, abundance_2, rank, "abundance")

        fig_indiv_unique = create_unique_lineages(
            only_a, only_b, "abundance",
            args.names, "unique individual lineage abundance")

        fig_indiv_cum = create_cumulative_abundance(
            only_a, only_b, "abundance",
            args.names, "cumulative unique individual lineage abundance")

        fig_shared_unique = create_unique_lineages(
            shared_1, shared_2,
            "abundance", args.names,
            "unique shared lineage abundance")

        fig_shared_cum = create_cumulative_abundance(
            shared_1, shared_2, "abundance",
            args.names, "cumulative shared lineage abundance")

        fig_indiv_unique.write_image(
            f"{args.output}/{rank}/unique_indiv_lineages_abundances.svg")
        fig_indiv_cum.write_image(
            f"{args.output}/{rank}/cumulative_indiv_abundances.svg")

        fig_shared_unique.write_image(
            f"{args.output}/{rank}/unique_shared_lineages_abundances.svg")
        fig_shared_cum.write_image(
            f"{args.output}/{rank}/cumulative_shared_abundances.svg")

        fig, ax = create_venn(a, b, args.names)
        fig.savefig(f"{args.output}/{rank}/venn.svg",
                    dpi=300, bbox_inches="tight")


def get_sets_for_col(abundance_1, abundance_2, column1, column2):
    g1 = (abundance_1.groupby(column1, as_index=False)[column2].sum()
          .rename(columns={column2: "abundance_g1"}))
    g2 = (abundance_2.groupby(column1, as_index=False)[column2].sum()
          .rename(columns={column2: "abundance_g2"}))

    outer_merge = g1.merge(g2, on=column1, how="outer")
    outer_merge[["abundance_g1", "abundance_g2"]] = outer_merge[
        ['abundance_g1', 'abundance_g2']].fillna(0)

    abundance_weighted_overlap = calc_abundance_weighted_overlap(outer_merge)
    print(f"The abundance weighted overlap is: "
          f"{round(abundance_weighted_overlap, 2)}%")

    a, b = get_sets(abundance_1, abundance_2, column1)
    only_a = (g1[g1[column1].isin(a - b)]
              .rename(columns={"abundance_g1": column2}))
    only_b = (g2[g2[column1].isin(b - a)]
              .rename(columns={"abundance_g2": column2}))

    shared = g1.merge(g2, on=column1, how="inner")
    shared_1 = (shared[[column1, "abundance_g1"]]
                .rename(columns={"abundance_g1": column2}))
    shared_2 = (shared[[column1, "abundance_g2"]]
                .rename(columns={"abundance_g2": column2}))
    return a, b, only_a, only_b, shared_1, shared_2


def calc_abundance_weighted_overlap(merged):
    """
    Calculates the abundance weighted overlap
    Sums the minimum abundance for every lineage in the 2 datasets
    :param merged: A merged dataframe
    :return: Abundance weighted overlap (int)
    """
    merged = merged.copy()
    merged["abundance_weighted_overlap"] = merged[
        ["abundance_g1", "abundance_g2"]].min(axis=1)
    return merged["abundance_weighted_overlap"].sum() * 100


def get_sets(abundance1, abundance2, rank):
    """
    Gets the lineage sets for 2 datasets
    :param abundance1: Species abundance df 1, with lineage columns
    :param abundance2: Species abundance df 2, with lineage columns
    :return: a set of the input dataframes (tuple of sets).
    """
    a = set(abundance1[rank].dropna())
    b = set(abundance2[rank].dropna())
    return a, b
