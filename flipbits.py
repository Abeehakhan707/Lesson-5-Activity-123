def totalflips(number1, number2):
    flips = 0
    while(number1>0 or number2>0):
        t1=(number1&1)
        t2=(number2&1)
        if(t1!=t2):
            flips+=1
        number1>>=1
        number2>>=1
    return flips

number1 = int(input("Enter the first number:"))
number2 = int(input("Enter the second number:"))
print("The total number of flips required is:", totalflips(number1, number2))