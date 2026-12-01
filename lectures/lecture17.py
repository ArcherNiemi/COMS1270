# Archer Niemi 11-19-2026
# Files demo for class!

import csv
import os
import sys

def main():
    # make an initial file!
    file = open("chapter_12_packing_items.txt", "w")
    file.write("Passport\nPhone Charger\nSweater\n")
    file.close()

    # A CSV file stores rows of data with commas between colums.
    # Notice, the 'with' keyword closes the file for us.
    with open("chapter_12_packing_weights.csv", "w") as file:
        file.write("item,weight_kg\n")
        file.write("Passport,0.1\n")
        file.write("Phone Charger,0.2\n")
        file.write("Sweater,0.7\n")

    with open("hello.py", "w") as file:
        file.write("print('Hello, World!')\n")

    # Reading files
    # 'r' opens an existing file for reading
    file = open("chapter_12_packing_items.txt", "r")
    items = file.readlines()
    file.close()

    for item in items:
        # Each line already ends with a newline
        print(item, end="")

    # Write a checklist
    # Each item gets a checkbox, such as:
    # [ ] Passport
    # [ ] Phone Charger
    # [ ] Sweater

    # Note: "w" creates or replaces the file.
    file = open("chapter_12_packing_checklist.txt", "w")
    for item in items:
        file.write(f"[ ] {item}")
    file.close()

    # Appending adds to the end of the file
    file = open("chapter_12_packing_checklist.txt", "a")
    file.write("[ ] Water Bottle\n")
    file.close()

    file = open("chapter_12_packing_checklist.txt", "r")
    print(file.read(), end="")
    file.close()

    # Text without a newline may wait in the output buffer
    buffer_path = "chapter_12_buffered_demo.txt"
    file = open(buffer_path, "w")
    file.write("Pack your passport")
    print("Size before flush:", os.path.getsize(buffer_path))
    # flush writes the waiting text before the file is closed.
    file.flush()
    print("Size after flush:", os.path.getsize(buffer_path))
    file.close()

    # Interacting with file systems
    # Build a path in the current folder.
    items_path = os.path.join(".", "chapter_12_packing_items.txt")
    print("Path exists:", os.path.exists(items_path))
    print("Path is a file:", os.path.isfile(items_path))

    # command-line arguments and files
    # Example:
    # python3 chapter_12.py chapter_12_packing_items.txt
    # sys.argv[1] is the filename entered after the program name.
    if len(sys.argv) == 2:
        file = open(sys.argv[1], "r")
        print(file.read(), end="")
        file.close()
    else:
        print("No filename was given. Run again with python3 chapter_12.py chapter_12_packing_items.txt")

    # Reading CSV file
    # Remeber, 'with' closes the file for us.
    # Each CSV row has colums: item and weight
    # csv.reader() reads one row at a time.
    with open("chapter_12_packing_weights.csv", "r", newline="") as file:
        reader = csv.reader(file)
        # Skip the header row
        next(reader)
        total_weight = 0
        item_count = 0
        for row in reader:
            item = row[0]
            weight = float(row[1])
            total_weight += weight
            item_count += 1
            print(f"{item} weighs {weight} kg")
    print(f"Average weight: {total_weight/item_count} kg")

    # Binary data
    # "wb" writes bytes: b"PACK" is a bytes value.
    binary_path = "chapter_12_packing_note.bin"
    with open(binary_path, "wb") as file:
        file.write(b"PACK")

    with open(binary_path, "rb") as file:
        data = file.read()
        print("Binary data:", data)

if __name__ == "__main__":
    main()