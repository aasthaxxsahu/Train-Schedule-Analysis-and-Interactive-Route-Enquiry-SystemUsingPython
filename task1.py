#level 1: Description: Gain an initial understanding of the dataset, its size, structure, and basic train information.
# task 1.1 Overview of dataset – total records & attributes
import pandas as pd
df = pd.read_csv("Dataset1.csv")
print("Total Records (rows):", df.shape[0])
print("Total Attributes (columns):", df.shape[1])
print("\nColumn Names:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nData Types:")
print(df.dtypes)
print("\nDataset Info:")
df.info()

# task 1.2 List all trains with their starting and ending stations.
start = df[df['SN'] == 1][['Train_No', 'Station_Name']]
start = start.rename(columns={'Station_Name': 'Starting_Station'})
last_stop_index = df.groupby('Train_No')['SN'].idxmax()
end = df.loc[last_stop_index][['Train_No', 'Station_Name']]
end = end.rename(columns={'Station_Name': 'Ending_Station'})
train_routes = pd.merge(start, end, on='Train_No')
print(train_routes)

# task 1.3 Calculate the number of stops per train.
stops_per_train = df.groupby('Train_No')['SN'].max()
stops_per_train = stops_per_train.reset_index()
stops_per_train.columns = ['Train_No', 'Number_of_Stops']
print(stops_per_train)
print("\nAverage stops per train:", stops_per_train['Number_of_Stops'].mean().round(2))

# task 1.4 Identify trains with maximum and minimum stops
max_value = stops_per_train['Number_of_Stops'].max()
min_value = stops_per_train['Number_of_Stops'].min()
max_stops_trains = stops_per_train[stops_per_train['Number_of_Stops'] == max_value]
min_stops_trains = stops_per_train[stops_per_train['Number_of_Stops'] == min_value]
print("Train(s) with MAXIMUM stops:")
print(max_stops_trains)

print("\nTrain(s) with MINIMUM stops:")
print(min_stops_trains)