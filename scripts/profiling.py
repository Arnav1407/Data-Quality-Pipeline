
# PURPOSE : Generate 4 charts to visually show what the data         looks like after cleaning


from matplotlib import colors
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the cleaned data
print("Loading cleaned data...")
df = pd.read_csv('cleaned_data.csv')
print(f"  {len(df)} rows loaded")

os.makedirs('output', exist_ok=True)


# CHART 1 - Missing values bar chart

print("\nCreating Chart 1: Missing values...")

missing = df.isnull().sum()
missing = missing[missing > 0]  # only show columns that have missing values

plt.figure(figsize=(10, 5))
plt.bar(missing.index, missing.values, color='steelblue')
plt.title('Missing Values Per Column After Cleaning', fontsize=14)
plt.xlabel('Column')
plt.ylabel('Number of Missing Values')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('output/chart1_missing_values.png')
plt.close()
print(" Saved: chart1_missing_values.png")


# CHART 2 - Cancellation rate pie chart

print("\nCreating Chart 2: Cancellation rate...")

cancel_counts = df['is_canceled'].value_counts()
labels        = ['Confirmed', 'Cancelled']
colors        = ['#2ecc71', '#e74c3c']

plt.figure(figsize=(7, 7))
plt.pie(cancel_counts, labels=labels, colors=colors,
        autopct='%1.1f%%', startangle=90)
plt.title('Booking Cancellation Rate', fontsize=14)
plt.tight_layout()
plt.savefig('output/chart2_cancellation_rate.png')
plt.close()
print( "Saved: chart2_cancellation_rate.png")


# CHART 3 - Top 10 countries bar chart

print("\nCreating Chart 3: Bookings by country...")

top_countries = (
    df[df['is_canceled'] == 0]    # only confirmed bookings
    ['country']
    .value_counts()
    .head(10)                     # top 10 countries only
)

plt.figure(figsize=(10, 5))
plt.bar(top_countries.index, top_countries.values, color='coral')
plt.title('Top 10 Countries by Number of Bookings', fontsize=14)
plt.xlabel('Country')
plt.ylabel('Number of Bookings')
plt.tight_layout()
plt.savefig('output/chart3_top_countries.png')
plt.close()
print("  Saved: chart3_top_countries.png")


# CHART 4 - Bookings by month bar chart

print("\nCreating Chart 4: Bookings by month...")


month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']

monthly = df['arrival_date_month'].value_counts()
monthly = monthly.reindex(month_order)   # sort by month order not alphabetically

plt.figure(figsize=(12, 5))
plt.bar(monthly.index, monthly.values, color='mediumpurple')
plt.title('Total Bookings by Month', fontsize=14)
plt.xlabel('Month')
plt.ylabel('Number of Bookings')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('output/chart4_bookings_by_month.png')
plt.close()
print(" Saved:chart4_bookings_by_month.png")

# All 4 charts are saved as PNG files in the output folder

print("\nAll charts saved to the output folder!")
print("Open the output folder to view your charts.")