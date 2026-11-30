filename=input("Enter the file name: ")
lines=[]
with open(filename,"r") as f:
for line in f:
lines.append(line.strip())
print("Lines stored in the list :")
print(lines)
