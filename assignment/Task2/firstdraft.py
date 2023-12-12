#!/usr/bin/env python3

 #import sys
#
def process_line(s):
     values = s.split(',')
     return values [0],values,[1], values[2][:-1]

  if __name__ == '__main__':
    with open('cat_shelter_1.txt', 'r') as f:
        count=0
        for line in f:
            values= process_line(line)
            if values [0] == 'THEIRS':
            count += 1

            print (f'THEIRS totaled {count}')