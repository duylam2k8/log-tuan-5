def is_perfect_number(x:int) -> bool:
    k=0
    for i in range(1,x):
      if x%i==0:
        k=k+i
    if x==k:
      return True
    return False
        

x = int(input())
print(is_perfect_number(x))