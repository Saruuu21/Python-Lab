source=input("Enter the source file name: ")
target=input("Enter the target file name: ")
with open(source,"r") as f1, open(target,"w") as f2:
for number,line in enumerate(f1,start=1):
if number%2!=0:
f2.write(line)
print("Contents of",target,":")
with open(target,"r") as f2:
print(f2.read(),end="")
