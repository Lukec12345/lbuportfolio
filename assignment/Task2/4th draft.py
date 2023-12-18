#!/usr/bin/env python3
def process_line(s):
    values = s.split(',')
    return values[0], values, [1], values[2][:-1]

import sys

if __name__ == '__main__':
    with open('shelter_2023-08-25.log', 'r') as f:
        count = 0
        for line in f:
            if line in f == 'END':
                break
            values = line.split(',').

    print('file processed')

def analyze_log(file_path):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()

        cat_visits = 0
        other_cats = 0
        total_time_in_house = 0
        durations = []

        for line in lines:
            if line.strip() == "END":
                break

            parts = line.strip().split(',')
            cat_name, entry_time, exit_time = parts

            entry_time = int(entry_time)
            exit_time = int(exit_time)

            if cat_name == "OURS":
                cat_visits += 1
                total_time_in_house += exit_time - entry_time
                durations.append(exit_time - entry_time)
            elif cat_name == "THEIRS":
                count = 0
                for line in file:
                    values = process_line(line)
                    if values[0] == 'THEIRS':
                        count += 1

                print(f'THEIRS totaled {count}')
                other_cats += 1

        if cat_visits == 0:
            print("No visits by the correct cat.")
            return

        average_duration = sum(durations) // len(durations)
        longest_duration = max(durations)
        shortest_duration = min(durations)

        print("Log File Analysis")
        print("==================")
        print(f"Cat Visits: {cat_visits}")
        print(f"Other Cats: {other_cats}")
        print(f"Total Time in House: {total_time_in_house // 60} Hours, {total_time_in_house % 60} Minutes")
        print(f"Average Visit Length: {average_duration // 60} Minutes, {average_duration % 60} Seconds")
        print(f"Longest Visit: {longest_duration // 60} Minutes, {longest_duration % 60} Seconds")
        print(f"Shortest Visit: {shortest_duration // 60} Minutes, {shortest_duration % 60} Seconds")

    except FileNotFoundError:
        print(f'Cannot open "{file_path}"!')

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Missing command line argument!")
    else:
        file_path = sys.argv[1]
        analyze_log(file_path)