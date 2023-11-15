#!/usr/bin/env python3


if __name__ == '__main__':
    highest_temp = float('-inf')
    lowest_temp = float ('inf')
    total_temp = 0
    count = 0

    temperature_readings=[11,13,18,9]

    for temp in temperature_readings:
         if temp > highest_temp:
              highest_temp = temp
     if temp < lowest_temp:
               lowest_temp = temp
          total_temp += temp
         count +=1

         average_temp = total_temp / count

     print(f"Highest Tempreature:{highest_temp}")
    print(f"lowest tempreature:{lowest_temp}")
    print(f"Average tempreature:{average_temp.2f}")