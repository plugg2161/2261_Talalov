n = int(input())
names = [input() for _ in range(n)]
arr = []
for i in range(1, n-1):
    if names[i - 1] == names[i+1]:
        arr.append(i + 1)

if arr:
    print(*arr)
else:
    print('-1')
