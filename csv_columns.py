import csv
with open("students.csv","r") as f:
reader=csv.DictReader(f)
print("Name","Mark")
for row in reader:
print(row["Name"],row["Mark"])
