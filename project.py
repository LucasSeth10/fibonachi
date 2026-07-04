def fibbonacci(num):
    a = 0
    b = 1
    for _ in range(num):
        print(a, end='')
        a, b = b, a + b

fibbonacci(10)

print("i used google, and i know what is does, first, we put the var to get the first number then forr _ in range(num): repeats num exactily num times then print(a, end ='') a outputs value a to screen while end="" protects it from jumping out  and we then add then because a, b = b, a + b because it adds the previous numbers together")