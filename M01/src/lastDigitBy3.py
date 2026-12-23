num =int(input())
k = num
#found = False
while num>0:
    digit = num%10
    if digit %3 == 0:
        print(f"The last multiple of 3 in {k} is {digit}.")
        break
#found = True
    num = num//10
else:
    print(f"No multiple of 3 found in {k}.")