import csv
with open("book.csv","r")as file:
 reader=csv.reader(file)
 for row in reader:
  if len(row)>1:
   print(row[1])
