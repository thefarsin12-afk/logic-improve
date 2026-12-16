number = 1234

reverse = 0

while 0 < number:

    digit = number % 10

    reverse = (reverse * 10) + digit

    number = number // 10

print(reverse)    



