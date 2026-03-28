def is_armstrong(num):
    #convert to string to find the number of digits
    power = len(str(num))
    temp = num
    sum = 0
    while temp > 0:
        digit = temp % 10
        sum += digit ** power
        temp //= 10
    return sum == num
#test
print(is_armstrong(153))  # True
print(is_armstrong(123))  # False
