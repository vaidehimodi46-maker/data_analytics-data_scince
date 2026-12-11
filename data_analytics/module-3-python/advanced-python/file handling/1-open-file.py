#define a file
# file = open("test.txt", "w")  # Open the file in write mode
# if file:
#     print("File opened successfully.")
# else:
#     print("Failed to open the file.")
# print(file.mode)  # Print the mode in which the file was opened

# file.close()  # Close the file

# file = open("test.txt", "r")  # Open the file in read mode
# if file:
#     txt=file.read()  # Read the contents of the file
#     print(txt)  # Print the contents of the file
# file.close()  # Close the file

# with open("list.txt", "w") as file:  # Open the file in write mode using 'with' statement
#     if file.mode == 'w':
#         txt1 = "This is a test file.\nIt contains some sample text."
#         file.write(txt1)  # Write the text to the file

import os
path = "test.txt"
try:
    os.rename(path, "new_test.txt")  # Rename the file
    print(f"File renamed to 'new_test.txt'.")
except FileNotFoundError:
    print(f"File '{path}' not found. Cannot rename.")
