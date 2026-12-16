number = 11

if number < 1:
    raise Exception("Not prime number")

else:
    for num in range(2,number):

        if number % num == 0:

            raise Exception("Not prime Number")

    else:
        print(number)
