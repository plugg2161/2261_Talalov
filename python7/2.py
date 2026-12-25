n, m = map(int, input().split())
seq = list(range(1, n + 1))
for _ in range(m):
    a, b = map(int, input().split())
    seq[a - 1], seq[b - 1] = seq[b - 1], seq[a - 1]
print(*seq)
