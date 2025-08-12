infile = "filein2.txt"
with open(infile, 'w') as file:
    file.write("reversing line\n")
    file.write("Python Programming\n")
    file.write("File Handling Example\n")

with open(infile, 'r') as file:
    for line in file:
        reverseline = line.strip()[::-1]  
        print(reverseline)
