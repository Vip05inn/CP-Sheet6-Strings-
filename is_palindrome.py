T = int(input())
for _ in range(T):
    s = input()
    print(1 if s == s[::-1] else 0)
