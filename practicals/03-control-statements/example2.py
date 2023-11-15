#!/usr/bin/env python 3

if __name__ == '__main__':
 sweet_total= int(input("How many sweets are they ?:"))
 pupil_total= int(input("How many pupils are they ?:"))


 print(f'Each pupil will have, {int(sweet_total/pupil_total)} sweets.')
 print(f'Teacher is left with ' + str(sweet_total % pupil_total) + ' sweets.')

