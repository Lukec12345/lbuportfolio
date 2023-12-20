#!/usr/bin/env python3
from assignment.Task3.draftutils import read_password_file, write_password_file, find_user
import sys

def delete_user(file_path, username_to_delete):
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


    if len(sys.argv) != 2:
        print("Usage: python deluser.py <username_to_delete>")
    else:
        username_to_delete = sys.argv[1]
        delete_user(file_path, username_to_delete)