num = int(input())
k = num
found = False

while num>0:
    digit = num % 10
    if digit % 2 == 0:
        print(f"The last even digit in {k} is {digit}.")
        found = True
        break
    num = num // 10

if not found:
    print("No even digit found.")