import sys
import typing


if __name__ == "__main__":
    error = False
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        print(" ")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            file: typing.IO = open(sys.argv[1], "r")
        except OSError as e:
            print(f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
                  end="\n\n", file=sys.stderr)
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

            sys.stdout.write("Enter new file name (or empty): ")
            sys.stdout.flush()
            name: str = sys.stdin.readline().rstrip("\n")
            if name != "":
                print(f"Saving data to '{name}'")
                try:
                    new_file: typing.IO = open(name, "w")
                except OSError as e:
                    print(f"[STDERR] Error opening file '{name}': {e}",
                          file=sys.stderr)
                    error = True
                if error is not True:
                    new_file.write(new_content)
                    new_file.close()
                    print(f"Data saved in file '{name}'.")
                else:
                    print("Data not saved.")
            else:
                print("Not saving data.")
