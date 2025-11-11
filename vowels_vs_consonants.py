T = int(input())
for _ in range(T):
    s = input()
    vowels = 'aeiouAEIOU'
    v = sum(1 for ch in s if ch in vowels)
    c = sum(1 for ch in s if ch.isalpha() and ch not in vowels)
    print(f"{v}{c}")
