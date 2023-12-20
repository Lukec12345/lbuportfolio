#!/usr/bin/env python3
import hashlib

def encrypt_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
    print(f"DEBUG: Password to Hash: {password}")
    print(f"DEBUG: Hashed Password: {hashed_password}")
    return hashed_password


def read_password_file(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
    return lines

def write_password_file(file_path, lines):
    with open(file_path, 'w') as file:
        file.writelines(lines)

def find_user(username, lines):
    for line in lines:
        if line.startswith(username + ':'):
            return line
    return None

