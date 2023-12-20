from assignment.Task3.draftutils import encrypt_password, read_password_file, find_user
import sys


def login(file_path, username, password):
    lines = read_password_file(file_path)

    user_line = find_user(username, lines)

    if user_line:
        user_data = user_line.split(':')

        if len(user_data) == 3:
            _, _, stored_password = user_data

            print(f"DEBUG: Expected Password (Stored): {stored_password}")

            # Strip both the stored and entered passwords
            entered_password = password.strip()
            stored_password = stored_password.strip()

            print(f"DEBUG: Entered Password (Stripped): {entered_password}")

            if entered_password == stored_password:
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
