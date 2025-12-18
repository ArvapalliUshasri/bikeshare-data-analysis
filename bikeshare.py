import time
import pandas as pd

# Mapping of cities to their CSV datasets
CITY_FILES = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

# Allowed month and day filters
VALID_MONTHS = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
VALID_DAYS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'all']


def prompt_user(message, valid_options):
    """Continuously prompt the user until they provide valid input."""
    while True:
        response = input(message).strip().lower()
        if response in valid_options:
            return response
        print(f"Invalid input. Please select from: {', '.join(valid_options)}")


def select_filters():
    """Ask the user to select a city, month, and day for analysis."""
    print("Welcome to the US Bikeshare Analysis Tool!\n")
    
    city = prompt_user("Choose a city (Chicago, New York City, Washington): ", CITY_FILES.keys())
    month = prompt_user(f"Choose a month ({', '.join(VALID_MONTHS)}): ", VALID_MONTHS)
    day = prompt_user(f"Choose a day of the week ({', '.join(VALID_DAYS)}): ", VALID_DAYS)
    
    print("-" * 50)
    return city, month, day


def load_bikeshare_data(city, month_filter, day_filter):
    """Load the dataset for the selected city and apply month/day filters if needed."""
    df = pd.read_csv(CITY_FILES[city])
    
    # Convert Start Time to datetime for easier analysis
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_name'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    # Filter by month
    if month_filter != 'all':
        month_number = VALID_MONTHS.index(month_filter) + 1
        df = df[df['month'] == month_number]

    # Filter by day
    if day_filter != 'all':
        df = df[df['day_name'].str.lower() == day_filter]

    return df


def display_time_statistics(df):
    """Show the most frequent travel times."""
    print("\n--- Frequent Travel Times ---")
    start = time.time()
    
    print(f"Most common month: {df['month'].mode()[0]}")
    print(f"Most common day of week: {df['day_name'].mode()[0]}")
    print(f"Most common start hour: {df['hour'].mode()[0]}")
    
    print(f"Analysis took {time.time() - start:.4f} seconds")
    print("-" * 50)


def display_station_statistics(df):
    """Show the most popular stations and trips."""
    print("\n--- Popular Stations & Trips ---")
    start = time.time()
    
    print(f"Top start station: {df['Start Station'].mode()[0]}")
    print(f"Top end station: {df['End Station'].mode()[0]}")
    
    df['trip_route'] = df['Start Station'] + " -> " + df['End Station']
    print(f"Most frequent trip: {df['trip_route'].mode()[0]}")
    
    print(f"Analysis took {time.time() - start:.4f} seconds")
    print("-" * 50)


def display_trip_duration(df):
    """Show total and average trip duration."""
    print("\n--- Trip Duration Stats ---")
    start = time.time()
    
    total = df['Trip Duration'].sum()
    mean = df['Trip Duration'].mean()
    print(f"Total travel time: {total:.0f} seconds")
    print(f"Average travel time: {mean:.2f} seconds")
    
    print(f"Analysis took {time.time() - start:.4f} seconds")
    print("-" * 50)


def display_user_info(df):
    """Show bikeshare user demographics and birth year statistics."""
    print("\n--- User Information ---")
    start = time.time()
    
    print("User types:\n", df['User Type'].value_counts())
    
    if 'Gender' in df.columns:
        print("\nGender counts:\n", df['Gender'].value_counts())
    else:
        print("\nNo gender data available for this city.")
    
    if 'Birth Year' in df.columns:
        print(f"\nEarliest birth year: {int(df['Birth Year'].min())}")
        print(f"Most recent birth year: {int(df['Birth Year'].max())}")
        print(f"Most common birth year: {int(df['Birth Year'].mode()[0])}")
    else:
        print("\nNo birth year data available for this city.")
    
    print(f"Analysis took {time.time() - start:.4f} seconds")
    print("-" * 50)


def run_bikeshare_analysis():
    """Main loop for the bikeshare analysis program."""
    while True:
        city, month, day = select_filters()
        df = load_bikeshare_data(city, month, day)
        
        display_time_statistics(df)
        display_station_statistics(df)
        display_trip_duration(df)
        display_user_info(df)
        
        restart = prompt_user("Do you want to analyze another dataset? (yes/no): ", ['yes', 'no'])
        if restart == 'no':
            print("\nThank you for using the Bikeshare Analysis Tool. Goodbye!")
            break


if __name__ == "__main__":
    run_bikeshare_analysis()
