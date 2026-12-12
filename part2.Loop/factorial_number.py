#6. Find the factorial of a number.

def factorial_number(number):

    # factorial = 1

    # i= 1

    # while i <= number:

    #     factorial = factorial * i

    #     i+=1

    # print(factorial)

    factorial = 1

    for i in range(1,number+1):

        factorial = factorial * i

    print(factorial)

factorial_number(5)       