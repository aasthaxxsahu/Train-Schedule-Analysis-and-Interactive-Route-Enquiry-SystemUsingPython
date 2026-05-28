# Level 4: Basic Analysis and Visualization. Description: Analyze journey durations and station traffic and create simple visual representations.
#TASK 4.1 — Compare Average Journey Durations Across Route Types
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("Dataset1_cleaned.csv")
df['Arrival_time'] = pd.to_datetime(df['Arrival_time'], format='%H:%M:%S', errors='coerce')
df['Departure_Time'] = pd.to_datetime(df['Departure_Time'], format='%H:%M:%S', errors='coerce')
first_stop = df[df['SN'] == 1][['Train_No', 'Departure_Time']].rename(columns={'Departure_Time': 'Journey_Start'})
last_idx = df.groupby('Train_No')['SN'].idxmax()
last_stop = df.loc[last_idx][['Train_No', 'Arrival_time']].rename(columns={'Arrival_time': 'Journey_End'})
journey = pd.merge(first_stop, last_stop, on='Train_No')
journey['Duration_Minutes'] = (journey['Journey_End'] - journey['Journey_Start']).dt.total_seconds() / 60
journey['Duration_Minutes'] = journey['Duration_Minutes'].abs().round(2)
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
journey = pd.merge(journey, route_distance[['Train_No', 'Route_Type']], on='Train_No')
avg_duration = journey.groupby('Route_Type')['Duration_Minutes'].mean().round(2).reset_index()
avg_duration.columns = ['Route_Type', 'Avg_Duration_Minutes']

print("=" * 45)
print("TASK 4.1 - Average Journey Duration by Route Type")
print("=" * 45)
print(avg_duration.to_string(index=False))

#task4.2 identify high traffic stations
print("\n" + "=" * 45)
print("TASK 4.2 - High Traffic Stations")
print("=" * 45)

station_traffic = df.groupby('Station_Name')['Train_No'].count().reset_index()
station_traffic.columns = ['Station_Name', 'Train_Count']
station_traffic = station_traffic.sort_values('Train_Count', ascending=False)
avg_traffic = station_traffic['Train_Count'].mean()
high_traffic = station_traffic[station_traffic['Train_Count'] > avg_traffic]

print(f"Average trains per station: {avg_traffic:.2f}")
print(f"\nHigh Traffic Stations (above average):")
print(high_traffic.to_string(index=False))
print(f"\nTop 10 Busiest Stations:")
print(station_traffic.head(10).to_string(index=False))

# TASK 4.3 — Create Basic Visualizations
print("\n" + "=" * 45)
print("TASK 4.3 - Creating Visualizations")
print("=" * 45)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(data=avg_duration, x='Route_Type', y='Avg_Duration_Minutes',
            palette='Blues_d', order=['Short', 'Medium', 'Long'])
plt.title('Average Journey Duration by Route Type', fontsize=14)
plt.xlabel('Route Type')
plt.ylabel('Average Duration (Minutes)')
plt.tight_layout()
plt.savefig('chart1_journey_duration.png')
plt.show()
print("Chart 1 saved as: chart1_journey_duration.png")
top10 = station_traffic.head(10)

plt.figure(figsize=(10, 6))
sns.barplot(data=top10, x='Train_Count', y='Station_Name', palette='Oranges_r')
plt.title('Top 10 Busiest Stations by Train Count', fontsize=14)
plt.xlabel('Number of Trains')
plt.ylabel('Station Name')
plt.tight_layout()
plt.savefig('chart2_station_traffic.png')
plt.show()
print("Chart 2 saved as: chart2_station_traffic.png")
route_counts = route_distance['Route_Type'].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(route_counts, labels=route_counts.index, autopct='%1.1f%%',
        colors=['#66b3ff', '#99ff99', '#ff9999'], startangle=90)
plt.title('Distribution of Route Types', fontsize=14)
plt.tight_layout()
plt.savefig('chart3_route_distribution.png')
plt.show()
print("Chart 3 saved as: chart3_route_distribution.png")


#task4.4 summarize

print("\n" + "=" * 45)
print("TASK 4.4 - Key Observations")
print("=" * 45)
