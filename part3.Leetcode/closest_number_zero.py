numbers = [1,-1,2,4]

closest = numbers[0]

for num in numbers:

    if abs(num) < abs(closest):

        closest = num

print(abs(closest))        