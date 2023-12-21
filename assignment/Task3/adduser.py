#!/usr/bin/env python3
from encryption import encrypt_password, read_password_file, write_password_file, find_user

def add_user(file_path):
    print("$ ./adduser.py")
    new_username = input("Enter new username: ")
    real_name = input("Enter real name: ")
    password = input("Enter password: ")

    lines = read_password_file(file_path)

    if find_user(new_username, lines):
        print("Cannot add. Most likely username already exists.")
        return

    encrypted_password = encrypt_password(password)

    new_user_entry = f"{new_username}:{real_name}:{encrypted_password}\n"
    lines.append(new_user_entry)

    write_password_file(file_path, lines)
    print("User Created.")

    new_user_info = f"{new_username}:{real_name}:{encrypted_password}"
    print(f"\nNew User Information:\n{new_user_info}")

if __name__ == "__main__":
    file_path = "passwd.txt"
    add_user(file_path)
