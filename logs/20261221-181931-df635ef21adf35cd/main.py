def hamming_distance(x: int, y: int) -> int:
    k=0
    while x>0 or y>0:
      if (x%2)!=(y%2):
        k=k+1
      x=x//2
      y=y//2
    return k
        
x, y = map(int, input().split())
print(hamming_distance(x, y))