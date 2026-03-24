def fibonacci():
    a, b = 0, 1
    print("first 15 fibonacci numbers:")
    for i in range(15):
        print(a, end=' ')
        a, b = b, a + b
fibonacci()    