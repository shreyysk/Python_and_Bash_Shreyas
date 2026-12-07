# Task 3 - Write to a file
# creates a text file and writes some content in it

file = open("sample.txt", "w")

file.write("Hello, this is my first file using Python.\n")
file.write("Python makes file handling easy.\n")
file.write("This file was created using open() and write().\n")

file.close()

print("Content written to sample.txt successfully")
