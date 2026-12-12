#2. Check whether a number is prime.

def prime_number(prime):

    if prime <= 1:
        prime("not prime")

    else:
        for i in range(2,prime):

            if prime % i == 0:
                print("not prime")
                break

        else:print("number is prime")

prime_number(11)        

