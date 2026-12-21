def sum_of_digits(n: int) -> int:
    k=0
    while n>0:
      k=k+(n%10)
      n=n//10
    return k
      

n = int(input())
print(sum_of_digits(n))