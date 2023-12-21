#!/usr/bin/env python3
from encryption import read_password_file, write_password_file, find_user

def delete_user(file_path):
    print("$ ./deluser.py")
    username_to_delete = input("Enter username to delete: ")

    lines = read_password_file(file_path)

    user_line = find_user(username_to_delete, lines)

    if user_line:
        lines.remove(user_line)
        write_password_file(file_path, lines)
        print("User Deleted.")
    else:
        print("User not found.")

if __name__ == "__main__":
    file_path = "passwd.txt"
    delete_user(file_path)
