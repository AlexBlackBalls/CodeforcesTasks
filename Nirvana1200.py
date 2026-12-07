def mult(n):
    S = 1
    for i in str(n):
        S *= int(i)
    return S


n = input()
best = mult(n)

for i in range(len(n)):
    if n[i] == "0":
        continue
    candidate = n[:i] + str(int(n[i]) - 1) + "9" * (len(n) - i - 1)
    best = max(best, mult(int(candidate)))

print(best)
