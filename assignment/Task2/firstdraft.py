#!/usr/bin/env python3
if __name__ == '__main__':
    with open('cat_shelter_1.txt', 'r') as f:
        count_OURS = 0
        count_THEIRS=0
        for line in f:
            if line == 'END':
                break
            values = line.split(',')
            if values[0] == 'THEIRS':
                count_THEIRS += 1
            if values[0] == 'OURS':
                count_OURS += 1

        print("Log File Analysis")
        print("==================")
        print(f'Cat Visits: {count_OURS}')
        print(f'Other Cats: {count_THEIRS}')


    print('file processed')





