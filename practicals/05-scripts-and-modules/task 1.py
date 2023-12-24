#!/usr/bin/env python 3
import sys

def main():
    if len(sys.argv) > 1:
        print(f"{sys.argv[1:]}")
    else:
        operating_platform = sys.platform
        print("The operating system is", operating_platform)

if __name__ == '__main__':
    main()