n = int(input())
g = [0] * (n + 1)
for k in range(2, n + 1):
	seen = set()
	for i in range(k - 1):
		seen.add(g[i] ^ g[k - 2 - i])
	m = 0
	while m in seen:
		m += 1
	g[k] = m
print(1 if g[n] else 2)
