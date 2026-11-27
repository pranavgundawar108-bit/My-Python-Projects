#Program to display first n fibonacci numbers:
n = int(input("Enter number of terms:"))
a = 0
b = 1
i = 0
while(i<n):
    print(a,end = " ")
    c = a + b
    a = b
    b = c
    i += 1