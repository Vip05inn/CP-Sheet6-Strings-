A = input().split('=')[1].strip('"')
B = int(input().split('=')[1])
ch = chr(B)
print(A.find(ch) if ch in A else -1)
