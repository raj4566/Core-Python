n = int(input())

def sum_natural(n):
    if n == 0:
        return 0
    else:
        return (n * (n + 1) // 2)

print(sum_natural(n))