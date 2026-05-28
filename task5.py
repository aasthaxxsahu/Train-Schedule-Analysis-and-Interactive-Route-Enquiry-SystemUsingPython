#Level 5: Advanced Analysis and Visualization. Description: Conduct in-depth analysis using pivot tables and cross-tabulations to uncover detailed trends.
# task 5.1 Pivot tables for station-wise train distribution
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("Dataset1_cleaned.csv")
pivot_station = pd.pivot_table(
    df,
    values='Train_No',
    index='Station_Name',
    columns='Route_Number',
    aggfunc='count',
    fill_value=0
)
print("=" * 50)
print("TASK 5.1 - Pivot Table: Station-wise Train Distribution")
print("=" * 50)
print(pivot_station)
print("\nShape of pivot table:", pivot_station.shape)
pivot_station['Total_Trains'] = pivot_station.sum(axis=1)
top_stations = pivot_station['Total_Trains'].sort_values(ascending=False).head(10)
print("\nTop 10 stations by total train count:")
print(top_stations)

#task 5.2 Cross-tabulations to analyze train frequency between stations and routes
print("\n" + "=" * 50)
print("TASK 5.2 - Cross-tabulation: Station vs Route")
print("=" * 50)

cross_tab1 = pd.crosstab(
    df['Station_Name'],
    df['Route_Number'],
    margins=True,
    margins_name='Total'
)
print(cross_tab1)
cross_tab2 = pd.crosstab(
    df['Route_Number'],
    df['Train_No'],
    margins=True,
    margins_name='Total'
)
print("\nCross-tab: Route vs Train Count")
print(f"Total unique routes: {df['Route_Number'].nunique()}")
print(f"Total unique trains: {df['Train_No'].nunique()}")
print(cross_tab2.iloc[:, :5])
cross_tab_normalized = pd.crosstab(
    df['Station_Name'],
    df['Route_Number'],
    normalize='columns'
).round(3) * 100

print("\nNormalized Cross-tab (percentage of trains per route stopping at each station):")
print(cross_tab_normalized.head(10))

# task 5.3 Visualize pivot and cross-tab results with comparative charts
print("\n" + "=" * 50)
print("TASK 5.3 - Comparative Visualizations")
print("=" * 50)
sns.set_theme(style="whitegrid")
top15 = pivot_station['Total_Trains'].sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 6))
sns.barplot(x=top15.values, y=top15.index, palette='viridis')
plt.title('Top 15 Stations by Total Train Count', fontsize=14)
plt.xlabel('Total Number of Trains')
plt.ylabel('Station Name')
plt.tight_layout()
plt.savefig('chart4_pivot_station_distribution.png')
plt.show()
print("Chart 4 saved!")
top10_stations = cross_tab_normalized.head(10)

plt.figure(figsize=(12, 7))
sns.heatmap(
    top10_stations,
    annot=True,
    fmt='.1f',
    cmap='YlOrRd',
    linewidths=0.5
)
plt.title('Heatmap: Station vs Route Distribution (%)', fontsize=14)
plt.xlabel('Route Number')
plt.ylabel('Station Name')
plt.tight_layout()
plt.savefig('chart5_crosstab_heatmap.png')
plt.show()
print("Chart 5 saved!")
trains_per_route = df.groupby('Route_Number')['Train_No'].nunique().reset_index()
trains_per_route.columns = ['Route_Number', 'Unique_Trains']
trains_per_route = trains_per_route.sort_values('Unique_Trains', ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(data=trains_per_route, x='Route_Number', y='Unique_Trains', palette='coolwarm')
plt.title('Number of Unique Trains per Route', fontsize=14)
plt.xlabel('Route Number')
plt.ylabel('Number of Unique Trains')
plt.tight_layout()
plt.savefig('chart6_trains_per_route.png')
plt.show()
print("Chart 6 saved!")

# task 5.4 Summarize advanced insights
print("\n" + "=" * 50)
print("TASK 5.4 - Advanced Insights Summary")
print("=" * 50)

top_station = pivot_station['Total_Trains'].idxmax()
top_station_count = pivot_station['Total_Trains'].max()
total_routes = df['Route_Number'].nunique()
total_trains = df['Train_No'].nunique()
total_stations = df['Station_Name'].nunique()

print(f"""
1. PIVOT TABLE INSIGHTS:
   - Total unique stations: {total_stations}
   - Total unique trains: {total_trains}
   - Total unique routes: {total_routes}
   - Busiest station overall: {top_station} with {top_station_count} trains

2. CROSS-TABULATION INSIGHTS:
   - Route with most trains: {trains_per_route.iloc[0]['Route_Number']} 
     ({trains_per_route.iloc[0]['Unique_Trains']} unique trains)
   - Route with least trains: {trains_per_route.iloc[-1]['Route_Number']} 
     ({trains_per_route.iloc[-1]['Unique_Trains']} unique trains)

3. DISTRIBUTION INSIGHTS:
   - Some stations serve multiple routes showing they are major junctions
   - The heatmap clearly shows which stations are dominant on each route
   - Certain routes have significantly more trains than others

4. CHARTS SAVED:
   - chart4_pivot_station_distribution.png
   - chart5_crosstab_heatmap.png
   - chart6_trains_per_route.png
""")