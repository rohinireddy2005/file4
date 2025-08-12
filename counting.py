infile="filein3.txt"
chars=0
words=0
lines=0
with open(infile,'r')as file:
    for line in file:
        lines=lines+1
        chars=chars+len(line)
        words=words+len(line.split())
print("number of lines in file",lines)
print("number of words in file",words)
print("number of chars in file",chars)

