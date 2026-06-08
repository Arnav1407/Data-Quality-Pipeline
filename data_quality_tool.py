import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os
import sys
from datetime import datetime

sns.set_theme(style="whitegrid", palette = "muted")

CONFIG = {
    'missing_threshold': 0.5,      # Drop column if >50% values missing
    'duplicate_keep': 'first',      # Keep first duplicate, remove rest
    'numeric_fill_strategy': 'median',  # Fill number gaps with median
    'categorical_fill_strategy': 'mode', # Fill text gaps with most common
    'output_dir': 'output',         # Folder to save cleaned file
}

FILE_PATH = r"C:\Users\parul\OneDrive\Desktop\Data Quality Automation\hotel_bookings.csv.csv"

df = pd.read_csv(FILE_PATH)

df_original = df.copy()

print('Shape: ', df.shape)
print(df.head())

missing_count = df.isnull().sum()

print('Missing values per column:\n', missing_count)

missing_df = pd.DataFrame({
    'Missing Count': missing_count,
    'Missing %': missing_count / len(df) * 100
})
missing_df = missing_df[missing_df['Missing Count'] > 0]

print('Columns with missing values:')
print(missing_df)

dup_count = df.duplicated().sum()
print('Duplicate rows: ', dup_count)
print('Data Types::')
print(df.dtypes)

print('Basic Statistics: ')
print(df.describe())

## fix 1 - Drop columns that are too empty

missing_frac = df.isnull().mean()

cols_to_drop = missing_frac[missing_frac > CONFIG['missing_threshold']].index.tolist()

if cols_to_drop:
    # .drop() removes those columns from df
    # inplace = True means change df directly, don't create a new copy
    df.drop(columns=cols_to_drop, inplace=True)
    print('Dropped columns:', cols_to_drop)
else:
    print('No columns needed dropping')

## fix 2 - Standardize column names

df.columns = (
    df.columns
    .str.strip()  # Remove leading/trailing spaces
    .str.lower()  # Convert to lowercase
    .str.replace(' ', '_')  # Replace spaces with underscores
)

print('New column names:', df.columns.tolist())

## fix 3 - Remove duplicates rows

before = len(df)
df.drop_duplicates(keep = 'first', inplace = True)
after = len(df)
print("Duplicates removed: ", before - after)

## fix 4 - Fix Data Types
for col in df.columns:
    if df[col].dtype == 'object':

        converted = pd.to_numeric(df[col], errors = 'coerce')

        non_null = df[col].dropna()

        # != 0 means: only run if the column actually has values
        if len(non_null) != 0:
            success = converted.notna().sum() / len(non_null)
            if success > 0.8:
                df[col] = converted
                print("Converted to number :", col)

## fix 5 - Handle missing values
for col in df.columns:
    if df[col].isnull().sum() > 0:

        if df[col].isnull().sum() > 0:

            if df[col].dtype == 'object' :
                fill_value = df[col].mode()[0]
                df[col].fillna(fill_value, inplace = True)
                print(f"  '{col}' filled with: '{fill_value}'")

            else:
                fill_value = df[col].median()
                df[col].fillna(fill_value, inplace = True)
                print(f" '{col}' filled with median: {fill_value}'")

print("Missing Values Remaining: ", df.isnull().sum().sum())

## fix 6 - Remove Price Outliers
rows_before = len(df)
df = df[(df ['adr'] >= 0) & (df['adr'] < 1000)]
print(f"Outlier rows removed: {rows_before - len(df)}")

CONFIG = {
    'output_dir': r'C:\Users\parul\OneDrive\Desktop\Arnav'
}

## fix 7 - Save the cleaned file

os.makedirs(CONFIG['output_dir'], exist_ok=True)

output_path = os.path.join(
    CONFIG['output_dir'],
    'cleaned_hotel_bookings.csv'
)

df.to_csv(output_path, index=False)

print(f"Cleaned file saved to: {output_path}")

## final summary - before vs after
print("\n" + "="*50)
print("CLEANING SUMMARY")
print("="*50)
print(f"Rows before:           {df_original.shape[0]}")
print(f"Rows after:            {df.shape[0]}")
print(f"Rows removed:          {df_original.shape[0] - df.shape[0]}")
print(f"Columns before:        {df_original.shape[1]}")
print(f"Columns after:         {df.shape[1]}")
print(f"Missing values before: {df_original.isnull().sum().sum()}")
print(f"Missing values after:  {df.isnull().sum().sum()}")
print(f"Duplicates removed:    {df_original.duplicated().sum()}")
print("="*50)
print("Cleaning complete! File saved to output folder.")





