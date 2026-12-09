#5. Reverse a number without converting it into a string.

def revese_number(number):

    revese = 0

    while number > 0:

        digit = number % 10

        revese = (revese * 10) + digit

        number = number // 10

    print(revese)

revese_number(1234)
