import sys

# Checking the command line argument before passing it to the function that will count the number of lines.
def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    else:
        file_name = sys.argv[1]
        if str(file_name[-3:]) != ".py" :
            sys.exit("Not a Python file")

        try:
            with open(file_name, "r") as file:
                print(f"{count_lines(file_name)}")
        except FileNotFoundError:
            sys.exit("File does not exist")

def count_lines(file):
    count = 0
    with open(file,"r") as file_val:

        for line in file_val:
            if line.strip() == "":
                continue
            elif line.lstrip()[0] == "#":
                continue
            else:
                count += 1
        return count




if __name__ == "__main__":
    main()
