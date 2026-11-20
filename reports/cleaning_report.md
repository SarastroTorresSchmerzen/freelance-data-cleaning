
# Data Cleaning Report

## 1. Project Overview

Dataset: Sales Transactions

Original file: sales_raw.csv

Processed file: sales_cleaned.csv

Tools: Python, Pandas, Jupyter Notebook

## 2. Dataset Summary

- Original records: 12
- Processed records: 12
- Final columns: 13
- Records removed: 0

## 3. Data Cleaning Operations

- Standardized text capitalization and whitespace.
- Converted unit_price to numeric.
- Converted order_date to datetime.
- Identified missing and invalid values.
- Detected potential duplicate transactions.
- Preserved all original records.

## 4. Data Quality Findings

| Issue | Records affected |
|---|---:|
| Missing customers | 1 |
| Missing products | 1 |
| Missing prices | 1 |
| Invalid quantities | 1 |
| Potential duplicate records | 4 |
| Records requiring review | 8 |

Potential duplicate order IDs: 1001, 1002, 1004, 1010

## 5. Pending Review

- Confirm missing customer information.
- Confirm missing product information.
- Verify invalid price information.
- Investigate zero-quantity transaction.
- Confirm whether potential duplicates represent separate sales.

## 6. Data Retention Policy

No records were automatically deleted.

Missing customer and product values were labeled as
'Unknown'. Invalid prices were retained as missing values.

Potential duplicates were preserved for manual review.

## 7. Deliverables

- sales_raw.csv
- sales_quality_review.csv
- sales_cleaned.csv
- cleaning_report.md

## 8. Conclusion

The dataset was normalized, processed and validated.
Eight records require further review before the data
can be considered fully resolved.
