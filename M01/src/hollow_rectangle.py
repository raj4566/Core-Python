rows = int(input("Enter the number of rows: "))
col = int(input("Enter the number of columns: "))
for i in range(rows):
    if i == 0 or i == rows-1:
        print('*' * col)
    else:
        print('*' + ' ' * (col-2) + '*')