import pandas as pd
EXCEL_FILE = 'hotel_analytics_report.xlsx'

# Step 1: Load the cleaned data

print("Loading cleaned data...")

cleaned_df = pd.read_csv('cleaned_data.csv')
cancel_df = pd.read_csv('output/cancellation_by_hotel.csv')
revenue_df = pd.read_csv('output/revenue_by_market_segment.csv')
country_df = pd.read_csv('output/top_countries.csv')
leadtime_df = pd.read_csv('output/lead_time_by_customer_type.csv')

# Step 2: Writing all data into 1 Excel file with multiple sheets

print("Writing data to Excel file...")

with pd.ExcelWriter(EXCEL_FILE, engine = 'openpyxl') as writer:
    cleaned_df.to_excel(writer, sheet_name='Cleaned Data', index=False)
    cancel_df.to_excel(writer, sheet_name='Cancellation by Hotel', index=False)
    revenue_df.to_excel(writer, sheet_name='Revenue by Market Segment', index=False)
    country_df.to_excel(writer, sheet_name='Top Countries', index=False)
    leadtime_df.to_excel(writer, sheet_name='Lead Time by Customer Type', index=False)

print(f"Report generated successfully: {EXCEL_FILE}")
print("Open the file to view the insights!")