#2. Find the largest of three numbers without using max().

def largest_number(num1,num2,num3):

    # print(max(num1,num1,num3), min(num1,num2,num3))
    if num1 > num2 and num1 > num3:
        print (num1)

    elif num2 > num1 and num2 > num3:
        print(num2)

    else:print(num3)    
    
largest_number(10,8,12)    