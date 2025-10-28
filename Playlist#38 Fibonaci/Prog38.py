def fib(n):
    a = 0
    b = 1

    if n == 1:
        print(a)
    else:
        print(a)
        print(b)

    for i in range(2, n):
        c = a + b
        print(c)   # 0 1 1 2 3 5 8 13
        a = b
        b = c

fib(9)
