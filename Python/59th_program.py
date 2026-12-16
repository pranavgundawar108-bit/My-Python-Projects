#Function to find sum of digits of the number recursively:

def sum_of_digits(n):
    n = abs(n)
    if(n==0):
        return 0
    return (n % 10) + sum_of_digits(n // 10)
print(sum_of_digits(4567))