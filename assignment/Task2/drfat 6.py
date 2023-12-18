

if __name__ == '__main__':
    with open('shelter_2023-08-25.log', 'r') as f:
        count = 0
        for line in f:
            if line in f == 'END':
                break
            values = line.split(',')

    print('file processed')
    print ('$ ./cat_shelter.py shelter_2023-08-26.log')
