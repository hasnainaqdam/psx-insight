import pandas as pd
from modules.fetch_data import get_financials
from modules.ratios import calculate_ratios

def compare_companies(tickers):
    """
    Takes a list of tickers e.g. ["OGDC.KA", "PSO.KA"]
    Returns a DataFrame with all ratios side by side.
    """
    all_ratios = {}

    for ticker in tickers:
        info, income, balance, _ = get_financials(ticker)
        ratios = calculate_ratios(info, income, balance)
        all_ratios[ticker] = ratios

    # Convert to a comparison DataFrame
    comparison_df = pd.DataFrame(all_ratios)
    return comparison_df