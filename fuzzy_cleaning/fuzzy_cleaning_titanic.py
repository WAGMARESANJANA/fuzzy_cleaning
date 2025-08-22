# fuzzy_cleaning_titanic.py

import pandas as pd
from fuzzywuzzy import fuzz, process
import warnings

warnings.filterwarnings("ignore")

# Load dataset
file_path = r"S:\BrainyBeam\fuzzy_cleaning\tested.csv"
df = pd.read_csv(file_path)

print("Original Data:")
print(df.head(), "\n")

# ----------- Fuzzy Matching Helper Function -----------
def get_fuzzy_mapping(unique_values, cutoff=85):
    """Build mapping of fuzzy duplicates to a canonical form"""
    mapping = {}
    for val in unique_values:
        if pd.isna(val):
            continue
        matches = process.extract(val, unique_values, scorer=fuzz.token_sort_ratio)
        # keep only matches above cutoff
        matches = [m for m in matches if m[1] >= cutoff]
        if matches:
            best_match = matches[0][0]
            mapping[val] = best_match
    return mapping

# ----------- Clean Names -----------
unique_names = df['Name'].unique()
name_mapping = get_fuzzy_mapping(unique_names, cutoff=90)
df['Name_Cleaned'] = df['Name'].map(name_mapping)

# ----------- Clean Tickets -----------
unique_tickets = df['Ticket'].unique()
ticket_mapping = get_fuzzy_mapping(unique_tickets, cutoff=90)
df['Ticket_Cleaned'] = df['Ticket'].map(ticket_mapping)

# ----------- Clean Cabins (fill missing + fuzzy match) -----------
df['Cabin'] = df['Cabin'].fillna("Unknown")
unique_cabins = df['Cabin'].unique()
cabin_mapping = get_fuzzy_mapping(unique_cabins, cutoff=85)
df['Cabin_Cleaned'] = df['Cabin'].map(cabin_mapping)

# Drop duplicates based on cleaned columns
df_cleaned = df.drop_duplicates(subset=['Name_Cleaned', 'Ticket_Cleaned', 'Cabin_Cleaned'])

print("Cleaned Data:")
print(df_cleaned.head(), "\n")

# Save cleaned dataset
df_cleaned.to_csv("cleaned_tested.csv", index=False)
print("Cleaned dataset saved as 'cleaned_tested.csv'")