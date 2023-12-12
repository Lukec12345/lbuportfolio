#!/usr/bin/env python3
import sys

# Define the analyze_log function
def analyze_log(file_path):
    # Implement the logic for analyzing the log file here
    # For example:
    # with open(file_path, 'r') as f:
    #     for line in f:
    #         # Your analysis logic goes here
    pass

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            print("Missing command line argument!")
        else:
            file_path = sys.argv[1]
            # Call the analyze_log function
            analyze_log(file_path)

            count_OURS = 0
            count_THEIRS = 0
            total_time_in_house = 0
            durations = []

            # Open the file for reading
            with open(file_path, 'r') as f:
                for line in f:
                    if line.strip() == 'END':  # Use strip to remove leading/trailing whitespaces
                        break

                    parts = line.strip().split(',')
                    cat_name, entry_time, exit_time = parts

                    entry_time = int(entry_time)
                    exit_time = int(exit_time)

                    if cat_name == 'THEIRS':  # Use cat_name instead of values[0]
                        count_THEIRS += 1
                    elif cat_name == 'OURS':  # Use elif to make the conditions exclusive
                        count_OURS += 1

                    total_time_in_house += exit_time - entry_time
                    durations.append(exit_time - entry_time)

            average_duration = sum(durations) // len(durations)
            longest_duration = max(durations)
            shortest_duration = min(durations)

            print("Log File Analysis")
            print("==================")
            print('')
            print(f'Cat Visits: {count_OURS}')
            print(f'Other Cats: {count_THEIRS}')
            print('')

            print(f"Total Time in House: {total_time_in_house // 60} Hours, {total_time_in_house % 60} Minutes")
            print('')
            print(f"Average Visit Length: {average_duration // 60} Minutes, {average_duration % 60} Seconds")
            print(f"Longest Visit: {longest_duration // 60} Minutes, {longest_duration % 60} Seconds")
            print(f"Shortest Visit: {shortest_duration // 60} Minutes, {shortest_duration % 60} Seconds")

        print('File processed')

    except FileNotFoundError:
        print(f'Cannot open "{file_path}"!')