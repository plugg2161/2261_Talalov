n = int(input())
a = [0] + list(map(int, input().split()))
arr = []
curr = 1

while curr != 0:
    arr.append(curr)
    curr = a[curr]

res = arr + arr[-2::-1]
print(*res)
