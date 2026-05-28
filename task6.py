# Level 6 : Final CapstoneSystem Description: Build an interactive train enquiry system for real-time route information.
#task 6.1 Interactive route-based train enquiry. system to display: All available direct trains between a source and destination, Estimated journey duration
import pandas as pd

df = pd.read_csv("Dataset1_cleaned.csv")
df['Arrival_time'] = pd.to_datetime(df['Arrival_time'], format='%H:%M:%S', errors='coerce')
df['Departure_Time'] = pd.to_datetime(df['Departure_Time'], format='%H:%M:%S', errors='coerce')

def show_all_stations():
    stations = sorted(df['Station_Name'].unique())
    print("\nAvailable Stations:")
    print("-" * 40)
    for i, station in enumerate(stations, 1):
        print(f"{i}. {station}")
    print("-" * 40)
    return stations

def find_trains(source, destination):
    source = source.strip().upper()
    destination = destination.strip().upper()

    source_trains = df[df['Station_Name'].str.upper() == source]
    if source_trains.empty:
        print(f"\nNo station found with name: {source}")
        print("Please check the station name and try again.")
        return

    dest_trains = df[df['Station_Name'].str.upper() == destination]
    if dest_trains.empty:
        print(f"\nNo station found with name: {destination}")
        print("Please check the station name and try again.")
        return

    source_train_nos = set(source_trains['Train_No'].unique())
    dest_train_nos = set(dest_trains['Train_No'].unique())
    common_trains = source_train_nos.intersection(dest_train_nos)

    if not common_trains:
        print(f"\nSorry! No direct trains found between {source} and {destination}.")
        return

    valid_trains = []
    for train_no in common_trains:
        train_data = df[df['Train_No'] == train_no].sort_values('SN')
        source_sn = train_data[train_data['Station_Name'].str.upper() == source]['SN'].values
        dest_sn = train_data[train_data['Station_Name'].str.upper() == destination]['SN'].values
        if len(source_sn) > 0 and len(dest_sn) > 0:
            if source_sn[0] < dest_sn[0]:
                valid_trains.append(train_no)

    if not valid_trains:
        print(f"\nSorry! No direct trains from {source} to {destination}.")
        print("(Trains exist but go in the opposite direction)")
        return

    print(f"\n{'='*55}")
    print(f"Trains from {source} to {destination}")
    print(f"{'='*55}")
    print(f"{'Train No':<12} {'Departure':<12} {'Arrival':<12} {'Duration':<15}")
    print("-" * 55)

    for train_no in valid_trains:
        train_data = df[df['Train_No'] == train_no].sort_values('SN')
        source_row = train_data[train_data['Station_Name'].str.upper() == source].iloc[0]
        dest_row = train_data[train_data['Station_Name'].str.upper() == destination].iloc[0]

        departure = source_row['Departure_Time']
        arrival = dest_row['Arrival_time']

        if pd.notna(departure) and pd.notna(arrival):
            duration = arrival - departure
            total_minutes = abs(int(duration.total_seconds() / 60))
            hours = total_minutes // 60
            minutes = total_minutes % 60
            duration_str = f"{hours}h {minutes}m"
            dep_str = departure.strftime('%H:%M')
            arr_str = arrival.strftime('%H:%M')
        else:
            duration_str = "N/A"
            dep_str = "N/A"
            arr_str = "N/A"

        print(f"{train_no:<12} {dep_str:<12} {arr_str:<12} {duration_str:<15}")

    print("-" * 55)
    print(f"Total direct trains found: {len(valid_trains)}")

def main():
    print("=" * 55)
    print("   WELCOME TO TRAIN ENQUIRY SYSTEM")
    print("=" * 55)
    print(f"Dataset loaded: {df['Train_No'].nunique()} trains | {df['Station_Name'].nunique()} stations")

    while True:
        print("\nMENU:")
        print("1. Search for trains")
        print("2. View all stations")
        print("3. Exit")
        print("-" * 30)

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            print("\nEnter station names exactly as shown in the station list.")
            source = input("Enter SOURCE station name: ").strip()
            destination = input("Enter DESTINATION station name: ").strip()
            if source == destination:
                print("Source and destination cannot be the same!")
            else:
                find_trains(source, destination)

        elif choice == '2':
            show_all_stations()

        elif choice == '3':
            print("\nThank you for using Train Enquiry System. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()