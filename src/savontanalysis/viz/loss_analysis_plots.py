import plotly.express as px

def create_unique_lineages(df1, df2, abundance_column, names, title):
    """
    Creates a cumulative abundance plot for both groups, with their respective lineages
    :param df1: Species abundance (with lineage) belonging to group A
    :param df2: Species abundance (with lineage) belonging to group B
    :param abundance_column: The name of the column holding abundance
    :param names: List of 2 names belonging to the 2 dataframes
    :return: Plotly fig
    """
    abundances1 = df1[abundance_column].sort_values(
        ascending=False
    ).reset_index(drop=True)
    abundances2 = df2[abundance_column].sort_values(
        ascending=False
    ).reset_index(drop=True)

    fig = px.scatter(
        x = range(1, len(abundances1)+1),
        y = abundances1,
        labels = {
            "x": "Lineage Rank",
            "y": "Relative abundance (log)"
        },
        title=title
    )

    fig.data[0].name = names[0]
    fig.data[0].showlegend = True
    fig.data[0].marker.opacity = 0.5

    fig.add_scatter(
        x=list(range(1, len(abundances2) + 1)),
        y=abundances2,
        mode="markers",
        name=names[1],
        marker=dict(
            opacity=0.5
        )
    )

    fig.update_yaxes(
        type="log",
    )
    fig.update_layout(template="simple_white", legend_title = "Dataset")

    return fig


def create_cumulative_abundance(df1, df2, abundance_column, names, title):
    """
    Creates a cumulative abundance plot for both groups, with their respective lineages
    Creates a unique lineage abundance plot
    :param df1: Species abundance (with lineage) belonging to group A
    :param df2: Species abundance (with lineage) belonging to group B
    :param abundance_column: The name of the column holding abundance
    :param names: List of 2 names belonging to the 2 dataframes
    :return: Plotly fig
    """
    abundances1 = df1[abundance_column].sort_values(
        ascending=False
    ).reset_index(drop=True)

    abundances2 = df2[abundance_column].sort_values(
        ascending=False
    ).reset_index(drop=True)

    cumulative1 = abundances1.cumsum()
    cumulative2 = abundances2.cumsum()

    fig = px.line(
        x=range(1, len(cumulative1) + 1),
        y=cumulative1,
        labels={
            "x": "Number of lineages",
            "y": "Cumulative relative abundance"
        },
        title=title
    )

    fig.data[0].name = names[0]
    fig.data[0].showlegend = True

    fig.add_scatter(
        x=list(range(1, len(cumulative2) + 1)),
        y=cumulative2,
        mode="lines",
        name="Long-only"
    )

    fig.update_layout(
        template="simple_white",
        legend_title="Dataset"
    )

    return fig
