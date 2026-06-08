## Data Quality Pipeline

A Python script that automatically performs data cleaning on the raw hotel booking data,
loads them into MySQL, and outputs an Excel report.

## Tools Used
Python, Pandas, MySQL, openpyxl

## Source Code Files
- data_quality_tool.py  → cleans 119k rows automatically
- load_to_mysql.py      → loads the data to MySQL, and runs queries
- generate_report.py    → creates Excel report with multiple sheets

## Functionality
- Drops columns having more than 50% missing data
- Eliminates 32k duplicate rows 
- Corrects the data types
- Fills in missing data automatically
- Loads over 80k rows into MySQL 
- Answers 4 business questions through SQL queries 
- Creates 5 sheets Excel report 

## How to Run
python data_quality_tool.py
python load_to_mysql.py
python generate_report.py

## Dataset
Hotel booking demand dataset – 119,390 rows, 32 columns
