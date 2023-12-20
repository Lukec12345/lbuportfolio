#!/usr/bin/env python3
from assignment.Task3.draftutils import encrypt_password, read_password_file, write_password_file, find_user
import sys

def add_user(file_path, new_username, real_name, password):
    lines = read_password_file(file_path)

    if find_user(new_username, lines):
        print("Cannot add. Most likely username already exists.")
        return

    encrypted_password = encrypt_password(password)

    new_user_entry = f"{new_username}:{real_name}:{encrypted_password}\n"
    lines.append(new_user_entry)

    write_password_file(file_path, lines)
    print("User Created.")


if __name__ == "__main__":
    file_path = "passwd.txt"

    if len(sys.argv) != 4:
        print("Usage: python adduser.py <new_username> <real_name> <password>")
    else:
        new_username = sys.argv[1]
        real_name = sys.argv[2]
        password = sys.argv[3]
        add_user(file_path, new_username, real_name, password)