import sys

def analyze_cat_activity('shelter_2023-08-25.log'):
    try:
        if __name__ == '__main__':
            with open('shelter_2023-08-25.log', 'r') as f:

        total_entries_correct_cat = 0
        intruding_cats_doused = 0
        total_time_correct_cat = 0
        visits_duration_correct_cat = []

        for line in lines:
            if line.strip() == 'END':
                break

            parts = line.strip().split(',')
            cat_name, entry_time, exit_time = parts

            entry_time = int(entry_time)
            exit_time = int(exit_time)

            if cat_name == 'OURS':
                total_entries_correct_cat += 1
                total_time_correct_cat += exit_time - entry_time
                visits_duration_correct_cat.append(exit_time - entry_time)
            else:
                intruding_cats_doused += 1

        if total_entries_correct_cat > 0:
            average_duration_correct_cat = sum(visits_duration_correct_cat) / total_entries_correct_cat
            longest_duration_correct_cat = max(visits_duration_correct_cat)
            shortest_duration_correct_cat = min(visits_duration_correct_cat)
        else:
            average_duration_correct_cat = longest_duration_correct_cat = shortest_duration_correct_cat = 0

        print(f"Total entries by correct cat: {total_entries_correct_cat}")
        print(f"Number of intruding cats doused: {intruding_cats_doused}")
        print(f"Total time spent by correct cat: {total_time_correct_cat} minutes")
        print(f"Average duration of each visit by correct cat: {average_duration_correct_cat} minutes")
        print(f"Longest visit duration by correct cat: {longest_duration_correct_cat} minutes")
        print(f"Shortest visit duration by correct cat: {shortest_duration_correct_cat} minutes")

    except FileNotFoundError:
        print(f"Error: File '{'shelter_2023-08-25.log'}' not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze_cats.py <file_path>")
    else:
        file_path = sys.argv[1]
        analyze_cat_activity('shelter_2023-08-25.log')