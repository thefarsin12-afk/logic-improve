number = 153

og = number

total = 0

digit_count = len(str(number))

while number != 0:

    last_digit = number % 10

    total = total + last_digit ** digit_count

    number = number // 10

if og == total:
    print("Armstrong Number Result =",{total})

else:
    print("Not Armstrong Number Result =",{total})        
