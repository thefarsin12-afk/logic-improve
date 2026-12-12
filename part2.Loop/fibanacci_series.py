#4.Find the Fibonacci series up to N terms.

def fibnacci_series(number):

    p = 0

    c = 1

    n = 0

    count = 0

    while count < number:
    
        print(p)

        n = p + c

        p = c

        c = n

        count+=1


fibnacci_series(9)        