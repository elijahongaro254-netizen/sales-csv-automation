Automated Branch Sales CSV Cleaner & Summary Generator

A lightweight Python automation tool built with pandas that transforms raw, inconsistent branch sales exports into clean datasets and executive-ready revenue reports.

Problem Solved

Small and medium businesses often spend hours manually fixing inconsistent column names, duplicate entries, and text-formatted currency strings in Excel before calculating branch totals. This script automates the entire cleaning and aggregation workflow in seconds.

Key Features

• Schema Standardization: Automatically normalizes column headers to lowercase snake_case.
• Data Deduplication & Validation: Removes duplicate records and rows missing critical fields (branch, amount).
• Currency Sanitization: Strips currency symbols and commas to convert string values into clean floating-point numbers.
• Executive Summary Generation: Groups transactions by branch to compute total transactions, total revenue, and average order value.

Usage

bash
pip install pandas
python sales_cleaner.py
Use code with caution.

Author

Elijah Ongaro — ICT & Network Specialist | Python Automation Developer | Technical Writer
