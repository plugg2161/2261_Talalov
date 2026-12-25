n = int(input())
v = list(map(int, input().split()))
min_v = min(v)
ans = 0
for x in v:
    if x == min_v:
        break
    ans += x - min_v
print(ans)
