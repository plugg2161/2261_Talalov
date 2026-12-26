n = int(input())
a = list(map(int, input().split()))
cur_max = a[0]
count = 0
arr = []
for x in a:
    if x > cur_max:
        cur_max = x
        count = 1
    elif x == cur_max:
        count += 1
    arr.append(cur_max)
    arr.append(count)

print(*arr)
