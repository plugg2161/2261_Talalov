n = int(input())
temps = list(map(int, input().split()))

curr = 0
maxx = 0

for t in temps:
    if t > 0:
        curr += 1
        if curr > maxx:
            maxx = curr
    else:
        curr= 0

print(maxx)
