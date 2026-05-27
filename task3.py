# Level 3: Data Quality Checks. Description: Clean and validate the dataset to ensure accurate and reliable analysis.
import pandas as pd

df = pd.read_csv("Dataset1.csv")

df['Arrival_time'] = pd.to_datetime(df['Arrival_time'], format='%H:%M:%S', errors='coerce')
df['Departure_Time'] = pd.to_datetime(df['Departure_Time'], format='%H:%M:%S', errors='coerce')

# task 3.1 Handle missing schedule values 
print("=" * 45)
print("TASK 3.1 - Handle Missing Schedule Values")
print("=" * 45)
print("Missing values in each column:")
print(df.isnull().sum())
print("\nMissing Arrival times:", df['Arrival_time'].isnull().sum())
print("Missing Departure times:", df['Departure_Time'].isnull().sum())

first_stops = df[df['SN'] == 1]
last_idx = df.groupby('Train_No')['SN'].idxmax()
last_stops = df.loc[last_idx]
print("\nMissing Arrival in first stops:", first_stops['Arrival_time'].isnull().sum())
print("Missing Departure in last stops:", last_stops['Departure_Time'].isnull().sum())

df['Arrival_time'] = df['Arrival_time'].fillna(pd.Timestamp('00:00:00'))
df['Departure_Time'] = df['Departure_Time'].fillna(pd.Timestamp('00:00:00'))
print("\nAfter handling - Missing values:")
print(df.isnull().sum())

# task 3.2 Remove duplicate train records.
print("\n" + "=" * 45)
print("TASK 3.2 - Remove Duplicate Records")
print("=" * 45)
total_before = len(df)
print("Total records BEFORE:", total_before)
duplicates = df.duplicated()
print("Duplicate rows found:", duplicates.sum())

if duplicates.sum() > 0:
    print("\nDuplicate rows:")
    print(df[duplicates])
else:
    print("No duplicate rows found! Dataset is clean.")

df = df.drop_duplicates()
print("Total records AFTER:", len(df))
print("Rows removed:", total_before - len(df))

# task 3.3 Verify correct station order in each route
print("\n" + "=" * 45)
print("TASK 3.3 - Verify Station Order")
print("=" * 45)

order_issues = []
for train, group in df.groupby('Train_No'):
    expected = list(range(1, len(group) + 1))
    actual = sorted(group['SN'].tolist())
    if expected != actual:
        order_issues.append(train)

if len(order_issues) == 0:
    print("All trains have correct station order! ✓")
else:
    print(f"Trains with order issues: {order_issues}")

distance_issues = []
for train, group in df.groupby('Train_No'):
    group_sorted = group.sort_values('SN')
    distances = group_sorted['Distance'].tolist()
    if distances != sorted(distances):
        distance_issues.append(train)

if len(distance_issues) == 0:
    print("All trains have correct distance progression! ✓")
else:
    print(f"Trains with distance issues: {distance_issues}")

# task 3.4 Save the verified dataset
print("\n" + "=" * 45)
print("TASK 3.4 - Save Verified Dataset")
print("=" * 45)
df.to_csv("Dataset1_cleaned.csv", index=False)
print("Cleaned dataset saved as: Dataset1_cleaned.csv")

verify = pd.read_csv("Dataset1_cleaned.csv")
print("Verification - Total rows:", len(verify))
print("Verification - Total columns:", len(verify.columns))
print("\nSaved file preview:")
print(verify.head())