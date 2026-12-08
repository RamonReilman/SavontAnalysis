import matplotlib.pyplot as plt
from matplotlib_venn import venn2

def create_venn(a, b, names):
    """
    Creates a venn diagram using 2  lineage sets
    :param a: Set of lineages from 1 species abundance
    :param b: Set of lineages from the second species abundance
    :param a_label: The name of the first dataset
    :param b_label: The name of the second dataset
    :return: Fig and ax from plt.subplots
    """
    fig, ax = plt.subplots()
    venn2([a, b], set_labels=tuple(names), ax=ax)
    return fig, ax
