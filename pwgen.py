#!/usr/bin/env python3

import secrets
import string
import sys

def generate_password(length=16, use_symbols=True):
    chars = string.ascii_letters + string.digits
    if use_symbols:
        chars += string.punctuation

    return ''.join(secrets.choice(chars) for _ in range(length))

def main():
    length = 16
    use_symbols = True

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == '-l' and i + 1 < len(args):
            length = int(args[i + 1])
            i += 2
        elif args[i] == '-n':
            use_symbols = False
            i += 1
        elif args[i] == '-h':
            print("Usage: pwgen [-l length] [-n]")
            print("  -l  password length (default: 16)")
            print("  -n  no symbols")
            sys.exit(0)
        else:
            print(f"Unknown option: {args[i]}")
            sys.exit(1)

    print(generate_password(length, use_symbols))

if __name__ == "__main__":
    main()
