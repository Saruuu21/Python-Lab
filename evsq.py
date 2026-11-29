starts=int(input("Enter the starting limit: "))
ends=int(input("Enter the ending limit: "))
for i in range(32,100):
sqr=i*i
if sqr>=starts and sqr<=ends:
d1=sqr//1000
d2=(sqr//100)%10
d3=(sqr//10)%10
d4=sqr%10
if d1%2==0 and d2%2==0 and d3%2==0 and d4%2==0:
print(sqr)
