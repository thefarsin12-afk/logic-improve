number = 7

if number <= 1:
    print("Not Prime Number")

else:
    for i in range(2,number):

        if number % i == 0:
            print("Not Prime")
            break

    else:print("Prime Number")    