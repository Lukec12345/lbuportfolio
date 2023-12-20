
from assignment.Task3.draftutils import encrypt_password, read_password_file, find_user
import sys


def login(file_path, username, password):
    lines = read_password_file(file_path)

    user_line = find_user(username, lines)

    if user_line:
        user_data = user_line.split(':')


        if len(user_data) == 3:
            _, _, encrypted_password = user_data

            print(f"DEBUG: Expected Password (Stored): {encrypted_password}")

            entered_password_hashed = encrypt_password(password.strip())

            print(f"DEBUG: Entered Password (Stripped): {password.strip()}")
            print(f"DEBUG: Entered Password (Hashed): {entered_password_hashed}")

            if entered_password_hashed == encrypted_password:
                print("Access granted.")
            else:
                print("Access denied. Incorrect password.")
        else:
            print(f"DEBUG: Invalid User Line Format: {user_line}")
            print("ERROR: Unable to log in. Invalid user line format.")
    else:
        print("User not found.")



if __name__ == "__main__":
    file_path = "passwd.txt"

    # Check if there are enough command-line arguments
    if len(sys.argv) != 3:
        print("Usage: python draftlogin.py <username> <password>")
    else:
        username = sys.argv[1]
        password = sys.argv[2]
        login(file_path, username, password)
