#!/usr/bin/env python3
import sys

def analyze_log(file_path):
    pass

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            print("Missing command line argument!")
        else:
            print("Command line arguments:", sys.argv[1])
            file_path = sys.argv[1]
            analyze_log(file_path)

            count_OURS = 0
            count_THEIRS = 0
            total_time_in_house = 0
            durations = []

            with open(file_path, 'r') as f:
                for line in f:
                    if line.strip() == 'END':
                        break

                    parts = line.strip().split(',')
                    cat_name, entry_time, exit_time = parts

                    entry_time = int(entry_time)
                    exit_time = int(exit_time)

                    if cat_name == 'THEIRS':
                        count_THEIRS += 1
                    elif cat_name == 'OURS':
                        count_OURS += 1

                    total_time_in_house += exit_time - entry_time
                    durations.append(exit_time - entry_time)

            average = sum(durations) // len(durations)
            longest = max(durations)
            shortest = min(durations)

            print()
            print('')
            print("Log File Analysis")
            print("==================")
            print('')
            print(f'Cat Visits: {count_OURS}')
            print(f'Other Cats: {count_THEIRS}')
            print('')

            print(f"Total Time in House: {total_time_in_house // 60} Hours, {total_time_in_house % 60} Minutes")
            print('')
            print(f"Average Visit Length: {average // 60} Minutes, {average % 60} Seconds")
            print(f"Longest Visit: {longest // 60} Minutes, {longest % 60} Seconds")
            print(f"Shortest Visit: {shortest // 60} Minutes, {shortest % 60} Seconds")

        print('File processed')

    except FileNotFoundError:
        print(f'Cannot open "{sys.argv[1]}"!')
