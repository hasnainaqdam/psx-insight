import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import pandas as pd
import io

def export_to_excel(ratios_df, ticker):
    """
    Exports ratios DataFrame to a styled Excel file.
    Returns bytes so Streamlit can offer a download.
    """
    buffer = io.BytesIO()

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        ratios_df.to_excel(writer,
            sheet_name="Financial Analysis",
            startrow=2)

        # Style the header row
        ws = writer.sheets["Financial Analysis"]
        ws["A1"] = f"PSX Insight Report — {ticker}"
        ws["A1"].font = Font(bold=True, size=14, color="003366")

    return buffer.getvalue()

# In app.py, add this download button:
# excel_data = export_to_excel(ratios_df, ticker)
# st.download_button("⬇️ Download Excel Report",
#     excel_data, f"{ticker}_report.xlsx")