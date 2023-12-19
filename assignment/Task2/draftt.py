#!/usr/bin/env python3
import sys

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Missing command line argument!")
    else:
        file_path = sys.argv[1]
        analyze_log(file_path)
        count_OURS = 0
        count_THEIRS=0
        total_time_in_house = 0
        durations = []

        for line in f:
            if line == 'END':
                break

            parts = line.strip().split(',')
            cat_name, entry_time, exit_time = parts

            entry_time = int(entry_time)
            exit_time = int(exit_time)

            values = line.split(',')
            if values[0] == 'THEIRS':
                count_THEIRS += 1
                total_time_in_house += exit_time - entry_time
                durations.append(exit_time - entry_time)
            if values[0] == 'OURS':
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




    print('file processed')
    except FileNotFoundError:
        print(f'Cannot open "{file_path}"!'))







