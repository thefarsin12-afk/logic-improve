x = 321

x = abs(x)

sign = -1 if x < 0 else 1

reverse = 0

while x > 0:

    digit = x % 10

    reverse = (reverse * 10) + digit

    x = x// 10

reverse = reverse * sign

if reverse < -(2 ** 32) or reverse > (2 ** 32 - 1):

    print(0)

print(reverse)