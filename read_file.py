# Task 4 - Read from a file
# opens sample.txt in read mode and prints the content

file = open("sample.txt", "r")

content = file.read()
print("Content of sample.txt:")
print(content)

file.close()
