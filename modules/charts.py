import plotly.graph_objects as go
import plotly.express as px

def price_chart(history_df, ticker):
    """Creates an interactive price history line chart."""
    fig = go.Figure()

    # Add the closing price line
    fig.add_trace(go.Scatter(
        x=history_df.index,
        y=history_df["Close"],
        mode="lines",
        name="Close Price",
        line=dict(color="#00d4ff", width=2)
    ))

    # Style the chart
    fig.update_layout(
        title=f"{ticker} — Price History",
        xaxis_title="Date",
        yaxis_title="Price (PKR)",
        template="plotly_dark",   # dark theme looks professional
        hovermode="x unified"
    )
    return fig


def ratios_chart(ratios_dict, ticker):
    """Creates a horizontal bar chart of financial ratios."""
    labels = list(ratios_dict.keys())
    values = [v if isinstance(v, (int, float)) else 0
              for v in ratios_dict.values()]

    fig = px.bar(
        x=values, y=labels,
        orientation="h",         # horizontal bars
        title=f"{ticker} — Financial Ratios",
        template="plotly_dark",
        color=values,
        color_continuous_scale="teal"
    )
    return fig