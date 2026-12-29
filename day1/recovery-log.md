# Recovery Log – Week 1

## Day 1 – 28 December 2026

### 1. GitHub Authentication Issue
- **Problem:** Git clone failed because GitHub authentication was not configured.
- **Solution:** Used GitHub CLI (`gh auth login`) and completed browser authentication.
- **Result:** Successfully cloned the repository.

### 2. Python Test File Indentation Error
- **Problem:** Python reported an indentation error while running the test file.
- **Solution:** Replaced the test file with correctly formatted code.
- **Result:** Tests ran successfully.

### 3. Date Parsing Issue
- **Problem:** The initial date-parsing approach interpreted day/month values incorrectly.
- **Solution:** Created a test using `03/04/2017`, identified the issue, and corrected the parser using the explicit format `%d/%m/%Y`.
- **Result:** The date parsing test passed.

### 4. Permission Error While Saving CSV
- **Problem:** The cleaning script returned a PermissionError when saving `clean.csv`.
- **Solution:** Closed the CSV file in the editor and reran the script.
- **Result:** The cleaned CSV was saved successfully.

### 5. Kaggle GPU Setup
- **Problem:** The Kaggle notebook accelerator options showed only `None`.
- **Action:** Continued the local development work using the CPU environment.
- **Status:** Pending investigation.

## Day 2 – Pending

No recovery entries yet.