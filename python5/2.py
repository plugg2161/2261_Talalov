n, m = map(int, input().split())
a = list(map(float, input().split()))

for _ in range(m):
    new_a = [(2 * a[0] + a[1]) / 3]
    for i in range(1, n - 1):
        new_a.append((a[i - 1] + a[i] + a[i + 1]) / 3)
    new_a.append((2 * a[-1] + a[-2]) / 3)
    a = new_a

print(*a)
