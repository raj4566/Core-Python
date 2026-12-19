a = int(input())
b = int(input())
c = int(input())

def add(a, b, c=0):
    return a + b + c
if c == 0:
    print(add(a, b))
else:
        print(add(a, b, c))