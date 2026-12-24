rows = int(input("Enter the number of rows: "))

for i in range(rows):
    print(' '*(rows-i-1), end="")
    for j in range(i+1):
        print(chr(65+j), end="")
    for j in range(i-1,-1,-1):
        print(chr(65+j), end="")
    print()