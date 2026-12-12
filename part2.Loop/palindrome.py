#3. Check whether a number is a palindrome.

def palindrome(number):

    og = number

    reverse = 0

    while number != 0 :

        digit = number % 10

        reverse = (reverse * 10) + digit

        number = number // 10

    if reverse == og:
        print("Palindrome")

    else:print("Not Palindrome")    

palindrome(101)    