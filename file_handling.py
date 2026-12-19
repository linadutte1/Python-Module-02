# Module 02: File Handling (write, read, append)
file_name = "sample.txt"

# Write to a file
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Learning Python file handling.\\n")

# Append to a file
with open(file_name, "a", encoding="utf-8") as file:
    file.write("This line was appended.\\n")

# Read from a file
with open(file_name, "r", encoding="utf-8") as file:
    print(file.read())
