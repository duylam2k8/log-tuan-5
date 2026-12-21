def index_of_k(arr, k) -> int:
    n=0
    for i in arr:
        n=n+1
        if k==i:
          return n
    return -1
        
      

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))