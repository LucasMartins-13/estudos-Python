def intervalof(a,b):
    if a > b:
        print('erro')
        return
    elif a == b:
        print(a, end = ' ')
        return
    else:
        intervalof(a+1, b)
        print(a, end = ' ')

def somatorio(n):
    if n == 1:
        return n
    else:
        return n + somatorio(n-1)

print(somatorio(10))