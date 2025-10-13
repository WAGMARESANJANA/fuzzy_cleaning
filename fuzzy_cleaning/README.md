## Project: Advanced Data Cleaning with Fuzzy String Matching (Titanic Dataset)

### 1. Overview

This project demonstrates **advanced data cleaning techniques** using **fuzzy string matching** to remove near-duplicate values from a dataset.
We use the **Titanic test dataset (`tested.csv`)** and apply cleaning on:

* **Passenger Names** → merges spelling variations and duplicates
* **Ticket Numbers** → standardizes similar ticket IDs
* **Cabin Codes** → fills missing values and groups similar codes

The cleaned dataset is saved as **`cleaned_tested.csv`**.

### 2. Files in this Project

* **tested.csv** → Original dataset (Titanic test data)
* **fuzzy\_cleaning\_titanic.py** → Python script for fuzzy cleaning
* **cleaned\_tested.csv** → Output file with cleaned data
* **README.txt** → This guide

### 3. Requirements

Install the following dependencies before running the script:

```bash
pip install pandas fuzzywuzzy python-Levenshtein
```

### 4. How to Run the Code in VS Code

1. Open **VS Code**.
2. Place the files (`tested.csv`, `fuzzy_cleaning_titanic.py`, `README.txt`) in the same folder.
3. Open a **new terminal** in VS Code.
4. Run the script with:

```bash
python fuzzy_cleaning_titanic.py
```

### 5. Expected Output

* The terminal will print a preview of the **original dataset** and the **cleaned dataset**.
* A new file **`cleaned_tested.csv`** will be created in the same folder.
* This file contains deduplicated names, tickets, and cabins.

### 6. Example

**Before Cleaning** (sample):

```
Name: Kelly, Mr. James
Ticket: 330911
Cabin: NaN
```

**After Cleaning** (sample):

```
Name_Cleaned: Kelly, Mr. James
Ticket_Cleaned: 330911
Cabin_Cleaned: Unknown
```

You are now ready to clean the dataset and explore deduplication using fuzzy string matching.
