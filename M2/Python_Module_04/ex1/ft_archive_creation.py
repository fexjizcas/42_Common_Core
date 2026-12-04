import sys
import typing


if __name__ == "__main__":
    error = False
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        print(" ")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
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
            print(" ")

            print("Transform data:")
            new_content: str = ""
            for line in content.splitlines():
                new_content += f"{line}#\n"

            print("---", end="\n\n")
            print(new_content, end="\n" if content.endswith("\n") else "\n\n")
            print("---")
            name = input("Enter new file name (or empty):")
            if name != "":
                print(f"Saving data to '{name}'")
                try:
                    new_file: typing.TextIO = open(name, "w")
                    new_file.write(new_content)
                    new_file.close()
                    print(f"Data saved in file '{name}'.")
                except OSError as e:
                    print(f"Error saving file '{name}': {e}")
            else:
                print("Not saving data.")
