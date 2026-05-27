# Level 2: Simple Data Processing. Description: Ensure data consistency, compute journey durations, and categorize trains for further analysis.
import pandas as pd

df = pd.read_csv("Dataset1.csv")

# task 2.1 Standardize schedule fields (arrival & departure times) 
print("=" * 45)
print("TASK 2.1 - Standardize Time Fields")
print("=" * 45)
print("BEFORE:")
print(df[['Train_No', 'Station_Name', 'Arrival_time', 'Departure_Time']].head(5))

df['Arrival_time'] = pd.to_datetime(df['Arrival_time'], format='%H:%M:%S', errors='coerce')
df['Departure_Time'] = pd.to_datetime(df['Departure_Time'], format='%H:%M:%S', errors='coerce')

print("\nAFTER:")
print(df[['Train_No', 'Station_Name', 'Arrival_time', 'Departure_Time']].head(5))
print("\nNew Data Type:", df['Arrival_time'].dtype)

# task 2.2 Compute total journey duration for each train
print("\n" + "=" * 45)
print("TASK 2.2 - Journey Duration Per Train")
print("=" * 45)

first_stop = df[df['SN'] == 1][['Train_No', 'Departure_Time']].rename(columns={'Departure_Time': 'Journey_Start'})

last_idx = df.groupby('Train_No')['SN'].idxmax()
last_stop = df.loc[last_idx][['Train_No', 'Arrival_time']].rename(columns={'Arrival_time': 'Journey_End'})

journey = pd.merge(first_stop, last_stop, on='Train_No')
journey['Duration_Minutes'] = (journey['Journey_End'] - journey['Journey_Start']).dt.total_seconds() / 60
journey['Duration_Minutes'] = journey['Duration_Minutes'].round(2)

print(journey[['Train_No', 'Duration_Minutes']].to_string(index=False))

# task 2.3 Classify routes as short, medium, or long
print("\n" + "=" * 45)
print("TASK 2.3 - Route Classification")
print("=" * 45)

route_distance = df.groupby('Train_No')['Distance'].max().reset_index()
route_distance.columns = ['Train_No', 'Total_Distance_km']

def classify_route(distance):
    if distance < 200:
        return 'Short'
    elif distance <= 500:
        return 'Medium'
    else:
        return 'Long'

route_distance['Route_Type'] = route_distance['Total_Distance_km'].apply(classify_route)

print(route_distance.to_string(index=False))
print("\nSummary:")
print(route_distance['Route_Type'].value_counts())

# task 2.4 Generate station-wise train frequency counts
print("\n" + "=" * 45)
print("TASK 2.4 - Station-wise Train Frequency")
print("=" * 45)

station_frequency = df.groupby('Station_Name')['Train_No'].count().reset_index()
station_frequency.columns = ['Station_Name', 'Train_Count']
station_frequency = station_frequency.sort_values('Train_Count', ascending=False)

print(station_frequency.to_string(index=False))
print("\nTop 10 Busiest Stations:")
print(station_frequency.head(10).to_string(index=False))