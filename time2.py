class Time:
def __init__(self,hour,minute,second):
self.__hour=hour
self.__minute=minute
self.__second=second

def __add__(self,other):
s=self.__second+other.__second
m=self.__minute+other.__minute+s//60
h=self.__hour+other.__hour+m//60
return Time(h,m%60,s%60)

def display(self):
print("%02d:%02d:%02d" % (self.__hour,self.__minute,self.__second))

h1=int(input("Enter hour of time 1: "))
m1=int(input("Enter minute of time 1: "))
s1=int(input("Enter second of time 1: "))
h2=int(input("Enter hour of time 2: "))
m2=int(input("Enter minute of time 2: "))
s2=int(input("Enter second of time 2: "))
t1=Time(h1,m1,s1)
t2=Time(h2,m2,s2)
t3=t1+t2
print("Time 1 :",end=" ")
t1.display()
print("Time 2 :",end=" ")
t2.display()
print("Sum    :",end=" ")
t3.display()
