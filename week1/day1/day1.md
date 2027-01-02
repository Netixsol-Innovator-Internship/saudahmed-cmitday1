# Day 1 – Data Cleaning and Environment Setup

## 1. Environment Setup
- Operating System: Windows
- Python Version: 3.13.7
- Virtual Environment: `.venv`
- IDE: Visual Studio Code
- Version Control: Git and GitHub
- Installed packages: pandas, numpy, pytest, jupyter, ipykernel, tiktoken, transformers, torch

## 2. Dataset Inspection
- Dataset: `sample.csv`
- Original shape: 93 rows × 7 columns
- Duplicate rows: 0
- Missing values:
  - `response_tweet_id`: 28
  - `in_response_to_tweet_id`: 25
- No missing values in the other columns.

## 3. Data Cleaning
Implemented the following cleaning operations:
- Standardized column names.
- Removed duplicate rows.
- Removed unnecessary whitespace from message text.
- Converted `created_at` into datetime format.
- Marked empty or whitespace-only messages as missing values.

## 4. Date Parsing Test
Created a test using `03/04/2017` to verify day/month interpretation.

The initial incorrect parsing approach was detected by the test and corrected using an explicit date format: `%d/%m/%Y`.

## 5. Custom Cleaning Rule
Created `mark_blank_messages_missing()` to replace empty or whitespace-only message values with missing values.

## 6. Automated Testing
Command:
```bash
python -m pytest day1/test_clean_data.py -v
```

Result: **9 tests passed.**

## 7. Final Cleaning Results
Command:
```bash
python -m day1.run_cleaning
```

Results:
- Original dataset: 93 rows × 7 columns
- Cleaned dataset: 93 rows × 7 columns
- Invalid dates: 0
- Blank messages marked missing: 0
- Output saved successfully to `day1/data/processed/clean.csv`.

## 8. Pending Items
- Kaggle GPU setup and screenshot evidence.
- Final screenshots.
- Recovery log.
- GitHub commit and push.