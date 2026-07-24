import csv
import os 
import shutil

print("=== python file handling & Automation===")

print("\n---  1. Text File Handling ---")

try: 
    with open("sample.txt","w") as file:
        file.write("Hello! This is a line inside our text file.\n")
        file.write("Python makes file handling simple.")
    print("Successfully created and wrote to 'sample.txt'.")
except Exception as error:
    print(f"An error occurred: {error}")

try: 
    with open("sample.txt","r") as file:
        content = file.read()

    print("\nReading content from 'sample.txt':")
    print(content)

except FileNotFoundError:
    print("Error: The file you are trying to read does not exist.")


print("\n--- 2. CSV File Handling ---")

try:
    data = [
        ["Name","Role","Department"],
        ["Alice","Developer","IT"],
        ["Bob","Analyst","Data"],
    ]

    with open("data.csv","w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(data)

    print("Successfully created and wrote to 'data.csv'.")

except Exception as error:
    print(f"An error occurred while writing CSV: {error}")


try:
    with open("data.csv","r") as csv_file:
        reader = csv.reader(csv_file)
        print("\nReading rows from 'data.csv':")

        for row in reader:
            print(f"Row data: {row}")
except FileNotFoundError:
    print("Error: 'data.csv' was not found.")

print("\n--- 3. File Automation Operations ---")

try:

    # rename
    if os.path.exists("sample.txt"):
        os.rename("sample.txt","renamed_sample.txt")
        print("Renamed 'sample.txt' to 'renamed_sample.txt'.")

    #create a archive folder 
    folder_name = "Archive"

    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        print(f"Created new folder: '{folder_name}'.")

    #move 
    if os.path.exists("renamed_sample.txt"):
        shutil.move(
                    "renamed_sample.txt",
                    f"{folder_name}/renamed_sample.txt"
                )
        print(f"moved 'renamed_sample.txt' into '{folder_name}' folder.")

        #delete
    if os.path.exists("data.csv"):
        os.remove("data.csv")
        print("Deleted 'data.csv'.")

except Exception as error:
    print(f"Automation step failed due to: {error}")

print("\nTask complete!")