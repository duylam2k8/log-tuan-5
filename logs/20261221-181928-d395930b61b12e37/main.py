def factorial(n: int) -> int:
    k=1
    for i in range(1,n+1):
      k=k*i
    return k
      

n = int(input())
print(factorial(n))