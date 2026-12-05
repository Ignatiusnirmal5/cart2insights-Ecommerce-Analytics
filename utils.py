import plotly.express as px

def format_currency(value):
    if value >= 1_000_000:
        return f"${value/1_000_000:.2f}M"
    elif value >= 1_000:
        return f"${value/1_000:.1f}K"
    return f"${value:,.2f}"

def plot_line_chart(df, x_col, y_col, title):
    fig = px.line(df, x=x_col, y=y_col, markers=True, title=title)
    fig.update_layout(xaxis_title="", yaxis_title="Revenue ($)", hovermode="x unified")
    return fig

def plot_bar_chart(df, x_col, y_col, title, orientation='v', color_col=None):
    fig = px.bar(df, x=x_col, y=y_col, title=title, orientation=orientation, color=color_col)
    fig.update_layout(xaxis_title="", yaxis_title="")
    return fig

def plot_pie_chart(df, names_col, values_col, title):
    fig = px.pie(df, names=names_col, values=values_col, title=title, hole=0.4)
    return fig