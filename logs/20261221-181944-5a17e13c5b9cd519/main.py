def fib(n: int) -> int:
  a=0
  b=1
  c=0
  if n==1:
    return 1
  for i in range(1,n):
    c=a+b
    a=b
    b=c
  return c

n = int(input())
print(fib(n))