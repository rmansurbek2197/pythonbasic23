def faktorial(n):
    if n == 0:
        return 1
    else:
        return n * faktorial(n-1)

son = int(input("Son kiriting: "))
print(faktorial(son))