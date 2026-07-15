import plotly.express as px


def create_bar_chart(df, x_col, y_col):
    """
    Creates a bar chart grouped by a category.
    """

    chart_data = df.groupby(x_col, as_index=False)[y_col].sum()

    return px.bar(
        chart_data,
        x=x_col,
        y=y_col,
        title=f"{y_col} by {x_col}"
    )


def create_line_chart(df, x_col, y_col):
    """
    Creates a line chart.
    """

    chart_data = df.sort_values(by=x_col)

    return px.line(
        chart_data,
        x=x_col,
        y=y_col,
        title=f"{y_col} over {x_col}"
    )


def create_scatter_plot(df, x_col, y_col):
    """
    Creates a scatter plot for comparing two numeric columns.
    """

    return px.scatter(
        df,
        x=x_col,
        y=y_col,
        title=f"{x_col} vs {y_col}"
    )


def create_pie_chart(df, names_col, values_col):
    """
    Creates a pie chart grouped by category.
    """

    chart_data = df.groupby(names_col, as_index=False)[values_col].sum()

    return px.pie(
        chart_data,
        names=names_col,
        values=values_col,
        title=f"{values_col} share by {names_col}"
    )