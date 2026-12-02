import sys
import typing


if __name__ == "__main__":
    error = False
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        print(" ")
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            file: typing.IO = open(sys.argv[1], "r")
        except OSError as e:
            print(f"Error opening file '{sys.argv[1]}': {e}", end="\n\n")
            error = True

        if error is not True:
            content: str = file.read()
            print("---", end="\n\n")
            print(content, end="\n" if content.endswith("\n") else "\n\n")
            print("---")

            file.close()
            print(f"File '{sys.argv[1]}' closed.")
