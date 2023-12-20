#!/usr/bin/env python3
from utils import read_password_file, find_user
import getpass

def login(file_path):
    print("$ ./login.py")
    username = input("User: ")
    password = input("Password: ")

    lines = read_password_file(file_path)
    user_line = find_user(username, lines)

    if user_line:
        user_data = user_line.split(':')

        if len(user_data) == 3:
            _, _, stored_password = user_data
            entered_password = password.strip()
            stored_password = stored_password.strip()

            if entered_password == stored_password:
                print("Access granted.")
            else:
                print("Access denied. Incorrect password.")
        else:
            print("ERROR: Unable to log in. Invalid user line format.")
    else:
        print("User not found.")

if __name__ == "__main__":
    file_path = "passwd.txt"
    login(file_path)
