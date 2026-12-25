t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    if n % 2 == 0 or m % 2 == 0 or n == 1 or m == 1:
        print(1)
    else:
        print(2)
