#!/usr/bin/env python 3

if __name__ == '__main__':
     temp_celsius = int(input("Enter a temperature in Celsius:"))
     temp_farenheit = ((temp_celsius*9/5) + 32)

     print("Temperature in Farenheit is " + str(temp_farenheit))