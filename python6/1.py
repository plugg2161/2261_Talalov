n = int(input())
nums = list(map(int, input().split()))
for i in range(n):
    if nums[i] >= 270:
        print("Crash", i +1)
        break
else:
    print("No crash")

    
