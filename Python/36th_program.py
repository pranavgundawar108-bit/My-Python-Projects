#Program to find all numbers in range which are Perfect Square and Sum of all Digits in the number is less than 10:

result = []
for i in range(1,11):
    num = i * i
    digit_sum = 0

    for d in str(num):
        digit_sum = digit_sum + int(d)

    if(digit_sum < 10):
        result.append(num)
print(result)