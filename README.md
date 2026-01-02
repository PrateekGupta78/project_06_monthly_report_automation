# Project 06 – Monthly Report Automation Script 📊

This is a Python automation project used to clean monthly CSV reports.

Every month the same data cleaning work was being done manually.
This script automates that process and saves time by generating a clean CSV file.

The script:
- Reads a CSV file
- Removes empty rows
- Removes duplicate rows
- Removes rows with missing values
- Saves a clean CSV file automatically

Project folder structure:

project_06_monthly_report_automation/
│
├── input_data/
│   └── raw_data.csv
│
├── output_data/
│   └── clean_data.csv
│
├── clean_report.py
└── README.md

Requirements:
- Python installed
- Pandas library

Install Pandas:
pip install pandas

Usage:
- Put raw_data.csv inside input_data folder
- Run: python clean_report.py
- Clean file will be generated in output_data folder

Input:
- CSV file may contain empty rows
- Duplicate records
- Missing values

Output:
- Clean CSV file
- No empty rows
- No duplicates
- No missing values
- Ready for reporting

Use case:
- Monthly reporting
- CSV / Excel data cleaning
- Automation practice
- Freelance data cleaning work

Author:
Prateek Gupta

Note:
This project is created for learning and practicing Python automation.