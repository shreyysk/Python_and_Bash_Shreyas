# writing to a file

f = open("myfile.txt", "w")
f.write("Hi, my name is Shreyas.\n")
f.write("I am learning Python and DevOps.\n")
f.write("This line is written using write() function.\n")
f.close()

print("File created and data written")
