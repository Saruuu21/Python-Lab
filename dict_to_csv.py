import csv
data=[{"Name":"Anu","Course":"MCA","Mark":85},
{"Name":"Arun","Course":"MCA","Mark":78},
{"Name":"Meera","Course":"MCA","Mark":92}]
fields=["Name","Course","Mark"]
with open("result.csv","w",newline="") as f:
writer=csv.DictWriter(f,fieldnames=fields)
writer.writeheader()
writer.writerows(data)
print("CSV file written successfully")
with open("result.csv","r") as f:
reader=csv.reader(f)
for row in reader:
print(row)
