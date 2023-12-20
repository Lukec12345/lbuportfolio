#!/usr/bin/env python3
from assignment.Task3.draftutils import encrypt_password, read_password_file, find_user, write_password_file
import sys

def change_password(file_path, username, current_password, new_password):
    lines = read_password_file(file_path)

    user_line = find_user(username, lines)

    if user_line:
        user_data = user_line.split(':')


        if len(user_data) == 3:
            _, _, encrypted_password = user_data
            current_password_stripped = current_password.strip()
            current_encrypted_password = encrypt_password(current_password_stripped)

            print(f"DEBUG: User Line Before Change: {user_line}")
            print(f"DEBUG: Old Password (Hashed): {encrypted_password}")
            print(f"DEBUG: Entered Current Password (Stripped): {current_password_stripped}")
            print(f"DEBUG: Entered Current Password (Hashed): {current_encrypted_password}")


            updated_user_line = user_line.replace(encrypted_password, current_encrypted_password)
            print(f"DEBUG: User Line After Change: {updated_user_line}")

            lines[lines.index(user_line)] = updated_user_line
            write_password_file(file_path, lines)

            print("Password changed.")
        else:
            print(f"DEBUG: Invalid User Line Format: {user_line}")
            print("ERROR: Unable to change password. Invalid user line format.")
    else:
        print("User not found.")


if __name__ == "__main__":
    file_path = "passwd.txt"


    if len(sys.argv) != 4:
        print("Usage: python draftpasswd.py <username> <current_password> <new_password>")
    else:
        username = sys.argv[1]
        current_password = sys.argv[2]
        new_password = sys.argv[3]
        change_password(file_path, username, current_password, new_password)

