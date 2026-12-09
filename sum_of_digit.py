#4. Find the sum of digits of a number.

def sumofdigit(number):

    sum = 0
    
    while number > 0:

        digit = number % 10

        sum = sum + digit

        number = number // 10

    print(sum)
    
sumofdigit(126)    