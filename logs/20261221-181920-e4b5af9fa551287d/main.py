def swap(a, b):
    c=a
    a=b
    b=c
    return(a,b)

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)