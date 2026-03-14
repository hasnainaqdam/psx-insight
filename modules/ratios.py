import numpy as np

def calculate_ratios(info, income, balance):
    """
    Takes financial statement data and returns
    a dictionary of all 10 key ratios.
    """
    ratios = {}   # empty dictionary to store results

    # --- PROFITABILITY RATIOS ---

    # Gross Profit Margin = (Revenue - COGS) / Revenue × 100
    try:
        revenue       = income.loc["Total Revenue"].iloc[0]
        gross_profit  = income.loc["Gross Profit"].iloc[0]
        net_income    = income.loc["Net Income"].iloc[0]
        ratios["Gross Profit Margin"] = round((gross_profit / revenue) * 100, 2)
        ratios["Net Profit Margin"]   = round((net_income   / revenue) * 100, 2)
    except: pass

    # --- LIQUIDITY RATIOS (from balance sheet) ---
    try:
        curr_assets   = balance.loc["Current Assets"].iloc[0]
        curr_liab     = balance.loc["Current Liabilities"].iloc[0]
        inventory     = balance.loc["Inventory"].iloc[0]
        ratios["Current Ratio"] = round(curr_assets / curr_liab, 2)
        ratios["Quick Ratio"]   = round((curr_assets - inventory) / curr_liab, 2)
    except: pass

    # --- VALUATION (from info dict) ---
    ratios["P/E Ratio"] = info.get("trailingPE", "N/A")
    ratios["EPS"]      = info.get("trailingEps", "N/A")
    ratios["ROE"]      = info.get("returnOnEquity", "N/A")
    ratios["ROA"]      = info.get("returnOnAssets", "N/A")

    return ratios