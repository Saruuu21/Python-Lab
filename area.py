square=lambda s:s*s
rectangle=lambda l,b:l*b
triangle=lambda b,h:0.5*b*h

s=float(input("Enter the side of the square: "))
print("Area of square =",square(s))
l=float(input("Enter the length of the rectangle: "))
b=float(input("Enter the breadth of the rectangle: "))
print("Area of rectangle =",rectangle(l,b))
base=float(input("Enter the base of the triangle: "))
h=float(input("Enter the height of the triangle: "))
print("Area of triangle =",triangle(base,h))
