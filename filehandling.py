infile="file.txt"
outfile="fileout"
with open(infile,'w') as file:
    file.write("rED BluE GREEN piNk")
with open(infile,'r') as file:
    char=file.read().lower().split()
sorted_characters=sorted(char)
with open(outfile,'w')as file:
    file.write(' '.join(sorted_characters))
with open(outfile,'r')as file:
    outcome=file.read()
    print("outfile contains only lower characters after sorting ")
    print("file handling")
