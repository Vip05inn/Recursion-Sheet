def fib(n):
    for i in range(n<=1):
        return n
    return fib(n - 1) + fib(n - 2)
n = int(input("enter number for fib :"))
print(fib(n))